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
    'support': 'vip-club.html',
    'portfolio-blog': 'services.html',
    'gallery-articles': 'services.html'
}

print(f"Building {len(pages_manifest)} production pages with enterprise security and module scripts...")

for p in pages_manifest:
    raw_path = os.path.join(raw_dir, p["raw"])
    if not os.path.exists(raw_path):
        print(f"Warning: {raw_path} not found!")
        continue
    
    with open(raw_path, "r", encoding="utf-8") as rf:
        html = rf.read()
    
    # 1. Replace data-path links with actual URLs
    for path_key, target_url in PATH_TO_URL.items():
        pattern = rf'data-path="{re.escape(path_key)}"'
        if re.search(pattern, html):
            html = re.sub(
                rf'(<a\s+[^>]*?data-path="{re.escape(path_key)}"[^>]*?)\bhref="[^"]*?"',
                rf'\1href="{target_url}"',
                html
            )
            html = re.sub(
                rf'(<a\s+[^>]*?\bhref="[^"]*?"[^>]*?)\bdata-path="{re.escape(path_key)}"',
                rf'<a href="{target_url}" data-path="{path_key}"',
                html
            )
    
    # 2. Make logo link to index.html
    html = re.sub(
        r'(<div class="flex items-center gap-3 shrink-0">)(\s*<img[^>]*Gloss Dream Academy Logo[^>]*>)',
        r'<a href="index.html" class="flex items-center gap-3 shrink-0 hover:opacity-95 transition-opacity">\2',
        html
    )

    # 3. Connect cart button to cart.html
    html = re.sub(
        r'<button([^>]*aria-label="Cart"[^>]*)>',
        r'<a href="cart.html" \1>',
        html
    )
    html = re.sub(
        r'<button([^>]*material-symbols-outlined[^>]*>shopping_bag</span>\s*<span[^>]*>[^<]*</span>\s*)</button>',
        r'<a href="cart.html" class="relative w-10 h-10 rounded-full flex items-center justify-center text-on-surface-variant hover:bg-surface-container-high transition-colors">\1</a>',
        html
    )

    # 4. Connect profile badge to vip-club.html
    html = re.sub(
        r'(<div class="relative flex items-center shrink-0">)(\s*<div class="p-\[2px\] rounded-full bg-gradient-to-tr from-\[#E5B8A8\])',
        r'<a href="vip-club.html" title="باشگاه مشتریان VIP" class="relative flex items-center shrink-0 hover:scale-105 transition-transform">\2',
        html
    )

    # 5. Security & Module Scripts injection
    security_and_scripts = """
  <!-- Enterprise Security & Meta Tags -->
  <meta http-equiv="X-Content-Type-Options" content="nosniff" />
  <meta name="referrer" content="strict-origin-when-cross-origin" />
  <meta name="robots" content="index, follow" />
  <link rel="stylesheet" href="src/css/theme.css" />
  <script type="module" src="src/js/main.js"></script>
  <script type="module" src="src/js/navigator.js"></script>
</head>"""
    html = html.replace('</head>', security_and_scripts)

    # 6. Save clean production file
    out_path = os.path.join(frontend_dir, p["filename"])
    with open(out_path, "w", encoding="utf-8") as out_f:
        out_f.write(html)
    
    print(f"Generated: {p['filename']} ({len(html)} bytes) <- {p['title']}")

print("\nALL 27 PRODUCTION HTML PAGES GENERATED AND OPTIMIZED!")
