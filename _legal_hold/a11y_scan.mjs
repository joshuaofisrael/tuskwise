import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';
import http from 'http';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');

function startServer() {
  const server = http.createServer((req, res) => {
    let urlPath = decodeURIComponent((req.url || '/').split('?')[0]);
    if (urlPath.endsWith('/')) urlPath += 'index.html';
    const filePath = path.join(ROOT, urlPath.replace(/^\//, ''));
    if (!filePath.startsWith(ROOT) || !fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
      res.writeHead(404); res.end('not found'); return;
    }
    const ext = path.extname(filePath);
    const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2' };
    res.writeHead(200, { 'Content-Type': types[ext] || 'application/octet-stream' });
    fs.createReadStream(filePath).pipe(res);
  });
  return new Promise((resolve) => server.listen(0, '127.0.0.1', () => resolve(server)));
}

async function main() {
  const server = await startServer();
  const { port } = server.address();
  const base = `http://127.0.0.1:${port}`;
  const pages = ['/', '/games/index.html', '/teachers/index.html'];
  const browser = await chromium.launch({ headless: true });
  const out = [];
  for (const p of pages) {
    const context = await browser.newContext();
    const page = await context.newPage();
    await page.goto(base + p, { waitUntil: 'networkidle' });
    const results = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
    out.push({
      page: p,
      violations: results.violations.map((v) => ({
        id: v.id, impact: v.impact, description: v.description, nodes: v.nodes.length,
        helpUrl: v.helpUrl,
        samples: v.nodes.slice(0, 3).map((n) => n.target),
      })),
      passesCount: results.passes.length,
      incompleteCount: results.incomplete.length,
    });
    await context.close();
  }
  await browser.close();
  server.close();
  const file = path.join(ROOT, '_legal_hold', 'a11y_results.json');
  fs.writeFileSync(file, JSON.stringify(out, null, 2));
  console.log(JSON.stringify(out.map((r) => ({ page: r.page, violationCount: r.violations.length, violations: r.violations.map((v) => `${v.id}:${v.impact}:${v.nodes}`) })), null, 2));
  console.log('wrote', file);
}

main().catch((e) => { console.error(e); process.exit(1); });
