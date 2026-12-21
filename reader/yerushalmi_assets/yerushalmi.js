/* Yerushalmi chapter pages (reader/yerushalmi_pages.py): reads data.json.gz next to the page and shows
   the Yerushalmi with Korban HaEdah and Penei Moshe. The strings in the data are sanitized at build time
   (only b, i, strong, em, sup, sub, br and <span lang="he" dir="rtl">). No network beyond this site. */
(() => {
  'use strict';
  const app = document.getElementById('yer-app');
  if (!app) return;
  const T = (en, he) => `<span class="l-en" lang="en" dir="ltr">${en}</span><span class="l-he" lang="he" dir="rtl">${he}</span>`;

  async function load(url) {
    const response = await fetch(url);
    if (!response.ok) throw new Error('HTTP ' + response.status);
    const bytes = new Uint8Array(await response.arrayBuffer());
    if (bytes[0] === 0x1f && bytes[1] === 0x8b) {
      if (typeof DecompressionStream === 'undefined') throw new Error('This browser cannot unpack the text.');
      const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
      return JSON.parse(await new Response(stream).text());
    }
    return JSON.parse(new TextDecoder().decode(bytes));   // already unpacked by the server
  }

  function render(data) {
    const byHal = new Map(data.halakhot.map(h => [h[0], { tier: h[1], he: h[2], intros: h[3], rows: [] }]));
    for (const row of data.sections) {
      const hal = row[0].split(':').slice(0, 2).join(':');
      byHal.get(hal)?.rows.push(row);
    }
    const names = Object.fromEntries(data.works.map(w => [w[0], w]));
    const out = [];
    for (const [hal, h] of byHal) {
      const badge = h.tier === 'kern' ? T('Beit HaMikdash · the Temple is the subject', 'בית המקדש · עיקר הנושא')
        : h.tier === 'bezug' ? T('Beit HaMikdash · related', 'בית המקדש · נוגע לעניין') : '';
      out.push(`<section class="yer-hal yer-tier-${h.tier || 'none'}" id="h-${hal.replace(':', '-')}">`
        + `<h2>${T('Halakhah ' + hal, 'הלכה ' + h.he)}${badge ? ` <span class="yer-badge">${badge}</span>` : ''}</h2>`);
      for (const [work, note] of Object.entries(h.intros || {})) {
        out.push(`<aside class="yer-intro"><div class="yer-note-head">${T('Beit HaMikdash · introduction to this halakhah', 'בית המקדש · מבוא להלכה')} · ${names[work][1]}</div><p class="y-en">${note}</p></aside>`);
      }
      for (const [ref, he, en, comments] of h.rows) {
        const id = ref.replaceAll(':', '-');
        out.push(`<article class="yer-seg" id="s-${id}"><div class="yer-ref">${ref}</div>`
          + `<div class="yer-text"><p class="y-he" lang="he" dir="rtl">${he}</p>${en ? `<p class="y-en" lang="en" dir="ltr">${en}</p>` : ''}</div>`);
        for (const [work, items] of Object.entries(comments)) {
          const [, name, nameHe, short] = names[work];
          const list = items.map(([cHe, cEn, cNote, flag], k) =>
            `<li id="${short}-${id}-${k + 1}"${flag ? ' class="yer-flag"' : ''}><div class="y-he" lang="he" dir="rtl">${cHe}</div>`
            + (cEn ? `<div class="y-en" lang="en" dir="ltr">${cEn}</div>` : `<div class="y-pending">${T('English in preparation', 'התרגום בהכנה')}</div>`)
            + (cNote ? `<aside class="yer-note"><span class="yer-note-head">${T('Beit HaMikdash', 'בית המקדש')}</span> ${cNote}</aside>` : '')
            + '</li>').join('');
          out.push(`<div class="yer-comm yer-${work}"><h3>${T(name, nameHe)}</h3><ol>${list}</ol></div>`);
        }
        out.push('</article>');
      }
      out.push('</section>');
    }
    app.innerHTML = out.join('');
    if (location.hash) document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView();
  }

  load(new URL(app.dataset.src, location.href))
    .then(render)
    .catch(error => {
      app.innerHTML = `<p class="yer-loading">${T('The text could not be loaded', 'לא ניתן היה לטעון את הטקסט')} (${String(error.message).replace(/[<>&"]/g, '')}).</p>`;
    });
})();
