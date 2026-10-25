import os
import re
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

frontend_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"
raw_dir = os.path.join(frontend_dir, "raw_designs")
manifest_path = os.path.join(frontend_dir, "manifest.json")

with open(manifest_path, "r", encoding="utf-8") as f:
    manifest = json.load(f)

# Mapping from raw filename prefix or id to clean route filename and category
# Format: index -> (clean_filename, category, display_title, description)
PAGE_MAP = {
    1: ("cart.html", "customer", "سبد خرید هوشمند و نوبت‌های من", "مدیریت سبد خرید محصولات هوم‌کر، خدمات انتخاب‌شده و درگاه پرداخت"),
    2: ("review-rewards.html", "customer", "ثبت نظر و پاداش باشگاه مشتریان", "امتیازدهی به خدمات، ارسال نظرات و دریافت امتیاز شکوفه"),
    3: ("service-detail.html", "customer", "جزئیات خدمت کراتین و احیای ابریشمی", "توضیحات تکمیلی، مراحل درمان، گارانتی سلامت مو و رزرو مستقیم"),
    4: ("academy-player.html", "academy", "پلیر تخصصی دوره‌های آکادمی", "سامانه آموزش آنلاین، تماشای سرفصل‌ها و دانلود منابع آموزشی"),
    5: ("admin-reception.html", "admin", "داشبورد مدیریت و پذیرش سالن", "میز پذیرش، صف نوبت‌های زنده، درآمد روزانه و وضعیت صندلی‌ها"),
    6: ("shop-homecare.html", "customer", "فروشگاه محصولات مراقبت خانگی", "هوم‌کر تخصصی بعد از کراتین و دکلره با فیلتر برندهای معتبر"),
    7: ("shop.html", "customer", "فروشگاه تخصصی محصولات و متریال مو", "کاتالوگ کامل محصولات، ماسک، روغن و مکمل‌های احیا"),
    8: ("staff-commission.html", "admin", "صندوق تسویه و پورسانت پرسنل", "محاسبه درصد پورسانت آرتیست‌ها، ثبت انعام و تسویه حساب"),
    9: ("inventory.html", "admin", "مدیریت انبار متریال و موجودی مخازن", "پایش گرمی مواد، رنگ مو، پودر پلکس و هشدارهای کسری موجودی"),
    10: ("hair-quiz.html", "customer", "تست هوشمند مشاوره و آنالیز مو", "کوئیز چندمرحله‌ای تریکولوژی، تشخیص نوع آسیب و نسخه درمانی اختصاصی"),
    11: ("index.html", "customer", "صفحه اصلی سالن و آکادمی", "لندینگ پیج اصلی با معرفی لاین‌ها، افتخارات، اسلایدرها و دسترسی‌ها"),
    12: ("booking.html", "customer", "ویزارد ۴ مرحله‌ای رزرو نوبت آنلاین", "انتخاب لاین تخصصی، مستر دلخواه، تاریخ و ساعت و ودیعه آنلاین"),
    13: ("staff-portal.html", "admin", "پنل اختصاصی پرسنل و آرتیست‌ها", "پرتال پرسنلی شامل جدول نوبت‌ها، لیست مراجعین و رتبه عملکرد"),
    14: ("product-detail.html", "customer", "جزئیات محصول اولاپلکس No.3", "صفحه اختصاصی کالا، مشخصات فنی، نظرات خریداران و افزودن به سبد"),
    15: ("admin-calendar.html", "admin", "تقویم نوبت‌دهی و زمان‌بندی سالن", "تقویم جامع روزانه و هفتگی نوبت‌ها، رزروهای تاییدشده و کنسل‌شده"),
    16: ("workshop-booking.html", "academy", "ثبت‌نام ورکشاپ حضوری VIP", "رزرو صندلی ورکشاپ عملی، پکیج‌های آموزشی و پرداخت اقساطی"),
    17: ("therapy-compare.html", "customer", "مقایسه زنده و هوشمند تراپی‌های مو", "جدول ماتریسی مقایسه کراتین، پروتئین، بوتاکس و خاویارتراپی"),
    18: ("staff-shifts.html", "admin", "تقویم شیفت پرسنل و آرتیست‌ها", "مدیریت ساعات حضور، مرخصی‌ها و شیفت‌های هفتگی لاین‌ها"),
    19: ("pwa-install.html", "customer", "راهنمای نصب وب‌اپلیکیشن (PWA)", "دستورالعمل نصب روی iOS و Android و فعال‌سازی نوتیفیکیشن"),
    20: ("vip-club.html", "customer", "باشگاه مشتریان VIP دختران صورتی", "امتیازهای شکوفه، کوپن‌های تخفیف تولد، سطح عضویت مروارید و الماس"),
    21: ("bridal-packages.html", "customer", "پکیج‌های عروس و VIP گلَس دریم", "منوی پکیج‌های فرمالیته، روز مراسم و مراقبت‌های ویژه VIP"),
    22: ("client-crm.html", "admin", "مدیریت مشتریان و پرونده‌های زیبایی", "پروفایل CRM مراجعین، فرمول رنگ قبلی، تاریخچه خدمات و سوابق"),
    23: ("pos-cashier.html", "admin", "صندوق، تسویه حضوری و صدور فاکتور", "سیستم فروشگاهی POS، صدور صورتحساب چاپی و روش‌های پرداخت"),
    24: ("academy-exam.html", "academy", "آزمون نهایی و ارسال پروژه هنرجو", "پرتال آپلود ژورنال کار عملی هنرجویان و آزمون دریافت مدرک بین‌المللی"),
    25: ("careers-models.html", "customer", "ثبت‌نام مدل آموزشی و جذب همکار", "فرم استخدام پرسنل و درخواست پذیرش به عنوان مدل خدمات"),
    26: ("services.html", "customer", "کاتالوگ جامع خدمات و منوی زیبایی", "لیست کامل لاین‌های مو، رنگ و لایت، ناخن، مژه، اسپا و کراتین"),
    27: ("inventory-advanced.html", "admin", "مدیریت پیشرفته انبار متریال", "داشبورد مانیتورینگ مصرف لحظه‌ای، وزن مخازن و گزارش استهلاک")
}

# Link replacements dictionary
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
    'system-settings': '#',
    'support': '#',
    'portfolio-blog': '#'
}

print(f"Preparing generation for {len(PAGE_MAP)} clean pages...")

# Create navigator data list
nav_data = []
for idx in range(1, 28):
    if idx in PAGE_MAP:
        clean_file, cat, title, desc = PAGE_MAP[idx]
        nav_data.append({
            "idx": idx,
            "filename": clean_file,
            "category": cat,
            "title": title,
            "desc": desc,
            "raw": manifest[idx-1]["filename"]
        })

# Save nav_data to frontend/pages_manifest.json
with open(os.path.join(frontend_dir, "pages_manifest.json"), "w", encoding="utf-8") as pf:
    json.dump(nav_data, pf, ensure_ascii=False, indent=2)

print("pages_manifest.json saved!")
