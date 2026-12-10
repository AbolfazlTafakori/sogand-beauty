import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

describe('Shop & Dashboard Wishlist Integration Suite', () => {
  const frontendDir = path.resolve(fileURLToPath(new URL('../../', import.meta.url)));
  const shopPath = path.join(frontendDir, 'shop.html');
  const dashboardPath = path.join(frontendDir, 'user-dashboard.html');
  const shopContent = fs.readFileSync(shopPath, 'utf-8');
  const dashboardContent = fs.readFileSync(dashboardPath, 'utf-8');

  test('Shop Structure: All 8 product cards have wishlist heart buttons with mandatory attributes', () => {
    const btnMatches = shopContent.match(/<button[^>]*data-wishlist-btn[^>]*>/g) || [];
    assert.strictEqual(btnMatches.length, 8, 'There must be exactly 8 wishlist buttons in shop.html');

    for (let i = 1; i <= 8; i++) {
      assert.ok(shopContent.includes(`data-product-id="${i}"`), `Card ${i} must have data-product-id="${i}"`);
      assert.ok(shopContent.includes(`data-wishlist-btn`), `Card ${i} must have data-wishlist-btn attribute`);
    }
  });

  test('Shop Styling & SVG: Wishlist buttons contain required styling and heart SVG markup', () => {
    assert.ok(shopContent.includes('w-9 h-9 rounded-full bg-white/90'), 'Button must include default circle styling classes');
    assert.ok(shopContent.includes('hover:text-[#d23284]'), 'Button must include pink hover color');
    assert.ok(shopContent.includes('d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"'), 'Button must contain heart path SVG');
  });

  test('Shop Logic & Structured Catalog: JavaScript includes SOGAND_PRODUCTS_CATALOG and stores full objects', () => {
    assert.ok(shopContent.includes('sogand_wishlist_items'), 'Script must use sogand_wishlist_items in localStorage');
    assert.ok(shopContent.includes('SOGAND_PRODUCTS_CATALOG'), 'Script must include master catalog data map');
    assert.ok(shopContent.includes('function getWishlistItems'), 'Script must define getWishlistItems');
    assert.ok(shopContent.includes('function saveWishlistItems'), 'Script must define saveWishlistItems');
    assert.ok(shopContent.includes('function updateWishlistButtonUI'), 'Script must define updateWishlistButtonUI');
    assert.ok(shopContent.includes('function syncWishlistUI'), 'Script must define syncWishlistUI');
  });

  test('Shop Event Delegation & Persian Toast: Handles clicks via delegation and produces Persian toasts', () => {
    assert.ok(shopContent.includes("e.target.closest('[data-wishlist-btn]')"), 'Must use delegated click listener for wishlist buttons');
    assert.ok(shopContent.includes('به لیست علاقه‌مندی‌های شما اضافه شد'), 'Must show added toast in Persian');
    assert.ok(shopContent.includes('از لیست علاقه‌مندی‌ها حذف شد'), 'Must show removed toast in Persian');
  });

  test('Dashboard Structure: Contains dedicated Wishlist section, empty state, grid and sidebar counter', () => {
    assert.ok(dashboardContent.includes('id="wishlist"'), 'Dashboard must contain #wishlist section');
    assert.ok(dashboardContent.includes('id="wishlistEmptyState"'), 'Dashboard must contain #wishlistEmptyState');
    assert.ok(dashboardContent.includes('id="wishlistGrid"'), 'Dashboard must contain #wishlistGrid');
    assert.ok(dashboardContent.includes('id="wishlistSidebarCount"'), 'Dashboard sidebar must contain #wishlistSidebarCount');
    assert.ok(dashboardContent.includes('id="wishlistCountBadge"'), 'Dashboard header must contain #wishlistCountBadge');
  });

  test('Dashboard Engine: Contains rendering, removal, add-to-cart and cross-tab storage sync', () => {
    assert.ok(dashboardContent.includes('function renderWishlistDashboard'), 'Dashboard must define renderWishlistDashboard');
    assert.ok(dashboardContent.includes('function removeFromWishlist'), 'Dashboard must define removeFromWishlist');
    assert.ok(dashboardContent.includes('function addWishlistItemToCart'), 'Dashboard must define addWishlistItemToCart');
    assert.ok(dashboardContent.includes("window.addEventListener('storage'"), 'Dashboard must listen for storage sync events');
  });
});
