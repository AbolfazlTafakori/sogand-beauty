import { test, describe, beforeEach } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { DEFAULT_SITE_CONFIG, SiteConfigStore } from '../../src/js/site-config.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const frontendDir = path.resolve(__dirname, '../..');

function hasPath(obj, dotPath) {
  return dotPath.split('.').reduce((acc, part) => (acc && acc[part] !== undefined ? acc[part] : undefined), obj) !== undefined;
}

describe('SiteConfigStore & CMS Hydration Integrity Suite', () => {
  beforeEach(() => {
    SiteConfigStore.reset();
  });

  test('DEFAULT_SITE_CONFIG defines all required top-level CMS sections', () => {
    const requiredSections = [
      'brand',
      'primaryFooterBranchId',
      'branches',
      'home',
      'policies',
      'faqs',
      'bridal',
      'careers',
      'academy',
      'blogPosts',
      'galleryItems',
      'reviews'
    ];
    for (const key of requiredSections) {
      assert.ok(DEFAULT_SITE_CONFIG[key] !== undefined, `Missing CMS section: ${key}`);
    }
    assert.strictEqual(DEFAULT_SITE_CONFIG.branches.length >= 2, true);
    assert.ok(DEFAULT_SITE_CONFIG.faqs.serviceDetail.length > 0);
    assert.ok(DEFAULT_SITE_CONFIG.faqs.shopHomecare.length > 0);
    assert.ok(DEFAULT_SITE_CONFIG.faqs.blogPost.length > 0);
  });

  test('SiteConfigStore.save deep-merges partial updates without clobbering siblings', () => {
    const updated = SiteConfigStore.save({
      brand: { siteName: 'آکادمی سوگند VIP' }
    });
    assert.strictEqual(updated.brand.siteName, 'آکادمی سوگند VIP');
    assert.strictEqual(updated.brand.siteSubtitle, DEFAULT_SITE_CONFIG.brand.siteSubtitle);
    assert.strictEqual(updated.brand.certificateBadge, DEFAULT_SITE_CONFIG.brand.certificateBadge);

    const restored = SiteConfigStore.reset();
    assert.strictEqual(restored.brand.siteName, DEFAULT_SITE_CONFIG.brand.siteName);
  });

  test('SiteConfigStore review workflow defaults new entries to pending, sanitizes XSS, and moderates status', () => {
    const afterAdd = SiteConfigStore.addReview({
      id: 'rev-test-99',
      name: '<script>alert(1)</script>سارا',
      text: 'خدمت بسیار عالی بود',
      rating: 5
    });
    const created = afterAdd.reviews.find((r) => r.id === 'rev-test-99');
    assert.ok(created, 'Review should be appended');
    assert.strictEqual(created.status, 'pending');
    assert.ok(!created.name.includes('<script>'), 'XSS tag must be escaped');

    const afterApprove = SiteConfigStore.updateReviewStatus('rev-test-99', 'approved');
    const approved = afterApprove.reviews.find((r) => r.id === 'rev-test-99');
    assert.strictEqual(approved.status, 'approved');
  });

  test('Blog, Gallery, and Course CRUD helpers mutate SiteConfigStore reliably', () => {
    const withPost = SiteConfigStore.upsertBlogPost({
      id: 'post-unit-1',
      title: 'تست پروتئین مو',
      category: 'مراقبت مو'
    });
    assert.ok(withPost.blogPosts.some((p) => p.id === 'post-unit-1'));

    const afterDeletePost = SiteConfigStore.deleteBlogPost('post-unit-1');
    assert.ok(!afterDeletePost.blogPosts.some((p) => p.id === 'post-unit-1'));

    const withGallery = SiteConfigStore.upsertGalleryItem({
      id: 999,
      title: 'نمونه تست',
      category: 'keratin'
    });
    assert.ok(withGallery.galleryItems.some((g) => g.id === 999));

    const afterDeleteGallery = SiteConfigStore.deleteGalleryItem(999);
    assert.ok(!afterDeleteGallery.galleryItems.some((g) => g.id === 999));
  });

  test('Public HTML data-cms-key attributes map to valid paths in DEFAULT_SITE_CONFIG', () => {
    const pagesToCheck = ['index.html', 'bridal-packages.html', 'contact.html', 'courses.html'];
    let totalKeysChecked = 0;

    for (const file of pagesToCheck) {
      const html = fs.readFileSync(path.join(frontendDir, file), 'utf8');
      const matches = [...html.matchAll(/data-cms-key="([^"]+)"/g)];
      assert.ok(matches.length > 0, `${file} should declare data-cms-key attributes`);
      for (const m of matches) {
        totalKeysChecked++;
        const keyPath = m[1];
        assert.ok(
          hasPath(DEFAULT_SITE_CONFIG, keyPath),
          `Invalid CMS key path "${keyPath}" referenced in ${file}`
        );
      }
    }

    assert.ok(totalKeysChecked >= 15, 'Should verify comprehensive CMS key coverage across key pages');
  });
});
