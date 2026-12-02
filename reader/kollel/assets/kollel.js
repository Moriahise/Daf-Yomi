/* Kollel Iyun Hadaf side panel. Progressive enhancement: all material is already in the page. */
(() => {
  'use strict';
  const panel = document.querySelector('.kollel');
  if (!panel) return;
  const root = document.documentElement;
  const STATE = 'dafyomi.kollel', KNOWN = 'dafyomi.kollel.known';
  const read = (key, fallback) => { try { return JSON.parse(localStorage.getItem(key)) ?? fallback; } catch (_) { return fallback; } };
  const write = (key, value) => { try { localStorage.setItem(key, JSON.stringify(value)); } catch (_) { /* storage is optional */ } };
  const state = Object.assign({ open: false, pinned: false, tab: null }, read(STATE, {}));
  const panes = new Map([...panel.querySelectorAll('[data-pane]')].map(p => [p.dataset.pane, p]));
  const tabs = [...panel.querySelectorAll('.kollel-tab')];
  const wide = () => matchMedia('(min-width:1101px)').matches;
  let chosen = false, returnFocus = null;

  root.classList.add('kollel-ready');
  panel.setAttribute('role', 'complementary');
  panel.querySelectorAll('[hidden][data-kollel-pin],[hidden][data-kollel-close],[hidden][data-kollel-expand],[hidden][data-kollel-reset],.kollel-check[hidden],.kollel-hint[hidden],.kollel-score[hidden]').forEach(el => { el.hidden = false; });

  const launcher = document.createElement('button');
  launcher.type = 'button';
  launcher.className = 'kollel-launcher';
  launcher.setAttribute('aria-controls', 'kollel');
  launcher.title = 'Insights · עיון הדף  (i)';
  for (const [lang, text] of [['en', 'Insights'], ['he', 'עיון הדף']]) {
    const span = document.createElement('span');
    span.className = 'l-' + lang; span.lang = lang; span.dir = lang === 'he' ? 'rtl' : 'ltr'; span.textContent = text;
    launcher.append(span);
  }
  document.body.append(launcher);

  function preferredTab(useSaved) {
    if ((useSaved || chosen) && state.tab && panes.has(state.tab)) return state.tab;
    const order = root.dataset.mode === 'he' ? ['charts', 'chidon', 'insights'] : ['insights', 'charts', 'chidon'];
    return order.find(key => panes.has(key));
  }
  function selectTab(key, remember) {
    if (!panes.has(key)) return;
    panes.forEach((pane, name) => { pane.hidden = name !== key; });
    tabs.forEach(tab => tab.setAttribute('aria-selected', String(tab.dataset.kollelTab === key)));
    if (remember) { chosen = true; state.tab = key; write(STATE, state); }
  }
  function applyPin() {
    const pinned = state.pinned && state.open && wide();
    root.classList.toggle('kollel-pinned', pinned);
    panel.querySelector('[data-kollel-pin]')?.setAttribute('aria-pressed', String(state.pinned));
  }
  function open(focus = true) {
    if (!state.open) returnFocus = document.activeElement;
    state.open = true; write(STATE, state);
    root.classList.add('kollel-is-open');
    panel.removeAttribute('aria-hidden');
    applyPin();
    if (focus && !(state.pinned && wide())) panel.querySelector('.kollel-tab[aria-selected=true]')?.focus({ preventScroll: true });
  }
  function close() {
    state.open = false; write(STATE, state);
    root.classList.remove('kollel-is-open', 'kollel-pinned');
    panel.setAttribute('aria-hidden', 'true');
    (returnFocus && document.contains(returnFocus) ? returnFocus : launcher).focus({ preventScroll: true });
  }
  function reveal(id) {
    const target = id && document.getElementById(id);
    if (!target || !panel.contains(target)) return;
    const pane = target.closest('[data-pane]');
    if (pane) selectTab(pane.dataset.pane, false);
    if (target.tagName === 'DETAILS') target.open = true;
    open(false);
    requestAnimationFrame(() => {
      target.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
      target.classList.remove('kollel-flash'); void target.offsetWidth; target.classList.add('kollel-flash');
    });
  }

  launcher.addEventListener('click', () => open());
  document.querySelectorAll('[data-kollel-open]').forEach(a => a.addEventListener('click', event => {
    event.preventDefault(); root.classList.contains('kollel-is-open') ? close() : open();
  }));
  panel.querySelector('[data-kollel-close]')?.addEventListener('click', close);
  panel.querySelector('[data-kollel-pin]')?.addEventListener('click', () => { state.pinned = !state.pinned; write(STATE, state); applyPin(); });
  tabs.forEach(tab => tab.addEventListener('click', event => { event.preventDefault(); selectTab(tab.dataset.kollelTab, true); panel.querySelector('.kollel-body').scrollTop = 0; }));
  tabs.forEach((tab, i) => tab.addEventListener('keydown', event => {
    const step = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
    if (!step) return;
    const next = tabs[(i + step + tabs.length) % tabs.length];
    next.focus(); selectTab(next.dataset.kollelTab, true);
  }));
  document.querySelectorAll('.contents a.kollel-toc').forEach(a => a.addEventListener('click', event => {
    event.preventDefault(); chosen = true; reveal(a.getAttribute('href').slice(1));
  }));

  const expand = panel.querySelector('[data-kollel-expand]');
  const items = [...panel.querySelectorAll('.kollel-item')];
  const syncExpand = () => { if (expand) expand.textContent = items.every(d => d.open) ? 'Close all' : 'Open all'; };
  expand?.addEventListener('click', () => { const all = !items.every(d => d.open); items.forEach(d => { d.open = all; }); syncExpand(); });
  items.forEach(d => d.addEventListener('toggle', syncExpand)); syncExpand();

  // Chidon self-check, remembered per question in this browser.
  const known = new Set(read(KNOWN, []));
  const questions = [...panel.querySelectorAll('.kollel-quiz li[data-q]')];
  const score = panel.querySelector('.kollel-score');
  function paint() {
    let count = 0;
    questions.forEach(li => {
      const on = known.has(li.dataset.q); if (on) count++;
      li.classList.toggle('known', on);
      li.querySelector('.kollel-check').setAttribute('aria-pressed', String(on));
    });
    if (score) score.textContent = questions.length ? `✓ ${count} / ${questions.length}` : '';
  }
  questions.forEach(li => li.querySelector('.kollel-check').addEventListener('click', () => {
    known.has(li.dataset.q) ? known.delete(li.dataset.q) : known.add(li.dataset.q);
    write(KNOWN, [...known]); paint();
  }));
  panel.querySelector('[data-kollel-reset]')?.addEventListener('click', () => { questions.forEach(li => known.delete(li.dataset.q)); write(KNOWN, [...known]); paint(); });
  paint();

  // Language changes choose the matching material unless the learner picked a tab.
  document.querySelectorAll('[data-mode-set]').forEach(b => b.addEventListener('click', () => setTimeout(() => { if (!chosen) selectTab(preferredTab(false), false); })));

  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && root.classList.contains('kollel-is-open') && !(state.pinned && wide())) { close(); return; }
    if (event.key !== 'i' || event.ctrlKey || event.metaKey || event.altKey) return;
    if (/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName) || document.activeElement?.isContentEditable) return;
    root.classList.contains('kollel-is-open') ? close() : open();
  });
  addEventListener('resize', applyPin);
  let restore = [];
  addEventListener('beforeprint', () => { restore = items.filter(d => !d.open); restore.forEach(d => { d.open = true; }); });
  addEventListener('afterprint', () => { restore.forEach(d => { d.open = false; }); });
  addEventListener('hashchange', () => { if (location.hash === '#kollel') open(); else if (location.hash.startsWith('#kollel-')) reveal(location.hash.slice(1)); });

  selectTab(preferredTab(true), false);
  if (location.hash.startsWith('#kollel-')) reveal(location.hash.slice(1));
  else if (location.hash === '#kollel' || (state.open && state.pinned && wide())) open(false);
  else { panel.setAttribute('aria-hidden', 'true'); state.open = false; }
})();
