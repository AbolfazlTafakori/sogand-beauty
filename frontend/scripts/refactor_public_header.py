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

# 5 Core Navigation Items
core_nav = [
    ('index.html', 'صفحه اصلی'),
    ('services.html', 'خدمات سالن'),
    ('booking.html', 'رزرو آنلاین'),
    ('shop.html', 'فروشگاه هوم‌کر'),
    ('courses.html', 'آکادمی')
]

# Secondary items in mobile drawer
drawer_items = [
    ('index.html', '🌸', 'صفحه اصلی'),
    ('services.html', '✨', 'خدمات و منوی قیمت‌ها'),
    ('booking.html', '📅', 'رزرو آنلاین نوبت VIP'),
    ('shop.html', '🛍️', 'فروشگاه هوم‌کر تخصصی مو'),
    ('courses.html', '🎓', 'آکادمی و دوره‌های آموزشی'),
    ('gallery.html', '📸', 'گالری قبل و بعد'),
    ('hair-quiz.html', '🔬', 'تست هوشمند سلامت مو'),
    ('blog.html', '📖', 'مجله تخصصی مو'),
    ('contact.html', '📞', 'تماس و شعب VIP')
]

def build_streamlined_header(current_page):
    # Desktop nav links
    nav_links = []
    for href, title in core_nav:
        is_active = (href == current_page or 
                     (current_page in ['product-detail.html', 'shop-homecare.html'] and href == 'shop.html') or 
                     (current_page in ['service-detail.html', 'bridal-packages.html', 'therapy-compare.html'] and href == 'services.html') or 
                     (current_page in ['academy-player.html', 'academy-exam.html', 'workshop-booking.html', 'careers-models.html'] and href == 'courses.html'))
        if is_active:
            nav_links.append(f'        <a href="{href}" aria-current="page" class="bg-[#d23284]/10 text-[#d23284] px-3 py-1.5 rounded-lg text-sm font-bold whitespace-nowrap shrink-0 transition-colors">{title}</a>')
        else:
            nav_links.append(f'        <a href="{href}" class="text-slate-600 hover:text-[#d23284] px-2 py-1.5 text-sm font-medium whitespace-nowrap shrink-0 transition-colors">{title}</a>')
    
    desktop_nav_html = '\n'.join(nav_links)

    # Drawer links
    drawer_links = []
    for href, icon, title in drawer_items:
        if href == current_page:
            cls = 'block px-4 py-2.5 rounded-xl text-sm font-bold text-[#d23284] bg-pink-50 hover:bg-[#ffe8ee] whitespace-nowrap'
        elif href == 'booking.html':
            cls = 'block px-4 py-2.5 rounded-xl text-sm font-bold text-[#b10e6b] bg-[#ffe8ee]/60 hover:bg-[#ffe8ee] whitespace-nowrap'
        else:
            cls = 'block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee] whitespace-nowrap'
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

      <!-- Action Cluster & Primary CTA (RTL End) -->
      <div class="flex items-center gap-2 sm:gap-2.5 shrink-0 whitespace-nowrap">
        <a href="services.html" aria-label="جستجوی خدمات" class="w-9 h-9 rounded-full flex items-center justify-center text-slate-600 hover:bg-pink-50 hover:text-[#d23284] transition-colors shrink-0">
          <span class="material-symbols-outlined text-[20px]">search</span>
        </a>

        <a href="cart.html" aria-label="سبد خرید" class="relative w-9 h-9 rounded-full flex items-center justify-center text-slate-600 hover:bg-pink-50 hover:text-[#d23284] transition-colors shrink-0">
          <span class="material-symbols-outlined text-[20px]">shopping_bag</span>
          <span class="absolute -top-1 -right-1 bg-[#b10e6b] text-white text-[10px] font-bold rounded-full w-4 h-4 flex items-center justify-center shadow-sm pointer-events-none">۲</span>
        </a>

        <!-- User Profile / Auth Trigger Button (Sleek Apple-Grade Icon Button) -->
        <a href="user-dashboard.html" aria-label="حساب کاربری" class="border border-[#debec8] bg-white hover:bg-[#fff5f8] text-slate-700 px-3 h-10 rounded-xl flex items-center gap-1.5 text-xs font-semibold whitespace-nowrap transition-all shadow-xs group shrink-0" title="حساب کاربری">
          <svg width="18" height="18" style="width:18px; height:18px;" class="w-4 h-4 text-[#d23284] group-hover:scale-110 transition-transform shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/>
          </svg>
          <span class="hidden sm:inline">حساب کاربری</span>
        </a>

        <!-- Online Booking Primary CTA -->
        <a href="booking.html" class="hidden md:inline-flex btn btn-primary h-10 px-4 rounded-xl text-xs sm:text-sm font-semibold whitespace-nowrap shadow-sm shrink-0">
          <span>رزرو آنلاین نوبت</span>
          <span class="material-symbols-outlined text-[17px]">calendar_month</span>
        </a>

        <!-- Mobile Hamburger Button -->
        <button id="mobile-menu-btn" aria-label="منوی موبایل" class="lg:hidden w-10 h-10 rounded-xl flex items-center justify-center text-slate-700 hover:bg-pink-50 transition-all shrink-0">
          <span class="material-symbols-outlined text-[24px]">menu</span>
        </button>
      </div>
    </div>

    <!-- Mobile Dropdown Navigation Drawer -->
    <div id="mobile-nav-drawer" class="lg:hidden hidden border-t border-[#debec8]/50 bg-white/98 backdrop-blur-2xl shadow-xl px-4 py-4 space-y-1">
{drawer_links_html}
      <div class="my-2 border-t border-[#debec8]/40"></div>
      <a href="user-dashboard.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#d23284] hover:bg-[#ffe8ee] whitespace-nowrap">👤 حساب کاربری</a>
    </div>
  </header>'''
    return header_html

header_regex = re.compile(r'<!-- PERSISTENT STICKY HEADER.*?<header class="app-header.*?/header>', re.DOTALL)
simple_header_regex = re.compile(r'<header class="app-header.*?/header>', re.DOTALL)

for page in public_pages:
    path = os.path.join('frontend', page)
    if not os.path.exists(path):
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
