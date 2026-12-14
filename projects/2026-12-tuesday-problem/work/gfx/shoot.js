const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1920,height:1080} });
  for (const [f,o,full,tr] of [['diagram','diagram.png'],['endcard','endcard.png'],['lowerthird','lowerthird.png',false,true],['sheet','sheet.png',true]]) {
    await p.goto('file://'+process.cwd()+'/'+f+'.html'); await p.waitForTimeout(300);
    await p.screenshot({path:o, fullPage:!!full, omitBackground:!!tr});
  }
  await b.close();
})();
