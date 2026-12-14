#!/usr/bin/env bash
# Rebuild docs/VIDEO-STYLE-GUIDE.pdf from the Markdown. Run after every change to the guide.
set -euo pipefail
cd "$(dirname "$0")"
pandoc VIDEO-STYLE-GUIDE.md -s --css style-guide.css -o /tmp/video-style-guide.html --metadata lang=en
cp style-guide.css /tmp/style-guide.css
node -e "
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file:///tmp/video-style-guide.html'); await p.waitForTimeout(300);
  await p.pdf({ path: 'VIDEO-STYLE-GUIDE.pdf', format: 'A4', printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style=\"font-size:8px;width:100%;text-align:center;color:#5A3A26\">Video Style Guide · page <span class=pageNumber></span> of <span class=totalPages></span></div>',
    margin: { top: '16mm', bottom: '16mm', left: '14mm', right: '14mm' } });
  await b.close(); })();"
echo "wrote docs/VIDEO-STYLE-GUIDE.pdf"
