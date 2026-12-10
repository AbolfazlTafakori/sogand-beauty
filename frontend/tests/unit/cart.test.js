import { test, describe, beforeEach } from 'node:test';
import assert from 'node:assert/strict';
import { CartStore } from '../../src/js/main.js';

describe('Cart Store Logic Suite', () => {
  beforeEach(() => {
    // Reset to initial test items
    CartStore.saveItems([
      { id: 'item-1', title: 'شامپو کراتین', price: 500000, quantity: 2 },
      { id: 'item-2', title: 'ماسک مو آرگان', price: 800000, quantity: 1 }
    ]);
  });

  test('Calculation: Total price is calculated accurately', () => {
    // 2 * 500,000 + 1 * 800,000 = 1,800,000
    assert.strictEqual(CartStore.getTotalPrice(), 1800000);
  });

  test('Mutation: Adding an existing item increments its quantity', () => {
    CartStore.addItem({ id: 'item-1', title: 'شامپو کراتین', price: 500000, quantity: 1 });
    const items = CartStore.getItems();
    const item1 = items.find(i => i.id === 'item-1');
    assert.strictEqual(item1.quantity, 3);
    assert.strictEqual(CartStore.getTotalPrice(), 2300000);
  });

  test('Mutation: Adding a new unique item appends to cart list', () => {
    CartStore.addItem({ id: 'item-3', title: 'روغن خاویار', price: 1200000, quantity: 1 });
    const items = CartStore.getItems();
    assert.strictEqual(items.length, 3);
    assert.strictEqual(CartStore.getTotalPrice(), 3000000);
  });

  test('Mutation: Incrementing quantity via updateQuantity', () => {
    CartStore.updateQuantity('item-2', 2);
    const item2 = CartStore.getItems().find(i => i.id === 'item-2');
    assert.strictEqual(item2.quantity, 3);
    assert.strictEqual(CartStore.getTotalPrice(), 3400000);
  });

  test('Boundary: Decreasing quantity to 0 removes the item from cart', () => {
    CartStore.updateQuantity('item-2', -1);
    const items = CartStore.getItems();
    assert.strictEqual(items.find(i => i.id === 'item-2'), undefined);
    assert.strictEqual(items.length, 1);
    assert.strictEqual(CartStore.getTotalPrice(), 1000000);
  });

  test('Mutation: Explicit removal of item', () => {
    CartStore.removeItem('item-1');
    const items = CartStore.getItems();
    assert.strictEqual(items.length, 1);
    assert.strictEqual(items[0].id, 'item-2');
    assert.strictEqual(CartStore.getTotalPrice(), 800000);
  });
});
