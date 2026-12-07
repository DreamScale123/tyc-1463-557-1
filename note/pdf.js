const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://./note/note.html');
  await p.pdf({ path: './note/TYC-1463-557-1-note.pdf', format: 'Letter', printBackground: true, preferCSSPageSize: true });
  await p.setViewportSize({ width: 816, height: 1056 });
  await p.emulateMedia({ media: 'print' });
  const h = await p.evaluate(() => document.documentElement.scrollHeight);
  console.log('content height px', h, '(page content area ~', Math.round((11 - 1.1) * 96), ')');
  await b.close();
})();
