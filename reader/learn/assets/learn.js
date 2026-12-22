/* Beit Midrash · guided learning of the daily daf.
   Opens over the shiur page and leaves the page beneath it untouched. It reads what the page already
   holds (guiding question, the shiur's sections, Kollel Iyun Hadaf insights, tables and review questions),
   the source sheet (the Hebrew Gemara) and one data file per daf (English Gemara, Rashi, Tosafot,
   the Yerushalmi on each Mishnah with Penei Moshe). A teacher leads through all of it, with read-aloud,
   choices, keyword highlighting, notes and questions. Wording varies by a seeded random choice:
   similar each time, never quite the same. */
(() => {
  'use strict';
  const starts = [...document.querySelectorAll('[data-lh-start]')];
  const V = window.LEHRHAUS_VOICES;
  if (!starts.length || !V || !window.fetch || !window.DOMParser) return;

  const root = document.documentElement;
  const KEY = 'dafyomi.lehrhaus';
  const BACKUP = 'dafyomi.lehrhaus';
  const KNOWN = 'dafyomi.kollel.known';     // shared with the Kollel panel's ✓ marks
  const MAX_NOTE = 4000;
  const isRecord = value => value !== null && typeof value === 'object' && !Array.isArray(value);
  let temporaryState = null;
  const load = () => {
    if (temporaryState) return temporaryState;
    try { const data = JSON.parse(localStorage.getItem(KEY)); return isRecord(data) ? data : {}; }
    catch (_) { return {}; }
  };
  function save(data, { restore = false } = {}) {
    try { localStorage.setItem(KEY, JSON.stringify(data)); temporaryState = null; return true; }
    catch (_) { if (!restore) temporaryState = data; return false; }
  }
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const bi = (en, he) => `<span class="l-en" lang="en" dir="ltr">${en}</span><span class="l-he" lang="he" dir="rtl">${he}</span>`;
  const T = (en, he) => ({ en, he: he === undefined ? en : he });
  const mode = () => root.dataset.mode || 'en';

  // ------------------------------------------------------------------ numbers and names
  const GEM = [[400, 'ת'], [300, 'ש'], [200, 'ר'], [100, 'ק'], [90, 'צ'], [80, 'פ'], [70, 'ע'], [60, 'ס'], [50, 'נ'], [40, 'מ'], [30, 'ל'], [20, 'כ'], [10, 'י'], [9, 'ט'], [8, 'ח'], [7, 'ז'], [6, 'ו'], [5, 'ה'], [4, 'ד'], [3, 'ג'], [2, 'ב'], [1, 'א']];
  function gem(n) {
    let out = '';
    for (const [value, letter] of GEM) while (n >= value) {
      if (n === 15) { out += 'טו'; n = 0; break; }
      if (n === 16) { out += 'טז'; n = 0; break; }
      out += letter; n -= value;
    }
    return out;
  }
  const unGem = word => [...word].reduce((n, ch) => n + (GEM.find(([, letter]) => letter === ch)?.[0] || 0), 0);
  // "18a:3" / "י״ח א:ג"
  const refOf = (daf, amud, n) => T(`${daf}${amud}${n ? ':' + n : ''}`, `${gem(daf)}${amud === 'a' ? '.' : ':'}${n ? ' ' + gem(n) : ''}`);
  const DAYS = [['Sunday', 'יום ראשון'], ['Monday', 'יום שני'], ['Tuesday', 'יום שלישי'], ['Wednesday', 'יום רביעי'], ['Thursday', 'יום חמישי'], ['Friday', 'יום שישי'], ['Shabbat', 'שבת']];
  const MARKS = { gemara: 'גמ׳', mishnah: 'משנה', rashi: 'רש״י', tosafot: 'תוס׳', rashbam: 'רשב״ם', yerushalmi: 'ירו׳',
    'penei-moshe': 'פנ״מ', 'korban-haedah': 'קה״ע', bartenura: 'רע״ב', rambam: 'רמב״ם',
    insight: 'עיון', chart: 'טבלה', shiur: 'שיעור', review: 'חזרה', you: '·' };
  const NAMES = {
    gemara: T('Gemara', 'גמרא'), rashi: T('Rashi', 'רש״י'), tosafot: T('Tosafot', 'תוספות'), rashbam: T('Rashbam', 'רשב״ם'),
    mishnah: T('Mishnah', 'משנה'), yerushalmi: T('Yerushalmi', 'ירושלמי'), 'penei-moshe': T('Penei Moshe', 'פני משה'),
    'korban-haedah': T('Korban HaEdah', 'קרבן העדה'), bartenura: T('Bartenura', 'ברטנורא'), rambam: T('Rambam', 'רמב״ם'),
    insight: T('Kollel insight', 'עיון הכולל'),
    chart: T('Kollel table', 'טבלת הכולל'), shiur: T('The shiur', 'השיעור')
  };
  // Tosafot call Rashi "the Kuntres"; a mention turns two commentaries into a conversation.
  const MENTIONS = { rashi: [/הקונטרס|בקונטרס|פירש"י|פרש"י|פי' הקונטרס|רש"י|רש״י|פ"ה/, /\bRashi\b/] };

  // ------------------------------------------------------------------ seeded variation
  function mulberry(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function hash(text) { let h = 2166136261; for (const ch of text) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }

  // ------------------------------------------------------------------ text helpers
  const strip = s => s.replace(/־/g, ' ').replace(/[֑-ׇ]/g, '');
  const FINALS = { 'ך': 'כ', 'ם': 'מ', 'ן': 'נ', 'ף': 'פ', 'ץ': 'צ' };
  const skeleton = w => strip(w).replace(/[^א-ת]/g, '').replace(/[ךםןףץ]/g, c => FINALS[c]).replace(/(?!^)[וי]/g, '');
  const SKIP = new Set(['וגו', 'וכו', 'כו', 'וגומר', 'גו']);
  const HE_STOP = new Set(['את', 'על', 'של', 'אם', 'לא', 'הוא', 'היא', 'זה', 'זו', 'מה', 'כי', 'אלא', 'או', 'גמ', 'מתני', 'אמר', 'רבי', 'דתנא', 'והא', 'ליה', 'להו', 'הכי', 'נמי', 'אי', 'ואי', 'הא', 'מאי', 'דאמר', 'קא', 'כל', 'אין', 'אינו', 'יש', 'ולא', 'לו', 'בו', 'לה', 'בה', 'כן', 'אף', 'דף', 'מדוע', 'באר', 'הדין', 'דין', 'ומה', 'למה']);
  const EN_STOP = new Set('the and that this with from which there their they them have been were what when where would could should into about also only then than because since does said says gemara rabbi mishna mishnah baraita other these those between while whether shall will must upon even both each such some more most very case cases with without against after before being does done just like'.split(' '));
  function textOf(html) {
    const box = document.createElement('div');
    box.innerHTML = html;
    box.querySelectorAll('small, sup, .pa-verse-credit, .lh-credit').forEach(n => n.remove());
    return box.textContent.replace(/\s+/g, ' ').trim();
  }
  // Opening words of a comment: bold, or (Vilna Rashi/Tosafot) the words before " - ".
  function lemmaOf(html) {
    if (!html) return '';
    const box = document.createElement('div');
    box.innerHTML = html;
    const b = box.querySelector('b, strong');
    if (b) return b.textContent.replace(/[.:,;]+\s*$/, '').trim();
    const text = box.textContent;
    const dash = text.indexOf(' - ');
    return dash > 0 && dash < 90 ? text.slice(0, dash).replace(/[.:,;]+\s*$/, '').trim() : '';
  }
  function findRun(tokens, lemma) {
    const words = lemma.split(/[\s־]+/).map(skeleton).filter(w => w && !SKIP.has(w)).slice(0, 4);
    if (!words.length) return null;
    const norm = tokens.map(skeleton);
    const same = (a, b) => a === b || (a.length > 1 && b.length > 1 && (a.slice(1) === b || b.slice(1) === a));
    for (let need = words.length; need >= 1; need--) {
      for (let i = 0; i + need <= norm.length; i++) {
        let ok = true;
        for (let j = 0; j < need; j++) if (!same(norm[i + j], words[j])) { ok = false; break; }
        if (ok) return [i, i + need - 1];
      }
      if (need <= Math.min(2, words.length - 1)) break;
    }
    return null;
  }
  const heWords = text => new Set(strip(text).split(/[^א-ת"״׳']+/).map(skeleton).filter(w => w.length >= 3 && !HE_STOP.has(w)));
  const enWords = text => new Set((text.toLowerCase().match(/[a-z][a-z'’-]{3,}/g) || []).filter(w => !EN_STOP.has(w)));
  const overlap = (a, b) => { let n = 0; for (const w of a) if (b.has(w)) n++; return n; };

  // ------------------------------------------------------------------ reading the material
  async function fetchDoc(url) {
    const response = await fetch(url, { credentials: 'same-origin' });
    if (!response.ok) throw new Error(`${response.status} ${url}`);
    return new DOMParser().parseFromString(await response.text(), 'text/html');
  }
  // The data file is gzip; Pages may or may not decompress it on the way.
  async function fetchData(url) {
    const response = await fetch(url, { credentials: 'same-origin' });
    if (!response.ok) throw new Error(`${response.status} ${url}`);
    const bytes = new Uint8Array(await response.arrayBuffer());
    if (bytes[0] === 0x1f && bytes[1] === 0x8b) {
      if (!('DecompressionStream' in window)) throw new Error('This browser cannot open compressed data');
      const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
      return JSON.parse(await new Response(stream).text());
    }
    return JSON.parse(new TextDecoder().decode(bytes));
  }
  function sheetLines(doc, daf) {
    // Hebrew Gemara from the source sheet, one line per Sefaria segment: { a: {n: text}, b: {...} }
    const out = { a: {}, b: {} };
    doc.querySelectorAll('article.source').forEach(article => {
      const heading = article.querySelector('h3 .l-en')?.textContent.trim() || '';
      const match = heading.match(/(\d+)([ab])(?::(\d+)(?:-(\d+))?)?$/);
      if (!match || +match[1] !== daf) return;
      const first = match[3] ? +match[3] : 1;
      const lines = (article.querySelector('blockquote')?.textContent || '').split('\n').map(x => x.trim()).filter(Boolean);
      lines.forEach((text, k) => { out[match[2]][first + k] = text; });
    });
    return out;
  }
  function readPage() {
    const q = document.querySelector('.guiding-question');
    const guiding = q ? T(q.querySelector('p.l-en')?.textContent.trim() || '', q.querySelector('p.l-he')?.textContent.trim() || '') : null;
    const sections = [...document.querySelectorAll('.lesson-section')].map(section => ({
      id: section.id,
      title: T(section.querySelector('h2 .l-en')?.textContent.trim() || '', section.querySelector('h2 .l-he')?.textContent.trim() || ''),
      text: T(section.querySelector('.paragraph-pair p.l-en')?.textContent.trim() || '', section.querySelector('.paragraph-pair p.l-he')?.textContent.trim() || ''),
      amudim: [...section.querySelectorAll('.section-refs .l-en')].map(s => (s.textContent.match(/\d+([ab])$/) || [])[1]).filter(Boolean)
    }));
    const kollel = document.querySelector('#kollel');
    const insights = kollel ? [...kollel.querySelectorAll('.kollel-item')].map(item => ({
      id: item.id, n: item.querySelector('.kollel-no')?.textContent.trim() || '',
      title: item.querySelector('.kollel-title')?.textContent.trim() || '',
      amud: (item.querySelector('.kollel-amud')?.textContent.match(/[ab]$/) || [])[0] || '',
      blocks: [...item.querySelectorAll('.kollel-text > p')].map(p => p.innerHTML)
    })) : [];
    const charts = [];
    if (kollel) {
      let amud = '';
      let pending = null;
      for (const node of kollel.querySelectorAll('.kollel-charts > *')) {
        if (node.matches('.masechtalabel')) { amud = /:/.test(node.textContent) ? 'b' : 'a'; continue; }
        if (node.matches('.textline')) { pending = { amud, question: node.textContent.trim(), html: node.outerHTML }; charts.push(pending); continue; }
        if (pending && node.matches('.tabletext, table')) pending.html += node.outerHTML;
      }
    }
    const questions = kollel ? [...kollel.querySelectorAll('.kollel-quiz li[data-q]')].map(li => ({
      id: li.dataset.q, n: li.querySelector('.kollel-qn')?.textContent.replace('.', '').trim() || '',
      html: li.querySelector('.kollel-q')?.innerHTML || '', text: li.querySelector('.kollel-q')?.textContent.trim() || '',
      ref: li.querySelector('.kollel-ref')?.textContent.replace(/[()]/g, '').trim() || ''
    })) : [];
    const credit = kollel?.querySelector('.kollel-credit')?.innerHTML || '';
    const originals = kollel ? [...kollel.querySelectorAll('.kollel-tools a[href^="http"]')].map(a => a.href) : [];
    return { guiding, sections, insights, charts, questions, credit, originals };
  }
  async function readLesson(button) {
    const base = new URL('./', location.href);
    const daf = +button.dataset.lhDaf;
    const data = await fetchData(new URL(button.dataset.lhData, location.href));
    const page = readPage();
    const lines = data.special ? null : sheetLines(await fetchDoc(new URL('sources/', base)), daf);
    const segs = [];
    for (const amud of ['a', 'b']) {
      if (data.special) {
        for (const [k, item] of (data.passages[amud] || []).entries()) {
          // English where the Beit Midrash translation covers Penei Moshe or Bartenura.
          const voices = Object.fromEntries(Object.entries(item.comments).map(([key, comments]) =>
            [key, { segs: comments.map((comment, k) => {
              const en = item.commentsEn?.[key]?.[k] || '';
              return { he: [comment], en: en ? [en] : [], by: en ? 'b' : '' };
            }) }]));
          segs.push({ ...item, amud, n: k + 1, voices, yerushalmi: [] });
        }
        continue;
      }
      const en = data.en?.[amud] || [];
      const count = Math.max(en.length, ...Object.keys(lines[amud]).map(Number), 0);
      for (let n = 1; n <= count; n++) {
        const seg = { amud, n, he: lines[amud][n] || '', en: en[n - 1] || '', voices: {}, yerushalmi: [] };
        for (const key of ['rashi', 'rashbam', 'tosafot', 'bartenura']) {   // bartenura: only Tamid (no Rashi there)
          const comments = data[key]?.[amud]?.[n - 1] || [];
          const english = data[key + '_en']?.[amud]?.[n - 1] || [];
          const by = data[key + '_en_by']?.[amud]?.[n - 1] || [];   // 's' Sefaria, 'b' Beit Midrash translation
          if (comments.length) seg.voices[key] = { segs: comments.map((c, k) => ({ he: [c], en: english[k] ? [english[k]] : [], by: by[k] || '' })) };
          const ref = data[key + '_ref']?.[amud]?.[n - 1];
          if (ref && comments.length) (seg.voiceRefs ||= {})[key] = ref;
        }
        seg.yerushalmi = (data.yerushalmi?.[amud] || []).filter(y => y.segment === n);
        if (seg.he || seg.en) segs.push(seg);
      }
    }
    const L = { slug: button.dataset.lhSlug, daf, base, segs, ...page,
      tractate: T(button.dataset.lhTractateEn, button.dataset.lhTractateHe), last: button.dataset.lhLast === '1',
      next: button.dataset.lhNext || '', credits: data.credits || {}, special: data.special,
      bartenuraIntro: data.bartenuraIntro,
      source: data.source, primary: data.special === 'shekalim' ? 'yerushalmi' : data.special ? 'mishnah' : 'gemara' };
    L.title = T(`${L.tractate.en} ${daf}`, `${L.tractate.he} דף ${gem(daf)}`);
    place(L);
    return L;
  }
  // Where the shiur's sections, the insights, the tables and the review questions belong in the Gemara.
  function place(L) {
    const words = L.segs.map(s => heWords(s.he + ' ' + Object.values(s.voices).flatMap(v => v.segs.flatMap(x => x.he)).join(' ')));
    const english = L.segs.map(s => enWords(textOf(s.en)));
    // Sections in order: the best monotone match of each summary to a starting passage.
    const m = L.sections.length, n = L.segs.length;
    L.sectionAt = new Map();
    if (m && n) {
      const score = (j, p) => {
        const s = L.sections[j];
        if (s.amudim.length && !s.amudim.includes(L.segs[p].amud)) return -2;
        const w = heWords(s.text.he);
        return overlap(w, words[p]) * 2 + (p + 1 < n ? overlap(w, words[p + 1]) : 0) + (p + 2 < n ? overlap(w, words[p + 2]) * 0.5 : 0);
      };
      const best = Array.from({ length: m }, () => new Array(n).fill(-Infinity));
      const from = Array.from({ length: m }, () => new Array(n).fill(-1));
      for (let p = 0; p < n; p++) best[0][p] = p === 0 ? score(0, 0) + 3 : score(0, p) - 4;
      for (let j = 1; j < m; j++) {
        let runMax = -Infinity, runAt = -1;
        for (let p = j; p < n; p++) {
          if (best[j - 1][p - 1] > runMax) { runMax = best[j - 1][p - 1]; runAt = p - 1; }
          best[j][p] = runMax + score(j, p); from[j][p] = runAt;
        }
      }
      const add = (p, j) => L.sectionAt.set(p, [j, ...(L.sectionAt.get(p) || [])]);
      if (m > n) {
        L.sections.forEach((_, j) => add(Math.min(j, n - 1), j));
      } else {
        let p = m - 1;
        for (let k = m - 1; k < n; k++) if (best[m - 1][k] > best[m - 1][p]) p = k;
        for (let j = m - 1; j >= 0 && p >= 0; j--) { add(p, j); p = j ? from[j][p] : -1; }
      }
    }
    const bestIn = (amud, test) => {
      let at = -1, top = 0;
      L.segs.forEach((s, i) => { if (amud && s.amud !== amud) return; const v = test(i); if (v > top) { top = v; at = i; } });
      if (at < 0) at = L.segs.reduce((last, s, i) => (!amud || s.amud === amud ? i : last), L.segs.length - 1);
      return at;
    };
    L.insightAt = new Map();
    for (const item of L.insights) {
      const w = enWords(item.title + ' ' + item.blocks.slice(0, 2).map(textOf).join(' ').slice(0, 900));
      const i = bestIn(item.amud, k => overlap(w, english[k]));
      L.insightAt.set(i, [...(L.insightAt.get(i) || []), item]);
    }
    L.chartAt = new Map();
    for (const chart of L.charts) {
      const w = heWords(chart.question + ' ' + textOf(chart.html).slice(0, 300));
      const i = bestIn(chart.amud, k => overlap(w, words[k]));
      L.chartAt.set(i, [...(L.chartAt.get(i) || []), chart]);
    }
    for (const q of L.questions) {
      const parts = [...q.ref.matchAll(/([א-ת]+)\s*([.:])/g)].map(x => ({ daf: unGem(x[1]), amud: x[2] === '.' ? 'a' : 'b' }));
      q.here = !parts.length || parts.some(x => x.daf === L.daf);
      const amud = parts.find(x => x.daf === L.daf)?.amud || '';
      const w = heWords(q.text);
      q.at = q.here ? bestIn(parts.length > 1 ? '' : amud, k => overlap(w, words[k])) : -1;
    }
  }

  // ------------------------------------------------------------------ the dialog
  const dlg = document.createElement('div');
  dlg.className = 'lh';
  dlg.hidden = true;
  dlg.setAttribute('role', 'dialog');
  dlg.setAttribute('aria-modal', 'true');
  dlg.setAttribute('aria-labelledby', 'lh-title');
  dlg.innerHTML = `<div class="lh-frame">
    <header class="lh-head">
      <div class="lh-heading"><p class="eyebrow">${bi('Beit Midrash · guided learning', 'בית המדרש · לימוד מודרך')}</p><h2 id="lh-title"></h2><p class="lh-sub" data-lh-sub></p></div>
      <div class="lh-ctl">
        <div class="lh-lang" role="group" aria-label="Language · שפה"><button type="button" data-lh-mode="en">EN</button><button type="button" data-lh-mode="he" lang="he">עב</button><button type="button" data-lh-mode="parallel">EN | עב</button></div>
        <button type="button" class="lh-toggle" data-lh-speak aria-pressed="true" title="Read aloud · הקראה">${bi('Read aloud', 'הקראה')}</button>
        <label class="lh-rate">${bi('Speed', 'מהירות')} <select data-lh-rate><option value="0.8">0.8×</option><option value="0.9">0.9×</option><option value="1" selected>1×</option><option value="1.15">1.15×</option><option value="1.3">1.3×</option></select></label>
        <button type="button" class="lh-toggle" data-lh-auto aria-pressed="false" title="Continue automatically · המשך אוטומטי">${bi('Auto', 'אוטומטי')}</button>
        <button type="button" class="lh-x" data-lh-close aria-label="Close · סגירה">×</button>
      </div>
      <div class="lh-progress" aria-hidden="true"><span></span></div>
    </header>
    <details class="lh-backup" data-lh-backup>
      <summary>${bi('Learning backup', 'גיבוי הלימוד')}</summary>
      <div class="lh-backup-controls">
        <button type="button" data-lh-export>${bi('Save learning state (JSON)', 'שמירת מצב הלימוד (JSON)')}</button>
        <button type="button" data-lh-import>${bi('Load learning state (JSON)', 'טעינת מצב הלימוד (JSON)')}</button>
        <input type="file" accept=".json,application/json" data-lh-file hidden>
      </div>
      <p class="lh-backup-status" data-lh-backup-status role="status"></p>
    </details>
    <div class="lh-setup" data-lh-setup></div>
    <div class="lh-log" data-lh-log aria-live="polite" hidden></div>
    <footer class="lh-bar" data-lh-bar hidden>
      <div class="lh-actions" data-lh-actions></div>
      <div class="lh-tools">
        <label class="lh-jump">${bi('Passage', 'קטע')} <select data-lh-jump></select></label>
        <button type="button" data-lh-repeat>${bi('Repeat', 'שוב')}</button>
        <button type="button" data-lh-note>${bi('Note / question', 'הערה / שאלה')}</button>
      </div>
      <form class="lh-note" data-lh-noteform hidden>
        <label for="lh-note-text">${bi('Write a note or ask about the daf and its commentaries.', 'כתבו הערה או שאלה על הדף ופירושיו.')}</label>
        <textarea id="lh-note-text" rows="2" dir="auto" maxlength="${MAX_NOTE}" required></textarea>
        <div class="lh-note-buttons">
          <button type="submit" value="question">${bi('Ask the teacher', 'לשאול את המורה')}</button>
          <button type="submit" value="note">${bi('Save note', 'לשמור הערה')}</button>
          <button type="button" data-lh-note-cancel>${bi('Cancel', 'ביטול')}</button>
        </div>
      </form>
    </footer>
  </div>`;
  document.body.appendChild(dlg);
  const $ = selector => dlg.querySelector(selector);
  const log = $('[data-lh-log]');
  const actions = $('[data-lh-actions]');

  // ------------------------------------------------------------------ language
  function syncMode() {
    const m = mode();
    dlg.querySelectorAll('[data-lh-mode]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lhMode === m)));
    dlg.dir = m === 'he' ? 'rtl' : 'ltr';
  }
  new MutationObserver(syncMode).observe(root, { attributes: true, attributeFilter: ['data-mode'] });
  function setMode(next) {
    const site = [...document.querySelectorAll(`[data-mode-set="${next}"]`)].find(x => !dlg.contains(x));
    if (site) site.click();
    else { root.dataset.mode = next; }
  }
  dlg.querySelectorAll('[data-lh-mode]').forEach(b => b.addEventListener('click', () => setMode(b.dataset.lhMode)));
  syncMode();

  // ------------------------------------------------------------------ read aloud
  const synth = window.speechSynthesis;
  let voiceList = [];
  const refreshVoices = () => { voiceList = synth ? synth.getVoices() : []; };
  if (synth) { refreshVoices(); synth.addEventListener?.('voiceschanged', refreshVoices); }
  const PREFIX = { he: ['he', 'iw'], en: ['en'] };
  function voiceFor(lang) {
    const fits = v => PREFIX[lang].some(p => v.lang.toLowerCase().startsWith(p));
    return voiceList.find(v => fits(v) && v.localService) || voiceList.find(fits) || null;
  }
  function speakable(text, lang) {
    let t = text.replace(/\[|\]|\(|\)/g, ' ');
    if (lang === 'he') {
      t = strip(t).replace(/ה['׳]/g, 'השם').replace(/יהוה/g, 'השם').replace(/(^|\s)(ו?)אלהים/g, '$1$2אלוקים').replace(/(^|\s)(ו?)אלהי/g, '$1$2אלוקי')
        .replace(/גמ['׳]/g, 'גמרא').replace(/מתני['׳]/g, 'מתניתין');
    }
    return t.replace(/\s+/g, ' ').trim();
  }
  function chunks(text) {
    const out = [];
    for (const sentence of text.split(/(?<=[.!?:;׃])\s+/)) {
      let rest = sentence;
      while (rest.length > 220) {
        const comma = rest.lastIndexOf(',', 220);
        const space = rest.lastIndexOf(' ', 220);
        const cut = comma > 60 ? comma + 1 : space > 0 ? space : 220;
        out.push(rest.slice(0, cut));
        rest = rest.slice(cut);
      }
      if (rest.trim()) out.push(rest);
    }
    return out;
  }
  let speechToken = 0;
  let warnedHebrew = false;
  function stopSpeech() { speechToken++; if (synth) synth.cancel(); }
  function speak(parts) {
    stopSpeech();
    if (!S || !S.settings.speak || !synth) return Promise.resolve(false);
    const token = speechToken;
    const queue = [];
    for (const part of parts) {
      if (!part.text) continue;
      const voice = voiceFor(part.lang);
      if (!voice) {
        if (part.lang === 'he' && !warnedHebrew) {
          warnedHebrew = true;
          setTimeout(() => { if (S && token === speechToken) guide('noHebrewVoice', {}, { silent: true }); }, 0);
        }
        continue;
      }
      for (const piece of chunks(speakable(part.text, part.lang))) queue.push({ piece, voice });
    }
    return new Promise(resolve => {
      let i = 0;
      const step = () => {
        if (token !== speechToken) return resolve(false);
        if (i >= queue.length) return resolve(true);
        const { piece, voice } = queue[i++];
        const u = new SpeechSynthesisUtterance(piece);
        u.voice = voice; u.lang = voice.lang; u.rate = S.settings.rate;
        u.onend = step; u.onerror = step;
        synth.speak(u);
      };
      setTimeout(step, 60);   // some engines drop an utterance queued right after cancel()
    });
  }
  function readParts(en, he, { guideLine = false } = {}) {
    const m = mode();
    if (m === 'he') return [{ lang: 'he', text: he || en }];
    if (m === 'en') return en ? [{ lang: 'en', text: en }] : [{ lang: 'he', text: he }];
    return guideLine ? [{ lang: 'en', text: en }] : [{ lang: 'he', text: he }, { lang: 'en', text: en }];
  }

  // ------------------------------------------------------------------ session state
  let S = null;
  const settingsDefaults = { role: 'rav', speak: !!synth, rate: 1, auto: false, yerushalmi: true, insights: true, pace: 'chavruta' };

  function line(key, vars) {
    const bank = V.lines[key] || {};
    const own = bank[S.role] || [];
    const shared = bank.all || [];
    const pool = own.map(x => [x, 2]).concat(shared.map(x => [x, 1]));
    if (!pool.length) return T('');
    const recent = S.recent[key] || [];
    let candidates = pool.filter(([x]) => !recent.includes(x[0]));
    if (!candidates.length) candidates = pool;
    const total = candidates.reduce((sum, [, w]) => sum + w, 0);
    let r = S.rng() * total;
    let chosen = candidates[0][0];
    for (const [x, w] of candidates) { r -= w; if (r <= 0) { chosen = x; break; } }
    S.recent[key] = [chosen[0], ...recent].slice(0, Math.max(1, pool.length - 1));
    const fill = (template, lang) => template.replace(/\{(\w+)\}/g, (_, k) => {
      const value = vars[k];
      if (value === undefined || value === null) return '';
      return typeof value === 'object' ? value[lang] : String(value);
    });
    return T(fill(chosen[0], 'en'), fill(chosen[1], 'he'));
  }
  const nameOf = key => NAMES[key] || T(key);
  function listNames(keys) {
    const names = keys.map(nameOf);
    const join = (lang, and) => names.length < 2 ? (names[0]?.[lang] || '') : names.slice(0, -1).map(n => n[lang]).join(', ') + and + names[names.length - 1][lang];
    return T(join('en', ' and '), join('he', ' ו'));
  }
  function displayRef(L, s) {
    return s.ref ? T(s.ref, s.ref.split(':').map(n => gem(+n)).join(':')) : refOf(L.daf, s.amud, s.n);
  }
  const segRef = i => displayRef(S.L, S.L.segs[i]);

  // ------------------------------------------------------------------ messages
  function message(kind, who, body, { voiceKey = kind, mark } = {}) {
    log.querySelector('.lh-msg.is-active')?.classList.remove('is-active');
    const node = document.createElement('div');
    node.className = `lh-msg lh-${kind} is-active`;
    node.dataset.voice = voiceKey;
    node.innerHTML = `<div class="lh-av" aria-hidden="true">${esc(mark || MARKS[voiceKey] || '')}</div><div class="lh-bub">${who ? `<p class="lh-who">${who}</p>` : ''}<div class="lh-txt">${body}</div></div>`;
    node.querySelectorAll('.lh-txt a[href^="http"]').forEach(a => { a.target = '_blank'; a.rel = 'noopener'; });
    log.appendChild(node);
    requestAnimationFrame(() => node.scrollIntoView({ block: 'nearest', behavior: 'smooth' }));
    return node;
  }
  const roleWho = () => { const r = V.roles[S.role]; return bi(esc(r.en), esc(r.he)); };
  function say(key, vars = {}) {
    const text = line(key, vars);
    message('guide', roleWho(), `<p>${bi(esc(text.en), esc(text.he))}</p>`, { voiceKey: 'guide', mark: V.roles[S.role].mark });
    return readParts(text.en, text.he, { guideLine: true });
  }
  function guide(key, vars = {}, { silent = false } = {}) {
    const parts = say(key, vars);
    return silent ? Promise.resolve() : speak(parts);
  }
  function learner(text) {
    message('you', bi('You', 'אתם'), `<p>${bi(esc(text.en), esc(text.he))}</p>`, { voiceKey: 'you' });
  }
  const chip = (key, i, extra = '') => `<button type="button" class="lh-chip" data-lh-voice="${key}" data-lh-seg="${i}"${extra}>${bi(esc(nameOf(key).en), esc(nameOf(key).he))}</button>`;

  // ------------------------------------------------------------------ the Gemara and its voices
  const SPLIT = /(\s+|־)/;
  function tokens(text) {
    return text.split(SPLIT).map((part, i) => /^\s+$|^־$/.test(part) || !part ? esc(part) : `<span class="lh-w" role="button" tabindex="0" data-i="${i}">${esc(part)}</span>`).join('');
  }
  function segWords(s) {
    if (!s.tok) {
      s.tok = s.he.split(SPLIT).filter((_, k) => k % 2 === 0);
      s.ranges = {};
      for (const [key, voice] of Object.entries(s.voices)) s.ranges[key] = voice.segs.map(x => findRun(s.tok, lemmaOf(x.he[0])));
    }
    return s.tok;
  }
  function voicesOn(i) {
    const s = S.L.segs[i];
    return Object.keys(s.voices).concat(s.yerushalmi.length && S.settings.yerushalmi ? ['yerushalmi'] : []);
  }
  function kindOf(s) {
    const he = strip(s.he).trim(); const en = textOf(s.en).trim();
    if (/^מתני/.test(he) || /^MISHNA/i.test(en)) return 'mishnah';
    if (/raises an objection|^The Gemara (challenges|refutes|rejects)/i.test(en) || /^מיתיבי|^איתיביה/.test(he)) return 'objection';
    if (/^The Gemara (asks|raises a difficulty|questions)/i.test(en)) return 'ask';
    if (/^The Gemara (answers|explains|resolves)/i.test(en)) return 'answer';
    if (/^(The Sages taught|It is taught in a baraita|It was taught)/i.test(en) || /^תנו רבנן|^תניא/.test(he)) return 'baraita';
    if (/^(The Gemara relates|There was an incident|It once happened)/i.test(en) || /^מעשה/.test(he)) return 'story';
    if (/^(Come and hear|The Gemara (cites|suggests) a proof|The Gemara proves)/i.test(en) || /^תא שמע|^ת"ש/.test(he)) return 'proof';
    return 'gemara';
  }
  function showSeg(i, lead = []) {
    const s = S.L.segs[i];
    segWords(s);
    const keys = voicesOn(i);
    const primary = nameOf(S.L.primary);
    const context = s.contextEn ? `<details class="lh-context"><summary>${bi('English translation of the full source passage', 'תרגום אנגלי של הקטע המלא במקור')}</summary><p lang="en" dir="ltr">${s.contextEn}</p></details>` : '';
    const node = message('gemara', bi(`${primary.en} · ${esc(S.L.tractate.en)} ${segRef(i).en}`, `${primary.he} · ${esc(S.L.tractate.he)} ${segRef(i).he}`),
      (s.he ? `<p class="${s.en ? 'l-he' : 'lh-he-only'} lh-gemara-he" lang="he" dir="rtl" data-lh-lang="he">${tokens(s.he)}</p>` : '')
      + (s.en ? `<p class="l-en lh-gemara-en" lang="en" dir="ltr">${s.en}</p>` : '')
      + context
      + (s.ref ? creditLine('en', `${S.L.source} ${s.ref}`) : '')
      + (keys.length ? `<div class="lh-chips" aria-label="Commentaries on this passage · מפרשים על הקטע">${keys.map(k => chip(k, i)).join('')}</div>` : ''), { voiceKey: S.L.primary });
    node.dataset.seg = i;
    S.segNode.set(i, node);
    return speak([...lead, ...readParts(textOf(s.en), s.he)]);
  }
  function highlight(i, key, indices) {
    const node = S.segNode.get(i);
    if (!node) return;
    node.querySelectorAll('.lh-hl').forEach(w => w.classList.remove('lh-hl'));
    const ranges = (S.L.segs[i].ranges?.[key] || []).filter((_, k) => indices.includes(k)).filter(Boolean);
    const words = node.querySelectorAll('[data-lh-lang="he"] .lh-w');
    const byIndex = new Map([...words].map(w => [Math.floor(+w.dataset.i / 2), w]));
    for (const r of ranges) for (let k = r[0]; k <= r[1]; k++) byIndex.get(k)?.classList.add('lh-hl');
  }
  const HE_NOTE = '<p class="l-en lh-he-note" lang="en" dir="ltr">Hebrew only · no English translation on Sefaria</p>';
  function commentHtml(html) {
    const dash = html.indexOf(' - ');
    const body = dash > 0 && dash < 90 && !/<b>/.test(html) ? `<b>${html.slice(0, dash)}</b> –${html.slice(dash + 2)}` : html;
    return `<p class="lh-he-only" lang="he" dir="rtl">${body}</p>`;
  }
  function heard(i, key) {
    S.heard[i] = S.heard[i] || new Set();
    S.heard[i].add(key);
    S.count[key] = (S.count[key] || 0) + 1;
    S.last[key] = S.step;
    S.segNode.get(i)?.querySelector(`[data-lh-voice="${key}"]`)?.classList.add('is-heard');
  }
  function bubbleWithMore(kind, key, who, pieces, perStep, speakPiece, { lead = [], footer = '', onShow = () => {} } = {}) {
    const node = message(kind, who, `<div class="lh-seg">${pieces.slice(0, perStep).join('')}</div>`, { voiceKey: key });
    const txt = node.querySelector('.lh-txt');
    let shown = Math.min(perStep, pieces.length);
    onShow([...Array(shown).keys()]);
    if (shown < pieces.length) {
      txt.insertAdjacentHTML('beforeend', `<p class="lh-more"><button type="button">${bi(`Read on (${pieces.length - shown})`, `להמשך (${pieces.length - shown})`)}</button></p>`);
      const button = txt.querySelector('.lh-more button');
      button.addEventListener('click', () => {
        const from = shown;
        shown = Math.min(shown + perStep, pieces.length);
        button.parentElement.insertAdjacentHTML('beforebegin', `<div class="lh-seg">${pieces.slice(from, shown).join('')}</div>`);
        onShow([...Array(shown - from).keys()].map(k => from + k));
        speak(speakPiece(from, shown));
        if (shown >= pieces.length) button.parentElement.remove();
        else button.innerHTML = bi(`Read on (${pieces.length - shown})`, `להמשך (${pieces.length - shown})`);
      });
    }
    if (footer) txt.insertAdjacentHTML('beforeend', footer);
    return speak([...lead, ...speakPiece(0, shown)]);
  }
  const SHORT = { yerushalmi: 'Guggenheimer edition', penei_moshe: 'Piotrków 1898–1900', rashi: 'Vilna', tosafot: 'Vilna', rashbam: 'Vilna',
    rashi_en: 'English: Sefaria Community Translation', tosafot_en: 'English: Sefaria Community Translation', rashbam_en: 'English: Sefaria Community Translation' };
  const creditLine = (key, ref) => {
    const c = S.L.credits[key] && { ...S.L.credits[key], title: (!S.L.special && SHORT[key]) || S.L.credits[key].title };
    const link = ref ? `<a href="https://www.sefaria.org/${esc(encodeURI(ref.replace(/ /g, '_')))}" target="_blank" rel="noopener">Sefaria ↗</a>` : '';
    return `<p class="lh-credit">${link}${c ? ` · ${esc(c.title)} (${esc(c.license)})` : ''}</p>`;
  };
  // English commentary translated for this Beit Midrash (reader/lehrhaus/translations/rashi), stored with the site.
  function beitMidrashCredit(key, credits = S.L.credits) {
    const c = credits[key + "_bm"];
    if (!c) return '';
    return `<p class="lh-credit">English: ${esc(c.title)}${c.license ? ' (' + esc(c.license) + ')' : ''} · <a href="${esc(c.source)}" download>Download</a></p>`;
  }
  function bartenuraIntro(L) {
    if (!L.bartenuraIntro) return '';
    const source = L.credits.bartenura;
    const sections = Object.entries(L.bartenuraIntro).map(([ref, notes]) =>
      `<details class="lh-context"><summary>${bi('Kinnim ' + esc(ref), 'קינים ' + esc(ref))}</summary>
        ${notes.map(x => bilingualComment(x.he, x.en)).join('')}</details>`).join('');
    return `<details class="lh-context" data-lh-intro>
      <summary>${bi('Before Kinnim 23 · Bartenura on chapter 1', 'לפני קינים כג · ברטנורא על פרק א')}</summary>
      ${sections}<p class="lh-credit"><a href="${esc(source.source)}.1" target="_blank" rel="noopener">Sefaria ↗</a>
      · ${esc(source.title)} (${esc(source.license)})</p>${beitMidrashCredit('bartenura', L.credits)}</details>`;
  }
  function bilingualComment(he, en) {
    return commentHtml(he).replace('class="lh-he-only"', 'class="l-he"') + `<p class="l-en" lang="en" dir="ltr">${en}</p>`;
  }
  function sayVoice(i, key, lead = []) {
    const s = S.L.segs[i];
    heard(i, key);
    const sefaria = `${S.L.tractate.en} ${S.L.daf}${s.amud}:${s.n}`;
    if (key === 'yerushalmi' || (key === 'penei-moshe' && !s.voices[key])) {
      const y = s.yerushalmi[0];
      if (key === 'penei-moshe') {
        const notes = y.penei_moshe.flat().filter(Boolean);
        return bubbleWithMore('voice', key, bi('Penei Moshe', 'פני משה'), notes.map(commentHtml), 3,
          (a, b) => readParts('', notes.slice(a, b).map(textOf).join(' ')), { lead, footer: creditLine('penei_moshe', 'Penei Moshe on ' + y.ref) });
      }
      const pieces = y.he.map((h, k) => `<p class="l-he" lang="he" dir="rtl">${h}</p>` + (y.en[k] ? `<p class="l-en" lang="en" dir="ltr">${y.en[k]}</p>` : ''));
      const [c, h] = (y.ref.match(/(\d+):(\d+):/) || [0, 0, 0]).slice(1).map(Number);
      const who = bi(`Yerushalmi · ${esc(S.L.tractate.en)} ${c}:${h}`, `ירושלמי · ${esc(S.L.tractate.he)} ${gem(c)}, ${gem(h)}`);
      return bubbleWithMore('voice', key, who, pieces, 1, (a, b) => readParts(y.en.slice(a, b).map(textOf).join(' '), y.he.slice(a, b).map(textOf).join(' ')),
        { lead, footer: creditLine('yerushalmi', y.ref) + (y.penei_moshe.flat().length ? `<div class="lh-chips">${chip('penei-moshe', i)}</div>` : '') });
    }
    const items = s.voices[key].segs;
    const per = key === 'tosafot' ? 1 : 3;
    const work = S.L.credits[key]?.source;
    const title = s.voiceRefs?.[key] || (s.ref && work ? `${decodeURIComponent(new URL(work).pathname.slice(1))}.${s.ref.replace(/:/g, '.')}`
      : `${nameOf(key).en} on ${sefaria}`);
    // Hebrew always; English beside it where the free translation covers this comment.
    const pieces = items.map(x => x.en.length
      ? bilingualComment(x.he[0], x.en[0])
      : commentHtml(x.he[0]));
    if (!items[0].en.length) pieces[0] = (s.ref ? '<p class="l-en lh-he-note" lang="en">Hebrew commentary</p>' : HE_NOTE) + pieces[0];
    const english = (items.some(x => x.en.length && x.by !== 'b') ? creditLine(key + '_en', '') : '')
      + (items.some(x => x.by === 'b') ? beitMidrashCredit(key) : '');
    return bubbleWithMore('voice', key, bi(esc(nameOf(key).en), esc(nameOf(key).he)), pieces, per,
      (a, b) => readParts(items.slice(a, b).map(x => textOf(x.en[0] || '')).join(' '), items.slice(a, b).map(x => textOf(x.he[0])).join(' ')),
      { lead, footer: creditLine(key, title) + english, onShow: idx => highlight(i, key, idx) });
  }
  function sayInsight(item, lead = []) {
    S.count.insight = (S.count.insight || 0) + 1;
    const pieces = item.blocks.map(b => `<p class="lh-insight-p" lang="en" dir="ltr">${b}</p>`);
    const footer = `<p class="lh-credit"><a href="#${esc(item.id)}" data-lh-page>Kollel Iyun Hadaf · Insights ${esc(item.n)}</a></p>`;
    const note = mode() === 'he' ? say('insightHe') : [];
    return bubbleWithMore('voice', 'insight', `Insights into the Daily Daf · ${esc(item.title)}`, pieces, 2,
      (a, b) => [{ lang: 'en', text: item.blocks.slice(a, b).map(textOf).join(' ') }], { lead: [...lead, ...note], footer });
  }
  function sayChart(chart, lead = []) {
    S.count.chart = (S.count.chart || 0) + 1;
    message('voice', bi('Kollel table', 'טבלת הכולל'), `<div class="lh-chart" lang="he" dir="rtl">${chart.html}</div><p class="lh-credit"><a href="#kollel-charts" data-lh-page>Kollel Iyun Hadaf · טבלאות</a></p>`, { voiceKey: 'chart' });
    return speak([...lead, { lang: 'he', text: chart.question }]);
  }
  function sayShiur(section, lead = []) {
    S.count.shiur = (S.count.shiur || 0) + 1;
    message('voice', bi(`The shiur · ${esc(section.title.en)}`, `השיעור · ${esc(section.title.he)}`),
      `<p class="l-en" lang="en" dir="ltr">${esc(section.text.en)}</p><p class="l-he" lang="he" dir="rtl">${esc(section.text.he)}</p>`, { voiceKey: 'shiur' });
    return speak([...lead, ...readParts(section.text.en, section.text.he)]);
  }
  function lemmaVars(i, key) {
    const html = S.L.segs[i].voices[key]?.segs[0]?.he[0];
    const he = lemmaOf(html);
    return he ? T(strip(he), strip(he)) : null;
  }
  function mentionsRashi(i) {
    const text = strip(S.L.segs[i].voices.tosafot?.segs.map(x => x.he[0]).join(' ') || '');
    return MENTIONS.rashi.some(rx => rx.test(text));
  }

  // ------------------------------------------------------------------ the script of a passage
  function chance(base, key) {
    const role = V.roles[S.role];
    const unitBoost = { amud: 0.1, daf: 0, review: 0 }[S.unit.type] || 0;
    return Math.max(0, Math.min(0.95, base + unitBoost + 0.08 * role.depth + 0.07 * (role.prefer[key] || 0)));
  }
  const bilingual = ([en, he]) => bi(esc(en), esc(he));
  function specialMethod(i) {
    const { L, unit } = S;
    const method = V.methods[L.special];
    const exercise = method.cases[L.daf];
    const at = exercise && unit.segs.find(j => L.segs[j].ref === exercise.ref);
    if (at !== undefined ? i !== at : i !== unit.segs[0]) return 'skip';
    const passage = L.segs[i];
    const chapter = passage.ref.split(':')[0];
    const task = at !== undefined ? exercise.question : method.chapters?.[chapter] || method.question || method.start;
    const cells = row => row.map(bilingual);
    const check = (at !== undefined && exercise.compass)
      ? `<div class="lh-compass">${exercise.rows.map(row => {
        const [place, gate] = cells(row);
        return `<div><b>${place}</b><div>${gate}</div></div>`;
      }).join('')}</div>`
      : (at !== undefined ? `<table class="lh-method-table"><thead><tr>${cells(method.columns).map(cell => `<th scope="col">${cell}</th>`).join('')}</tr></thead><tbody>${exercise.rows.map(row => {
        const [label, value] = cells(row);
        return `<tr><th scope="row">${label}</th><td>${value}</td></tr>`;
      }).join('')}</tbody></table>` : '');
    const open = S.settings.pace === 'bekiut' ? '' : ' open';
    const body = `<details class="lh-exercise"${open}><summary>${bilingual(method.title)}</summary>
      <p>${bilingual(task)}</p>${check ? `<details><summary>${bi('Check your answer', 'בדקו את התשובה')}</summary>${check}</details>` : ''}
      <div class="lh-chips">${Object.keys(passage.voices).map(k => chip(k, i)).join('')}</div></details>`;
    message('guide', roleWho(), body, { voiceKey: 'guide', mark: V.roles[S.role].mark });
    return open ? speak(readParts(...task, { guideLine: true })) : Promise.resolve();
  }

  function planSeg(pos, intro = null) {
    const i = S.unit.segs[pos];
    const s = S.L.segs[i];
    const role = V.roles[S.role];
    const beats = [() => { S.pos = pos; progress(); remember(); return 'skip'; }];
    const previous = pos > 0 ? S.L.segs[S.unit.segs[pos - 1]] : null;
    for (const j of S.L.sectionAt.get(i) || []) {
      const sec = S.L.sections[j];
      beats.push(() => {
        const lead = intro ? intro() : [];
        intro = null;
        return sayShiur(sec, [...lead, ...say('section', { title: sec.title })]);
      });
    }
    beats.push(() => {
      const lead = intro ? intro() : [];
      if (previous && previous.amud !== s.amud) lead.push(...say('amud', { amud: T(s.amud === 'a' ? 'A' : 'B', s.amud === 'a' ? 'א' : 'ב') }));
      if (s.ref) {
        const current = segRef(i);
        lead.push(...say('specialRead', { ref: current, name: nameOf(S.L.primary) }));
      } else {
        const kind = pos === 0 ? 'first' : kindOf(s);
        lead.push(...say(kind, { ref: segRef(i) }));
      }
      return showSeg(i, lead);
    });
    const shown = [];
    if (s.ref) {
      beats.push(() => specialMethod(i));
      const key = Object.keys(s.voices)[0];
      if (key && (S.settings.pace === 'chavruta' || pos === 0)) {
        shown.push(key);
        beats.push(() => sayVoice(i, key, say('voicePlain', { name: nameOf(key) })));
      }
    }
    for (const key of ['rashi', 'rashbam']) {
      if (!s.voices[key]) continue;
      const lemma = lemmaVars(i, key);
      if (key === 'rashi' && lemma && role.questionFirst && S.rng() < role.ask * 0.6) {
        shown.push(key);
        beats.push(() => choice('rashiAsk', { lemma }, [
          { label: T('Show me Rashi', 'הראו לי את רש״י'), run: () => [() => sayVoice(i, 'rashi')] },
          { label: T('I have an answer', 'יש לי תשובה'), run: () => [() => openNote(true), () => sayVoice(i, 'rashi')] }]));
      } else if (S.rng() < chance(0.62, key)) {
        shown.push(key);
        beats.push(() => sayVoice(i, key, key === 'rashbam' ? say('rashbam') : lemma ? say('rashi', { lemma }) : say('rashiPlain')));
      }
    }
    if (s.voices.bartenura && !s.ref) {   // Tamid: Bartenura explains the Mishnah in place of Rashi
      shown.push('bartenura');
      beats.push(() => sayVoice(i, 'bartenura', say('voicePlain', { name: nameOf('bartenura') })));
    }
    if (s.voices.tosafot && S.rng() < chance(0.25, 'tosafot')) {
      const dialog = shown.includes('rashi') && mentionsRashi(i);
      const lemma = lemmaVars(i, 'tosafot');
      shown.push('tosafot');
      beats.push(() => sayVoice(i, 'tosafot', dialog ? say('dialog') : lemma ? say('tosafot', { lemma }) : say('voicePlain', { name: nameOf('tosafot') })));
    }
    if (s.yerushalmi.length && S.settings.yerushalmi && S.rng() < chance(0.7, 'yerushalmi')) {
      shown.push('yerushalmi');
      beats.push(() => sayVoice(i, 'yerushalmi', say('yerushalmi')));
      if (S.rng() < chance(0.25, 'penei-moshe') && s.yerushalmi[0].penei_moshe.flat().length) {
        beats.push(() => sayVoice(i, 'penei-moshe', say('peneiMoshe')));
      }
    }
    if (S.settings.insights) {
      for (const item of S.L.insightAt.get(i) || []) beats.push(() => sayInsight(item, say('insight', { title: item.title })));
      for (const chart of S.L.chartAt.get(i) || []) beats.push(() => sayChart(chart, say('chart')));
    }
    if (shown.length >= 2 && shown.includes('rashi') && shown.includes('tosafot') && S.rng() < role.contrast) {
      beats.push(() => choice('contrastAsk', { a: nameOf('rashi'), b: nameOf('tosafot') }, [
        { label: nameOf('rashi'), run: () => [() => guide('contrastReact', { pick: nameOf('rashi'), other: nameOf('tosafot') })] },
        { label: nameOf('tosafot'), run: () => [() => guide('contrastReact', { pick: nameOf('tosafot'), other: nameOf('rashi') })] },
        { label: T('Both', 'שניהם'), run: () => [() => guide('bothReact')] }]));
    }
    const rest = voicesOn(i).filter(k => !shown.includes(k));
    if (!shown.length && !rest.length && !(S.L.insightAt.get(i) || []).length) {
      if (!s.ref && S.silentAt !== pos - 1 && S.rng() < 0.5) beats.push(() => guide('none'));
      S.silentAt = pos;
    } else if (rest.length && (!s.ref || S.settings.pace === 'chavruta') && S.rng() < 0.45) beats.push(() => offer(i, rest));
    if (!s.ref || S.settings.pace === 'chavruta') S.sinceReflect++;
    if (S.sinceReflect >= 4 && S.rng() < role.reflect) {
      S.sinceReflect = 0;
      beats.push(() => choice('reflect', { ref: segRef(i) }, [
        { label: T('Continue', 'המשך'), run: () => [] },
        { label: T('Write a note', 'לכתוב הערה'), run: () => [() => openNote(true)] }], { quiet: true }));
    } else if (pos > 0 && pos % S.recapEvery === 0) {
      beats.push(() => guide('recap', { count: pos + 1, voices: listNames(topVoices(4)) }));
    }
    if (pos === S.unit.segs.length - 1) beats.push(() => guide('last'));
    return beats;
  }
  function topVoices(n) { return Object.entries(S.count).sort((a, b) => b[1] - a[1]).slice(0, n).map(([k]) => k); }
  function offer(i, keys) {
    const text = line('more', { names: listNames(keys) });
    message('guide', roleWho(), `<p>${bi(esc(text.en), esc(text.he))}</p><div class="lh-chips">${keys.map(k => chip(k, i)).join('')}</div>`, { voiceKey: 'guide', mark: V.roles[S.role].mark })
      .classList.add('lh-offer');
    return Promise.resolve();
  }

  // ------------------------------------------------------------------ beats, choices, flow
  function setActions(buttons) {
    actions.replaceChildren(...buttons.map(({ label, run, primary }) => {
      const b = document.createElement('button');
      b.type = 'button';
      if (primary) b.className = 'lh-primary';
      b.innerHTML = bi(esc(label.en), esc(label.he));
      b.addEventListener('click', run);
      return b;
    }));
    actions.querySelector('button')?.focus({ preventScroll: true });
  }
  function continueButton() { setActions([{ label: T('Continue ▸', '◂ המשך'), run: () => next(), primary: true }]); }
  function choice(key, vars, options, { quiet = false, lead = [] } = {}) {
    S.waiting = true;
    const spoken = speak([...lead, ...say(key, vars)]);
    setActions(options.map((o, n) => ({ label: o.label, primary: n === 0, run: () => {
      S.waiting = false;
      if (!quiet || n > 0) learner(o.label);
      S.queue.unshift(...o.run());
      next();
    } })));
    return spoken.then(() => 'wait');
  }
  async function next() {
    if (!S || S.busy) return;
    const session = S;
    stopSpeech();
    clearTimeout(S.timer);
    if (!S.queue.length) {
      if (S.done) return;
      if (S.pos + 1 < S.unit.segs.length) S.queue.push(...planSeg(S.pos + 1));
      else S.queue.push(...planEnd());
    }
    const beat = S.queue.shift();
    S.step++;
    S.busy = true;
    continueButton();
    let result;
    try { result = beat(); } finally { S.busy = false; }
    if (result === 'skip') return next();
    const run = ++S.run;
    const outcome = await Promise.resolve(result);
    if (S !== session || outcome === 'wait' || S.waiting || run !== S.run) return;
    if (S.settings.auto && !S.done) {
      const last = log.lastElementChild?.textContent.length || 0;
      S.timer = setTimeout(() => { if (S === session && run === S.run && !S.waiting) next(); }, outcome === true ? 700 : Math.max(1600, Math.min(9000, last * 45)));
    }
  }
  function interject(beats) {
    stopSpeech();
    S.waiting = false;
    S.run++;
    S.queue.unshift(...beats);
    next();
  }

  // ------------------------------------------------------------------ learner questions, looked up in the texts of this daf
  const questionWords = text => text.normalize('NFKD').toLowerCase().replace(/\p{M}/gu, '')
    .replace(/['"’‘׳״]/g, '').match(/[\p{L}\p{N}]+/gu) || [];
  const QUESTION_STOP = new Set(questionWords(
    'a an and are as at about be but by can compare could daf did do does explain for from here how i in is it me mean means meaning on of or page please problem read says say show speak tell than that the their there these they this to us was what when where which who why with word would you bother bothers bothered differ different difference gemara amud line passage ' +
    'ach als am auf aus bei bitte das dass dem den der des die dieser diesem ein eine er erklaert erklärt frage gestört hat hier im in ist kann man meint mich mir mit nach oder sagt sagen sich steht stört über und unterschied vergleiche von warum was welche wem wenn wer wie wird wort wo zum zur seite ' +
    'אומר אמר אומרת איך האם את בין במה כאן למה מה מדוע מי מסביר מפרש על עם של זה זאת יש הוא היא כיצד פירוש פירושים קושי השווה הבדל ההבדל דברי הקשה קשה מילה הגמרא גמרא דף עמוד'
  ));
  const QUESTION_ALIASES = {
    rashi: ['Rashi', 'Raschi', 'רשי'], tosafot: ['Tosafot', 'Tosafos', 'Tosfos', 'Tosafoth', 'תוספות', 'תוס'], rashbam: ['Rashbam', 'רשבם'],
    yerushalmi: ['Yerushalmi', 'Jerusalem Talmud', 'Jeruschalmi', 'ירושלמי'], 'penei-moshe': ['Penei Moshe', 'Pnei Moshe', 'פני משה'],
    mishnah: ['Mishna', 'Mischna', 'משנה'], 'korban-haedah': ['Korban HaEdah', 'Korban Ha Edah', 'קרבן העדה', 'קורבן העדה'],
    rambam: ['Rambam', 'Maimonides', 'רמבם'], bartenura: ['Bartenura', 'Bertinoro', 'ברטנורא', 'רעב'],
    insight: ['Insight', 'Insights', 'Kollel', 'עיון', 'כולל'], shiur: ['Shiur', 'Summary', 'Zusammenfassung', 'סיכום', 'שיעור']
  };
  const questionTerm = word => word.length >= 5 && /^[a-z]+$/.test(word) ? word.replace(/(?:ing|ed|s)$/, '') : word;
  const questionTerms = words => [...new Set(words.filter(w => w.length >= 2 && !QUESTION_STOP.has(w)).map(questionTerm))];
  const namedIn = (text, name) => {
    const words = questionWords(name).join(' ');
    return text.includes(` ${words} `) || (/^[א-ת]/.test(words) && ['ו', 'כ', 'ל', 'מ', 'ב', 'ה', 'ש', 'ד'].some(prefix => text.includes(` ${prefix}${words} `)));
  };
  function answerExcerpt(text, terms) {
    if (text.length <= 640) return text;
    const word = [...text.matchAll(/\S+/g)].find(w => questionWords(w[0]).some(token => terms.includes(questionTerm(token))));
    const start = word?.index > 480 ? text.lastIndexOf(' ', word.index - 120) + 1 : 0;
    const end = text.length - start > 640 ? text.lastIndexOf(' ', start + 640) : text.length;
    return (start ? '…' : '') + text.slice(start, end > start ? end : start + 640).trim() + (end < text.length ? '…' : '');
  }
  function questionSources(L, i, key) {
    const s = L.segs[i];
    const source = (en, he, lemma) => ({ i, key, en, he, lemma, terms: new Set(questionTerms(questionWords(`${en} ${he}`))),
      focus: new Set(questionTerms(questionWords(lemma))) });
    if (key === L.primary || (key === 'mishnah' && L.primary === 'gemara' && kindOf(s) === 'mishnah')) return [source(textOf(s.en), s.he, '')];
    if (key === 'yerushalmi') return s.yerushalmi.map(y => source(y.en.map(textOf).join(' '), y.he.map(textOf).join(' '), ''));
    if (key === 'penei-moshe' && !L.special) return s.yerushalmi.map(y => source('', y.penei_moshe.flat().map(textOf).join(' '), ''));
    if (key === 'insight') return (L.insightAt.get(i) || []).map(item => source(item.title + ' ' + item.blocks.map(textOf).join(' '), '', item.title));
    if (key === 'shiur') return (L.sectionAt.get(i) || []).map(j => source(L.sections[j].text.en, L.sections[j].text.he, L.sections[j].title.en));
    return (s.voices[key]?.segs || []).map(x => source(textOf(x.en[0] || ''), textOf(x.he[0]), lemmaOf(x.he[0])));
  }
  function lookupQuestion(text, current) {
    const { L } = S;
    const query = ' ' + questionWords(text).join(' ') + ' ';
    const names = Object.keys(QUESTION_ALIASES).filter(key => QUESTION_ALIASES[key].concat(nameOf(key).en, nameOf(key).he).some(name => namedIn(query, name)));
    // "18a", "18b:3", "יח: ג", "עמוד ב"
    const latin = text.match(/(\d{1,3})\s*([ab])(?:\s*[:.]?\s*(\d{1,2}))?/i);
    const hebrew = text.match(/([א-ת]{1,3})\s*([.:])\s*([א-ת]{1,2})?/);
    const canonical = L.special && !latin ? text.match(/(?<![א-ת\d:])(?:\d+\s*:\s*\d+(?:\s*:\s*\d+)?|[א-ת׳״"']{1,4}\s*:\s*[א-ת׳״"']{1,4}(?:\s*:\s*[א-ת׳״"']{1,4})?)(?![א-ת\d:])/) : null;
    let at = current, place = null;
    if (latin) place = { daf: +latin[1], amud: latin[2].toLowerCase(), n: latin[3] ? +latin[3] : 0 };
    else if (!canonical && hebrew && unGem(hebrew[1]) === L.daf) place = { daf: L.daf, amud: hebrew[2] === '.' ? 'a' : 'b', n: hebrew[3] ? unGem(hebrew[3]) : 0 };
    if (place) {
      if (place.daf !== L.daf) return { outside: true, hits: [] };
      const found = L.segs.findIndex(s => s.amud === place.amud && (!place.n || s.n === place.n));
      if (found < 0) return { outside: true, hits: [] };
      at = found;
    }
    if (canonical) {
      const sourceRef = canonical[0].split(':').map((part, i) => {
        const letters = part.replace(/[^א-ת]/g, '');
        if (!letters) return +part;
        const number = unGem(letters);
        const unprefixed = i === 0 && gem(number) !== letters ? letters.replace(/^[בלמ]/, '') : letters;
        return unGem(unprefixed);
      }).join(':');
      const found = L.segs[at].ref === sourceRef ? at : L.segs.findIndex(s => s.ref === sourceRef);
      if (found < 0) return { outside: true, hits: [] };
      at = found;
    }
    const ignored = new Set(names.flatMap(key => [...QUESTION_ALIASES[key], nameOf(key).en, nameOf(key).he].flatMap(questionWords)));
    const quoted = text.match(/“([^”]+)”|(?:^|\s)"([^"]+)"(?=\W|$)/u);
    const terms = questionTerms(questionWords(quoted ? quoted[1] || quoted[2] : text.replace(canonical?.[0] || latin?.[0] || hebrew?.[0] || '', '')).filter(word =>
      !ignored.has(word) && !(/^[וכלמבהשד][א-ת]/.test(word) && ignored.has(word.slice(1)))));
    const directRef = place || canonical;
    const order = directRef || terms.length === 0 ? [at] : [at, ...L.segs.map((_, k) => k).filter(k => k !== at)];
    if (!names.length && !terms.length && !directRef) return { hits: [] };
    const best = new Map();
    const cache = L.questionIndex || (L.questionIndex = new Map());
    for (const i of order) {
      const keys = names.length ? names : [L.primary, ...voicesOn(i), 'insight', 'shiur'];
      for (const key of keys) {
        const cacheKey = `${i}|${key}`;
        if (!cache.has(cacheKey)) cache.set(cacheKey, questionSources(L, i, key));
        for (const item of cache.get(cacheKey)) {
          const matches = terms.filter(term => item.terms.has(term) || item.focus.has(term));
          const literal = terms.length === 1 && matches.some(term => term.length >= 3);
          const direct = directRef && (names.length || !terms.length);
          const contextual = names.length && !terms.length && i === at;
          if (!direct && !contextual && matches.length < 2 && !literal) continue;
          const score = matches.length * 3 + matches.filter(term => item.focus.has(term)).length * 2 + (i === at ? 1 : 0);
          const previous = best.get(key);
          if (!previous || score > previous.score) best.set(key, { item: { ...item, matches }, score });
        }
      }
    }
    const hits = names.length ? names.map(key => best.get(key)?.item).filter(Boolean)
      : [...best.values()].sort((a, b) => b.score - a.score).slice(0, 2).map(({ item }) => item);
    return { hits, missing: names.filter(key => !best.has(key)), compared: names.length > 1 };
  }
  function answerQuestion(text, at) {
    const { hits, missing, compared, outside } = lookupQuestion(text, at);
    const intro = outside ? T('That passage is outside the daf we are studying.', 'הקטע הזה מחוץ לדף שאנו לומדים.')
      : !hits.length ? T('I found no clear match in our texts. Try the passage number, a word from the text, or the name of a commentator shown on this daf.',
        'לא מצאתי התאמה ברורה במקורות שלנו. נסו לציין מספר קטע, מילה מהטקסט או שם של מפרש המופיע בדף.')
      : compared ? T('Read these sources alongside one another. The opening words show what each is addressing.', 'קראו את המקורות זה לצד זה. מילות הפתיחה מראות במה עוסק כל אחד.')
      : T('Here is what I found in the texts of this daf.', 'הנה מה שמצאתי במקורות של הדף.');
    const blocks = hits.map(item => {
      const where = segRef(item.i);
      const label = `${bi(esc(`${nameOf(item.key).en} · ${S.L.tractate.en} ${where.en}`), esc(`${nameOf(item.key).he} · ${S.L.tractate.he} ${where.he}`))}`;
      const quoteText = lang => {
        const excerpt = answerExcerpt(item[lang], item.matches);
        return item.lemma && excerpt.startsWith(item.lemma) ? `<b>${esc(item.lemma)}</b>${esc(excerpt.slice(item.lemma.length))}` : esc(excerpt);
      };
      const quote = `<blockquote>${item.en ? `<p class="l-en" lang="en" dir="ltr">${quoteText('en')}</p>` : ''}
          ${item.he ? `<p class="${item.en ? 'l-he' : 'lh-he-only'}" lang="he" dir="rtl">${quoteText('he')}</p>` : ''}</blockquote>`;
      const seg = S.L.segs[item.i];
      const work = item.key === S.L.primary ? S.L.source : S.L.credits[item.key]?.source;
      const citation = seg.ref && work ? creditLine(item.key === S.L.primary ? 'en' : item.key,
        `${work.startsWith('https://') ? decodeURIComponent(new URL(work).pathname.slice(1)) : work}.${seg.ref.replace(/:/g, '.')}`) : '';
      return `<div class="lh-source"><p><button type="button" class="lh-linkish" data-lh-goto="${item.i}">${label}</button></p>${quote}${citation}</div>`;
    }).join('');
    const names = missing?.length && listNames(missing);
    const note = names && T(`No matching passage from ${names.en} on this daf.`, `לא נמצא קטע מתאים מאת ${names.he} בדף הזה.`);
    message('guide', roleWho(), `<p>${bi(esc(intro.en), esc(intro.he))}</p>${blocks}
      ${hits.length && note ? `<p>${bi(esc(note.en), esc(note.he))}</p>` : ''}`, { voiceKey: 'guide', mark: V.roles[S.role].mark });
    const replies = hits.flatMap(item => readParts(answerExcerpt(item.en, item.matches), answerExcerpt(item.he, item.matches)));
    return speak([...readParts(intro.en, intro.he, { guideLine: true }), ...replies]);
  }

  // ------------------------------------------------------------------ learner actions
  function askVoice(i, key) {
    learner(line('learnerVoice', { name: nameOf(key) }));
    interject([() => sayVoice(i, key, say('pickReact', { name: nameOf(key) }))]);
  }
  function askWord(word) {
    const msg = word.closest('.lh-gemara');
    if (!msg) return;
    const i = +msg.dataset.seg;
    const s = S.L.segs[i];
    const index = Math.floor(+word.dataset.i / 2);
    const clean = word.textContent.replace(/[֑-ֽ֯׀׃]/g, '').replace(/[.,;:׃?!]+$/, '');
    learner(line('learnerWord', { word: clean }));
    const hits = Object.entries(s.ranges || {}).filter(([, list]) => list.some(r => r && index >= r[0] && index <= r[1])).map(([k]) => k);
    if (!hits.length) return interject([() => guide('wordNone', { word: clean })]);
    interject([() => {
      const text = line('wordHit', { word: clean, names: listNames(hits) });
      message('guide', roleWho(), `<p>${bi(esc(text.en), esc(text.he))}</p><div class="lh-chips">${hits.map(k => chip(k, i)).join('')}</div>`, { voiceKey: 'guide', mark: V.roles[S.role].mark });
      return speak(readParts(text.en, text.he, { guideLine: true }));
    }]);
  }
  function jump(pos) {
    const i = S.unit.segs[pos];
    learner(line('learnerJump', { ref: segRef(i) }));
    S.queue = [];
    interject(planSeg(pos, () => say('jumpAck', { ref: segRef(i) })));
  }
  const noteForm = $('[data-lh-noteform]');
  const noteText = noteForm.querySelector('textarea');
  let notePause = null;
  function showNoteForm(open) {
    noteForm.hidden = !open;
    actions.inert = log.inert = $('[data-lh-jump]').disabled = $('[data-lh-repeat]').disabled = $('[data-lh-note]').disabled = open;
    if (open) { noteText.value = ''; noteText.focus(); }
  }
  function openNote(step = false) {
    stopSpeech();
    clearTimeout(S.timer);
    S.run++;
    notePause = { step, wasWaiting: S.waiting };
    S.waiting = true;
    showNoteForm(true);
    return 'wait';
  }
  const noteRef = () => {
    const i = S.unit.segs[Math.max(0, Math.min(S.pos, S.unit.segs.length - 1))];
    return i === undefined ? 'review' : `${S.L.daf}${S.L.segs[i].amud}:${S.L.segs[i].n}`;
  };
  async function finishNote(text, kind) {
    const session = S;
    const pause = notePause;
    if (!session || !pause) return;
    notePause = null;
    showNoteForm(false);
    actions.querySelector('button')?.focus({ preventScroll: true });
    const run = ++S.run;
    S.waiting = pause.wasWaiting;
    if (text) {
      const data = load();
      data.notes = data.notes || {};
      const note = { ref: noteRef(), text, kind, unit: unitKey(S.unit), date: new Date().toISOString().slice(0, 10) };
      (data.notes[S.L.slug] = data.notes[S.L.slug] || []).push(note);
      save(data);
      S.notes.push(note);
      message('you', bi('You', 'אתם'), `<p dir="auto">${esc(text)}</p>`, { voiceKey: 'you' });
      const at = S.unit.segs[Math.max(0, S.pos)] ?? 0;
      await (kind === 'question' ? answerQuestion(text, at) : guide('noteAck'));
    }
    if (pause.step && S === session && S.run === run) next();
  }
  noteForm.addEventListener('submit', event => {
    event.preventDefault();
    const text = noteText.value.trim();
    if (text) finishNote(text, event.submitter?.value || 'question');
  });
  $('[data-lh-note-cancel]').addEventListener('click', () => finishNote(''));
  $('[data-lh-note]').addEventListener('click', () => { if (S && !S.done && noteForm.hidden) openNote(false); });
  $('[data-lh-repeat]').addEventListener('click', () => {
    const active = log.querySelector('.lh-msg.is-active') || log.lastElementChild;
    if (!active) return;
    const he = [...active.querySelectorAll('.lh-txt .l-he, .lh-he-only, .lh-chart')].map(n => n.textContent).join(' ');
    const en = [...active.querySelectorAll('.lh-txt .l-en:not(.lh-he-note), .lh-insight-p')].map(n => n.textContent).join(' ');
    speak(readParts(en, he, { guideLine: active.classList.contains('lh-guide') }));
  });
  $('[data-lh-jump]').addEventListener('change', event => { if (S) jump(+event.target.value); });
  log.addEventListener('click', event => {
    if (!S) return;
    const voice = event.target.closest('[data-lh-voice]');
    if (voice) return askVoice(+voice.dataset.lhSeg, voice.dataset.lhVoice);
    const goto = event.target.closest('[data-lh-goto]');
    if (goto) { const pos = S.unit.segs.indexOf(+goto.dataset.lhGoto); if (pos >= 0) return jump(pos); return interject([() => showSeg(+goto.dataset.lhGoto)]); }
    const page = event.target.closest('[data-lh-page]');
    if (page) {
      // Close the session and let the Kollel panel open at this item (it listens to the address).
      event.preventDefault();
      const target = page.getAttribute('href');
      close();
      if (location.hash === target) history.replaceState(null, '', location.pathname + location.search);
      location.hash = target;
      return;
    }
    const word = event.target.closest('.lh-w');
    if (word) askWord(word);
  });
  log.addEventListener('keydown', event => {
    const word = event.target.closest?.('.lh-w');
    if (word && (event.key === 'Enter' || event.key === ' ')) { event.preventDefault(); askWord(word); }
  });

  // ------------------------------------------------------------------ review (chidon), prayers, end
  function markKnown(id) {
    const button = document.querySelector(`li[data-q="${CSS.escape(id)}"] .kollel-check`);
    if (button && button.getAttribute('aria-pressed') !== 'true') { button.click(); return; }
    if (!button) {
      try { const known = new Set(JSON.parse(localStorage.getItem(KNOWN)) || []); known.add(id); localStorage.setItem(KNOWN, JSON.stringify([...known])); } catch (_) { /* optional */ }
    }
  }
  function reviewBeats(limit) {
    const qs = S.L.questions.filter(q => S.unit.type !== 'amud' || q.at < 0 || S.L.segs[q.at]?.amud === S.unit.amud).slice(0, limit);
    if (!qs.length) return [];
    S.review = { asked: 0, knew: 0 };
    const beats = [() => guide('reviewIntro')];
    qs.forEach((q, k) => beats.push(() => {
      S.review.asked++;
      const lead = say('reviewAsk', { n: T(String(k + 1), gem(k + 1)) });
      if (mode() === 'en' && k === 0) lead.push(...say('reviewHe'));
      message('voice', bi(`Review question ${esc(q.n)}`, `שאלה ${esc(q.n)}`), `<p class="lh-he-only lh-question" lang="he" dir="rtl">${q.html}${q.ref ? ` <small>(${esc(q.ref)})</small>` : ''}</p>`
        + '<p class="lh-credit"><a href="#kollel-chidon" data-lh-page>Kollel Iyun Hadaf · חידונים על הדף</a></p>', { voiceKey: 'review' });
      S.waiting = true;
      const spoken = speak([...lead, { lang: 'he', text: q.text }]);
      const look = () => q.at >= 0 ? [() => { const parts = say('reviewLook'); return showSeg(q.at, parts); }] : [() => guide('reviewNone')];
      setActions([
        { label: T('I knew it ✓', 'ידעתי ✓'), primary: true, run: () => { S.waiting = false; S.review.knew++; markKnown(q.id); learner(line('learnerKnew', {})); S.queue.unshift(() => guide('reviewKnew')); next(); } },
        { label: T('Show me where', 'הראו לי היכן'), run: () => { S.waiting = false; learner(line('learnerLook', {})); S.queue.unshift(...look()); next(); } },
        { label: T('Skip', 'דלג'), run: () => { S.waiting = false; next(); } }]);
      return spoken.then(() => 'wait');
    }));
    beats.push(() => guide('reviewScore', { knew: S.review.knew, count: S.review.asked }));
    return beats;
  }
  function prayer(which, lead = []) {
    const p = V.prayers[which];
    const fill = text => text.replace(/\{(en|he)\}/g, (_, k) => S.L.tractate[k] || '');
    const he = fill(p.he), en = fill(p.en);
    const source = which === 'hadran' ? V.prayers.hadranSource : V.prayers.source;
    message('prayer', bi(esc(p.title[0]), esc(p.title[1])),
      `<p class="l-he lh-prayer-he" lang="he" dir="rtl">${esc(he)}</p><p class="l-en" lang="en" dir="ltr">${esc(en)}</p>`
      + `<p class="lh-credit">${bi(esc(source[0]), esc(source[1]))}</p>`, { voiceKey: 'prayer', mark: which === 'enter' ? 'יה״ר' : which === 'hadran' ? 'הדרן' : 'מודה' });
    return speak([...lead, ...readParts(en, he)]);
  }
  function planEnd() {
    const notes = S.notes;
    const beats = [];
    if (S.unit.type !== 'review') beats.push(() => {
      S.pos = S.unit.segs.length - 1; progress(1);
      const parts = say('summary', { unit: S.unit.label, count: S.unit.segs.length });
      if (Object.keys(S.count).length) parts.push(...say('voicesHeard', { voices: listNames(topVoices(6)) }));
      return speak(parts);
    });
    if (S.L.guiding && S.unit.type !== 'amud') beats.push(() => {
      const parts = say('guidingBack');
      message('voice', bi('The guiding question', 'השאלה המנחה'), `<p class="l-en" lang="en" dir="ltr">${esc(S.L.guiding.en)}</p><p class="l-he" lang="he" dir="rtl">${esc(S.L.guiding.he)}</p>`, { voiceKey: 'shiur' });
      S.waiting = true;
      setActions([
        { label: T('Yes', 'כן'), primary: true, run: () => { S.waiting = false; next(); } },
        { label: T('Write my answer', 'לכתוב את התשובה'), run: () => { S.waiting = false; learner(T('Write my answer', 'לכתוב את התשובה')); S.queue.unshift(() => openNote(true)); next(); } }]);
      return speak([...parts, ...readParts(S.L.guiding.en, S.L.guiding.he)]).then(() => 'wait');
    });
    if (S.settings.insights) beats.push(...reviewBeats(S.unit.type === 'review' ? 99 : S.unit.type === 'amud' ? 3 : 5));
    beats.push(() => {
      if (!notes.length) return 'skip';
      const text = line('notesBack', {});
      message('guide', roleWho(), `<p>${bi(esc(text.en), esc(text.he))}</p>${notesHTML(notes)}`, { voiceKey: 'guide', mark: V.roles[S.role].mark });
      return speak(readParts(text.en, text.he, { guideLine: true }));
    });
    beats.push(() => {
      const links = furtherLinks();
      const text = line('further', {});
      const thanks = S.L.credit ? line('kollelCredit', {}) : null;
      message('guide', roleWho(), `<p>${bi(esc(text.en), esc(text.he))}</p>${links}`
        + (thanks ? `<p>${bi(esc(thanks.en), esc(thanks.he))}</p><div class="lh-credit lh-kollel-credit">${S.L.credit}</div>` : ''), { voiceKey: 'guide', mark: V.roles[S.role].mark });
      return speak(readParts(text.en, text.he, { guideLine: true }));
    });
    if (S.L.last && S.unit.type !== 'amud') beats.push(() => prayer('hadran', say('hadranIntro')));
    beats.push(() => prayer('leave', say('hodaahIntro')));
    beats.push(() => { S.done = true; complete(); const spoken = guide('farewell'); endActions(); return spoken.then(() => 'wait'); });
    return beats;
  }
  function furtherLinks() {
    const items = [];
    const link = (href, label, external) => `<li><a href="${esc(href)}" target="_blank" rel="noopener">${label}${external ? ' ↗' : ''}</a></li>`;
    items.push(link(new URL('sources/', S.L.base).href, bi('The source sheet of this daf', 'דף המקורות של הדף')));
    const source = S.L.source ? `${S.L.source} ${S.L.segs[0].ref}` : `${S.L.tractate.en} ${S.L.daf}a`;
    items.push(link(`https://www.sefaria.org/${encodeURI(source.replace(/ /g, '_'))}?lang=bi`, bi('Read the text with its commentaries on Sefaria', 'לטקסט ולמפרשים בספריא'), true));
    for (const url of S.L.originals.slice(0, 3)) items.push(link(url, bi('Kollel Iyun Hadaf, original page', 'כולל עיון הדף, הדף המקורי'), true));
    return `<ul class="lh-further">${items.join('')}</ul>`;
  }
  function endActions() {
    const buttons = [{ label: T('Close', 'סגירה'), run: close, primary: true }];
    if (S.unit.type === 'amud' && S.unit.amud === 'a' && S.L.segs.some(s => s.amud === 'b')) {
      buttons.push({ label: T('On to amud B', 'הלאה לעמוד ב'), run: () => begin(S.L, { type: 'amud', amud: 'b' }, { chained: true }) });
    }
    if (S.L.next) buttons.push({ label: T('Next daf ▸', '◂ הדף הבא'), run: () => { location.href = S.L.next + '#lehrhaus'; } });
    setActions(buttons);
  }

  // ------------------------------------------------------------------ progress
  function unitKey(unit) { return unit.type === 'amud' ? `amud-${unit.amud}` : unit.type; }
  function remember() {
    if (S.unit.type === 'review') return;
    const data = load();
    const pos = Math.max(0, S.pos);
    data.progress = data.progress || {};
    (data.progress[S.L.slug] = data.progress[S.L.slug] || {})[unitKey(S.unit)] = { pos, ref: noteRef(), ts: Date.now() };
    save(data);
  }
  function complete() {
    const data = load();
    if (data.progress?.[S.L.slug]) delete data.progress[S.L.slug][unitKey(S.unit)];
    data.done = data.done || {};
    (data.done[S.L.slug] = data.done[S.L.slug] || {})[unitKey(S.unit)] = new Date().toISOString().slice(0, 10);
    save(data);
  }
  function progress(fraction) {
    const bar = $('.lh-progress span');
    const f = fraction ?? (S.unit.segs.length ? (S.pos + 1) / S.unit.segs.length : 0);
    bar.style.width = `${Math.round(f * 100)}%`;
    const jumpSelect = $('[data-lh-jump]');
    if (S.pos >= 0 && +jumpSelect.value !== S.pos) jumpSelect.value = String(S.pos);
  }
  function notesHTML(notes) {
    return `<ul class="lh-notes">${notes.map(n => `<li><b>${esc(n.ref)}</b>
      ${n.kind === 'question' ? bi('Question', 'שאלה') + ' · ' : ''}<span dir="auto">${esc(n.text)}</span></li>`).join('')}</ul>`;
  }

  // A single, versioned backup covers every daf and can be restored on another browser.
  const slugKey = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
  const validUnit = /^(?:daf|amud-[ab]|review)$/;
  const validRef = /^(?:[1-9]\d{0,2}[ab]:[1-9]\d{0,2}|review)$/;
  const validDate = /^\d{4}-\d{2}-\d{2}$/;
  const modes = ['en', 'he', 'parallel'];
  function validateBackup(input) {
    const assert = valid => { if (!valid) throw new Error('Invalid learning backup'); };
    const map = (object, keyPattern, transform) => {
      assert(isRecord(object));
      return Object.fromEntries(Object.entries(object).map(([key, value]) => {
        assert(key.length <= 80 && keyPattern.test(key));
        return [key, transform(value)];
      }));
    };
    assert(isRecord(input) && input.format === BACKUP && input.version === 1 && isRecord(input.data));
    const { settings, progress, done, notes, mode: readingMode } = input.data;
    assert(modes.includes(readingMode) && isRecord(settings) && Object.hasOwn(V.roles, settings.role));
    assert([settings.speak, settings.auto, settings.yerushalmi, settings.insights].every(value => typeof value === 'boolean'));
    assert([0.8, 0.9, 1, 1.15, 1.3].includes(settings.rate));
    assert(settings.pace === undefined || ['chavruta', 'bekiut'].includes(settings.pace));
    return {
      data: {
        settings: { role: settings.role, speak: settings.speak, auto: settings.auto, yerushalmi: settings.yerushalmi,
          insights: settings.insights, rate: settings.rate, pace: settings.pace || settingsDefaults.pace },
        progress: map(progress, slugKey, units => map(units, validUnit, point => {
          assert(isRecord(point) && Number.isSafeInteger(point.pos) && point.pos >= 0 && Number.isSafeInteger(point.ts) && point.ts >= 0
            && (point.ref === undefined || validRef.test(point.ref)));
          return { pos: point.pos, ts: point.ts, ...(point.ref ? { ref: point.ref } : {}) };
        })),
        done: map(done, slugKey, units => map(units, validUnit, date => { assert(typeof date === 'string' && validDate.test(date)); return date; })),
        notes: map(notes, slugKey, entries => {
          assert(Array.isArray(entries));
          return entries.map(note => {
            assert(isRecord(note) && typeof note.text === 'string' && note.text.trim() && note.text.length <= MAX_NOTE
              && typeof note.ref === 'string' && validRef.test(note.ref) && typeof note.date === 'string' && validDate.test(note.date)
              && (note.unit === undefined || (typeof note.unit === 'string' && validUnit.test(note.unit)))
              && (note.kind === undefined || ['note', 'question'].includes(note.kind)));
            return { ref: note.ref, text: note.text, date: note.date, ...(note.unit ? { unit: note.unit } : {}), kind: note.kind || 'note' };
          });
        })
      },
      readingMode
    };
  }
  const statusBox = $('[data-lh-backup-status]');
  const fileInput = $('[data-lh-file]');
  const backupStatus = (en, he) => { statusBox.innerHTML = bi(esc(en), esc(he)); };
  function exportLearning() {
    const data = load();
    const snapshot = { format: BACKUP, version: 1, exportedAt: new Date().toISOString(),
      data: { settings: { ...settingsDefaults, ...data.settings }, progress: data.progress || {}, done: data.done || {}, notes: data.notes || {}, mode: mode() } };
    const blob = new Blob([JSON.stringify(snapshot, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `Daf-Yomi-Lehrhaus-${snapshot.exportedAt.slice(0, 10)}.json`;
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 30000);
    backupStatus('Learning backup downloaded.', 'גיבוי הלימוד הורד.');
  }
  async function importLearning(file) {
    const request = openCount;
    let snapshot;
    try {
      if (file.size > 8 * 1024 * 1024) throw new Error('Backup too large');
      snapshot = validateBackup(JSON.parse(await file.text()));
    } catch (_) {
      if (request === openCount) backupStatus('This file is not a valid Daf Yomi learning backup.', 'הקובץ אינו גיבוי לימוד תקין של הדף היומי.');
      return;
    }
    if (request !== openCount) return;
    if (Object.keys(load()).length || !noteForm.hidden) {
      const confirmed = window.confirm(mode() === 'he' ? 'טעינת הגיבוי תחליף את מצב הלימוד השמור בדפדפן. להמשיך?'
        : 'Loading this backup will replace the learning state in this browser. Continue?');
      if (!confirmed) return;
    }
    if (!save(snapshot.data, { restore: true })) {
      backupStatus('This browser could not save the backup. Your current session is still open.', 'הדפדפן לא הצליח לשמור את הגיבוי. הלימוד הנוכחי עדיין פתוח.');
      return;
    }
    setMode(snapshot.readingMode);
    resetSession();
    if (openedLesson) setup(openedLesson);
    backupStatus('Learning state restored.', 'מצב הלימוד שוחזר.');
  }
  $('[data-lh-export]').addEventListener('click', exportLearning);
  $('[data-lh-import]').addEventListener('click', () => fileInput.click());
  fileInput.addEventListener('change', () => { const file = fileInput.files[0]; fileInput.value = ''; if (file) importLearning(file); });

  // ------------------------------------------------------------------ units
  function units(L) {
    const seg = amud => L.segs.map((s, k) => [s, k]).filter(([s]) => !amud || s.amud === amud).map(([, k]) => k);
    const list = [{ type: 'daf', segs: seg(''), label: T(`${L.title.en}`, `${L.title.he}`), short: T('The whole daf', 'כל הדף'), detail: T(`${seg('').length} passages`, `${seg('').length} קטעים`) }];
    for (const amud of ['a', 'b']) {
      const segs = seg(amud);
      if (segs.length) list.push({ type: 'amud', amud, segs, label: T(`amud ${amud.toUpperCase()} of ${L.title.en}`, `עמוד ${amud === 'a' ? 'א' : 'ב'} של ${L.title.he}`),
        short: T(`Amud ${amud.toUpperCase()}`, `עמוד ${amud === 'a' ? 'א' : 'ב'}`), detail: T(`${L.daf}${amud} · ${segs.length} passages`, `${gem(L.daf)}${amud === 'a' ? '.' : ':'} · ${segs.length} קטעים`) });
    }
    if (L.questions.length || L.charts.length) list.push({ type: 'review', segs: [], label: T(`a review of ${L.title.en}`, `חזרה על ${L.title.he}`),
      short: T('Review only (chazarah)', 'חזרה בלבד'), detail: T(`${L.questions.length} questions · ${L.charts.length} tables`, `${L.questions.length} שאלות · ${L.charts.length} טבלאות`) });
    return list;
  }

  // ------------------------------------------------------------------ setup screen
  function setup(L) {
    const data = load();
    const settings = { ...settingsDefaults, ...(data.settings || {}) };
    const list = units(L);
    const done = data.done?.[L.slug] || {};
    const checkpoints = Object.entries(data.progress?.[L.slug] || {}).sort((a, b) => b[1].ts - a[1].ts);
    const [resumeUnit, point] = checkpoints.map(([key, saved]) => [list.find(u => unitKey(u) === key), saved]).find(([unit]) => unit) || [];
    const exact = resumeUnit ? resumeUnit.segs.findIndex(i => `${L.daf}${L.segs[i].amud}:${L.segs[i].n}` === point.ref) : -1;
    const resumePos = resumeUnit ? (exact >= 0 ? exact : Math.min(point.pos, resumeUnit.segs.length - 1)) : 0;
    const latest = Object.entries(data.progress || {}).flatMap(([slug, entries]) =>
      slugKey.test(slug) ? Object.values(entries).map(entry => ({ slug, ts: entry.ts })) : []).sort((a, b) => b.ts - a.ts)[0];
    const otherDaf = latest && latest.slug !== L.slug ? new URL(`../${latest.slug}/#lehrhaus`, L.base) : null;
    const savedNotes = data.notes?.[L.slug] || [];
    const option = (u, checked) => `<label class="lh-unit"><input type="radio" name="lh-unit" value="${unitKey(u)}"${checked ? ' checked' : ''}>`
      + `<span>${bi(esc(u.short.en), esc(u.short.he))} <small>${bi(esc(u.detail.en), esc(u.detail.he))}</small>${done[unitKey(u)] ? ' <em class="lh-done">✓</em>' : ''}</span></label>`;
    const roleCards = Object.entries(V.roles).map(([key, r]) => `<label class="lh-role"><input type="radio" name="lh-role" value="${key}"${key === settings.role ? ' checked' : ''}>`
      + `<span class="lh-av" aria-hidden="true">${esc(r.mark)}</span><span><b>${bi(esc(r.en), esc(r.he))}</b><small>${bi(esc(r.blurb[0]), esc(r.blurb[1]))}</small></span></label>`).join('');
    const hasYerushalmi = L.segs.some(s => s.yerushalmi.length);
    const hasKollel = L.insights.length || L.charts.length || L.questions.length;
    const resumeSeg = resumeUnit && L.segs[resumeUnit.segs[resumePos]];
    const resumeRef = resumeSeg && displayRef(L, resumeSeg);
    const method = L.special && V.methods[L.special];
    const box = $('[data-lh-setup]');
    box.innerHTML = `
      ${L.guiding ? `<p class="lh-guiding">${bi(esc(L.guiding.en), esc(L.guiding.he))}</p>` : ''}
      ${bartenuraIntro(L)}
      <section><h3>${bi('What do we learn today?', 'מה נלמד היום?')}</h3>
        ${resumeSeg ? `<label class="lh-unit lh-resume"><input type="radio" name="lh-unit" value="resume" checked><span>${bi('Continue where you stopped', 'להמשיך מהמקום שעצרתם')} · ${bi(esc(resumeUnit.short.en), esc(resumeUnit.short.he))} · ${bi(resumeRef.en, resumeRef.he)}</span></label>` : ''}
        ${otherDaf ? `<p><a class="lh-resume-link" href="${esc(otherDaf.href)}">${bi('Open the daf you were learning last', 'לפתוח את הדף שלמדתם לאחרונה')}</a></p>` : ''}
        <div class="lh-unit-grid">${list.map((u, k) => option(u, !resumeSeg && k === 0)).join('')}</div>
      </section>
      <section><h3>${bi('Who learns with you?', 'מי לומד איתכם?')}</h3><div class="lh-roles">${roleCards}</div></section>
      <section class="lh-options"><h3>${bi('How', 'איך')}</h3>
        ${method ? `<p class="lh-method-start">${bilingual(method.start)}</p>
        <label><input type="radio" name="pace" value="chavruta"${settings.pace === 'chavruta' ? ' checked' : ''}>
          ${bi('Chavruta · read, explain and compare', 'חברותא · קריאה, הסבר והשוואה')}</label>
        <label><input type="radio" name="pace" value="bekiut"${settings.pace === 'bekiut' ? ' checked' : ''}>
          ${bi('Bekiut · keep reading, with optional exercises', 'בקיאות · קריאה רצופה, עם תרגילים לבחירה')}</label>` : ''}
        <label><input type="checkbox" name="speak"${settings.speak ? ' checked' : ''}${synth ? '' : ' disabled'}> ${bi('Read aloud', 'הקראה בקול')}${synth ? '' : ` <small>${bi('(not available in this browser)', '(לא זמין בדפדפן זה)')}</small>`}</label>
        <label><input type="checkbox" name="auto"${settings.auto ? ' checked' : ''}> ${bi('Continue automatically after each step', 'המשך אוטומטי אחרי כל שלב')}</label>
        ${hasYerushalmi ? `<label><input type="checkbox" name="yerushalmi"${settings.yerushalmi ? ' checked' : ''}> ${bi('Include the Yerushalmi on each Mishnah', 'לכלול את הירושלמי על כל משנה')}</label>` : ''}
        ${hasKollel ? `<label><input type="checkbox" name="insights"${settings.insights ? ' checked' : ''}> ${bi('Include Kollel Iyun Hadaf: insights, tables, review questions', 'לכלול את כולל עיון הדף: עיונים, טבלאות, שאלות חזרה')}</label>` : ''}
      </section>
      ${savedNotes.length ? `<details class="lh-saved-notes"><summary>${bi('Saved notes and questions', 'הערות ושאלות שמורות')}</summary>${notesHTML(savedNotes)}</details>` : ''}
      <p class="lh-begin"><button type="button" class="lh-primary" data-lh-begin>${bi('Begin with the prayer ▸', '◂ נפתח בתפילה')}</button></p>`;
    box.querySelector('[data-lh-begin]').addEventListener('click', () => {
      const value = box.querySelector('input[name="lh-unit"]:checked')?.value;
      const checked = name => { const input = box.querySelector(`input[name="${name}"]`); return input ? input.checked : settings[name]; };
      const chosen = { ...settings, role: box.querySelector('input[name="lh-role"]:checked')?.value || settings.role,
        pace: box.querySelector('input[name="pace"]:checked')?.value || settings.pace,
        speak: checked('speak'), auto: checked('auto'), yerushalmi: checked('yerushalmi'), insights: checked('insights') };
      const all = load(); all.settings = chosen; save(all);
      if (value === 'resume') begin(L, resumeUnit, { resume: resumePos });
      else begin(L, list.find(u => unitKey(u) === value) || list[0]);
    });
    box.hidden = false;
    log.hidden = true;
    $('[data-lh-bar]').hidden = true;
  }

  // ------------------------------------------------------------------ begin, open, close
  function daypart() {
    const now = new Date();
    if (now.getDay() === 6) return T('Shabbat shalom', 'שבת שלום');
    const h = now.getHours();
    return h < 12 ? T('Good morning', 'בוקר טוב') : h < 17 ? T('Good afternoon', 'צהריים טובים') : T('Good evening', 'ערב טוב');
  }
  function begin(L, unitDef, { resume = null, chained = false } = {}) {
    const data = load();
    const settings = { ...settingsDefaults, ...(data.settings || {}) };
    const unit = units(L).find(u => unitKey(u) === unitKey(unitDef)) || unitDef;
    stopSpeech();
    if (S) clearTimeout(S.timer);
    const prayed = chained && S?.prayed;
    const notes = (data.notes?.[L.slug] || []).filter(note => !note.unit || note.unit === unitKey(unit));
    S = { L, unit, settings, role: settings.role, rng: mulberry(hash(`${L.slug}|${unitKey(unit)}|${new Date().toDateString()}|${settings.role}|${Date.now() % 9973}`)),
      recent: {}, queue: [], pos: resume ?? -1, step: 0, run: 0, heard: {}, count: {}, last: {}, notes, segNode: new Map(),
      sinceReflect: 0, recapEvery: 0, silentAt: -9, waiting: false, busy: false, done: false, prayed: !!prayed, timer: 0 };
    S.recapEvery = 7 + Math.floor(S.rng() * 4);
    $('[data-lh-setup]').hidden = true;
    log.hidden = false;
    $('[data-lh-bar]').hidden = false;
    if (!chained) log.replaceChildren();
    $('[data-lh-sub]').innerHTML = bi(`${esc(unit.short.en)} · ${esc(V.roles[S.role].en)}`, `${esc(unit.short.he)} · ${esc(V.roles[S.role].he)}`);
    $('[data-lh-speak]').setAttribute('aria-pressed', String(settings.speak));
    $('[data-lh-auto]').setAttribute('aria-pressed', String(settings.auto));
    $('[data-lh-rate]').value = String(settings.rate);
    $('[data-lh-jump]').innerHTML = unit.segs.map((i, pos) => {
      const seg = L.segs[i], folio = refOf(L.daf, seg.amud, seg.n).en;
      return `<option value="${pos}">${folio}${seg.ref ? ` · ${esc(seg.ref)}` : ''}</option>`;
    }).join('');
    $('[data-lh-jump]').disabled = !unit.segs.length;
    const vars = { daf: L.title, daypart: daypart(), unit: unit.label, count: unit.segs.length };
    const guiding = () => L.guiding && unit.type !== 'review' ? [() => {
      const parts = say('guiding');
      message('voice', bi('The guiding question', 'השאלה המנחה'), `<p class="l-en" lang="en" dir="ltr">${esc(L.guiding.en)}</p><p class="l-he" lang="he" dir="rtl">${esc(L.guiding.he)}</p>`, { voiceKey: 'shiur' });
      return speak([...parts, ...readParts(L.guiding.en, L.guiding.he)]);
    }] : [];
    const body = () => unit.type === 'review'
      ? [() => { S.prayed = true; return 'skip'; },
        ...L.sections.map((sec, k) => () => sayShiur(sec, k === 0 ? say('afterPrayer') : say('section', { title: sec.title }))),
        ...(settings.insights ? L.charts.map(chart => () => sayChart(chart, say('chart'))) : [])]
      : [];
    if (resume !== null) {
      const at = L.segs[unit.segs[resume]];
      S.queue.push(() => prayer('enter', [...say('resume', { ref: displayRef(L, at) }), ...say('prayerIntro')]),
        ...planSeg(resume, () => { S.prayed = true; return say('afterPrayer'); }));
    } else if (chained && S.prayed) {
      S.queue.push(...planSeg(0, () => say('unit', vars)));
    } else {
      S.queue.push(() => speak([...say('greet', vars), ...say('unit', vars)]),
        () => prayer('enter', say('prayerIntro')), ...guiding(), ...body(),
        ...(unit.segs.length ? planSeg(0, () => { S.prayed = true; return say('afterPrayer'); }) : []));
    }
    progress(0);
    remember();
    next();
  }
  let opener = null;
  let openedLesson = null;
  let openCount = 0;
  let lessonCache = null;
  async function open(button) {
    const request = ++openCount;
    opener = button;
    openedLesson = null;
    dlg.hidden = false;
    $('[data-lh-backup]').open = false;
    statusBox.replaceChildren();
    root.classList.add('lh-open');
    syncMode();
    $('#lh-title').innerHTML = bi('Begin learning', 'בואו נלמד');
    $('[data-lh-sub]').textContent = '';
    const box = $('[data-lh-setup]');
    box.hidden = false; log.hidden = true; $('[data-lh-bar]').hidden = true;
    box.innerHTML = `<p class="lh-loading">${bi('Opening the sources…', 'פותחים את המקורות…')}</p>`;
    $('[data-lh-close]').focus({ preventScroll: true });
    try {
      if (!lessonCache) lessonCache = readLesson(button);
      const L = await lessonCache;
      if (request !== openCount) return;
      openedLesson = L;
      $('#lh-title').innerHTML = bi(esc(L.title.en), esc(L.title.he));
      setup(L);
    } catch (error) {
      lessonCache = null;
      if (request !== openCount) return;
      box.innerHTML = `<p class="lh-loading">${bi('The texts could not be loaded. Please try again.', 'לא ניתן היה לטעון את הטקסטים. נסו שוב.')}</p>`;
    }
  }
  function resetSession() {
    stopSpeech();
    if (S) { clearTimeout(S.timer); S.run++; }
    notePause = null;
    showNoteForm(false);
    log.replaceChildren();
    actions.replaceChildren();
    $('.lh-progress span').style.width = '0%';
    $('[data-lh-sub]').textContent = '';
    S = null;
  }
  function close() {
    // Return the reader to the section of the shiur where the session stopped.
    let section = null;
    if (S && S.pos >= 0 && S.unit.segs.length) {
      const at = S.unit.segs[Math.min(S.pos, S.unit.segs.length - 1)];
      for (const [i, list] of [...S.L.sectionAt].sort((a, b) => a[0] - b[0])) if (i <= at) section = S.L.sections[list[list.length - 1]]?.id || section;
    }
    ++openCount;
    resetSession();
    dlg.hidden = true;
    root.classList.remove('lh-open');
    if (section) document.getElementById(section)?.scrollIntoView({ block: 'start' });
    opener?.focus({ preventScroll: true });
  }
  $('[data-lh-close]').addEventListener('click', close);
  dlg.addEventListener('keydown', event => {
    if (event.key === 'Escape') { event.preventDefault(); close(); }
    if ((event.key === 'Enter' || event.key === ' ') && S && !S.waiting && !S.done && !event.target.closest('button, a, input, select, textarea, summary, .lh-w')) { event.preventDefault(); next(); }
  });
  $('[data-lh-speak]').addEventListener('click', event => {
    if (!S) return;
    S.settings.speak = !S.settings.speak;
    event.currentTarget.setAttribute('aria-pressed', String(S.settings.speak));
    if (!S.settings.speak) stopSpeech();
    const data = load(); data.settings = { ...(data.settings || {}), speak: S.settings.speak }; save(data);
  });
  $('[data-lh-auto]').addEventListener('click', event => {
    if (!S) return;
    S.settings.auto = !S.settings.auto;
    event.currentTarget.setAttribute('aria-pressed', String(S.settings.auto));
    const data = load(); data.settings = { ...(data.settings || {}), auto: S.settings.auto }; save(data);
    if (S.settings.auto && !S.waiting && !S.done) next();
  });
  $('[data-lh-rate]').addEventListener('change', event => {
    if (!S) return;
    S.settings.rate = +event.target.value;
    const data = load(); data.settings = { ...(data.settings || {}), rate: S.settings.rate }; save(data);
  });
  starts.forEach(button => {
    button.hidden = false;
    button.addEventListener('click', event => { event.preventDefault(); open(button); });
  });
  if (location.hash === '#lehrhaus') open(starts[0]);
})();
