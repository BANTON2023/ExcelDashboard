const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1080,height:1920} });
  await p.goto('file://'+process.cwd()+'/endcard_v.html'); await p.waitForTimeout(300);
  await p.screenshot({path:'endcard_v.png'}); await b.close();
})();
