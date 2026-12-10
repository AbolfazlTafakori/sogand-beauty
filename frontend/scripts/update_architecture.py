# -*- coding: utf-8 -*-
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

FRONTEND_DIR = os.path.abspath('c:/Users/Abolfazl/Desktop/Sogand Salon/frontend')

PUBLIC_PAGES = [
    'index.html',
    'services.html',
    'service-detail.html',
    'booking.html',
    'shop.html',
    'shop-homecare.html',
    'product-detail.html',
    'cart.html',
    'hair-quiz.html',
    'therapy-compare.html',
    'bridal-packages.html',
    'vip-club.html',
    'review-rewards.html',
    'workshop-booking.html',
    'academy-player.html',
    'academy-exam.html',
    'careers-models.html',
    'pwa-install.html',
    'auth.html',
    'user-dashboard.html'
]

ADMIN_PAGES = [
    'admin-reception.html',
    'admin-calendar.html',
    'pos-cashier.html',
    'client-crm.html',
    'staff-shifts.html',
    'staff-portal.html',
    'staff-commission.html',
    'inventory.html',
    'inventory-advanced.html'
]

def get_public_nav_links(active_page):
    links = [
        ('index.html', 'صفحه اصلی', ['index.html']),
        ('services.html', 'خدمات سالن', ['services.html', 'service-detail.html']),
        ('booking.html', 'رزرو آنلاین', ['booking.html']),
        ('shop.html', 'فروشگاه هوم‌کر', ['shop.html', 'shop-homecare.html', 'product-detail.html', 'cart.html']),
        ('hair-quiz.html', 'کوئیز مو', ['hair-quiz.html']),
        ('academy-player.html', 'آکادمی', ['academy-player.html', 'academy-exam.html', 'workshop-booking.html']),
        ('vip-club.html', 'باشگاه VIP', ['vip-club.html', 'review-rewards.html', 'bridal-packages.html', 'therapy-compare.html', 'careers-models.html', 'pwa-install.html']),
    ]
    
    html = []
    for href, title, matches in links:
        is_active = active_page in matches
        if is_active:
            html.append(f'<a href="{href}" aria-current="page" class="bg-[#d23284]/10 text-[#d23284] px-3 py-1.5 rounded-lg text-sm font-semibold whitespace-nowrap shrink-0 transition-colors">{title}</a>')
        else:
            html.append(f'<a href="{href}" class="text-slate-600 hover:text-[#d23284] hover:bg-pink-50/50 px-3 py-1.5 rounded-lg text-sm font-medium whitespace-nowrap shrink-0 transition-colors">{title}</a>')
    return '\n        '.join(html)

def build_public_header(page_name):
    nav_links = get_public_nav_links(page_name)
    auth_active_class = "border-2 border-[#d23284] bg-[#d23284]/10 text-[#d23284]" if page_name in ['auth.html', 'user-dashboard.html'] else "border border-[#debec8] bg-white hover:bg-[#fff5f8] text-slate-700"
    
    return f'''  <!-- 1. PERSISTENT STICKY HEADER (72px, Apple/Linear Glassmorphic) -->
  <header class="app-header sticky top-0 z-50 w-full bg-white/90 backdrop-blur-md border-b border-[#debec8]/50 shadow-[0_1px_12px_rgba(210,50,132,0.04)] h-[72px]">
    <div class="h-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between gap-4">
      
      <!-- Brand Logo & Identity (RTL Start) -->
      <a href="index.html" class="flex items-center gap-3 shrink-0 rounded-2xl focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#d23284]">
        <img alt="سالن و آکادمی سوگند" width="36" height="36" style="width:36px; height:36px; object-fit:contain;" class="h-8 md:h-9 w-auto object-contain shrink-0" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBgThp5O9f6Tn2uDjsALJrL_AWXJFNmkF7Udx2Gm4XoyYzrIo_j9APD9SnVgvgyqtxWZFeCEHGum8NiA7jWDXAs9UaKcuDXoMdbVaHb6E2A0uQejv8ws7J83ACQtx6Dt3KF8nsTsNqvhfha23KzO7t8RAhfayA2HJ30JxgVjUgJBQD7mbXdeLXirNWW4Zgu8fO1jm2K7Udlqjin26ozTm4e-AeSTXodqzh04z6h158LMIdJPdpGAcX9gw" />
        <div class="flex flex-col text-right">
          <span class="text-base font-extrabold text-[#28161d] leading-tight whitespace-nowrap">سالن و آکادمی سوگند</span>
          <span class="text-xs text-[#574048] font-medium hidden sm:inline whitespace-nowrap">مرکز تخصصی مو، ناخن و مژه</span>
        </div>
      </a>

      <!-- Desktop Navigation Links (Single Line, whitespace-nowrap, Apple/Linear active pill - Zero Admin Clutter) -->
      <nav class="hidden lg:flex items-center gap-1.5 xl:gap-2.5 whitespace-nowrap" aria-label="ناوبری اصلی">
        {nav_links}
      </nav>

      <!-- Action Cluster & Primary CTA (RTL End) -->
      <div class="flex items-center gap-2 sm:gap-2.5 shrink-0 whitespace-nowrap">
        <a href="services.html" aria-label="جستجوی خدمات" class="w-9 h-9 rounded-full flex items-center justify-center text-slate-600 hover:bg-pink-50 hover:text-[#d23284] transition-colors shrink-0">
          <span class="material-symbols-outlined text-[20px]">search</span>
        </a>

        <a href="cart.html" aria-label="سبد خرید" class="relative w-9 h-9 rounded-full flex items-center justify-center text-slate-600 hover:bg-pink-50 hover:text-[#d23284] transition-colors shrink-0">
          <span class="material-symbols-outlined text-[20px]">shopping_bag</span>
          <span class="absolute -top-1 -right-1 bg-[#b10e6b] text-white text-[10px] font-bold rounded-full w-4 h-4 flex items-center justify-center shadow-sm pointer-events-none">۲</span>
        </a>

        <!-- User Profile / Auth Trigger Button (Apple-Grade) -->
        <a href="user-dashboard.html" aria-label="حساب کاربری" class="{auth_active_class} px-3 sm:px-3.5 h-10 rounded-xl flex items-center gap-2 text-xs sm:text-sm font-medium whitespace-nowrap transition-all shadow-sm group shrink-0">
          <svg width="16" height="16" style="width:16px; height:16px;" class="w-4 h-4 text-[#d23284] group-hover:scale-110 transition-transform shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/>
          </svg>
          <span class="hidden sm:inline">ورود | حساب کاربری</span>
        </a>

        <!-- Online Booking Primary CTA -->
        <a href="booking.html" class="hidden md:inline-flex btn btn-primary h-10 px-4 rounded-xl text-sm font-medium whitespace-nowrap shadow-sm shrink-0">
          <span>رزرو آنلاین نوبت</span>
          <span class="material-symbols-outlined text-[18px]">calendar_month</span>
        </a>

        <!-- Mobile Hamburger Button (44x44px touch target) -->
        <button id="mobile-menu-btn" aria-label="منوی موبایل" class="lg:hidden w-10 h-10 rounded-xl flex items-center justify-center text-slate-700 hover:bg-pink-50 transition-all shrink-0">
          <span class="material-symbols-outlined text-[24px]">menu</span>
        </button>
      </div>
    </div>

    <!-- Mobile Dropdown Navigation Drawer -->
    <div id="mobile-nav-drawer" class="lg:hidden hidden border-t border-[#debec8]/50 bg-white/98 backdrop-blur-2xl shadow-xl px-4 py-4 space-y-1">
      <a href="index.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee] whitespace-nowrap">🌸 صفحه اصلی</a>
      <a href="services.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee] whitespace-nowrap">✨ خدمات و منوی قیمت‌ها</a>
      <a href="booking.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#b10e6b] bg-[#ffe8ee]/60 hover:bg-[#ffe8ee] whitespace-nowrap">📅 رزرو آنلاین نوبت VIP</a>
      <a href="shop.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee] whitespace-nowrap">🛍️ فروشگاه هوم‌کر تخصصی مو</a>
      <a href="hair-quiz.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee] whitespace-nowrap">🔬 تست هوشمند سلامت مو</a>
      <a href="therapy-compare.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee] whitespace-nowrap">⚖️ مقایسه زنده تراپی‌ها</a>
      <a href="academy-player.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee] whitespace-nowrap">🎓 آکادمی و دوره‌های آموزشی</a>
      <a href="vip-club.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee] whitespace-nowrap">👑 باشگاه مشتریان VIP</a>
      <div class="my-2 border-t border-[#debec8]/40"></div>
      <a href="user-dashboard.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#d23284] bg-pink-50 hover:bg-[#ffe8ee] whitespace-nowrap">👤 حساب کاربری و نوبت‌های من</a>
    </div>
  </header>'''

def build_admin_header(page_name):
    tabs = [
        ('admin-reception.html', 'پذیرش و نوبت‌ها', ['admin-reception.html']),
        ('admin-calendar.html', 'تقویم سالن', ['admin-calendar.html']),
        ('pos-cashier.html', 'صندوق POS', ['pos-cashier.html']),
        ('client-crm.html', 'مشتریان CRM', ['client-crm.html']),
        ('staff-shifts.html', 'شیفت پرسنل', ['staff-shifts.html', 'staff-portal.html']),
        ('staff-commission.html', 'پورسانت‌ها', ['staff-commission.html']),
        ('inventory.html', 'انبارداری', ['inventory.html', 'inventory-advanced.html']),
    ]
    
    tab_html = []
    for href, label, matches in tabs:
        if page_name in matches:
            tab_html.append(f'<a href="{href}" class="px-3 py-1.5 rounded-lg bg-white/20 text-white font-bold transition-colors whitespace-nowrap shrink-0">{label}</a>')
        else:
            tab_html.append(f'<a href="{href}" class="px-3 py-1.5 rounded-lg text-slate-300 hover:text-white hover:bg-white/10 transition-colors whitespace-nowrap shrink-0">{label}</a>')
    tabs_rendered = '\n        '.join(tab_html)

    return f'''  <!-- DEDICATED ENTERPRISE MANAGEMENT HEADER (72px, Dark Slate Glassmorphic) -->
  <header class="admin-header sticky top-0 z-50 w-full bg-[#1e131d]/95 backdrop-blur-md border-b border-pink-900/40 shadow-lg h-[72px] text-slate-100">
    <div class="h-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between gap-4">
      
      <!-- Brand & Admin Status (RTL Start) -->
      <div class="flex items-center gap-3 shrink-0">
        <a href="admin-reception.html" class="flex items-center gap-3 focus-visible:outline-none shrink-0">
          <div class="w-9 h-9 rounded-xl bg-[#d23284] flex items-center justify-center text-white shadow-md font-black text-sm shrink-0">
            SD
          </div>
          <div class="flex flex-col text-right">
            <div class="flex items-center gap-2">
              <span class="text-sm font-extrabold text-white leading-tight whitespace-nowrap">پنل مدیریت یکپارچه گلس دریم</span>
              <span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 text-[10px] font-medium whitespace-nowrap shrink-0">
                <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
                <span>همگام‌سازی ابری</span>
              </span>
            </div>
            <span class="text-xs text-pink-200/70 font-medium hidden sm:inline whitespace-nowrap">سامانه عملیاتی سالن و آکادمی سوگند</span>
          </div>
        </a>
      </div>

      <!-- Admin Desktop Navigation Links (Quick Workspaces) -->
      <nav class="hidden xl:flex items-center gap-1 whitespace-nowrap text-xs font-medium" aria-label="بخش‌های اداری سالن">
        {tabs_rendered}
      </nav>

      <!-- Staff Identity & Actions (RTL End) -->
      <div class="flex items-center gap-2 sm:gap-3 shrink-0 whitespace-nowrap">
        <!-- Logged-in Staff Badge -->
        <div class="hidden sm:flex items-center gap-2.5 px-3 py-1.5 rounded-xl bg-white/5 border border-white/10 shrink-0">
          <div class="w-7 h-7 rounded-lg bg-pink-600/30 text-pink-300 flex items-center justify-center font-bold text-xs shrink-0">
            MS
          </div>
          <div class="flex flex-col text-right leading-none whitespace-nowrap">
            <span class="text-xs font-bold text-white whitespace-nowrap">مریم سعادتی</span>
            <span class="text-[10px] text-pink-300/80 whitespace-nowrap">سرپرست پذیرش و صندوق</span>
          </div>
        </div>

        <!-- View Public Site CTA -->
        <a href="index.html" class="inline-flex items-center gap-1.5 px-3 h-9 rounded-xl bg-white/10 hover:bg-white/20 text-white text-xs font-medium border border-white/15 transition-all whitespace-nowrap shrink-0">
          <span class="material-symbols-outlined text-[16px]">visibility</span>
          <span class="hidden md:inline whitespace-nowrap">نمای سایت عمومی</span>
        </a>

        <!-- Logout CTA -->
        <a href="admin-login.html" class="inline-flex items-center gap-1 px-2.5 h-9 rounded-xl bg-rose-500/20 hover:bg-rose-500/30 text-rose-300 text-xs font-medium border border-rose-500/30 transition-all whitespace-nowrap shrink-0" title="خروج امن به پرتال ورود">
          <span class="material-symbols-outlined text-[16px]">logout</span>
          <span class="hidden sm:inline whitespace-nowrap">خروج</span>
        </a>
      </div>
    </div>
  </header>'''

def update_public_footer(content):
    # Update footer link from admin-reception.html or ورود همکاران to admin-login.html
    content = re.sub(
        r'<a\s+href=["\x27]admin-reception\.html["\x27][^>]*>([^<]*)</a>',
        r'<a href="admin-login.html" class="text-xs text-slate-400 hover:text-[#d23284] transition-colors">ورود پرسنل و مدیریت سالن</a>',
        content
    )
    return content

def refactor_all_pages():
    print("Starting Architecture and Navigation Refactoring...")

    # Refactor Public Pages
    for p in PUBLIC_PAGES:
        filepath = os.path.join(FRONTEND_DIR, p)
        if not os.path.exists(filepath):
            print(f"Skipping {p} (not found)")
            continue
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Replace Header
        new_header = build_public_header(p)
        content = re.sub(r'<header.*?</header>', new_header, content, flags=re.DOTALL)
        
        # Update Footer
        content = update_public_footer(content)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ Public Header & Footer updated for: {p}")

    # Refactor Admin Pages
    for p in ADMIN_PAGES:
        filepath = os.path.join(FRONTEND_DIR, p)
        if not os.path.exists(filepath):
            print(f"Skipping {p} (not found)")
            continue
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Replace Header with Dedicated Admin Header
        new_header = build_admin_header(p)
        content = re.sub(r'<header.*?</header>', new_header, content, flags=re.DOTALL)

        # Update Footer in admin pages
        content = update_public_footer(content)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ Dedicated Admin Header updated for: {p}")

if __name__ == '__main__':
    refactor_all_pages()
