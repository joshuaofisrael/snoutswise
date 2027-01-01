import { chromium } from '/tmp/node_modules/playwright/index.mjs';
import AxeBuilder from '/tmp/node_modules/@axe-core/playwright/dist/index.js';
import http from 'http';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const pages = ['/', '/can-dogs-eat.html', '/blog/dog-ate-chocolate.html', '/privacy.html'];

function staticServer(root) {
  const mime = { '.html': 'text/html', '.js': 'application/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.xml': 'application/xml', '.txt': 'text/plain' };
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

const server = staticServer(ROOT);
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch({ headless: true });
const out = [];
for (const p of pages) {
  const context = await browser.newContext();
  const page = await context.newPage();
  await page.goto(base + p, { waitUntil: 'networkidle' });
  const results = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
  const serious = results.violations.filter((v) => ['critical', 'serious'].includes(v.impact));
  out.push({
    page: p,
    violations: results.violations.map((v) => ({ id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.length })),
    seriousOrCritical: serious.length,
  });
  console.log(p, 'violations', results.violations.length, 'serious/critical', serious.length,
    results.violations.map(v => v.id + ':' + v.impact).join(', '));
  await context.close();
}
await browser.close();
server.close();
fs.writeFileSync(path.join(ROOT, '_legal_hold', 'a11y_scan_results.json'), JSON.stringify({ generated: new Date().toISOString(), out }, null, 2));
