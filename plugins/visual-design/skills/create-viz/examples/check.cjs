// Run with Node and playwright, not the test runner.
const {chromium} = require('playwright');
const {pathToFileURL} = require('node:url');
const assert = require('node:assert/strict');
const fs = require('node:fs');
(async () => {
  const browser = await chromium.launch({channel: 'chrome'});
  try {
    const page = await browser.newPage({offline: true});
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    page.on('request', r => {if (/^https?:/.test(r.url())) errors.push(r.url())});
    await page.goto(pathToFileURL(process.argv[2]).href);
    await page.waitForSelector('#plot .scatterlayer .point');
    await page.keyboard.press('Tab');
    const downloading = page.waitForEvent('download');
    await page.keyboard.press('Enter');
    const file = await downloading;
    const csv = fs.readFileSync(await file.path(), 'utf8').trim().split(/\r?\n/);
    assert.deepEqual(csv.slice(1), ['run7,0,12,2','run7,1,,','run7,2,14,4']);
    await page.keyboard.press('Tab');
    assert.equal(await page.evaluate(() => document.activeElement.tagName), 'TABLE');
    assert.deepEqual(await page.locator('tr').last().locator('td').allTextContents(), ['2','14','4']);
    const trace = await page.locator('#plot').evaluate(p => [p.data[1].yaxis,p.layout.yaxis2.title.text,p.data[1].y,p.data[1].connectgaps]);
    assert.deepEqual(trace, ['y2','Residual (ms)',[2,null,4],false]);
    assert.deepEqual(errors, []);
    console.log('Offline plot, gap, axes, table and CSV passed');
  } finally { await browser.close(); }
})().catch(e => {console.error(e); process.exitCode=1});
