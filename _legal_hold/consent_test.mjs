/**
 * Consent / tracking network test for SnoutsWise legal gate.
 * Fresh contexts; US and EEA-like locales; local branch build + live domain.
 * Real geo-IP cannot be simulated — noted in output.
 */
import { chromium } from '/tmp/node_modules/playwright/index.mjs';
import http from 'http';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const TRACK = /googletagmanager|google-analytics|gtag\/js|pagead2|adsbygoogle|doubleclick|fundingchoices|googlesyndication|googleadservices|cloudflareinsights|beacon\.min\.js|analytics\.google/i;

function staticServer(root) {
  const mime = { '.html': 'text/html', '.js': 'application/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.xml': 'application/xml', '.txt': 'text/plain', '.json': 'application/json' };
  return http.createServer((req, res) => {
    let url = decodeURIComponent((req.url || '/').split('?')[0]);
    if (url.endsWith('/')) url += 'index.html';
    const file = path.join(root, url.replace(/^\//, ''));
    if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
      res.writeHead(404); res.end('not found'); return;
    }
    res.writeHead(200, { 'Content-Type': mime[path.extname(file)] || 'application/octet-stream' });
    fs.createReadStream(file).pipe(res);
  });
}

async function runScenario(browser, base, label, locale, timezoneId, gpc) {
  const third = [];
  const context = await browser.newContext({
    locale,
    timezoneId,
    extraHTTPHeaders: gpc ? { 'Sec-GPC': '1' } : {},
  });
  const page = await context.newPage();
  page.on('request', (r) => {
    const u = r.url();
    if (TRACK.test(u)) third.push(u);
  });
  const snap = async (phase) => {
    const cookies = await context.cookies();
    let ls = {};
    try { ls = await page.evaluate(() => Object.assign({}, localStorage)); } catch {}
    return {
      phase,
      thirdPartyMatching: [...third],
      cookies: cookies.map((c) => c.name + '=' + c.domain),
      localStorage: ls,
    };
  };
  await page.goto(base + '/', { waitUntil: 'networkidle', timeout: 60000 });
  const before = await snap('1_first_load_before_interaction');
  // Reject / Accept controls are absent while tracking hold is on; still attempt.
  const reject = page.locator('#mtm-consent .rej');
  const accept = page.locator('#mtm-consent .acc');
  let afterReject = null, afterWithdraw = null, afterAccept = null;
  if (await reject.count()) {
    await reject.click();
    await page.waitForTimeout(500);
    afterReject = await snap('2_after_reject');
  } else {
    afterReject = await snap('2_after_reject_NO_BANNER');
  }
  const settings = page.locator('[data-consent-open]');
  if (await settings.count()) {
    await settings.first().click();
    await page.waitForTimeout(300);
    if (await reject.count()) {
      await reject.click();
      await page.waitForTimeout(300);
    }
    afterWithdraw = await snap('3_after_withdraw_reject');
  } else {
    afterWithdraw = await snap('3_after_withdraw_NO_CONTROL');
  }
  // Fresh context for Accept path
  await context.close();
  const context2 = await browser.newContext({
    locale,
    timezoneId,
    extraHTTPHeaders: gpc ? { 'Sec-GPC': '1' } : {},
  });
  const page2 = await context2.newPage();
  const third2 = [];
  page2.on('request', (r) => { if (TRACK.test(r.url())) third2.push(r.url()); });
  await page2.goto(base + '/', { waitUntil: 'networkidle', timeout: 60000 });
  const accept2 = page2.locator('#mtm-consent .acc');
  if (await accept2.count()) {
    await accept2.click();
    await page2.waitForTimeout(1500);
    afterAccept = {
      phase: '4_after_accept',
      thirdPartyMatching: [...third2],
      cookies: (await context2.cookies()).map((c) => c.name + '=' + c.domain),
      localStorage: await page2.evaluate(() => Object.assign({}, localStorage)),
    };
  } else {
    afterAccept = {
      phase: '4_after_accept_NO_BANNER',
      thirdPartyMatching: [...third2],
      cookies: (await context2.cookies()).map((c) => c.name + '=' + c.domain),
      localStorage: await page2.evaluate(() => Object.assign({}, localStorage)),
    };
  }
  await context2.close();
  const nonessential = (s) => (s.thirdPartyMatching || []).length;
  return {
    label,
    locale,
    timezoneId,
    gpc: !!gpc,
    note: 'Real geo-IP cannot be simulated; locale/timezone only.',
    phases: [before, afterReject, afterWithdraw, afterAccept],
    nonessentialCounts: {
      before: nonessential(before),
      afterReject: nonessential(afterReject),
      afterWithdraw: nonessential(afterWithdraw),
      afterAccept: nonessential(afterAccept),
    },
  };
}

const server = staticServer(ROOT);
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const port = server.address().port;
const local = `http://127.0.0.1:${port}`;
const browser = await chromium.launch({ headless: true });
const results = [];
for (const [base, name] of [[local, 'local_branch'], ['https://snoutswise.com', 'live']]) {
  results.push(await runScenario(browser, base, name + '_US', 'en-US', 'America/New_York', false));
  results.push(await runScenario(browser, base, name + '_EEA_like', 'de-DE', 'Europe/Berlin', false));
  results.push(await runScenario(browser, base, name + '_US_GPC', 'en-US', 'America/New_York', true));
}
await browser.close();
server.close();
const out = { generated: new Date().toISOString(), results };
const outPath = path.join(ROOT, '_legal_hold', 'consent_test_results.json');
fs.writeFileSync(outPath, JSON.stringify(out, null, 2));
let fail = 0;
for (const r of results) {
  if (r.label.startsWith('local_branch') && (r.nonessentialCounts.before > 0 || r.nonessentialCounts.afterReject > 0 || r.nonessentialCounts.afterWithdraw > 0 || r.nonessentialCounts.afterAccept > 0)) {
    fail++;
    console.log('FAIL local nonessential', r.label, r.nonessentialCounts, r.phases.map(p => p.thirdPartyMatching));
  } else {
    console.log('OK', r.label, r.nonessentialCounts);
  }
}
console.log('wrote', outPath, 'fail=', fail);
process.exit(fail ? 1 : 0);
