import os
import re
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

frontend_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"
raw_dir = os.path.join(frontend_dir, "raw_designs")

with open(os.path.join(frontend_dir, "pages_manifest.json"), "r", encoding="utf-8") as f:
    pages_manifest = json.load(f)

PATH_TO_URL = {
    'home': 'index.html',
    'صفحه-اصلی': 'index.html',
    'service-detail': 'service-detail.html',
    'services-pricing': 'services.html',
    'salon-services': 'services.html',
    'خدمات-و-منوی-سالن': 'services.html',
    'service-menu-pricing': 'services.html',
    'booking-wizard': 'booking.html',
    'booking-calendar': 'booking.html',
    'appointments-schedule': 'booking.html',
    'shop': 'shop.html',
    'product-store': 'shop.html',
    'فروشگاه-محصولات-مراقبت-خانگی-بعد-از-تراپی': 'shop-homecare.html',
    'product-detail': 'product-detail.html',
    'cart': 'cart.html',
    'cart-checkout': 'cart.html',
    'academy-lms': 'academy-player.html',
    'courses-and-workshops': 'academy-player.html',
    'courses-academy-lms': 'academy-player.html',
    'ورکشاپ‌ها-و-آکادمی': 'workshop-booking.html',
    'course-builder': 'workshop-booking.html',
    'user-dashboard': 'vip-club.html',
    'user-panel': 'vip-club.html',
    'vip-profile': 'vip-club.html',
    'marketing-loyalty': 'vip-club.html',
    'loyalty-discounts': 'vip-club.html',
    'ai-hair-analysis': 'hair-quiz.html',
    'hair-diagnostic-quiz': 'hair-quiz.html',
    'مقایسه-زنده-و-هوشمند-تراپی‌های-مو': 'therapy-compare.html',
    'پکیج‌های-عروس-و-vip-گلَس-دریم': 'bridal-packages.html',
    'راهنمای-نصب-وب‌اپلیکیشن-و-وب‌نوتیفیکیشن': 'pwa-install.html',
    'ثبت‌نام-مدل-آموزشی-و-جذب-همکار': 'careers-models.html',
    'dashboard': 'admin-reception.html',
    'main-dashboard': 'admin-reception.html',
    'admin-dashboard': 'admin-reception.html',
    'desk-dashboard': 'admin-reception.html',
    'master-calendar': 'admin-calendar.html',
    'appointments-clients': 'staff-shifts.html',
    'commissions-earnings': 'staff-portal.html',
    'service-portfolio': 'staff-portal.html',
    'masterclass-sessions': 'staff-portal.html',
    'dashboard-overview': 'staff-portal.html',
    'client-records': 'staff-portal.html',
    'clients-crm': 'client-crm.html',
    'client-crm': 'client-crm.html',
    'crm-client-management': 'client-crm.html',
    'pos-finance': 'pos-cashier.html',
    'pos-staff-settlement': 'pos-cashier.html',
    'finance-commission': 'staff-commission.html',
    'inventory-stock': 'inventory.html',
    'certificates': 'academy-exam.html',
    'students-certificates': 'academy-exam.html',
    'certificate-verification': 'academy-exam.html',
    'about-us': 'index.html#about-us',
    'system-settings': 'admin-reception.html',
    'salon-settings': 'admin-reception.html',
    'support': 'vip-club.html',
    'portfolio-blog': 'services.html',
    'gallery-articles': 'services.html'
}

def generate_header(active_file):
    nav_links = [
        ('index.html', 'صفحه اصلی'),
        ('services.html', 'خدمات سالن'),
        ('booking.html', 'رزرو آنلاین'),
        ('shop.html', 'فروشگاه هوم‌کر'),
        ('hair-quiz.html', 'کوئیز مو'),
        ('academy-player.html', 'آکادمی'),
        ('vip-club.html', 'باشگاه VIP'),
        ('admin-reception.html', 'مدیریت'),
    ]

    nav_items_html = []
    for href, label in nav_links:
        is_active = (href == active_file) or (href == 'index.html' and active_file == '')
        if is_active:
            nav_items_html.append(
                f'<a href="{href}" aria-current="page" class="px-3.5 py-2 rounded-full text-sm font-bold bg-[#d23284] text-white shadow-sm transition-all">{label}</a>'
            )
        else:
            if href == 'admin-reception.html':
                nav_items_html.append(
                    f'<a href="{href}" class="px-3.5 py-2 rounded-full text-sm font-semibold transition-all bg-[#ffd0bf]/40 text-[#795649] hover:bg-[#ffd0bf]">{label}</a>'
                )
            else:
                nav_items_html.append(
                    f'<a href="{href}" class="px-3.5 py-2 rounded-full text-sm font-semibold text-[#574048] hover:bg-[#ffe8ee] hover:text-[#b10e6b] transition-all">{label}</a>'
                )
    
    desktop_nav = "\n      ".join(nav_items_html)

    return f"""  <!-- 1. PERSISTENT UNIFIED HEADER -->
  <header class="app-header sticky top-0 z-50 w-full bg-white/95 backdrop-blur-xl border-b border-[#debec8]/50 shadow-[0_2px_16px_rgba(210,50,132,0.06)]">
    <div class="h-20 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between gap-4">
      
      <!-- Brand Logo & Slogan -->
      <a href="index.html" class="flex items-center gap-3 shrink-0 rounded-2xl focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#d23284]">
        <img alt="سالن و آکادمی سوگند" class="h-8 md:h-9 w-auto object-contain" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBgThp5O9f6Tn2uDjsALJrL_AWXJFNmkF7Udx2Gm4XoyYzrIo_j9APD9SnVgvgyqtxWZFeCEHGum8NiA7jWDXAs9UaKcuDXoMdbVaHb6E2A0uQejv8ws7J83ACQtx6Dt3KF8nsTsNqvhfha23KzO7t8RAhfayA2HJ30JxgVjUgJBQD7mbXdeLXirNWW4Zgu8fO1jm2K7Udlqjin26ozTm4e-AeSTXodqzh04z6h158LMIdJPdpGAcX9gw" />
        <div class="flex flex-col text-right">
          <span class="text-base font-extrabold text-[#28161d] leading-tight">سالن و آکادمی سوگند</span>
          <span class="text-xs text-[#574048] font-medium hidden sm:inline">مرکز تخصصی مو، ناخن و مژه</span>
        </div>
      </a>

      <!-- Desktop Nav -->
      <nav class="hidden lg:flex items-center gap-1 xl:gap-2" aria-label="ناوبری اصلی">
      {desktop_nav}
      </nav>

      <!-- Action Cluster -->
      <div class="flex items-center gap-2 sm:gap-3 shrink-0">
        <a href="services.html" aria-label="جستجوی خدمات" class="w-10 h-10 rounded-full flex items-center justify-center text-[#574048] hover:bg-[#ffe8ee] hover:text-[#28161d] transition-all">
          <span class="material-symbols-outlined text-[22px]">search</span>
        </a>

        <a href="cart.html" aria-label="سبد خرید" class="relative w-10 h-10 rounded-full flex items-center justify-center text-[#574048] hover:bg-[#ffe8ee] hover:text-[#28161d] transition-all">
          <span class="material-symbols-outlined text-[22px]">shopping_bag</span>
          <span class="absolute top-1 left-1 bg-[#b10e6b] text-white text-[10px] font-bold rounded-full w-4 h-4 flex items-center justify-center shadow-sm">۲</span>
        </a>

        <a href="booking.html" class="hidden sm:inline-flex btn btn-primary btn-sm md:btn-md btn-pill">
          <span>رزرو آنلاین نوبت</span>
          <span class="material-symbols-outlined text-sm">calendar_month</span>
        </a>

        <!-- Mobile Hamburger Button -->
        <button id="mobile-menu-btn" aria-label="منوی موبایل" class="lg:hidden w-10 h-10 rounded-full flex items-center justify-center text-[#574048] hover:bg-[#ffe8ee] transition-all">
          <span class="material-symbols-outlined text-[24px]">menu</span>
        </button>
      </div>
    </div>

    <!-- Mobile Dropdown Navigation Drawer -->
    <div id="mobile-nav-drawer" class="lg:hidden hidden border-t border-[#debec8]/40 bg-white/98 backdrop-blur-2xl shadow-xl px-4 py-4 space-y-1">
      <a href="index.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee]">🌸 صفحه اصلی</a>
      <a href="services.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee]">✨ خدمات و قیمت‌ها</a>
      <a href="booking.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#b10e6b] bg-[#ffe8ee]/60 hover:bg-[#ffe8ee]">📅 رزرو آنلاین نوبت VIP</a>
      <a href="shop.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee]">🛍️ فروشگاه هوم‌کر مو</a>
      <a href="hair-quiz.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee]">🔬 کوئیز هوشمند سلامت مو</a>
      <a href="therapy-compare.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee]">⚖️ مقایسه زنده تراپی‌ها</a>
      <a href="academy-player.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee]">🎓 آکادمی و دوره‌های آموزشی</a>
      <a href="vip-club.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee]">👑 باشگاه مشتریان VIP</a>
      <div class="my-2 border-t border-[#debec8]/40"></div>
      <a href="admin-reception.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#795649] bg-[#ffd0bf]/40 hover:bg-[#ffd0bf]/80">💼 ورود به پنل مدیریت سالن</a>
    </div>
  </header>"""

def generate_footer():
    return """  <!-- 3. PERSISTENT UNIFIED FOOTER -->
  <footer class="app-footer w-full bg-[#ffe8ee] border-t border-[#debec8]/60 mt-auto relative z-10">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12 md:py-16">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 lg:gap-12 text-right">
        
        <!-- Col 1: Brand & Accreditation -->
        <div class="space-y-4">
          <div class="flex items-center gap-3">
            <img alt="سالن و آکادمی سوگند" class="h-8 md:h-9 w-auto object-contain" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBgThp5O9f6Tn2uDjsALJrL_AWXJFNmkF7Udx2Gm4XoyYzrIo_j9APD9SnVgvgyqtxWZFeCEHGum8NiA7jWDXAs9UaKcuDXoMdbVaHb6E2A0uQejv8ws7J83ACQtx6Dt3KF8nsTsNqvhfha23KzO7t8RAhfayA2HJ30JxgVjUgJBQD7mbXdeLXirNWW4Zgu8fO1jm2K7Udlqjin26ozTm4e-AeSTXodqzh04z6h158LMIdJPdpGAcX9gw" />
            <span class="text-lg font-extrabold text-[#28161d]">سالن و آکادمی سوگند</span>
          </div>
          <p class="text-sm text-[#574048] leading-relaxed">
            تخصصی‌ترین مرکز خدمات احیا، صافی و کراتین مو، رنگ و لایت‌های ترکیبی روسی و آکادمی بین‌المللی با اعطای مدرک معتبر انگلستان QAL.
          </p>
          <div class="inline-flex items-center gap-2 bg-white/80 px-3 py-1.5 rounded-full border border-[#d23284]/20 text-xs font-bold text-[#b10e6b]">
            <span class="material-symbols-outlined text-sm">verified</span>
            <span>دارای سرتیفیکیت رسمی QAL انگلیس</span>
          </div>
        </div>

        <!-- Col 2: Services -->
        <div class="space-y-3">
          <h3 class="text-base font-bold text-[#28161d] mb-4">خدمات تخصصی سالن</h3>
          <ul class="space-y-2 text-sm text-[#574048]">
            <li><a href="services.html" class="hover:text-[#b10e6b] transition-colors">نانوبوتاکس و هیدروتراپی مو</a></li>
            <li><a href="services.html" class="hover:text-[#b10e6b] transition-colors">رنگ و لایت روسی، آمبره و بالیاژ</a></li>
            <li><a href="services.html" class="hover:text-[#b10e6b] transition-colors">کراتین گیاهی بدون قرنطینه</a></li>
            <li><a href="bridal-packages.html" class="hover:text-[#b10e6b] transition-colors">پکیج‌های فوق تخصصی عروس VIP</a></li>
            <li><a href="therapy-compare.html" class="hover:text-[#b10e6b] transition-colors">مقایسه هوشمند تراپی‌های مو</a></li>
          </ul>
        </div>

        <!-- Col 3: Academy & Workplaces -->
        <div class="space-y-3">
          <h3 class="text-base font-bold text-[#28161d] mb-4">آکادمی و آموزش</h3>
          <ul class="space-y-2 text-sm text-[#574048]">
            <li><a href="academy-player.html" class="hover:text-[#b10e6b] transition-colors">سامانه آموزش مجازی هنرجویان</a></li>
            <li><a href="workshop-booking.html" class="hover:text-[#b10e6b] transition-colors">ورکشاپ‌های تخصصی حضوری</a></li>
            <li><a href="academy-exam.html" class="hover:text-[#b10e6b] transition-colors">آزمون جامع و استعلام مدارک</a></li>
            <li><a href="careers-models.html" class="hover:text-[#b10e6b] transition-colors">ثبت‌نام مدل آموزشی و جذب همکار</a></li>
            <li><a href="vip-club.html" class="hover:text-[#b10e6b] transition-colors">باشگاه مشتریان و امتیازات شکوفه</a></li>
          </ul>
        </div>

        <!-- Col 4: Contact & Working Hours -->
        <div class="space-y-3">
          <h3 class="text-base font-bold text-[#28161d] mb-4">ارتباط و ساعات کاری</h3>
          <div class="space-y-2 text-sm text-[#574048]">
            <p class="flex items-center gap-2">
              <span class="material-symbols-outlined text-base text-[#b10e6b]">schedule</span>
              <span>شنبه تا پنج‌شنبه: ۱۰:۰۰ الی ۱۹:۰۰</span>
            </p>
            <p class="flex items-center gap-2">
              <span class="material-symbols-outlined text-base text-[#b10e6b]">phone</span>
              <span dir="ltr">۰۲۱ - ۲۲ ۰۰ ۰۰ ۰۰</span>
            </p>
            <p class="flex items-center gap-2">
              <span class="material-symbols-outlined text-base text-[#b10e6b]">location_on</span>
              <span>تهران، زعفرانیه، خیابان آصف، مجتمع تجاری لوکس</span>
            </p>
            <div class="pt-2">
              <a href="booking.html" class="btn btn-primary btn-sm w-full">
                <span>رزرو فوری نوبت سالن</span>
                <span class="material-symbols-outlined text-sm">arrow_back</span>
              </a>
            </div>
          </div>
        </div>
      </div>

      <!-- Sub-footer Bottom Bar -->
      <div class="mt-12 pt-6 border-t border-[#debec8]/50 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-[#574048]">
        <p>© ۱۴۰۳ تمامی حقوق مادی و معنوی متعلق به سالن زیبایی و آکادمی سوگند می‌باشد.</p>
        <div class="flex items-center gap-4">
          <a href="pwa-install.html" class="hover:text-[#b10e6b] transition-colors">نصب اپلیکیشن سالن (PWA)</a>
          <span>•</span>
          <a href="vip-club.html" class="hover:text-[#b10e6b] transition-colors">قوانین و حریم خصوصی</a>
          <span>•</span>
          <a href="admin-reception.html" class="hover:text-[#b10e6b] transition-colors">ورود همکاران</a>
        </div>
      </div>
    </div>
  </footer>"""

def build_head(title, desc):
    return f"""<!DOCTYPE html>
<html dir="rtl" lang="fa">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} | سالن و آکادمی تخصصی زیبایی سوگند</title>
  
  <!-- Enterprise Security & Meta Tags -->
  <meta http-equiv="X-Content-Type-Options" content="nosniff" />
  <meta name="referrer" content="strict-origin-when-cross-origin" />
  <meta name="robots" content="index, follow" />
  <meta name="description" content="{desc}" />

  <!-- Typography: Official Google Font Vazirmatn & Material Symbols -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet" />
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200" rel="stylesheet" />

  <!-- Tailwind CSS Engine & Global Theme -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      darkMode: "class",
      theme: {{
        extend: {{
          colors: {{
            primary: "#b10e6b",
            "primary-container": "#d23284",
            "primary-fixed": "#ffd9e4",
            "primary-fixed-dim": "#ffb0cd",
            "on-primary": "#ffffff",
            "on-primary-container": "#fffbff",
            secondary: "#795649",
            "secondary-container": "#ffd0bf",
            "on-secondary": "#ffffff",
            "on-secondary-container": "#7a574a",
            tertiary: "#38645c",
            "tertiary-container": "#517d75",
            "on-tertiary": "#ffffff",
            "on-tertiary-container": "#f4fffb",
            surface: "#fff8f8",
            "surface-container": "#ffe8ee",
            "surface-container-low": "#fff0f3",
            "surface-container-high": "#ffe0ea",
            "surface-container-highest": "#fadae4",
            "on-surface": "#28161d",
            "on-surface-variant": "#574048",
            background: "#fff8f8",
            outline: "#8b7079",
            "outline-variant": "#debec8"
          }},
          fontFamily: {{
            sans: ["Vazirmatn", "sans-serif"]
          }}
        }}
      }}
    }};
  </script>
  <link rel="stylesheet" href="src/css/theme.css" />
  <script type="module" src="src/js/main.js"></script>
  <script type="module" src="src/js/navigator.js"></script>
</head>"""

print(f"Starting architectural refactoring for {len(pages_manifest)} production pages...")

for p in pages_manifest:
    filename = p["filename"]
    title = p["title"]
    desc = p["desc"]
    raw_path = os.path.join(raw_dir, p["raw"])

    if not os.path.exists(raw_path):
        print(f"Warning: {raw_path} not found!")
        continue

    with open(raw_path, "r", encoding="utf-8") as rf:
        raw_html = rf.read()

    # 1. Map data-path attributes and raw hrefs to real production URLs
    for path_key, target_url in PATH_TO_URL.items():
        pattern = rf'data-path="{re.escape(path_key)}"'
        if re.search(pattern, raw_html):
            raw_html = re.sub(
                rf'(<a\s+[^>]*?data-path="{re.escape(path_key)}"[^>]*?)\bhref="[^"]*?"',
                rf'\1href="{target_url}"',
                raw_html
            )
            raw_html = re.sub(
                rf'(<a\s+[^>]*?\bhref="[^"]*?"[^>]*?)\bdata-path="{re.escape(path_key)}"',
                rf'<a href="{target_url}" data-path="{path_key}"',
                raw_html
            )
        # Direct href replacement for relative stitch paths
        raw_html = re.sub(
            rf'\bhref="{re.escape(path_key)}"',
            rf'href="{target_url}"',
            raw_html
        )

    # 2. Extract <aside> if present (Admin / Dashboard / Academy layout)
    aside_match = re.search(r'<aside\b[^>]*>(.*?)</aside>', raw_html, re.DOTALL)
    aside_content = ""
    if aside_match:
        aside_inner = aside_match.group(1)
        # Clean inner aside links and classes
        aside_inner = re.sub(r'data-path="([^"]+)"', lambda m: f'href="{PATH_TO_URL.get(m.group(1), m.group(1))}"', aside_inner)
        aside_content = f"""<aside class="w-full lg:w-64 xl:w-72 shrink-0 card p-4 space-y-4 lg:sticky lg:top-24">
          {aside_inner}
        </aside>"""

    # 3. Extract core content from <main>
    main_match = re.search(r'<main\b[^>]*>(.*?)</main>', raw_html, re.DOTALL)
    if main_match:
        main_inner = main_match.group(1)
    else:
        # Fallback if no main tag: extract body content
        body_match = re.search(r'<body\b[^>]*>(.*?)</body>', raw_html, re.DOTALL)
        main_inner = body_match.group(1) if body_match else raw_html

    # Remove any existing headers and footers from within extracted content
    main_inner = re.sub(r'<header\b[^>]*>.*?</header>', '', main_inner, flags=re.DOTALL)
    main_inner = re.sub(r'<footer\b[^>]*>.*?</footer>', '', main_inner, flags=re.DOTALL)
    main_inner = re.sub(r'<aside\b[^>]*>.*?</aside>', '', main_inner, flags=re.DOTALL)

    # 4. Clean up layout shifts, arbitrary margins, and fixed width artifacts
    main_inner = re.sub(r'\b(pt-\[84px\]|pt-16|pt-20|pt-24|pt-\[137px\])\b', '', main_inner)
    main_inner = re.sub(r'\b(mr-72|pr-72|right-72|left-0)\b', '', main_inner)
    main_inner = re.sub(r'\b(max-w-\[1280px\]|max-w-\[1180px\]|w-\[1280px\]|w-\[1180px\])\b', 'w-full', main_inner)
    main_inner = re.sub(r'\b(px-margin-mobile|px-margin|gutter-mobile|py-space-lg|py-space-xl|py-space-md|mb-space-lg|mb-space-md)\b', 'py-6 px-4 md:px-0', main_inner)
    main_inner = re.sub(r'style="[^"]*margin-top:\s*137px[^"]*"', '', main_inner)

    # 5. Connect buttons and forms to standard design system
    # Map primary CTA buttons
    main_inner = re.sub(r'\b(bg-primary|bg-primary-container)\b\s+(hover:[^\s]+)?\s*(text-on-primary|text-white)', 'btn btn-primary', main_inner)

    # 6. Assemble the Unified Page View
    header_html = generate_header(filename)
    footer_html = generate_footer()
    head_html = build_head(title, desc)

    if aside_content:
        # Workspace layout inside max-w-7xl
        page_body = f"""  <!-- Ambient Dream Lighting Blobs -->
  <div class="pointer-events-none fixed inset-0 z-0 overflow-hidden" aria-hidden="true">
    <div class="absolute -top-32 right-1/4 h-96 w-96 rounded-full bg-pink-100/50 blur-3xl"></div>
    <div class="absolute top-1/3 -left-20 h-96 w-96 rounded-full bg-rose-100/30 blur-3xl"></div>
  </div>

{header_html}

  <!-- UNIFIED WORKSPACE MAIN CONTAINER -->
  <main class="app-main flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-12 relative z-10">
    <div class="flex flex-col lg:flex-row gap-8 items-start w-full">
      {aside_content}
      <div class="flex-1 min-w-0 w-full space-y-6">
        {main_inner}
      </div>
    </div>
  </main>

{footer_html}"""
    else:
        # Standard Public Page layout inside max-w-7xl
        page_body = f"""  <!-- Ambient Dream Lighting Blobs -->
  <div class="pointer-events-none fixed inset-0 z-0 overflow-hidden" aria-hidden="true">
    <div class="absolute -top-32 right-1/4 h-96 w-96 rounded-full bg-pink-100/50 blur-3xl"></div>
    <div class="absolute top-1/3 -left-20 h-96 w-96 rounded-full bg-rose-100/30 blur-3xl"></div>
  </div>

{header_html}

  <!-- UNIFIED PUBLIC MAIN CONTAINER -->
  <main class="app-main flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-12 relative z-10">
    {main_inner}
  </main>

{footer_html}"""

    # Preserve special high-fidelity custom polish for index.html if desired
    if filename == "index.html":
        # Keep index.html's hero and sections, just wrap inside the unified shell
        with open(os.path.join(frontend_dir, "index.html"), "r", encoding="utf-8") as f_idx:
            curr_idx = f_idx.read()
        idx_main = re.search(r'<main\b[^>]*>(.*?)</main>', curr_idx, re.DOTALL)
        if idx_main:
            clean_idx_main = idx_main.group(1)
            # Remove pt-24 or similar
            clean_idx_main = re.sub(r'\bpt-24\b', '', clean_idx_main)
            page_body = f"""  <!-- Ambient Dream Lighting Blobs -->
  <div class="pointer-events-none fixed inset-0 z-0 overflow-hidden" aria-hidden="true">
    <div class="absolute -top-32 right-1/4 h-96 w-96 rounded-full bg-pink-100/50 blur-3xl"></div>
    <div class="absolute top-1/3 -left-20 h-96 w-96 rounded-full bg-rose-100/30 blur-3xl"></div>
  </div>

{header_html}

  <!-- UNIFIED PUBLIC MAIN CONTAINER -->
  <main class="app-main flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-12 relative z-10">
    {clean_idx_main}
  </main>

{footer_html}"""

    final_html = f"""{head_html}
<body class="app-shell antialiased min-h-screen flex flex-col bg-background text-on-surface">
{page_body}
</body>
</html>"""

    out_file = os.path.join(frontend_dir, filename)
    with open(out_file, "w", encoding="utf-8") as out_f:
        out_f.write(final_html)

    print(f"Refactored: {filename} ({len(final_html)} bytes) -> Unified Layout Shell Applied")

print("\nALL 27 PRODUCTION HTML PAGES REFACTORED INTO UNIFIED LAYOUT SHELL!")
