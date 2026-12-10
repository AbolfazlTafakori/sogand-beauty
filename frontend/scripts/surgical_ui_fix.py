import os
import re
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

frontend_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"

def get_apple_header(active_file):
    nav_links = [
        ('index.html', 'صفحه اصلی'),
        ('services.html', 'خدمات سالن'),
        ('booking.html', 'رزرو آنلاین'),
        ('shop.html', 'فروشگاه هوم‌کر'),
        ('hair-quiz.html', 'کوئیز مو'),
        ('academy-player.html', 'آکادمی'),
        ('vip-club.html', 'باشگاه VIP'),
        ('admin-reception.html', 'مدیریت سالن'),
    ]

    nav_items_html = []
    for href, label in nav_links:
        is_active = (href == active_file) or (href == 'index.html' and active_file == '')
        if href == 'admin-reception.html':
            if is_active:
                nav_items_html.append(
                    f'<a href="{href}" class="border border-[#d23284] bg-[#d23284]/10 text-[#d23284] px-3 py-1.5 rounded-lg text-xs font-semibold whitespace-nowrap transition-colors mr-1">{label}</a>'
                )
            else:
                nav_items_html.append(
                    f'<a href="{href}" class="border border-slate-200 bg-slate-50 hover:bg-slate-100 hover:text-slate-900 text-slate-700 px-3 py-1.5 rounded-lg text-xs font-medium whitespace-nowrap transition-colors mr-1">{label}</a>'
                )
        else:
            if is_active:
                nav_items_html.append(
                    f'<a href="{href}" aria-current="page" class="bg-[#d23284]/10 text-[#d23284] px-3 py-1.5 rounded-lg text-sm font-semibold whitespace-nowrap transition-colors">{label}</a>'
                )
            else:
                nav_items_html.append(
                    f'<a href="{href}" class="text-slate-600 hover:text-[#d23284] hover:bg-pink-50/50 px-3 py-1.5 rounded-lg text-sm font-medium whitespace-nowrap transition-colors">{label}</a>'
                )
    
    desktop_nav = "\n        ".join(nav_items_html)

    return f"""  <!-- 1. PERSISTENT STICKY HEADER (72px, Apple/Linear Glassmorphic) -->
  <header class="app-header sticky top-0 z-50 w-full bg-white/90 backdrop-blur-md border-b border-[#debec8]/50 shadow-[0_1px_12px_rgba(210,50,132,0.04)] h-[72px]">
    <div class="h-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between gap-4">
      
      <!-- Brand Logo & Identity (RTL Start) -->
      <a href="index.html" class="flex items-center gap-3 shrink-0 rounded-2xl focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#d23284]">
        <img alt="سالن و آکادمی سوگند" class="h-8 md:h-9 w-auto object-contain" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBgThp5O9f6Tn2uDjsALJrL_AWXJFNmkF7Udx2Gm4XoyYzrIo_j9APD9SnVgvgyqtxWZFeCEHGum8NiA7jWDXAs9UaKcuDXoMdbVaHb6E2A0uQejv8ws7J83ACQtx6Dt3KF8nsTsNqvhfha23KzO7t8RAhfayA2HJ30JxgVjUgJBQD7mbXdeLXirNWW4Zgu8fO1jm2K7Udlqjin26ozTm4e-AeSTXodqzh04z6h158LMIdJPdpGAcX9gw" />
        <div class="flex flex-col text-right">
          <span class="text-base font-extrabold text-[#28161d] leading-tight whitespace-nowrap">سالن و آکادمی سوگند</span>
          <span class="text-xs text-[#574048] font-medium hidden sm:inline whitespace-nowrap">مرکز تخصصی مو، ناخن و مژه</span>
        </div>
      </a>

      <!-- Desktop Navigation Links (Single Line, whitespace-nowrap, Apple/Linear active pill) -->
      <nav class="hidden lg:flex items-center gap-1.5 xl:gap-2.5 whitespace-nowrap" aria-label="ناوبری اصلی">
        {desktop_nav}
      </nav>

      <!-- Action Cluster & Primary CTA (RTL End) -->
      <div class="flex items-center gap-2.5 shrink-0 whitespace-nowrap">
        <a href="services.html" aria-label="جستجوی خدمات" class="w-9 h-9 rounded-full flex items-center justify-center text-slate-600 hover:bg-pink-50 hover:text-[#d23284] transition-colors">
          <span class="material-symbols-outlined text-[20px]">search</span>
        </a>

        <a href="cart.html" aria-label="سبد خرید" class="relative w-9 h-9 rounded-full flex items-center justify-center text-slate-600 hover:bg-pink-50 hover:text-[#d23284] transition-colors">
          <span class="material-symbols-outlined text-[20px]">shopping_bag</span>
          <span class="absolute -top-1 -right-1 bg-[#b10e6b] text-white text-[10px] font-bold rounded-full w-4 h-4 flex items-center justify-center shadow-sm pointer-events-none">۲</span>
        </a>

        <a href="booking.html" class="hidden sm:inline-flex btn btn-primary h-10 px-4 rounded-xl text-sm font-medium whitespace-nowrap shadow-sm">
          <span>رزرو آنلاین نوبت</span>
          <span class="material-symbols-outlined text-[18px]">calendar_month</span>
        </a>

        <!-- Mobile Hamburger Button (44x44px touch target) -->
        <button id="mobile-menu-btn" aria-label="منوی موبایل" class="lg:hidden w-10 h-10 rounded-xl flex items-center justify-center text-slate-700 hover:bg-pink-50 transition-all">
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
      <a href="admin-reception.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#795649] bg-[#ffd0bf]/40 hover:bg-[#ffd0bf]/80 whitespace-nowrap">💼 ورود به پنل مدیریت سالن</a>
    </div>
  </header>"""

# 1. Update Header across all 27 HTML files
html_files = [f for f in os.listdir(frontend_dir) if f.endswith('.html')]
print(f"Updating Header across {len(html_files)} files...")

for hf in html_files:
    file_path = os.path.join(frontend_dir, hf)
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    new_header = get_apple_header(hf)
    # Replace <header ...>...</header>
    updated_content = re.sub(r'<!-- 1\. PERSISTENT STICKY HEADER.*?<!-- Mobile Dropdown Navigation Drawer -->\s*<div id="mobile-nav-drawer".*?</div>\s*</header>', new_header, content, flags=re.DOTALL)
    if updated_content == content:
        # Fallback regex
        updated_content = re.sub(r'<header\b[^>]*>.*?</header>', new_header, content, flags=re.DOTALL)
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(updated_content)

print("Header successfully updated across all files!")
