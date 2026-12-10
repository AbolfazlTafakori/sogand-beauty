import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { CartStore } from '../../src/js/main.js';
import {
  DEFAULT_SHARED_DB,
  computeArtistNetCommission,
  computeCommissionSummary
} from '../../src/js/admin-core.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const frontendDir = path.resolve(__dirname, '../..');

describe('Financial & E-Commerce Calculation Integrity Suite', () => {
  test('Artist commissions obey exact net formula: round(gross * rate/100) - materials', () => {
    const artists = DEFAULT_SHARED_DB.commissions;
    assert.strictEqual(artists.length, 4);

    // Negar Radfar: 76,800,000 * 40% - 2,400,000 = 28,320,000
    assert.strictEqual(computeArtistNetCommission(artists[0]), 28320000);
    // Mahsa Tehrani: 45,000,000 * 40% - 1,200,000 = 16,800,000
    assert.strictEqual(computeArtistNetCommission(artists[1]), 16800000);
    // Aida Moghaddam (fixed discrepancy): 57,600,000 * 35% - 3,100,000 = 17,060,000
    assert.strictEqual(computeArtistNetCommission(artists[2]), 17060000);
    // Niloufar Rostami: 20,000,000 * 30% - 1,000,000 = 5,000,000
    assert.strictEqual(computeArtistNetCommission(artists[3]), 5000000);

    const summary = computeCommissionSummary(artists);
    assert.strictEqual(summary.totalGross, 199400000);
    assert.strictEqual(summary.totalNet, 67180000);
    assert.strictEqual(summary.paidCommission, 45120000);
    assert.strictEqual(summary.pendingCommission, 22060000);
    assert.strictEqual(summary.pendingCount, 2);
  });

  test('staff-commission.html contains zero hardcoded stale figures and reads single source of truth', () => {
    const html = fs.readFileSync(path.join(frontendDir, 'staff-commission.html'), 'utf8');
    const staleNumbers = ['۷,۴۰۰,۰۰۰', '۱۲,۴۰۰,۰۰۰', '۱۸۴,۰۰۰,۰۰۰', '۷۳,۶۰۰,۰۰۰', '۱۱۰,۴۰۰,۰۰۰'];
    for (const stale of staleNumbers) {
      assert.ok(!html.includes(stale), `Found stale financial figure "${stale}" in staff-commission.html`);
    }
    assert.ok(html.includes('۱۹۹,۴۰۰,۰۰۰'), 'Initial SSR Gross KPI must reflect exact 199,400,000');
    assert.ok(html.includes('۲۲,۰۶۰,۰۰۰'), 'Initial SSR Pending KPI must reflect exact 22,060,000');
  });

  test('admin-orders.html filter tab counters sum cleanly and use dynamic syncAllOrderFilterCounts', () => {
    const html = fs.readFileSync(path.join(frontendDir, 'admin-orders.html'), 'utf8');
    assert.ok(html.includes('syncAllOrderFilterCounts'), 'admin-orders.html must dynamically compute filter counts');

    const match = html.match(/(?:let|const)\s+ALL_ORDERS\s*=\s*(\[[\s\S]*?\]);/);
    assert.ok(match, 'ALL_ORDERS seed array must exist in admin-orders.html');

    const seedBlock = match[1];
    // Count occurrences of orderStatus values in static ALL_ORDERS seed array + verify filter math
    const pendingMatches = (seedBlock.match(/orderStatus:\s*'pending'/g) || []).length;
    const shippedMatches = (seedBlock.match(/orderStatus:\s*'shipped'/g) || []).length;
    const deliveredMatches = (seedBlock.match(/orderStatus:\s*'delivered'/g) || []).length;
    const returnedMatches = (seedBlock.match(/orderStatus:\s*'returned'/g) || []).length;
    assert.strictEqual(
      pendingMatches + shippedMatches + deliveredMatches + returnedMatches,
      42,
      'Order status counts must sum to exact 42 total orders (6 + 28 + 5 + 3)'
    );
    assert.strictEqual(deliveredMatches, 5);
  });

  test('CartStore.calculateCheckoutBreakdown computes coupons, min thresholds, and 65k Blossom points accurately', () => {
    const sampleItems = [
      { id: 'p1', title: 'Olaplex', price: 2000000, oldPrice: 2400000, quantity: 1 },
      { id: 'p2', title: 'Serum', price: 500000, oldPrice: 500000, quantity: 1 }
    ];

    // No coupon, no points
    const base = CartStore.calculateCheckoutBreakdown({ items: sampleItems, couponCode: '', usePoints: false });
    assert.strictEqual(base.subtotal, 2500000);
    assert.strictEqual(base.campaignDiscount, 400000);
    assert.strictEqual(base.finalPayable, 2500000);

    // Valid coupon AUTUMN1403 (15% off, min 2,000,000) + Blossom points (65,000)
    const withAll = CartStore.calculateCheckoutBreakdown({
      items: sampleItems,
      couponCode: 'AUTUMN1403',
      usePoints: true,
      promoList: DEFAULT_SHARED_DB.promoCodes
    });
    assert.strictEqual(withAll.couponValid, true);
    assert.strictEqual(withAll.couponPercent, 15);
    assert.strictEqual(withAll.couponDiscount, 375000); // 15% of 2,500,000
    assert.strictEqual(withAll.pointsDiscount, 65000);
    assert.strictEqual(withAll.finalPayable, 2060000); // 2,500,000 - 375,000 - 65,000

    // Minimum threshold check for VIPBRIDE (min 5,000,000)
    const tooSmall = CartStore.calculateCheckoutBreakdown({
      items: sampleItems,
      couponCode: 'VIPBRIDE',
      usePoints: false,
      promoList: DEFAULT_SHARED_DB.promoCodes
    });
    assert.strictEqual(tooSmall.couponValid, false);
    assert.strictEqual(tooSmall.couponDiscount, 0);
    assert.ok(tooSmall.couponError.length > 0);
  });
});
