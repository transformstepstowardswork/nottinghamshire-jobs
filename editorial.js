(function () {
  'use strict';
  const PAGE_SIZE = 12;
  const normalize = (value) => String(value || '').normalize('NFKC').trim().replace(/\s+/gu, ' ').toLocaleLowerCase();

  function readState(search, activity = false) {
    const params = new URLSearchParams(search);
    const rawPage = Number(params.get('page'));
    return {
      q: params.get('q') || '', category: params.get('category') || '', tag: params.get('tag') || '',
      status: activity && ['all', 'upcoming', 'uncertain', 'past'].includes(params.get('status')) ? params.get('status') : (activity ? 'upcoming' : 'all'),
      page: Number.isSafeInteger(rawPage) && rawPage > 0 ? rawPage : 1
    };
  }

  function urlFor(path, state, activity = false) {
    const params = new URLSearchParams();
    ['q', 'category', 'tag'].forEach((key) => { if (state[key]) params.set(key, state[key]); });
    if (activity && state.status !== 'upcoming') params.set('status', state.status);
    if (state.page > 1) params.set('page', state.page);
    return path + (params.size ? '?' + params.toString() : '');
  }

  function selectEntries(entries, state, size = PAGE_SIZE) {
    const words = normalize(state.q).split(' ').filter(Boolean);
    const matches = entries.filter((entry) => {
      const topics = entry.tags.map(normalize);
      const haystack = normalize([entry.title, entry.summary, entry.author, entry.category, ...entry.tags].join(' '));
      return (!state.category || normalize(entry.category) === normalize(state.category)) &&
        (!state.tag || topics.includes(normalize(state.tag))) &&
        (state.status === 'all' || entry.status === state.status) && words.every((word) => haystack.includes(word));
    });
    const pages = Math.max(1, Math.ceil(matches.length / size));
    const page = Math.min(Math.max(1, state.page), pages);
    return { matches, total: matches.length, page, pages, visible: matches.slice((page - 1) * size, page * size) };
  }

  function mount(document, window) {
    const root = document.querySelector('[data-editorial-browser]');
    const detail = document.querySelector('[data-editorial-detail]');
    const section = document.documentElement.dataset.contentSection;
    const locale = document.documentElement.lang;
    const storageKey = 'transform-editorial:' + section + ':' + locale;
    if (detail) {
      const back = detail.querySelector('[data-editorial-back]');
      try {
        const saved = new URL(window.sessionStorage.getItem(storageKey), window.location.href);
        const fallback = new URL(back.href);
        if (saved.origin === fallback.origin && saved.pathname === fallback.pathname) back.href = saved.href;
      } catch (_) { /* Browsing still works if storage is disabled. */ }
      const headings = [...detail.querySelectorAll('.editorial-prose h2[id], .editorial-prose h3[id]')];
      const contents = detail.querySelector('.editorial-contents');
      if (headings.length >= 3 && contents) {
        headings.forEach((heading) => {
          const item = document.createElement('li');
          const link = document.createElement('a');
          link.href = '#' + encodeURIComponent(heading.id);
          link.textContent = heading.textContent;
          item.appendChild(link);
          contents.querySelector('ol').appendChild(item);
        });
        contents.hidden = false;
      }
      const ended = detail.querySelector('[data-event-ended]');
      if (ended) {
        const update = () => { ended.hidden = window.TransformActivities.classify(ended.dataset) !== 'past'; };
        update();
        window.setInterval(update, 30000);
      }
    }
    if (!root) return;
    const controls = root.querySelector('.editorial-controls');
    if (!controls) return;
    const ui = JSON.parse(root.dataset.ui);
    const activity = section === 'activities';
    const cards = [...root.querySelectorAll('[data-entry]')];
    const entries = cards.map((card) => ({ card, ...card.dataset, tags: JSON.parse(card.dataset.tags || 'null') || [], status: 'all' }));
    const input = root.querySelector('#editorial-search');
    const topic = root.querySelector('#editorial-topic');
    const status = root.querySelector('#editorial-status');
    const clear = root.querySelector('#editorial-search-clear');
    const categories = [...root.querySelectorAll('[data-category-choice]')];
    const pagination = root.querySelector('.editorial-pagination');
    const previous = root.querySelector('#editorial-previous');
    const next = root.querySelector('#editorial-next');
    const topicLabels = new Map();
    entries.forEach((entry) => entry.tags.forEach((tag) => { if (normalize(tag) && !topicLabels.has(normalize(tag))) topicLabels.set(normalize(tag), tag.trim().replace(/\s+/gu, ' ')); }));
    [...topicLabels.values()].sort((a, b) => a.localeCompare(b, locale)).forEach((tag) => {
      const option = document.createElement('option');
      option.value = tag;
      option.textContent = tag;
      topic.appendChild(option);
    });
    let state = readState(window.location.search, activity);
    let composing = false;

    function render(mode) {
      if (activity) entries.forEach((entry) => { entry.status = window.TransformActivities.classify(entry.card.dataset); });
      const selection = selectEntries(entries, state);
      state.page = selection.page;
      cards.forEach((card) => { card.hidden = true; });
      selection.visible.forEach((entry) => { entry.card.hidden = false; });
      if (!composing) input.value = state.q;
      clear.hidden = !state.q;
      const actualTopic = topicLabels.get(normalize(state.tag));
      // An obsolete topic remains visible and yields an honest empty state.
      const unknownOption = topic.querySelector('[data-unknown-topic]');
      if (unknownOption) unknownOption.remove();
      if (state.tag && !actualTopic) {
        const option = document.createElement('option');
        option.value = state.tag; option.textContent = state.tag;
        option.setAttribute('data-unknown-topic', ''); topic.appendChild(option);
      }
      topic.value = actualTopic || state.tag;
      if (status) status.value = state.status;
      categories.forEach((link) => {
        const active = normalize(link.dataset.categoryChoice) === normalize(state.category);
        if (active) link.setAttribute('aria-current', 'true'); else link.removeAttribute('aria-current');
        link.href = urlFor(window.location.pathname, { ...state, category: link.dataset.categoryChoice, page: 1 }, activity);
      });
      root.querySelector('#editorial-no-results').hidden = selection.total !== 0;
      root.querySelector('#editorial-results').textContent = selection.total + ' ' + (selection.total === 1 ? ui.result : ui.results);
      pagination.hidden = selection.pages <= 1;
      previous.hidden = state.page <= 1;
      next.hidden = state.page >= selection.pages;
      previous.href = urlFor(window.location.pathname, { ...state, page: state.page - 1 }, activity);
      next.href = urlFor(window.location.pathname, { ...state, page: state.page + 1 }, activity);
      root.querySelector('#editorial-page-number').textContent = ui.page + ' ' + state.page + ' / ' + selection.pages;
      const url = urlFor(window.location.pathname, state, activity);
      if (mode) window.history[mode + 'State'](null, '', url);
      try { window.sessionStorage.setItem(storageKey, new URL(url, window.location.href).href); } catch (_) { /* Optional continuity. */ }
    }

    function change(patch, mode = 'push') { state = { ...state, ...patch, page: patch.page || 1 }; render(mode); }
    input.addEventListener('compositionstart', () => { composing = true; });
    input.addEventListener('input', (event) => { if (!composing && !event.isComposing) change({ q: input.value }, 'replace'); });
    input.addEventListener('compositionend', () => { composing = false; change({ q: input.value }, 'replace'); });
    clear.addEventListener('click', () => { change({ q: '' }); input.focus(); });
    topic.addEventListener('change', () => change({ tag: topic.value }));
    if (status) status.addEventListener('change', () => change({ status: status.value }));
    categories.forEach((link) => link.addEventListener('click', (event) => {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault(); change({ category: link.dataset.categoryChoice });
    }));
    root.querySelector('#editorial-reset').addEventListener('click', () => { state = readState('', activity); render('push'); input.focus(); });
    [previous, next].forEach((link) => link.addEventListener('click', (event) => {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault(); state = readState(new URL(link.href).search, activity); render('push');
      root.querySelector('#editorial-results').scrollIntoView({ block: 'nearest' });
    }));
    window.addEventListener('popstate', () => { state = readState(window.location.search, activity); render(); });
    render('replace');
    controls.hidden = false;
    root.querySelector('.editorial-nojs').hidden = true;
    if (activity) window.setInterval(() => render(), 30000);
  }

  if (typeof module !== 'undefined' && module.exports) module.exports = { normalize, readState, urlFor, selectEntries, mount };
  else mount(document, window);
}());
