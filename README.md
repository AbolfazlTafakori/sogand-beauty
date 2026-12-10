# 🌸 Sogand Beauty — سامانه جامع مدیریت سالن زیبایی، فروشگاه و آکادمی بین‌المللی (Gloss Dream)

![Node.js](https://img.shields.io/badge/Node.js-22_LTS-339933?style=flat-square&logo=node.js&logoColor=white)
![Fastify](https://img.shields.io/badge/Fastify-v5-000000?style=flat-square&logo=fastify&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Prisma](https://img.shields.io/badge/Prisma-ORM_v6-2D3748?style=flat-square&logo=prisma&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Isolated_Deploy-2496ED?style=flat-square&logo=docker&logoColor=white)
![License](https://img.shields.io/badge/Architecture-Production_Ready-b10e6b?style=flat-square)

پلتفرم فول‌استک، راست‌به‌چپ (`RTL`) و پروداکشن‌ریدی برای مدیریت یکپارچه **سالن تخصصی احیا و رنگ مو**، **فروشگاه آنلاین محصولات هوم‌کر**، **آکادمی آموزش آنلاین (LMS) و کارگاه‌های حضوری**، **صندوق فروش (POS)** و **پرونده الکترونیک ۳۶۰ درجه مراجعین (CRM)** با طراحی اختصاصی **Gloss Dream**.

---

## ✨ امکانات کلیدی سامانه

- **۴۲ صفحه اختصاصی فرانت‌اند (Vite + Tailwind + Material Symbols):**
  - ویترین عمومی، لیست خدمات، ماشین‌حساب هوشمند تعرفه، تست تشخیص آسیب مو (Hair Quiz)، مقایسه تراپی‌ها، پکیج‌های عروس VIP، گالری قبل/بعد و مجله تخصصی.
  - رزرواسیون آنلاین نوبت با قفل تداخل زمانی (`409 SLOT_CONFLICT`)، ثبت تصویر مو و نگهداری ۱۵ دقیقه‌ای ظرفیت پرداخت‌نشده.
  - فروشگاه و سبد خرید یکپارچه با کد تخفیف، امتیاز باشگاه مشتریان **Pink Blossom** و محاسبه قطعی سمت سرور.
  - پلتفرم آکادمی: پلیر آموزشی اختصاصی، آزمون پایانی، رزرو صندلی ورکشاپ با قفل اتمیک و استعلام اصالت مدرک بین‌المللی **QAL / CPD**.
- **پنل مدیریت و عملیات کامل (۱۶ ماژول با RBAC واقعی):**
  - میز پذیرش، تقویم هوشمند، رزرو فوری اپراتوری، صندوق نقد/پوز (`POS`)، پورسانت و خروجی پایا (`CSV`)، شیفت پرسنل، انبارداری و توزین متریال، CRM ۳۶۰° و **مدیریت متون و بنرهای کل سایت (Master CMS)**.
- **اتصال مستقیم به سرویس‌های بومی ایران (Provider Adapter Pattern):**
  - **درگاه‌های پرداخت:** `ZarinPal` (REST v4 Live & Sandbox)، `Zibal` (v1) و شبیه‌ساز لوکال شاپرک (`Mock`) با تایید Idempotent سمت سرور.
  - **پنل‌های پیامکی خط خدماتی:** `Kavenegar` (Lookup API) و `SMS.ir` (Verify v1) به همراه ثبت لاگ بدون ذخیره کد خام OTP.

---

## 🚀 نصب تک‌دستوری و کاملاً ایزوله روی سرور Ubuntu (22.04 / 24.04)

نصب‌کننده خودکار `sogand-beauty` به‌صورت **کاملاً ایزوله** در مسیر `/opt/sogand-beauty` مستقر می‌شود و بدون تداخل با پورت‌ها، Nginx، کانتینرها یا کران‌جاب‌های سایر پروژه‌های سرور اجرا می‌گردد:

### نصب تعاملی (پیشنهادی برای اولین استقرار)
```bash
bash <(curl -fsSL https://raw.githubusercontent.com/AbolfazlTafakori/sogand-beauty/main/install.sh)
```

### نصب خودکار (Unattended) همراه با دامنه و گواهی رایگان SSL (Let's Encrypt)
```bash
bash <(curl -fsSL https://raw.githubusercontent.com/AbolfazlTafakori/sogand-beauty/main/install.sh) -- \
  --domain sogand-beauty.ir \
  --ssl-email admin@sogand-beauty.ir \
  --sms kavenegar \
  --payment zarinpal \
  -y
```

---

## 📁 ساختار کاملاً ایزوله در سرور (`/opt/sogand-beauty`)

```text
/opt/sogand-beauty/
├── app/                     # سورس پروژه، Dockerfile و docker-compose.prod.yml
├── config/
│   ├── .env.production      # کلیدهای محرمانه و تنظیمات (دسترسی 0600 فقط root)
│   └── install-result.env   # خلاصه اطلاعات دسترسی و رمزهای اولیه (0600)
├── data/
│   └── uploads/             # فایل‌های آپلودی ماندگار (UID 1000 برای کانتینر node)
├── backups/                 # بکاپ‌های شبانه فشرده PostgreSQL و فایل‌ها (نگهداری ۱۴ روزه)
├── logs/                    # لاگ‌های نصب، به‌روزرسانی و بکاپ
└── bin/
    └── sogand-beauty.sh     # اسکریپت منوی مدیریت -> /usr/local/bin/sogand-beauty
```

- **شبکه و کانتینر ایزوله:** `sogand_beauty_app` و `sogand_beauty_postgres` در شبکه اختصاصی `sogand_beauty_net` (پروژه Compose: `sogand-beauty`)؛ پورت دیتابیس هرگز روی اینترنت یا میزبان منتشر نمی‌شود و اپلیکیشن صرفاً روی `127.0.0.1:<port>` پشت Nginx قرار می‌گیرد.
- **منوی مدیریت حرفه‌ای CLI (`sudo sogand-beauty`):**
  1. وضعیت لحظه‌ای سرویس‌ها، سلامت `/api/v1/health` و مصرف منابع
  2. مدیریت سرویس‌ها (`Start / Stop / Restart`)
  3. به‌روزرسانی ایمن همراه با بکاپ خودکار و اجرای مایگریشن‌ها
  4. مشاهده لاگ‌های زنده اپلیکیشن، دیتابیس و Nginx
  5. بکاپ فوری، بازیابی ایمن دیتابیس (`RESTORE`) و مدیریت کران شبانه
  6. ویزارد پیکربندی و ارسال پیامک تست (`Kavenegar / SMS.ir / Console`)
  7. ویزارد پیکربندی درگاه پرداخت (`ZarinPal Live/Sandbox / Zibal / Mock`)
  8. تغییر رمز مالک/پرسنل، تغییر پین تسویه پایا و بررسی `SecurityAuditLog`
  9. صدور/تمدید خودکار گواهی **SSL (Certbot)**، بررسی پیش‌نیاز DNS و تغییر پورت بدون تداخل
  10. نمایش خلاصه اطلاعات نصب
  11. حذف جراحی‌شده و کاملاً ایزوله (`DELETE SOGAND-BEAUTY`) بدون کوچک‌ترین اثر روی سایر پروژه‌های سرور

---

## 🛠️ اجرای محلی توسعه و تست‌های خودکار

```bash
# ۱. راه‌اندازی دیتابیس توسعه
docker compose up -d postgres

# ۲. بک‌اند (Prisma Migrate + Seed + Build + Integration Tests)
cd backend
npm install
npx prisma migrate dev
npx prisma db seed
npm run build && npm test

# ۳. فرانت‌اند (Unit / Structural / Security Tests + Vite 42-Page Build)
cd ../frontend
npm install
npm test && npm run build
```

> برای مستندات کامل عملیات روی اوبونتو، فایل [DEPLOY_UBUNTU.md](DEPLOY_UBUNTU.md) را مطالعه کنید.
