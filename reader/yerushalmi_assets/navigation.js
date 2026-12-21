// Appended to the built site.js only when the local Yerushalmi is available.
(() => {
  'use strict';
  const nav = document.querySelector('.site-header nav[aria-label="Main navigation"]');
  const script = document.currentScript;
  if (!nav || !script || nav.querySelector('a[href$="yerushalmi/"]')) return;
  const link = document.createElement('a');
  link.href = new URL('../yerushalmi/', script.src).href;
  link.innerHTML = '<span class="l-en" lang="en" dir="ltr">Yerushalmi</span><span class="l-he" lang="he" dir="rtl">ירושלמי</span>';
  nav.append(link);
})();
