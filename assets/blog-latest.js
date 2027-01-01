(function () {
  'use strict';

  const component = document.querySelector('.blog-latest');
  if (!component || !window.fetch || !window.AbortController) return;

  const list = component.querySelector('.blog-latest__articles');
  if (list.childElementCount) return;

  const atom = 'http://www.w3.org/2005/Atom';
  const xmlLanguage = 'http://www.w3.org/XML/1998/namespace';
  const blogOrigin = 'https://aiforstats.org';
  const lang = component.dataset.lang;
  const dateFormat = new Intl.DateTimeFormat(lang === 'fr' ? 'fr-FR' : 'en-GB', {
    day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC'
  });
  const controller = new AbortController();
  const timeout = window.setTimeout(() => controller.abort(), 4500);

  function elements(parent, name) {
    return Array.from(parent.children).filter(node => node.namespaceURI === atom && node.localName === name);
  }

  function text(entry, name) {
    const node = elements(entry, name)[0];
    return node ? node.textContent.trim() : '';
  }

  function readEntry(entry, feedLanguage) {
    const entryLang = entry.getAttributeNS(xmlLanguage, 'lang') || feedLanguage || 'en';
    if (entryLang.toLowerCase().split('-')[0] !== lang) return null;

    const link = elements(entry, 'link').find(node => {
      const rel = node.getAttribute('rel');
      return !rel || rel === 'alternate';
    });
    const title = text(entry, 'title');
    const rawDate = text(entry, 'published') || text(entry, 'updated');
    const date = Date.parse(rawDate);
    if (!link || !title || !Number.isFinite(date)) return null;

    try {
      const url = new URL(link.getAttribute('href'));
      if (url.origin !== blogOrigin || url.username || url.password) return null;
      url.hash = '';
      const summary = document.createElement('template');
      summary.innerHTML = text(entry, 'summary');
      summary.content.querySelectorAll('script, style').forEach(element => element.remove());
      const excerpt = summary.content.textContent.trim().replace(/\s+/g, ' ');
      return { excerpt: excerpt.length > 165 ? excerpt.slice(0, 162).trimEnd() + '…' : excerpt, id: text(entry, 'id'), href: url.href, key: url.pathname.replace(/\/$/, ''), title, date };
    } catch (error) {
      return null;
    }
  }

  function renderArticles(xml) {
    const feed = new DOMParser().parseFromString(xml, 'application/xml').documentElement;
    if (feed.localName !== 'feed' || feed.namespaceURI !== atom) return;
    const feedLanguage = feed.getAttributeNS(xmlLanguage, 'lang');
    const entries = elements(feed, 'entry').map(entry => readEntry(entry, feedLanguage))
      .filter(Boolean).sort((a, b) => b.date - a.date);

    const seenPaths = new Set();
    const seenIds = new Set();
    for (const entry of entries) {
      if (seenPaths.has(entry.key) || (entry.id && seenIds.has(entry.id))) continue;
      seenPaths.add(entry.key);
      if (entry.id) seenIds.add(entry.id);

      const article = document.createElement('article');
      article.className = 'portfolio-tile';
      const time = document.createElement('time');
      time.dateTime = new Date(entry.date).toISOString();
      time.textContent = dateFormat.format(entry.date);
      const heading = document.createElement('h3');
      const anchor = document.createElement('a');
      anchor.href = entry.href;
      anchor.textContent = entry.title;
      heading.appendChild(anchor);
      const label = document.createElement('span');
      label.className = 'tile-kicker';
      label.append(lang.toUpperCase() + ' · ', time);
      article.append(label, heading);
      if (entry.excerpt) {
        const description = document.createElement('p');
        description.textContent = entry.excerpt;
        article.appendChild(description);
      }
      list.appendChild(article);
      if (list.childElementCount === 3) break;
    }
    list.hidden = list.childElementCount === 0;
  }

  fetch(component.dataset.feed, { credentials: 'omit', signal: controller.signal, redirect: 'error' })
    .then(response => {
      if (!response.ok) throw new Error('Blog feed unavailable');
      return response.text();
    })
    .then(renderArticles)
    .catch(() => { /* Keep the blog invitation available. */ })
    .finally(() => window.clearTimeout(timeout));
}());
