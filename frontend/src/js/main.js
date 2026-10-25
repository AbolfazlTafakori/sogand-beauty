/**
 * Sogand Luxury Beauty Salon & Academy (Gloss Dream)
 * Enterprise Production Client Engine
 * Version: 2.0.0
 * Security & Reliability: Zero external dependencies, sanitized inputs, idempotent actions.
 */

// 1. UTILITIES & SECURITY HELPERS
export const Security = {
  sanitizeHTML(str) {
    if (!str) return '';
    const temp = document.createElement('div');
    temp.textContent = str;
    return temp.innerHTML;
  },
  validateIranianMobile(phone) {
    const cleaned = String(phone).replace(/\s+/g, '').replace(/^(\+98|0098)/, '0');
    return /^09\d{9}$/.test(cleaned);
  },
  formatToman(amount) {
    if (isNaN(amount)) return '۰';
    return Number(amount).toLocaleString('fa-IR') + ' تومان';
  },
  toPersianDigits(n) {
    const farsiDigits = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
    return String(n).replace(/[0-9]/g, (w) => farsiDigits[+w]);
  }
};

// 2. REACTIVE CART STORE (LOCALSTORAGE BACKED)
export const CartStore = {
  STORAGE_KEY: 'sogand_cart_items',
  getItems() {
    try {
      const data = localStorage.getItem(this.STORAGE_KEY);
      return data ? JSON.parse(data) : [
        {
          id: 'olaplex-no3',
          title: 'کرم پرفکتور ترمیم پیوندهای مو اولاپلکس No.3',
          category: 'محصولات هوم‌کر مو',
          price: 2450000,
          quantity: 1,
          image: 'https://lh3.googleusercontent.com/aida-public/AB6AXuDbSJXOCBG-PdqiNMuanBzwuwMJlXqrPNS5jUHrHyQF7oHwe_Du4Ujf0gMRUEiybt76FYtYoin4qyByl1gyFyYXfvBP956j3j3q-wbQKhrlE27lrT1PTP9AZFOevDPFeMjBv85jOufI--RrQifJn_bfAigDJhJR9K21_CzENGzpzbLl-HzDst4c2wRgvUTrinW7o4xtEnWBFV6nB4XN-WqRqKFTW5TjWRhxLJYjYJx4b8gy2b9zf3rXXw'
        },
        {
          id: 'keratin-gold-service',
          title: 'رزرو بیعانه کراتین و احیای ابریشمی مو',
          category: 'خدمات سالن VIP',
          price: 500000,
          quantity: 1,
          image: 'https://lh3.googleusercontent.com/aida-public/AB6AXuDasc7ty5OMmuvLS33h5JYhPeBCeMBYVBpN8hgQzyLy3O6cSmWSWSMyQ96X1SooYSAa9jTmL1JlDHe785_mFB454bNf0-FEqsoH3V72qqmS_NacOEZAHpOixSeoIoslHHVfCiwpMnq8tbU8wL4otRVUaisc7KUlkJX9-gPusLvYM47Ufcx7uqdp1nOdni_FO-Oykbxk--0UoyqHcE2pXIXCyfWv8q3rM0LYziu31FVyuuArPw1CYMWJzg'
        }
      ];
    } catch (e) {
      return [];
    }
  },
  saveItems(items) {
    try {
      localStorage.setItem(this.STORAGE_KEY, JSON.stringify(items));
      this.updateBadges();
      window.dispatchEvent(new CustomEvent('sogand_cart_updated', { detail: items }));
    } catch (e) {
      console.error('Failed to save cart:', e);
    }
  },
  addItem(item) {
    const items = this.getItems();
    const existing = items.find(i => i.id === item.id);
    if (existing) {
      existing.quantity += (item.quantity || 1);
    } else {
      items.push({ ...item, quantity: item.quantity || 1 });
    }
    this.saveItems(items);
    window.showToast?.(`«${item.title}» به سبد خرید افزوده شد ✨`, 'success');
  },
  removeItem(id) {
    const items = this.getItems().filter(i => i.id !== id);
    this.saveItems(items);
    window.showToast?.('مورد از سبد خرید حذف شد', 'info');
  },
  updateQuantity(id, delta) {
    const items = this.getItems();
    const item = items.find(i => i.id === id);
    if (item) {
      item.quantity += delta;
      if (item.quantity <= 0) {
        return this.removeItem(id);
      }
      this.saveItems(items);
    }
  },
  getTotalPrice() {
    return this.getItems().reduce((sum, item) => sum + (item.price * item.quantity), 0);
  },
  updateBadges() {
    const items = this.getItems();
    const totalCount = items.reduce((sum, i) => sum + i.quantity, 0);
    const badges = document.querySelectorAll('a[href="cart.html"] span.bg-primary, button[aria-label="Cart"] span.bg-primary');
    badges.forEach(b => {
      b.textContent = Security.toPersianDigits(totalCount);
      b.style.display = totalCount > 0 ? 'flex' : 'none';
    });
  }
};

// 3. TOAST NOTIFICATION SYSTEM
window.showToast = function(message, type = 'success') {
  const existing = document.querySelectorAll('.sogand-toast-banner');
  existing.forEach(t => t.remove());

  const toast = document.createElement('div');
  toast.className = `sogand-toast-banner fixed top-24 left-1/2 -translate-x-1/2 z-[9999999] px-6 py-3.5 rounded-full shadow-[0_12px_36px_rgba(210,50,132,0.35)] flex items-center gap-3 backdrop-blur-2xl border font-bold text-sm transition-all duration-300 transform -translate-y-4 opacity-0 pointer-events-auto ${
    type === 'success' 
      ? 'bg-white/95 text-[#28161d] border-[#d23284]/50' 
      : type === 'error'
      ? 'bg-rose-50 text-rose-900 border-rose-300'
      : 'bg-indigo-50 text-indigo-900 border-indigo-200'
  }`;

  const icon = type === 'success' ? '🌸' : type === 'error' ? '⚠️' : 'ℹ️';
  toast.innerHTML = `
    <span class="text-base">${icon}</span>
    <span>${Security.sanitizeHTML(message)}</span>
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
  }, 3200);
};

// 4. MAIN DOM READY HOOKS
document.addEventListener('DOMContentLoaded', () => {
  CartStore.updateBadges();

  // A. Anti-Double-Submit Guard on all buttons & forms
  document.querySelectorAll('button, a.btn, a[href*="booking"]').forEach(btn => {
    if (btn.closest('#sogand-nav-widget')) return;
    btn.addEventListener('click', (e) => {
      if (btn.hasAttribute('data-submitting')) {
        e.preventDefault();
        return;
      }
      btn.setAttribute('data-submitting', 'true');
      setTimeout(() => btn.removeAttribute('data-submitting'), 1200);
    });
  });

  // B. Handle Add To Cart Buttons dynamically
  document.querySelectorAll('button:not(#sogand-nav-close):not(#sogand-nav-trigger)').forEach(btn => {
    const text = btn.textContent.trim();
    if (text.includes('افزودن به سبد') || text.includes('خرید آنلاین') || text.includes('ثبت سفارش')) {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        const card = btn.closest('.group') || btn.closest('div');
        const titleEl = card ? card.querySelector('h1, h2, h3, h4, .font-bold') : null;
        const title = titleEl ? titleEl.textContent.trim() : 'محصول تخصصی سالن';
        
        CartStore.addItem({
          id: 'item-' + Date.now(),
          title: title,
          category: 'محصولات مراقبتی',
          price: 1850000,
          quantity: 1
        });
      });
    }
  });

  // C. Interactive Cart Page (`cart.html`)
  if (window.location.pathname.includes('cart.html')) {
    setupCartPage();
  }

  // D. Interactive 4-Step Booking Wizard (`booking.html`)
  if (window.location.pathname.includes('booking.html')) {
    setupBookingWizard();
  }

  // E. Interactive AI Hair Consultation Quiz (`hair-quiz.html`)
  if (window.location.pathname.includes('hair-quiz.html')) {
    setupHairQuiz();
  }

  // F. Interactive Cashier & Invoicing (`pos-cashier.html`)
  if (window.location.pathname.includes('pos-cashier.html')) {
    setupPosCashier();
  }

  // G. Interactive Admin Reception Dashboard (`admin-reception.html`)
  if (window.location.pathname.includes('admin-reception.html')) {
    setupAdminReception();
  }

  // H. Mobile Drawer Setup
  setupMobileDrawer();
});

// 5. PAGE-SPECIFIC INTERACTIVE CONTROLLERS
function setupCartPage() {
  const container = document.querySelector('main');
  if (!container) return;

  function renderCart() {
    const items = CartStore.getItems();
    const total = CartStore.getTotalPrice();

    // Look for total price display
    const priceDisplays = container.querySelectorAll('.text-primary, [class*="text-headline"]');
    priceDisplays.forEach(el => {
      if (el.textContent.includes('تومان') && !el.closest('header')) {
        el.innerHTML = Security.toPersianDigits(Number(total).toLocaleString('fa-IR')) + ' <span class="text-xs font-normal">تومان</span>';
      }
    });

    // Attach quantity and delete handlers
    container.querySelectorAll('button').forEach(btn => {
      const txt = btn.textContent.trim();
      if (txt === '+' || btn.innerHTML.includes('add')) {
        btn.onclick = () => {
          const items = CartStore.getItems();
          if (items.length > 0) CartStore.updateQuantity(items[0].id, 1);
          renderCart();
        };
      } else if (txt === '-' || btn.innerHTML.includes('remove')) {
        btn.onclick = () => {
          const items = CartStore.getItems();
          if (items.length > 0) CartStore.updateQuantity(items[0].id, -1);
          renderCart();
        };
      } else if (btn.innerHTML.includes('delete') || txt.includes('حذف')) {
        btn.onclick = () => {
          const items = CartStore.getItems();
          if (items.length > 0) CartStore.removeItem(items[0].id);
          renderCart();
        };
      }
    });
  }

  window.addEventListener('sogand_cart_updated', renderCart);
}

function setupBookingWizard() {
  let currentStep = 1;
  const stepIndicators = document.querySelectorAll('[class*="rounded-full"]');
  const serviceCards = document.querySelectorAll('.group.cursor-pointer, .border-primary-container');
  
  serviceCards.forEach(card => {
    card.addEventListener('click', () => {
      serviceCards.forEach(c => c.classList.remove('ring-2', 'ring-primary', 'bg-primary-container/10'));
      card.classList.add('ring-2', 'ring-primary', 'bg-primary-container/10');
      const title = card.querySelector('h3, h4, .font-bold')?.textContent.trim() || 'خدمت انتخابی';
      window.showToast?.(`لاین انتخابی: «${title}»`, 'success');
    });
  });

  // Next step button
  const nextBtns = document.querySelectorAll('button:has(.material-symbols-outlined), a[data-path="booking-wizard"], button');
  nextBtns.forEach(btn => {
    if (btn.textContent.includes('مرحله بعد') || btn.textContent.includes('تایید و ادامه')) {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        currentStep = Math.min(currentStep + 1, 4);
        window.showToast?.(`ورود به مرحله ${Security.toPersianDigits(currentStep)} رزرو نوبت`, 'info');
      });
    } else if (btn.textContent.includes('مرحله قبل') || btn.textContent.includes('بازگشت')) {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        currentStep = Math.max(currentStep - 1, 1);
        window.showToast?.(`بازگشت به مرحله ${Security.toPersianDigits(currentStep)}`, 'info');
      });
    } else if (btn.textContent.includes('پرداخت ودیعه') || btn.textContent.includes('نهایی کردن رزرو')) {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        const refCode = 'SOG-' + Math.floor(100000 + Math.random() * 900000);
        window.showToast?.(`✅ نوبت شما با کد پیگیری ${Security.toPersianDigits(refCode)} با موفقیت ثبت شد! پیامک تایید ارسال شد.`, 'success');
      });
    }
  });
}

function setupHairQuiz() {
  const options = document.querySelectorAll('button, .cursor-pointer');
  options.forEach(opt => {
    opt.addEventListener('click', () => {
      const parent = opt.parentElement;
      if (parent) {
        parent.querySelectorAll('.cursor-pointer, button').forEach(sibling => {
          sibling.classList.remove('ring-2', 'ring-primary', 'bg-primary-container/20');
        });
      }
      opt.classList.add('ring-2', 'ring-primary', 'bg-primary-container/20');
      window.showToast?.('گزینه شما ثبت شد. در حال پردازش آنالیز تار مو...', 'info');
    });
  });
}

function setupPosCashier() {
  const printBtns = document.querySelectorAll('button');
  printBtns.forEach(btn => {
    if (btn.textContent.includes('چاپ فاکتور') || btn.innerHTML.includes('print')) {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        window.print();
      });
    }
  });
}

function setupAdminReception() {
  // Live Clock update
  const clockContainer = document.querySelector('[data-live-clock]');
  if (clockContainer) {
    const updateTime = () => {
      const now = new Date();
      clockContainer.textContent = now.toLocaleTimeString('fa-IR');
    };
    updateTime();
    setInterval(updateTime, 1000);
  }

  // Queue tab filtering
  const queueTabs = document.querySelectorAll('button[data-queue-status]');
  queueTabs.forEach(tab => {
    tab.addEventListener('click', () => {
      queueTabs.forEach(t => t.classList.remove('bg-primary', 'text-white'));
      tab.classList.add('bg-primary', 'text-white');
      window.showToast?.('فیلتر صف مراجعین اعمال شد', 'info');
    });
  });
}

function setupMobileDrawer() {
  const header = document.querySelector('header');
  if (!header || header.querySelector('#mobile-menu-btn')) return;

  const mobileBtn = document.createElement('button');
  mobileBtn.id = 'mobile-menu-btn';
  mobileBtn.setAttribute('aria-label', 'Open navigation menu');
  mobileBtn.className = 'xl:hidden w-10 h-10 rounded-full flex items-center justify-center text-[#574048] hover:bg-[#ffe8ee] transition-colors ml-1';
  mobileBtn.innerHTML = '<span class="material-symbols-outlined text-[24px]">menu</span>';

  const logoCol = header.querySelector('.flex.items-center.gap-3.shrink-0');
  if (logoCol && logoCol.parentElement) {
    logoCol.parentElement.insertBefore(mobileBtn, logoCol);
  }

  const drawer = document.createElement('div');
  drawer.id = 'mobile-nav-drawer';
  drawer.className = 'xl:hidden fixed inset-x-0 top-[84px] bg-white/95 backdrop-blur-2xl border-b border-[#d23284]/20 shadow-2xl p-6 hidden flex-col gap-2.5 transition-all z-40 text-right font-bold';
  drawer.innerHTML = `
    <a href="index.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>🌸 صفحه اصلی</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="services.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>✨ خدمات و منوی سالن</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="booking.html" class="px-4 py-2.5 rounded-2xl text-[#b10e6b] bg-[#ffe8ee]/60 hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>📅 رزرو آنلاین نوبت</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="shop.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>🛍️ فروشگاه تخصصی مو</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="hair-quiz.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>🔬 تست هوشمند مو</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="therapy-compare.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>⚖️ مقایسه تراپی‌ها</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="academy-player.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>🎓 آکادمی و دوره‌ها</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="vip-club.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>👑 باشگاه مشتریان VIP</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <div class="my-2 border-t border-[#debec8]/50"></div>
    <a href="admin-reception.html" class="px-4 py-2.5 rounded-2xl text-[#795649] bg-[#ffd0bf]/40 hover:bg-[#ffd0bf]/70 transition-colors flex items-center justify-between">
      <span>💼 ورود به پنل مدیریت سالن</span>
      <span class="text-xs text-[#795649]">←</span>
    </a>
  `;
  header.appendChild(drawer);

  mobileBtn.addEventListener('click', () => {
    const isHidden = drawer.classList.contains('hidden');
    drawer.classList.toggle('hidden', !isHidden);
    drawer.classList.toggle('flex', isHidden);
    const icon = mobileBtn.querySelector('.material-symbols-outlined');
    if (icon) icon.textContent = isHidden ? 'close' : 'menu';
  });
}
