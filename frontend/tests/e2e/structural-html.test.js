import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const frontendDir = path.resolve(__dirname, '../..');

const ADMIN_FILES = new Set([
  'admin-calendar.html', 'admin-cms.html', 'admin-login.html', 'admin-orders.html',
  'admin-quick-booking.html', 'admin-reception.html', 'admin-roles.html', 'admin-services.html',
  'client-crm.html', 'client-profile.html',
  'inventory.html', 'inventory-advanced.html',
  'pos-cashier.html',
  'staff-commission.html', 'staff-portal.html', 'staff-shifts.html'
]);

const allHtmlFiles = fs.readdirSync(frontendDir).filter((f) => f.endsWith('.html')).sort();
const publicHtmlFiles = allHtmlFiles.filter((f) => !ADMIN_FILES.has(f));

describe('Structural HTML, Tailwind, Accessibility & Navigator Audit Suite', () => {
  test('tailwind.config.js parses cleanly and nests label typography inside extend.fontFamily', () => {
    const configPath = path.join(frontendDir, 'tailwind.config.js');
    const source = fs.readFileSync(configPath, 'utf8');
    const mod = { exports: {} };
    new Function('module', 'exports', source)(mod, mod.exports);
    const cfg = mod.exports;
    assert.ok(cfg?.theme?.extend?.fontFamily, 'extend.fontFamily must exist');
    assert.ok(Array.isArray(cfg.theme.extend.fontFamily['label-lg']), 'label-lg must be inside fontFamily');
    assert.ok(Array.isArray(cfg.theme.extend.fontFamily['label-md']), 'label-md must be inside fontFamily');
    assert.ok(Array.isArray(cfg.theme.extend.fontFamily['label-sm']), 'label-sm must be inside fontFamily');
  });

  test('All 42 HTML files have syntactically valid inline scripts and zero native alert/confirm/prompt', () => {
    assert.strictEqual(allHtmlFiles.length, 42);

    for (const file of allHtmlFiles) {
      const html = fs.readFileSync(path.join(frontendDir, file), 'utf8');

      const scripts = [...html.matchAll(/<script(?![^>]*src=)[^>]*>([\s\S]*?)<\/script>/gi)];
      scripts.forEach((m, idx) => {
        assert.doesNotThrow(() => {
          new Function(m[1]);
        }, `${file} inline script #${idx} must be syntactically valid JS`);
      });

      const nativeCalls = html.match(/\b(?:alert|confirm|prompt)\s*\(/g);
      assert.strictEqual(nativeCalls, null, `${file} must contain zero native alert/confirm/prompt calls`);
    }
  });

  test('Zero nested <main> tags across all 42 HTML files', () => {
    for (const file of allHtmlFiles) {
      const html = fs.readFileSync(path.join(frontendDir, file), 'utf8');
      const opens = (html.match(/<main[\s>]/gi) || []).length;
      const closes = (html.match(/<\/main>/gi) || []).length;
      assert.strictEqual(opens, 1, `${file} must have exactly 1 <main> tag (found ${opens})`);
      assert.strictEqual(closes, 1, `${file} must have exactly 1 </main> closing tag (found ${closes})`);
    }
  });

  test('All 26 public pages share unified Gloss Dream footer and clean #mobileNavBackdrop', () => {
    assert.strictEqual(publicHtmlFiles.length, 26);

    for (const file of publicHtmlFiles) {
      const html = fs.readFileSync(path.join(frontendDir, file), 'utf8');

      // Unified footer hooks
      assert.ok(html.includes('footer-brand-name'), `${file} footer must contain footer-brand-name`);
      assert.ok(html.includes('footer-branch-hours'), `${file} footer must contain footer-branch-hours`);
      assert.ok(html.includes('footer-branch-phone'), `${file} footer must contain footer-branch-phone`);
      assert.ok(html.includes('footer-branch-address'), `${file} footer must contain footer-branch-address`);
      assert.ok(html.includes('footer-cert-badge'), `${file} footer must contain footer-cert-badge`);
      assert.ok(html.includes('footer-copyright'), `${file} footer must contain footer-copyright`);

      // Check clean #mobileNavBackdrop without double-closed empty div
      const backdropMatch = html.match(/<div id="mobileNavBackdrop"[\s\S]{0,120}/);
      assert.ok(backdropMatch, `${file} must contain #mobileNavBackdrop`);
      assert.ok(!backdropMatch[0].includes('</div></div>'), `${file} #mobileNavBackdrop must not have extra closing div`);
    }
  });

  test('blog-post.html resolves WCAG contrast bugs (no text-white/90 on light tip/FAQ boxes)', () => {
    const html = fs.readFileSync(path.join(frontendDir, 'blog-post.html'), 'utf8');
    const amberTipIdx = html.indexOf('bg-amber-50');
    assert.ok(amberTipIdx !== -1, 'blog-post.html must have golden tip box');
    const amberSlice = html.slice(amberTipIdx, amberTipIdx + 450);
    assert.ok(!amberSlice.includes('text-white'), 'Golden tip box must not contain white text');

    const detailsMatches = [...html.matchAll(/<details[\s\S]*?<\/details>/g)];
    assert.ok(detailsMatches.length >= 2, 'blog-post.html must contain FAQ details blocks');
    for (const d of detailsMatches) {
      assert.ok(!d[0].includes('text-white/90'), 'FAQ answer boxes must not use low-contrast text-white/90');
    }
  });

  test('navigator.js indexes all 42 unique HTML pages', () => {
    const navSrc = fs.readFileSync(path.join(frontendDir, 'src/js/navigator.js'), 'utf8');
    const listedFiles = [...navSrc.matchAll(/filename:\s*'([^']+\.html)'/g)].map((m) => m[1]);
    const uniqueListed = new Set(listedFiles);

    assert.strictEqual(uniqueListed.size, 42, 'navigator.js must list 42 unique HTML filenames');
    for (const file of allHtmlFiles) {
      assert.ok(uniqueListed.has(file), `navigator.js must include ${file}`);
    }
  });
});
