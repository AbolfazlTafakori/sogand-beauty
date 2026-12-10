import os
import re

public_pages = [
    'academy-exam.html',
    'academy-player.html',
    'auth.html',
    'blog-post.html',
    'blog.html',
    'booking.html',
    'bridal-packages.html',
    'careers-models.html',
    'cart.html',
    'contact.html',
    'courses.html',
    'gallery.html',
    'hair-quiz.html',
    'index.html',
    'payment-callback.html',
    'product-detail.html',
    'pwa-install.html',
    'review-rewards.html',
    'service-detail.html',
    'services.html',
    'shop-homecare.html',
    'shop.html',
    'therapy-compare.html',
    'user-dashboard.html',
    'vip-club.html',
    'workshop-booking.html'
]

# 5 Core Navigation Items strictly requested:
# 1. صفحه اصلی (index.html)
# 2. خدمات سالن (services.html)
# 3. فروشگاه هوم‌کر (shop.html)
# 4. آکادمی (courses.html)
# 5. گالری نمونه‌کارها (gallery.html)
core_nav = [
    ('index.html', 'صفحه اصلی'),
    ('services.html', 'خدمات سالن'),
    ('shop.html', 'فروشگاه هوم‌کر'),
    ('courses.html', 'آکادمی'),
    ('gallery.html', 'گالری نمونه‌کارها')
]

# Secondary items in mobile drawer
drawer_items = [
    ('index.html', '🌸', 'صفحه اصلی'),
    ('services.html', '✨', 'خدمات سالن'),
    ('shop.html', '🛍️', 'فروشگاه هوم‌کر'),
    ('courses.html', '🎓', 'آکادمی و دوره‌های آموزشی'),
    ('gallery.html', '📸', 'گالری نمونه‌کارها'),
    ('hair-quiz.html', '🔬', 'تست هوشمند سلامت مو'),
    ('blog.html', '📖', 'مجله تخصصی مو'),
    ('contact.html', '📞', 'تماس و شعب VIP')
]

def is_item_active(href, current_page):
    if href == current_page:
        return True
    if href == 'services.html' and current_page in ['service-detail.html', 'bridal-packages.html', 'therapy-compare.html']:
        return True
    if href == 'shop.html' and current_page in ['product-detail.html', 'shop-homecare.html', 'cart.html']:
        return True
    if href == 'courses.html' and current_page in ['academy-player.html', 'academy-exam.html', 'workshop-booking.html', 'careers-models.html']:
        return True
    if href == 'gallery.html' and current_page == 'gallery.html':
        return True
    return False

def build_streamlined_header(current_page):
    # Desktop nav links
    nav_links = []
    for href, title in core_nav:
        active = is_item_active(href, current_page)
        if active:
            nav_links.append(f'        <a href="{href}" aria-current="page" class="bg-[#d23284]/10 text-[#d23284] px-3 py-1.5 rounded-lg text-sm font-bold whitespace-nowrap shrink-0 transition-colors">{title}</a>')
        else:
            nav_links.append(f'        <a href="{href}" class="text-slate-600 hover:text-[#d23284] px-2 py-1.5 text-sm font-medium whitespace-nowrap shrink-0 transition-colors">{title}</a>')
    
    desktop_nav_html = '\n'.join(nav_links)

    # Drawer links
    drawer_links = []
    for href, icon, title in drawer_items:
        if is_item_active(href, current_page):
            cls = 'block px-4 py-2 rounded-xl text-sm font-bold text-[#d23284] bg-pink-50 hover:bg-[#ffe8ee] whitespace-nowrap'
        else:
            cls = 'block px-4 py-2 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee] whitespace-nowrap'
        drawer_links.append(f'      <a href="{href}" class="{cls}">{icon} {title}</a>')

    drawer_links_html = '\n'.join(drawer_links)

    header_html = f'''  <!-- PERSISTENT STICKY HEADER (Streamlined Minimalist Apple/Linear Standard) -->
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

      <!-- Desktop Navigation Links (Clean 5 Core Links, Apple/Linear Standard) -->
      <nav class="hidden lg:flex items-center gap-6 whitespace-nowrap" aria-label="ناوبری اصلی">
{desktop_nav_html}
      </nav>

      <!-- Clean Action Cluster on the Left (RTL End) -->
      <div class="flex items-center gap-2 sm:gap-2.5 shrink-0 whitespace-nowrap">
        <!-- Cart Button & Perfect Centered Badge -->
        <a href="cart.html" aria-label="سبد خرید" title="سبد خرید" class="relative inline-flex items-center justify-center w-11 h-11 rounded-xl border border-[#debec8] bg-white hover:bg-[#fff5f8] text-slate-700 hover:text-[#d23284] transition-all shadow-xs shrink-0">
          <!-- Cart SVG Icon -->
          <svg width="20" height="20" style="width:20px; height:20px;" class="w-5 h-5 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"/>
          </svg>
          <!-- Perfect Centered Badge -->
          <span class="header-cart-badge absolute -top-1.5 -right-1.5 w-5 h-5 bg-[#d23284] text-white text-[11px] font-bold rounded-full flex items-center justify-center shadow-sm leading-none pointer-events-none font-sans" dir="ltr" style="line-height:1; display:flex; align-items:center; justify-content:center;">2</span>
        </a>

        <!-- User Account Button (Clean w-11 h-11 Icon Button) -->
        <a href="user-dashboard.html" aria-label="حساب کاربری" title="حساب کاربری" class="inline-flex items-center justify-center w-11 h-11 rounded-xl border border-[#debec8] bg-white hover:bg-[#fff5f8] text-slate-700 hover:text-[#d23284] transition-all shadow-xs group shrink-0">
          <svg width="20" height="20" style="width:20px; height:20px;" class="w-5 h-5 text-[#d23284] group-hover:scale-110 transition-transform shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/>
          </svg>
        </a>

        <!-- Primary CTA Button: رزرو آنلاین نوبت -->
        <a href="booking.html" class="hidden sm:flex h-10 px-4 rounded-xl text-sm font-medium bg-[#d23284] text-white hover:bg-[#b0246b] transition-all whitespace-nowrap shadow-sm items-center gap-2 shrink-0">
          <span>رزرو آنلاین نوبت</span>
          <span class="material-symbols-outlined text-[18px]">calendar_month</span>
        </a>

        <!-- Mobile Hamburger Button -->
        <button id="mobile-menu-btn" aria-label="منوی موبایل" class="lg:hidden inline-flex items-center justify-center w-11 h-11 rounded-xl border border-[#debec8] bg-white hover:bg-[#fff5f8] text-slate-700 hover:text-[#d23284] transition-all shadow-xs shrink-0">
          <span class="material-symbols-outlined text-[24px]">menu</span>
        </button>
      </div>
    </div>

    <!-- Mobile Dropdown Navigation Drawer -->
    <div id="mobile-nav-drawer" class="lg:hidden hidden border-t border-[#debec8]/50 bg-white/98 backdrop-blur-2xl shadow-xl px-4 py-4 space-y-1.5">
      <a href="booking.html" class="flex items-center justify-center gap-2 w-full py-2.5 rounded-xl bg-[#d23284] text-white font-bold text-sm shadow-sm hover:bg-[#b0246b] transition-all">
        <span class="material-symbols-outlined text-[18px]">calendar_month</span>
        <span>رزرو آنلاین نوبت VIP</span>
      </a>
      <div class="my-1.5 border-t border-[#debec8]/40"></div>
{drawer_links_html}
      <div class="my-1.5 border-t border-[#debec8]/40"></div>
      <a href="user-dashboard.html" class="block px-4 py-2 rounded-xl text-sm font-bold text-slate-700 hover:bg-[#ffe8ee] whitespace-nowrap">👤 حساب کاربری</a>
    </div>
  </header>'''
    return header_html

header_regex = re.compile(r'<!-- PERSISTENT STICKY HEADER.*?<header class="app-header.*?/header>', re.DOTALL)
simple_header_regex = re.compile(r'<header class="app-header.*?/header>', re.DOTALL)

for page in public_pages:
    path = os.path.join('frontend', page)
    if not os.path.exists(path):
        print(f"Skipping non-existent {path}")
        continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    new_header = build_streamlined_header(page)
    if header_regex.search(content):
        updated = header_regex.sub(new_header, content, count=1)
    elif simple_header_regex.search(content):
        updated = simple_header_regex.sub(new_header, content, count=1)
    else:
        print(f"Warning: header not matched in {page}")
        continue

    with open(path, 'w', encoding='utf-8') as f:
        f.write(updated)
    print(f"Refactored header in {page}")
