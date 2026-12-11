/**
 * Sogand Luxury Beauty Salon & Academy (Gloss Dream)
 * Enterprise Production Client Engine
 * Version: 3.0.0
 */

import { SiteConfigStore, DEFAULT_SITE_CONFIG, hydrateSiteContent } from './site-config.js';
import { AdminCore, SogandDB, ROLE_PRESETS, computeArtistNetCommission, computeCommissionSummary } from './admin-core.js';
import { SogandAPI } from './api-client.js';

// 1. UTILITIES & SECURITY HELPERS
export const Security = {
  sanitizeHTML(str) {
    if (!str) return '';
    if (typeof document !== 'undefined') {
      const temp = document.createElement('div');
      temp.textContent = str;
      return temp.innerHTML;
    }
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#039;');
  },
  validateIranianMobile(phone) {
    const normalized = this.toLatinDigits(String(phone || ''))
      .replace(/[\s\-()]+/g, '')
      .replace(/^(\+98|0098)/, '0');
    return /^09\d{9}$/.test(normalized);
  },
  formatToman(amount) {
    if (amount === '' || amount === null || amount === undefined || isNaN(amount)) return '۰';
    return Number(amount).toLocaleString('fa-IR') + ' تومان';
  },
  toPersianDigits(n) {
    const farsiDigits = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
    return String(n).replace(/[0-9]/g, (w) => farsiDigits[+w]);
  },
  toLatinDigits(str) {
    return String(str || '')
      .replace(/[۰-۹]/g, (d) => String('۰۱۲۳۴۵۶۷۸۹'.indexOf(d)))
      .replace(/[٠-٩]/g, (d) => String('٠١٢٣٤٥٦٧٨٩'.indexOf(d)));
  },
  parsePriceNumber(str) {
    const clean = this.toLatinDigits(String(str || '0')).replace(/[^0-9]/g, '');
    return parseInt(clean, 10) || 0;
  }
};

if (typeof window !== 'undefined') {
  window.Security = Security;
}

// 2. REACTIVE CART STORE (LOCALSTORAGE & MEMORY BACKED)
export const CartStore = {
  STORAGE_KEY: 'sogand_cart_items',
  COUPON_KEY: 'sogand_cart_coupon',
  POINTS_KEY: 'sogand_cart_use_points',
  _memoryItems: null,
  _memoryCoupon: '',
  _memoryUsePoints: true,
  _defaultItems: [
    {
      id: 'olaplex-no3',
      sku: 'OLX-N3-100',
      title: 'کرم پرفکتور ترمیم پیوندهای مو اولاپلکس No.3',
      category: 'محصولات هوم‌کر مو',
      price: 1380000,
      oldPrice: 1650000,
      meta: 'حجم: ۱۰۰ میلی‌لیتر • بچ کد USA',
      quantity: 1,
      image: 'https://lh3.googleusercontent.com/aida-public/AB6AXuDbSJXOCBG-PdqiNMuanBzwuwMJlXqrPNS5jUHrHyQF7oHwe_Du4Ujf0gMRUEiybt76FYtYoin4qyByl1gyFyYXfvBP956j3j3q-wbQKhrlE27lrT1PTP9AZFOevDPFeMjBv85jOufI--RrQifJn_bfAigDJhJR9K21_CzENGzpzbLl-HzDst4c2wRgvUTrinW7o4xtEnWBFV6nB4XN-WqRqKFTW5TjWRhxLJYjYJx4b8gy2b9zf3rXXw'
    },
    {
      id: 'keratin-gold-service',
      sku: 'SRV-101',
      title: 'بیعانه نوبت کراتین ابریشمی و بوتاکس درمانی مو',
      category: 'خدمات سالن VIP',
      price: 500000,
      oldPrice: 850000,
      meta: 'شعبه فرشته • مستر نگار رادفر',
      quantity: 1,
      image: 'https://lh3.googleusercontent.com/aida-public/AB6AXuDasc7ty5OMmuvLS33h5JYhPeBCeMBYVBpN8hgQzyLy3O6cSmWSWSMyQ96X1SooYSAa9jTmL1JlDHe785_mFB454bNf0-FEqsoH3V72qqmS_NacOEZAHpOixSeoIoslHHVfCiwpMnq8tbU8wL4otRVUaisc7KUlkJX9-gPusLvYM47Ufcx7uqdp1nOdni_FO-Oykbxk--0UoyqHcE2pXIXCyfWv8q3rM0LYziu31FVyuuArPw1CYMWJzg'
    }
  ],
  getItems() {
    try {
      if (typeof localStorage === 'undefined') {
        return this._memoryItems ? [...this._memoryItems] : [...this._defaultItems];
      }
      const data = localStorage.getItem(this.STORAGE_KEY);
      if (data === null) return [...this._defaultItems];
      const parsed = JSON.parse(data);
      return Array.isArray(parsed) ? parsed : [...this._defaultItems];
    } catch {
      return this._memoryItems ? [...this._memoryItems] : [...this._defaultItems];
    }
  },
  saveItems(items) {
    this._memoryItems = [...items];
    try {
      if (typeof localStorage !== 'undefined') {
        localStorage.setItem(this.STORAGE_KEY, JSON.stringify(items));
      }
      this.updateBadges();
      if (typeof window !== 'undefined' && window.dispatchEvent) {
        window.dispatchEvent(new CustomEvent('sogand_cart_updated', { detail: items }));
      }
    } catch (e) {
      console.error('Failed to save cart:', e);
    }
  },
  addItem(item) {
    const items = this.getItems();
    const existing = items.find((i) => i.id === item.id);
    if (existing) {
      existing.quantity += item.quantity || 1;
    } else {
      items.push({ ...item, quantity: item.quantity || 1 });
    }
    this.saveItems(items);
    if (typeof window !== 'undefined' && window.showToast && !item.silent) {
      window.showToast(`«${item.title}» به سبد خرید افزوده شد ✨`, 'success');
    }
  },
  removeItem(id) {
    const items = this.getItems().filter((i) => i.id !== id);
    this.saveItems(items);
    if (typeof window !== 'undefined' && window.showToast) {
      window.showToast('مورد از سبد خرید حذف شد', 'info');
    }
  },
  updateQuantity(id, delta) {
    const items = this.getItems();
    const item = items.find((i) => i.id === id);
    if (item) {
      item.quantity += delta;
      if (item.quantity <= 0) {
        return this.removeItem(id);
      }
      this.saveItems(items);
    }
  },
  clearCart() {
    this.saveItems([]);
  },
  getTotalPrice() {
    return this.getItems().reduce((sum, item) => sum + item.price * item.quantity, 0);
  },
  getAppliedCoupon() {
    try {
      if (typeof localStorage === 'undefined') return this._memoryCoupon || '';
      return localStorage.getItem(this.COUPON_KEY) ?? 'GLOSS-GIRL';
    } catch {
      return this._memoryCoupon || '';
    }
  },
  setAppliedCoupon(code) {
    this._memoryCoupon = String(code || '').trim().toUpperCase();
    try {
      if (typeof localStorage !== 'undefined') {
        localStorage.setItem(this.COUPON_KEY, this._memoryCoupon);
      }
    } catch { /* ignore */ }
  },
  isPointsRedeemed() {
    try {
      if (typeof localStorage === 'undefined') return this._memoryUsePoints;
      const val = localStorage.getItem(this.POINTS_KEY);
      return val === null ? true : val === 'true';
    } catch {
      return this._memoryUsePoints;
    }
  },
  setPointsRedeemed(usePoints) {
    this._memoryUsePoints = Boolean(usePoints);
    try {
      if (typeof localStorage !== 'undefined') {
        localStorage.setItem(this.POINTS_KEY, String(Boolean(usePoints)));
      }
    } catch { /* ignore */ }
  },
  calculateCheckoutBreakdown({ items, couponCode, usePoints, promoList, availablePointsDiscount = 65000 } = {}) {
    const activeItems = items || this.getItems();
    const subtotal = activeItems.reduce((sum, i) => sum + (Number(i.price) || 0) * (Number(i.quantity) || 1), 0);
    const oldSubtotal = activeItems.reduce((sum, i) => sum + (Number(i.oldPrice || i.price) || 0) * (Number(i.quantity) || 1), 0);
    const campaignDiscount = Math.max(0, oldSubtotal - subtotal);

    const promos = promoList || (SogandDB ? SogandDB.get().promoCodes : []);
    const normalizedCode = String(couponCode !== undefined ? couponCode : this.getAppliedCoupon()).trim().toUpperCase();
    const matchedPromo = promos.find((p) => p.active !== false && String(p.code).toUpperCase() === normalizedCode);

    let couponDiscount = 0;
    let couponPercent = 0;
    let couponValid = false;
    let couponError = '';

    if (normalizedCode) {
      if (!matchedPromo) {
        couponError = 'کد تخفیف واردشده معتبر نیست یا منقضی شده است.';
      } else if (subtotal < (matchedPromo.minInvoice || 0)) {
        couponError = `حداقل مبلغ سبد برای این کد ${Security.formatToman(matchedPromo.minInvoice)} است.`;
      } else {
        couponValid = true;
        couponPercent = Number(matchedPromo.discount) || 0;
        couponDiscount = Math.round(subtotal * (couponPercent / 100));
      }
    }

    const redeemPoints = usePoints !== undefined ? Boolean(usePoints) : this.isPointsRedeemed();
    const afterCoupon = Math.max(0, subtotal - couponDiscount);
    const pointsDiscount = redeemPoints && subtotal > 0 ? Math.min(availablePointsDiscount, afterCoupon) : 0;
    const finalPayable = Math.max(0, afterCoupon - pointsDiscount);

    return {
      subtotal,
      oldSubtotal,
      campaignDiscount,
      couponCode: normalizedCode,
      couponValid,
      couponError,
      couponPercent,
      couponDiscount,
      pointsRedeemed: redeemPoints,
      pointsDiscount,
      finalPayable
    };
  },
  updateBadges() {
    if (typeof document === 'undefined') return;
    const items = this.getItems();
    const totalCount = items.reduce((sum, i) => sum + (Number(i.quantity) || 0), 0);
    const badges = document.querySelectorAll('.header-cart-badge, a[href="cart.html"] span.bg-primary, button[aria-label="Cart"] span.bg-primary');
    badges.forEach((b) => {
      b.textContent = Security.toPersianDigits(totalCount);
      b.style.display = totalCount > 0 ? 'flex' : 'none';
    });
  }
};

// 3. TOAST NOTIFICATION SYSTEM
export function showToast(message, type = 'success') {
  if (typeof document === 'undefined') return;

  const existing = document.querySelectorAll('.sogand-toast-banner');
  existing.forEach((t) => t.remove());

  const toast = document.createElement('div');
  toast.setAttribute('role', 'status');
  toast.setAttribute('aria-live', 'polite');
  toast.className = `sogand-toast-banner fixed top-24 left-1/2 -translate-x-1/2 z-[9999999] px-5 sm:px-6 py-3 rounded-full shadow-[0_12px_36px_rgba(210,50,132,0.3)] flex items-center gap-2.5 backdrop-blur-2xl border font-bold text-xs sm:text-sm transition-all duration-300 transform -translate-y-4 opacity-0 pointer-events-auto max-w-[92vw] ${
    type === 'success'
      ? 'bg-white/95 text-[#28161d] border-[#d23284]/50'
      : type === 'error'
      ? 'bg-rose-50 text-rose-900 border-rose-300'
      : 'bg-indigo-50 text-indigo-900 border-indigo-200'
  }`;

  const icon = type === 'success' ? '🌸' : type === 'error' ? '⚠️' : 'ℹ️';
  toast.innerHTML = `
    <span class="text-base shrink-0">${icon}</span>
    <span class="leading-snug">${Security.sanitizeHTML(message)}</span>
  `;

  document.body.appendChild(toast);
  requestAnimationFrame(() => {
    toast.classList.remove('-translate-y-4', 'opacity-0');
    toast.classList.add('translate-y-0', 'opacity-100');
  });

  setTimeout(() => {
    toast.classList.remove('translate-y-0', 'opacity-100');
    toast.classList.add('-translate-y-4', 'opacity-0');
    setTimeout(() => toast.remove(), 300);
  }, 3400);
}

// 4. ACCESSIBLE GLOSS DREAM CONFIRMATION MODAL (REPLACES BROWSER confirm() / alert())
export function showConfirmModal({
  title = 'تایید عملیات',
  message = 'آیا از انجام این عملیات مطمئن هستید؟',
  confirmText = 'بله، تایید می‌کنم',
  cancelText = 'انصراف',
  variant = 'danger'
} = {}) {
  if (typeof document === 'undefined') return Promise.resolve(true);

  return new Promise((resolve) => {
    const existing = document.getElementById('sogandConfirmDialogOverlay');
    if (existing) existing.remove();

    const prevFocused = document.activeElement;
    const isDanger = variant === 'danger';
    const overlay = document.createElement('div');
    overlay.id = 'sogandConfirmDialogOverlay';
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.setAttribute('aria-labelledby', 'sogandConfirmTitle');
    overlay.setAttribute('dir', 'rtl');
    overlay.className = 'fixed inset-0 z-[999999] bg-slate-900/55 backdrop-blur-xs flex items-end sm:items-center justify-center p-0 sm:p-4 transition-opacity duration-200';

    overlay.innerHTML = `
      <div class="bg-white rounded-t-3xl sm:rounded-2xl border border-[#debec8] shadow-2xl w-full sm:max-w-md p-6 text-right space-y-5 max-h-[90vh] overflow-y-auto">
        <div class="flex items-start gap-3">
          <div class="w-11 h-11 rounded-2xl shrink-0 flex items-center justify-center ${
            isDanger ? 'bg-rose-50 text-[#ba1a1a] border border-rose-200' : 'bg-[#ffe8ee] text-[#b10e6b] border border-[#f5c2da]'
          }">
            <span class="material-symbols-outlined text-[24px]">${isDanger ? 'warning' : 'help'}</span>
          </div>
          <div class="space-y-1 flex-1">
            <h3 id="sogandConfirmTitle" class="text-base font-extrabold text-[#28161d]">${Security.sanitizeHTML(title)}</h3>
            <p class="text-xs sm:text-sm text-[#574048] leading-relaxed">${Security.sanitizeHTML(message)}</p>
          </div>
        </div>
        <div class="flex items-center justify-end gap-2.5 pt-3 border-t border-slate-100">
          ${cancelText ? `<button type="button" id="sogandConfirmCancelBtn" class="px-4 h-11 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-xs font-bold text-[#574048] transition-colors cursor-pointer">${Security.sanitizeHTML(cancelText)}</button>` : ''}
          <button type="button" id="sogandConfirmOkBtn" class="px-5 h-11 rounded-xl text-xs font-bold text-white shadow-sm transition-all cursor-pointer ${
            isDanger ? 'bg-[#ba1a1a] hover:bg-rose-800' : 'bg-[#d23284] hover:bg-[#b10e6b]'
          }">${Security.sanitizeHTML(confirmText)}</button>
        </div>
      </div>
    `;

    document.body.appendChild(overlay);
    const okBtn = overlay.querySelector('#sogandConfirmOkBtn');
    const cancelBtn = overlay.querySelector('#sogandConfirmCancelBtn');

    function cleanup(result) {
      document.removeEventListener('keydown', onKeyDown);
      overlay.remove();
      if (prevFocused && typeof prevFocused.focus === 'function') {
        prevFocused.focus();
      }
      resolve(result);
    }

    function onKeyDown(e) {
      if (e.key === 'Escape') {
        e.preventDefault();
        cleanup(false);
      }
    }

    document.addEventListener('keydown', onKeyDown);
    overlay.addEventListener('click', (e) => {
      if (e.target === overlay) cleanup(false);
    });
    okBtn?.addEventListener('click', () => cleanup(true));
    cancelBtn?.addEventListener('click', () => cleanup(false));

    requestAnimationFrame(() => (cancelBtn || okBtn)?.focus());
  });
}

if (typeof window !== 'undefined') {
  window.CartStore = CartStore;
  window.showToast = showToast;
  window.showConfirmModal = showConfirmModal;
  window.SiteConfigStore = SiteConfigStore;
  window.DEFAULT_SITE_CONFIG = DEFAULT_SITE_CONFIG;
  window.hydrateSiteContent = hydrateSiteContent;
  window.AdminCore = AdminCore;
  window.SogandDB = SogandDB;
  window.ROLE_PRESETS = ROLE_PRESETS;
  window.computeArtistNetCommission = computeArtistNetCommission;
  window.computeCommissionSummary = computeCommissionSummary;
  window.SogandAPI = SogandAPI;
}

// 4.5 CENTRALIZED AUTH SESSION — login state, route guards, real logout
const USER_SESSION_KEY = 'sogand_user_session';
const CUSTOMER_PROTECTED_PAGES = ['user-dashboard.html'];

export const AuthSession = {
  getUserToken() { return SogandAPI.getStoredToken('user'); },
  getAdminToken() { return SogandAPI.getStoredToken('admin'); },
  isCustomerLoggedIn() { return Boolean(this.getUserToken()); },
  isAdminLoggedIn() { return Boolean(this.getAdminToken()); },

  // Real logout: wipe the stored credential + cached session, then leave the page.
  logoutCustomer(redirectTo = 'auth.html') {
    SogandAPI.setUserToken('');
    try {
      if (typeof localStorage !== 'undefined') localStorage.removeItem(USER_SESSION_KEY);
    } catch { /* ignore */ }
    if (typeof window !== 'undefined') window.location.replace(redirectTo || 'auth.html');
  },

  logoutAdmin(redirectTo = 'admin-login.html') {
    AdminCore.clearSession();
    if (typeof window !== 'undefined') window.location.replace(redirectTo || 'admin-login.html');
  }
};

if (typeof window !== 'undefined') {
  window.AuthSession = AuthSession;
}

function currentFileName() {
  if (typeof window === 'undefined') return '';
  return (window.location.pathname.split('/').pop() || 'index.html').toLowerCase();
}

// A page carries the admin operations shell when its sidebar links to the reception desk.
function isAdminShellPage() {
  return typeof document !== 'undefined' && Boolean(document.querySelector('aside a[href="admin-reception.html"]'));
}

// Route guard. Returns true when it redirected (caller must stop initializing).
// Only enforced on a real server origin, so offline/file:// demo browsing still works.
function enforceAuthGuard() {
  if (typeof document === 'undefined' || !SogandAPI.isHttpEnvironment()) return false;
  const file = currentFileName();

  if (isAdminShellPage() && file !== 'admin-login.html' && !AuthSession.getAdminToken()) {
    window.location.replace('admin-login.html');
    return true;
  }

  if (CUSTOMER_PROTECTED_PAGES.includes(file) && !AuthSession.getUserToken()) {
    window.location.replace('auth.html');
    return true;
  }

  return false;
}

// Turn the "خروج" anchors (which were plain links that never cleared the token)
// into genuine logout actions scoped to the page type.
function setupLogoutControls() {
  if (typeof document === 'undefined') return;
  const adminPage = isAdminShellPage();
  document.querySelectorAll('a').forEach((a) => {
    const icon = a.querySelector('.material-symbols-outlined');
    const isLogout = Boolean(icon) && (icon.textContent || '').trim() === 'logout';
    if (!isLogout || a.dataset.logoutBound) return;
    a.dataset.logoutBound = '1';
    a.addEventListener('click', (e) => {
      e.preventDefault();
      const href = a.getAttribute('href') || '';
      if (adminPage) AuthSession.logoutAdmin(href || 'admin-login.html');
      else AuthSession.logoutCustomer(href || 'auth.html');
    });
  });
}

// Not-logged-in visitors who tap "account" should land on the login page,
// not an empty dashboard. Leaves the admin shell's own nav untouched.
function reflectAccountLinks() {
  if (typeof document === 'undefined' || !SogandAPI.isHttpEnvironment()) return;
  if (AuthSession.getUserToken()) return;
  document.querySelectorAll('a[href="user-dashboard.html"]').forEach((a) => {
    if (a.closest('aside')) return;
    a.setAttribute('href', 'auth.html');
  });
}

// 5. MAIN DOM READY HOOKS
export function initApp() {
  if (enforceAuthGuard()) return;
  CartStore.updateBadges();
  hydrateSiteContent();
  AdminCore.hydrateAdminShell();

  if (SogandAPI.isHttpEnvironment()) {
    void SiteConfigStore.syncFromServer?.();
    if (AdminCore.getToken?.()) {
      void AdminCore.syncFromServer?.();
    }
  }

  // Anti-Double-Submit Guard on booking links & standard action buttons
  document.querySelectorAll('a.btn, a[href*="booking"]').forEach((btn) => {
    if (btn.closest('#sogand-nav-widget') || btn.closest('#mobileNavDrawer')) return;
    btn.addEventListener('click', (e) => {
      if (btn.hasAttribute('data-submitting')) {
        e.preventDefault();
        return;
      }
      btn.setAttribute('data-submitting', 'true');
      setTimeout(() => btn.removeAttribute('data-submitting'), 900);
    });
  });

  setupMobileDrawer();
  setupBottomNav();
  setupLogoutControls();
  reflectAccountLinks();

  if (typeof window !== 'undefined') {
    window.addEventListener('storage', (e) => {
      if (e.key === CartStore.STORAGE_KEY) {
        CartStore.updateBadges();
      }
    });
    window.dispatchEvent(new CustomEvent('sogand_app_ready'));
  }
}

if (typeof document !== 'undefined') {
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initApp);
  } else {
    initApp();
  }
}

export function openMobileNav() {
  const drawer = document.getElementById('mobileNavDrawer') || document.getElementById('mobile-nav-drawer');
  const backdrop = document.getElementById('mobileNavBackdrop') || document.getElementById('mobileMenuBackdrop');
  if (!drawer) return;

  drawer.classList.remove('translate-x-full');
  drawer.classList.add('translate-x-0');
  if (backdrop) {
    backdrop.classList.remove('hidden');
    requestAnimationFrame(() => {
      backdrop.classList.remove('opacity-0');
      backdrop.classList.add('opacity-100');
    });
  }
  document.body.classList.add('overflow-hidden');
}

export function closeMobileNav() {
  const drawer = document.getElementById('mobileNavDrawer') || document.getElementById('mobile-nav-drawer');
  const backdrop = document.getElementById('mobileNavBackdrop') || document.getElementById('mobileMenuBackdrop');
  if (!drawer) return;

  drawer.classList.remove('translate-x-0');
  drawer.classList.add('translate-x-full');
  if (backdrop) {
    backdrop.classList.remove('opacity-100');
    backdrop.classList.add('opacity-0');
    setTimeout(() => {
      backdrop.classList.add('hidden');
    }, 300);
  }
  document.body.classList.remove('overflow-hidden');
}

export function toggleMobileNav() {
  const drawer = document.getElementById('mobileNavDrawer') || document.getElementById('mobile-nav-drawer');
  if (!drawer) return;
  const isOpen = drawer.classList.contains('translate-x-0');
  if (isOpen) closeMobileNav();
  else openMobileNav();
}

export function setupMobileDrawer() {
  const openDrawer = openMobileNav;
  const closeDrawer = closeMobileNav;
  const toggleDrawer = toggleMobileNav;

  if (typeof window !== 'undefined') {
    window.openMobileNav = openMobileNav;
    window.closeMobileNav = closeMobileNav;
    window.toggleMobileNav = toggleMobileNav;
    window.openDrawer = openDrawer;
    window.closeDrawer = closeDrawer;
    window.toggleDrawer = toggleDrawer;
  }

  document.querySelectorAll('#mobileMenuBtn, #mobile-menu-btn, [data-mobile-menu-btn]').forEach((btn) => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      toggleMobileNav();
    });
  });

  document.querySelectorAll('#closeMobileNavBtn, #close-mobile-nav-btn, [data-close-mobile-nav]').forEach((btn) => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      closeMobileNav();
    });
  });

  document.querySelectorAll('#mobileNavBackdrop, #mobileMenuBackdrop').forEach((backdrop) => {
    backdrop.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      closeMobileNav();
    });
  });

  if (typeof document !== 'undefined' && !document._mobileNavDelegationAttached) {
    document._mobileNavDelegationAttached = true;

    document.addEventListener('click', (e) => {
      const trigger = e.target.closest('#mobileMenuBtn, #mobile-menu-btn, [data-mobile-menu-btn]');
      if (trigger) {
        e.preventDefault();
        e.stopPropagation();
        toggleMobileNav();
        return;
      }

      const close = e.target.closest('#closeMobileNavBtn, #close-mobile-nav-btn, [data-close-mobile-nav]');
      if (close) {
        e.preventDefault();
        e.stopPropagation();
        closeMobileNav();
        return;
      }

      const backdrop = e.target.closest('#mobileNavBackdrop, #mobileMenuBackdrop');
      if (backdrop) {
        e.preventDefault();
        e.stopPropagation();
        closeMobileNav();
        return;
      }
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') closeMobileNav();
    });

    document.addEventListener('click', (e) => {
      const navLink = e.target.closest('#mobileNavDrawer a, #mobile-nav-drawer a');
      if (navLink) closeMobileNav();
    });
  }
}

export function setupBottomNav() {
  const bottomNav = document.getElementById('mobileBottomNav');
  if (!bottomNav) return;

  const currentPath = (window.location.pathname || '').toLowerCase();
  const currentFile = currentPath.substring(currentPath.lastIndexOf('/') + 1) || 'index.html';

  const navLinks = bottomNav.querySelectorAll('a[data-nav-item]');
  navLinks.forEach((link) => {
    const itemType = link.dataset.navItem;
    let isActive = false;

    if (itemType === 'home' && (currentFile === '' || currentFile === 'index.html')) {
      isActive = true;
    } else if (itemType === 'shop' && (currentFile.includes('shop') || currentFile.includes('product') || currentFile === 'cart.html')) {
      isActive = true;
    } else if (itemType === 'booking' && currentFile.includes('booking') && !currentFile.includes('workshop')) {
      isActive = true;
    } else if (itemType === 'academy' && (currentFile.includes('course') || currentFile.includes('academy') || currentFile.includes('workshop'))) {
      isActive = true;
    } else if (itemType === 'profile' && (currentFile.includes('user-dashboard') || currentFile.includes('vip-club') || currentFile.includes('auth') || currentFile.includes('review'))) {
      isActive = true;
    }

    if (itemType !== 'booking') {
      if (isActive) {
        link.className = 'flex-1 flex flex-col items-center justify-center text-[#d23284] font-extrabold scale-105 transition-all no-underline py-1';
        link.setAttribute('aria-current', 'page');
      } else {
        link.className = 'flex-1 flex flex-col items-center justify-center text-slate-500 hover:text-[#d23284] font-medium transition-all no-underline py-1';
        link.removeAttribute('aria-current');
      }
    } else {
      const bubble = link.querySelector('div');
      // The label is the link's own direct-child <span>; `span:last-child`
      // wrongly matched the icon <span> (last child of the inner bubble div),
      // overwriting its `material-symbols-outlined` class and breaking the icon.
      const label = link.querySelector(':scope > span');
      if (isActive) {
        if (bubble) bubble.classList.add('ring-4', 'ring-[#d23284]/40');
        if (label) label.className = 'text-[10px] font-extrabold text-[#d23284] leading-none text-center';
      } else {
        if (bubble) bubble.classList.remove('ring-4', 'ring-[#d23284]/40');
        if (label) label.className = 'text-[10px] font-bold text-slate-600 group-hover:text-[#d23284] leading-none text-center';
      }
    }
  });

  if (typeof window !== 'undefined') {
    window.setupBottomNav = setupBottomNav;
  }
}

export { SiteConfigStore, DEFAULT_SITE_CONFIG, hydrateSiteContent, AdminCore, SogandDB, computeArtistNetCommission, computeCommissionSummary, SogandAPI };
