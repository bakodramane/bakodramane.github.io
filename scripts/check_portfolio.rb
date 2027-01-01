# frozen_string_literal: true

require "json"
require "nokogiri"
require "yaml"

site = File.expand_path(ARGV.fetch(0, "_site"))
# Use the production build here so canonical URLs and the sitemap match the public origin.
origin = YAML.safe_load_file("_config.yml").fetch("url")
apps = YAML.safe_load_file("_data/apps.yml")
featured_apps = apps.select { |app| app["featured_order"] }.sort_by { |app| app.fetch("featured_order") }
publications = YAML.safe_load_file("_data/publications.yml").fetch("topics")
selection = YAML.safe_load_file("_data/featured_publications.yml")
years = selection.map do |item|
  url = item.fetch("url")
  matches = publications.flat_map do |topic|
    topic.fetch("publications").select { |pub| pub["url"] == url }.map { |pub| [topic.fetch("id"), pub] }
  end
  abort "Expected exactly one publication for #{url}" unless matches.size == 1
  topic, publication = matches.first
  abort "Wrong featured topic for #{url}" unless topic == item.fetch("topic")
  publication.fetch("year")
end
publication_urls = selection.map { |item| item.fetch("url") }
abort "Featured publications repeat or are out of order" unless publication_urls.uniq == publication_urls &&
                                                              years == years.sort.reverse

pairs = [["/", "/fr/accueil/"]]
pairs += %w[about apps contact experience expertise insights projects publications].map { |page| ["/#{page}/", "/#{page}-fr/"] }
pairs += featured_apps.map { |app| app.values_at("case_en", "case_fr") }
sitemap = Nokogiri::XML(File.read(File.join(site, "sitemap.xml"))) { |config| config.strict.nonet }
sitemap_urls = sitemap.xpath("//s:url/s:loc", "s" => "http://www.sitemaps.org/schemas/sitemap/0.9").map(&:text)
abort "Invalid sitemap origin" unless sitemap_urls.all? { |url| url.start_with?("#{origin}/") }
abort "Invalid sitemap URL in robots.txt" unless File.readlines(File.join(site, "robots.txt"), chomp: true).include?("Sitemap: #{origin}/sitemap.xml")

pages = {}
titles = []
descriptions = []
pairs.each do |en, fr|
  abort "Missing translation route" if en.nil? || fr.nil?
  alternates = { "en" => origin + en, "fr" => origin + fr, "x-default" => origin + en }
  { en => "en", fr => "fr" }.each do |route, lang|
    url = origin + route
    file = File.join(site, route.delete_prefix("/"), "index.html")
    abort "Missing from the sitemap: #{route}" unless sitemap_urls.count(url) == 1
    page = Nokogiri::HTML(File.read(file))
    pages[route] = page
    titles << page.css("head title").map(&:text)
    descriptions << page.css('head meta[name="description"]').map { |tag| tag["content"] }
    abort "Unexpected document language at #{route}" unless page.at_css("html")["lang"] == lang
    abort "Expected exactly one H1 at #{route}" unless page.css("h1").size == 1
    canonicals = page.css('head link[rel="canonical"]').map { |link| link["href"] }
    abort "Expected one self-canonical at #{route}" unless canonicals == [url]
    languages = page.css("head link[hreflang]").map { |link| [link["hreflang"], link["href"]] }
    abort "Incorrect alternate links at #{route}" unless languages.size == 3 && languages.to_h == alternates
    switch = page.css(".language-switch a[hreflang]").map { |link| [link["hreflang"], link["href"]] }.to_h
    abort "Incorrect language switch at #{route}" unless switch == { "en" => en, "fr" => fr }

    images = page.css('head meta[property="og:image"]').map { |tag| tag["content"] }
    expected_image = "#{origin}/assets/img/social-preview.png"
    abort "Incorrect social preview at #{route}" unless images == [expected_image]
    abort "Incorrect large image card at #{route}" unless page.at_css('head meta[name="twitter:card"]')&.[]("content") == "summary_large_image"
    structured_data = page.css('head script[type="application/ld+json"]').map { |script| JSON.parse(script.text) }
    abort "Missing structured data at #{route}" if structured_data.empty?
    next unless ["/", "/fr/accueil/", "/about/", "/about-fr/"].include?(route)

    people = structured_data.select { |record| record["@type"] == "Person" }
    abort "Incorrect Person data at #{route}" unless people.size == 1 && people.first["@id"] == "#{origin}/#dramane-bako"
  end
end

[titles, descriptions].each do |values|
  abort "Missing, duplicate or empty page metadata" unless values.all? { |group| group.size == 1 && !group.first.to_s.strip.empty? } &&
                                                         values.uniq == values
end

["/", "/fr/accueil/", "/publications/", "/publications-fr/"].each do |route|
  rendered_urls = pages.fetch(route).css(".featured-publications article a").map { |link| link["href"] }
  abort "Incorrect featured publications at #{route}" unless rendered_urls == publication_urls
end

{ "/" => "en", "/fr/accueil/" => "fr" }.each do |route, lang|
  rendered = pages.fetch(route).css(".featured-work article").map { |card| card["data-featured-app"] }
  abort "Incorrect featured case order at #{route}" unless rendered == featured_apps.map { |app| app.fetch("id") }
  featured_apps.each do |app|
    path = app.fetch("case_#{lang}")
    abort "Missing direct homepage link to #{path}" unless pages.fetch(route).at_css(%(.featured-work a[href="#{path}"]))
  end
end

%w[AGENTS.md docs scripts].each do |path|
  abort "Internal content was published: #{path}" if File.exist?(File.join(site, path))
end

png = File.binread(File.join(site, "assets/img/social-preview.png"), 24)
abort "Social preview must be a 1200×630 PNG" unless png.start_with?("\x89PNG\r\n\x1a\n".b) &&
                                                    png.byteslice(16, 8).unpack("NN") == [1200, 630]
puts "Verified #{pages.size} bilingual pages, metadata, sitemap, social image and featured selections."
