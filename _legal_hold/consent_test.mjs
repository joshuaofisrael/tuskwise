/**
 * Consent / tracking gate test for TuskWise legal hold.
 * Runs against local static server and optionally live.
 * Contexts: US (en-US, America/New_York) and EEA-like (de-DE, Europe/Berlin).
 * Note: real geo-IP cannot be simulated.
 */
import { chromium } from 'playwright';
import http from 'http';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const TRACK_HOST_RE = /googletagmanager|google-analytics|googleads|pagead2|adsbygoogle|doubleclick|fundingchoices|cloudflareinsights|google\.com\/ads|gtag\/js/i;

function contentType(p) {
  if (p.endsWith('.html')) return 'text/html; charset=utf-8';
  if (p.endsWith('.css')) return 'text/css';
  if (p.endsWith('.js')) return 'text/javascript';
  if (p.endsWith('.svg')) return 'image/svg+xml';
  if (p.endsWith('.webp')) return 'image/webp';
  if (p.endsWith('.png')) return 'image/png';
  if (p.endsWith('.woff2')) return 'font/woff2';
  if (p.endsWith('.xml')) return 'application/xml';
  if (p.endsWith('.txt')) return 'text/plain';
  return 'application/octet-stream';
}

function startServer() {
  const server = http.createServer((req, res) => {
    let urlPath = decodeURIComponent((req.url || '/').split('?')[0]);
    if (urlPath.endsWith('/')) urlPath += 'index.html';
    const filePath = path.join(ROOT, urlPath.replace(/^\//, ''));
    if (!filePath.startsWith(ROOT) || !fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
      res.writeHead(404); res.end('not found'); return;
    }
    res.writeHead(200, { 'Content-Type': contentType(filePath) });
    fs.createReadStream(filePath).pipe(res);
  });
  return new Promise((resolve) => server.listen(0, '127.0.0.1', () => resolve(server)));
}

async function snapshot(page, label) {
  const cookies = await page.context().cookies();
  const localStorage = await page.evaluate(() => {
    const o = {};
    for (let i = 0; i < localStorage.length; i++) {
      const k = localStorage.key(i);
      o[k] = localStorage.getItem(k);
    }
    return o;
  });
  return { label, cookies: cookies.map(c => c.name), localStorage };
}

async function runScenario({ base, locale, timezoneId, gpc, path: pagePath }) {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    locale,
    timezoneId,
    extraHTTPHeaders: gpc ? { 'Sec-GPC': '1' } : {},
  });
  const page = await context.newPage();
  const thirdParty = [];
  page.on('request', (req) => {
    const u = req.url();
    if (TRACK_HOST_RE.test(u)) thirdParty.push(u);
  });

  const url = base + pagePath;
  await page.goto(url, { waitUntil: 'networkidle' });
  await page.waitForTimeout(800);
  const before = await snapshot(page, 'before_interaction');
  const beforeReqs = [...thirdParty];

  // Open cookie settings (hold dialog with Accept/Reject that must not load trackers)
  const open = page.locator('[data-consent-open]');
  if (await open.count()) {
    await open.first().click();
    await page.waitForTimeout(300);
  }
  const rejectBtn = page.locator('#mtm-consent .rej');
  if (await rejectBtn.count()) {
    await rejectBtn.click();
    await page.waitForTimeout(500);
  }
  const afterReject = await snapshot(page, 'after_reject');
  const afterRejectReqs = [...thirdParty];

  if (await open.count()) {
    await open.first().click();
    await page.waitForTimeout(200);
  }
  // "withdraw" = open settings again and reject (hold has no stored grant)
  if (await rejectBtn.count()) {
    await rejectBtn.click();
    await page.waitForTimeout(300);
  }
  const afterWithdraw = await snapshot(page, 'after_withdraw');

  if (await open.count()) {
    await open.first().click();
    await page.waitForTimeout(200);
  }
  const acceptBtn = page.locator('#mtm-consent .acc');
  if (await acceptBtn.count()) {
    await acceptBtn.click();
    await page.waitForTimeout(800);
  }
  const afterAccept = await snapshot(page, 'after_accept');
  const afterAcceptReqs = [...thirdParty];

  await browser.close();
  return {
    url, locale, timezoneId, gpc: !!gpc,
    thirdPartyUnique: [...new Set(thirdParty)],
    counts: {
      before: beforeReqs.length,
      afterReject: afterRejectReqs.length,
      afterAccept: afterAcceptReqs.length,
    },
    snapshots: { before, afterReject, afterWithdraw, afterAccept },
    pass: thirdParty.length === 0,
  };
}

async function main() {
  const server = await startServer();
  const { port } = server.address();
  const localBase = `http://127.0.0.1:${port}`;
  const pages = ['/', '/games/index.html', '/teachers/index.html', '/privacy.html'];
  const results = { note: 'Real geo-IP cannot be simulated; locale/timezone only.', local: [], live: [] };

  for (const pagePath of pages) {
    for (const ctx of [
      { locale: 'en-US', timezoneId: 'America/New_York', gpc: false },
      { locale: 'de-DE', timezoneId: 'Europe/Berlin', gpc: false },
      { locale: 'en-US', timezoneId: 'America/New_York', gpc: true },
    ]) {
      results.local.push(await runScenario({ base: localBase, path: pagePath, ...ctx }));
    }
  }

  // Live sanity (expect FAIL while undeployed): home only, US before-interaction
  try {
    const live = await runScenario({
      base: 'https://tuskwise.com',
      path: '/',
      locale: 'en-US',
      timezoneId: 'America/New_York',
      gpc: false,
    });
    results.live.push(live);
  } catch (e) {
    results.live.push({ error: String(e) });
  }

  server.close();
  const out = path.join(ROOT, '_legal_hold', 'consent_test_results.json');
  fs.writeFileSync(out, JSON.stringify(results, null, 2));
  const localPass = results.local.every((r) => r.pass);
  console.log(JSON.stringify({
    localPass,
    localCases: results.local.length,
    localFailures: results.local.filter((r) => !r.pass).map((r) => ({ url: r.url, locale: r.locale, gpc: r.gpc, thirdPartyUnique: r.thirdPartyUnique })),
    livePass: results.live[0]?.pass,
    liveThirdPartySample: results.live[0]?.thirdPartyUnique?.slice(0, 5),
    out,
  }, null, 2));
  process.exit(localPass ? 0 : 1);
}

main().catch((e) => { console.error(e); process.exit(1); });
