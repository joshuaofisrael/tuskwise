/**
 * Legal-pages check: inventory presence, contact, operator naming, and claim vs implementation.
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import http from 'http';
import { chromium } from 'playwright';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');

const LEGAL_PAGES = [
  'privacy.html', 'terms.html', 'disclaimer.html', 'disclosure.html',
  'contact.html', 'about.html', 'editorial-policy.html', 'image-policy/index.html', 'credits/index.html',
];

function startServer() {
  const server = http.createServer((req, res) => {
    let urlPath = decodeURIComponent((req.url || '/').split('?')[0]);
    if (urlPath.endsWith('/')) urlPath += 'index.html';
    const filePath = path.join(ROOT, urlPath.replace(/^\//, ''));
    if (!filePath.startsWith(ROOT) || !fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
      res.writeHead(404); res.end('not found'); return;
    }
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    fs.createReadStream(filePath).pipe(res);
  });
  return new Promise((resolve) => server.listen(0, '127.0.0.1', () => resolve(server)));
}

async function main() {
  const inventory = [];
  for (const p of LEGAL_PAGES) {
    const fp = path.join(ROOT, p);
    const exists = fs.existsSync(fp);
    const raw = exists ? fs.readFileSync(fp, 'utf8') : '';
    const text = raw.replace(/<!--[\s\S]*?-->/g, ''); // ignore preserved hold comments
    inventory.push({
      page: p,
      exists,
      hasLLC: /Joshua Israel Ventures LLC/.test(text),
      claimsGA4Active: /uses Google Analytics 4|GA4 loads only after/i.test(text) && !/disabled|not in use|legal hold/i.test(text),
      claimsAdsActive: /may show advertisements from Google AdSense/i.test(text),
      documentsChildren: /children under 13|child-directed|classroom materials/i.test(text),
      hasFormSubmitActive: /<form[^>]+formsubmit\.co/i.test(text),
      hasGtagScript: /googletagmanager\.com\/gtag/.test(text),
      hasBeacon: /beacon\.min\.js/.test(text),
      formSubmitPreservedInCommentOnly: /<!--[\s\S]*formsubmit\.co[\s\S]*?-->/i.test(raw) && !/<form[^>]+formsubmit\.co/i.test(text),
    });
  }

  // Link check changed pages
  const server = await startServer();
  const { port } = server.address();
  const base = `http://127.0.0.1:${port}`;
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  const linkResults = [];
  for (const p of ['privacy.html', 'contact.html', 'about.html', 'disclaimer.html', 'disclosure.html', 'games/index.html', 'teachers/index.html']) {
    await page.goto(base + '/' + p, { waitUntil: 'domcontentloaded' });
    const hrefs = await page.$$eval('a[href]', (as) => as.map((a) => a.getAttribute('href')));
    const broken = [];
    for (const href of hrefs) {
      if (!href || href.startsWith('mailto:') || href.startsWith('http') || href.startsWith('#') || href.startsWith('{')) continue;
      const abs = new URL(href, base + '/' + p).pathname;
      const filePath = path.join(ROOT, abs.replace(/^\//, '').replace(/\/$/, '/index.html'));
      const alt = filePath.endsWith('.html') ? filePath : filePath + '.html';
      if (!fs.existsSync(filePath) && !fs.existsSync(alt) && !fs.existsSync(path.join(filePath, 'index.html'))) {
        broken.push(href);
      }
    }
    linkResults.push({ page: p, linkCount: hrefs.length, brokenInternal: [...new Set(broken)] });
  }
  await browser.close();
  server.close();

  const out = { inventory, linkResults, checkedAt: new Date().toISOString() };
  fs.writeFileSync(path.join(ROOT, '_legal_hold', 'legal_pages_check.json'), JSON.stringify(out, null, 2));
  const claimProblems = inventory.filter((i) => i.claimsGA4Active || i.claimsAdsActive || i.hasGtagScript || i.hasBeacon || i.hasFormSubmitActive);
  console.log(JSON.stringify({
    legalPagesPresent: inventory.filter((i) => i.exists).length,
    missing: inventory.filter((i) => !i.exists).map((i) => i.page),
    claimProblems,
    brokenLinks: linkResults.filter((r) => r.brokenInternal.length),
  }, null, 2));
}

main().catch((e) => { console.error(e); process.exit(1); });
