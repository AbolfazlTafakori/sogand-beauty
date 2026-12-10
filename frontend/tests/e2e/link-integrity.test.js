import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const frontendDir = path.resolve(fileURLToPath(new URL('../../', import.meta.url)));

describe('Link & Route Integrity Across All 42 Screens', () => {
  const htmlFiles = fs.readdirSync(frontendDir).filter(f => f.endsWith('.html'));

  test('Page Count: Must have all 42 core production pages', () => {
    assert.strictEqual(htmlFiles.length, 42, `Expected 42 pages, found ${htmlFiles.length}`);
  });

  htmlFiles.forEach(file => {
    test(`Link Check: ${file} contains zero broken internal links`, () => {
      const content = fs.readFileSync(path.join(frontendDir, file), 'utf-8');
      
      // Regex to capture href attributes
      const hrefMatches = content.matchAll(/href=["']([^"']+)["']/g);
      const brokenLinks = [];

      for (const match of hrefMatches) {
        let href = match[1].trim();

        // Skip anchor only (#), tel, mailto, javascript, external https://
        if (
          href === '#' ||
          href.startsWith('#') ||
          href.startsWith('tel:') ||
          href.startsWith('mailto:') ||
          href.startsWith('javascript:') ||
          href.startsWith('http://') ||
          href.startsWith('https://')
        ) {
          continue;
        }

        // Clean query params or anchors
        const cleanTarget = href.split('?')[0].split('#')[0];
        if (!cleanTarget) continue;

        // Check if target file exists
        const targetPath = path.resolve(frontendDir, cleanTarget);
        if (!fs.existsSync(targetPath)) {
          brokenLinks.push(href);
        }
      }

      assert.strictEqual(
        brokenLinks.length, 
        0, 
        `Broken internal links found in ${file}: ${brokenLinks.join(', ')}`
      );
    });
  });
});
