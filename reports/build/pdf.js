const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.emulateMedia({ colorScheme: 'light' });
  await pg.goto('file://' + path.resolve(src));
  await pg.pdf({ path: out, format: 'Letter', margin: { top: '0.8in', bottom: '0.8in', left: '0.8in', right: '0.8in' },
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8pt;width:100%;text-align:center;color:#777">' + (process.argv[4] || 'After LUMA, revised Dec. 12, 2026') + ' · <span class="pageNumber"></span></div>' });
  await b.close();
})();
