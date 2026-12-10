# راهنمای استقرار ایزوله محصول روی سرور Ubuntu (نسخه ۲۲.۰۴ و ۲۴.۰۴)
**Sogand Beauty (Gloss Dream)** — استقرار کاملاً ایزوله در `/opt/sogand-beauty`

---

## ۱. نصب تک‌دستوری سریع و ایزوله (پیشنهادی)

نصب‌کننده رسمی `sogand-beauty` به‌صورت خودکار Docker، Nginx (در صورت درخواست)، گواهی SSL و منوی مدیریت CLI را بدون کوچک‌ترین تداخل با پروژه‌های دیگر سرور راه‌اندازی می‌کند:

### حالت تعاملی:
```bash
bash <(curl -fsSL https://raw.githubusercontent.com/AbolfazlTafakori/sogand-beauty/main/install.sh)
```

### حالت خودکار با دامنه و SSL رایگان Let's Encrypt:
```bash
bash <(curl -fsSL https://raw.githubusercontent.com/AbolfazlTafakori/sogand-beauty/main/install.sh) -- \
  --domain sogand-beauty.ir \
  --ssl-email admin@sogand-beauty.ir \
  --sms kavenegar \
  --payment zarinpal \
  -y
```

### فلگ‌های پشتیبانی‌شده در `install.sh`:
- `--dir <path>`: مسیر نصب ایزوله (پیش‌فرض: `/opt/sogand-beauty`)
- `--port <port>`: پورت لوپ‌بک دلخواه (به‌صورت خودکار پورت آزاد از `4000` را بررسی و انتخاب می‌کند)
- `--domain <domain>`: دامنه اختصاصی برای کانفیگ ایزوله Nginx (`/etc/nginx/sites-available/sogand-beauty.conf`)
- `--ssl` / `--no-ssl`: صدور خودکار گواهی HTTPS (همراه با بررسی پیش‌نیاز تطابق DNS با IP سرور)
- `--no-nginx`: رد کردن Nginx در صورت استفاده از Caddy / Traefik
- `--admin-pass <pass>`: تعیین رمز دلخواه مالک (`director.sogand`) — در صورت عدم ارسال، رمز ۱۶ کاراکتری تصادفی ساخته می‌شود

---

## ۲. استفاده از منوی مدیریت اختصاصی `sogand-beauty`

پس از اتمام نصب، دستور زیر در تمام سیستم فعال است:

```bash
sudo sogand-beauty
```

همچنین دستورات مستقیم CLI پشتیبانی می‌شوند:
- `sudo sogand-beauty status` — نمایش وضعیت کانتینرها، `/api/v1/health` و فضای دیسک
- `sudo sogand-beauty update` — بکاپ خودکار، آپدیت کد، بیلد مجدد و مایگریشن دیتابیس
- `sudo sogand-beauty ssl` — صدور و تمدید گواهی SSL و همگام‌سازی `https://` در `APP_BASE_URL`
- `sudo sogand-beauty backup` / `restore` — بکاپ فوری و بازیابی ایمن دیتابیس
- `sudo sogand-beauty logs` — مشاهده لاگ‌های زنده سرویس
- `sudo sogand-beauty restart` / `stop` / `start`
- `sudo sogand-beauty uninstall` — حذف جراحی‌شده بدون اثرگذاری بر پروژه‌های مجاور

---

## ۳. امنیت چندپروژه‌ای و ایزوله‌سازی روی سرور مشترک

1. **ایزوله‌سازی Docker:** پروژه با نام Compose اختصاصی `sogand-beauty`، شبکه `sogand_beauty_net`، والیوم `sogand_beauty_pg_data` و کانتینرهای `sogand_beauty_postgres` / `sogand_beauty_app` اجرا می‌شود. دیتابیس هیچ پورتی روی `0.0.0.0` باز نمی‌کند و اپلیکیشن تنها روی `127.0.0.1:<port>` گوش می‌دهد.
2. **ایزوله‌سازی Nginx:** پیش از ساخت `/etc/nginx/sites-available/sogand-beauty.conf`، تمام سایت‌های دیگر در `/etc/nginx/sites-enabled/` از نظر تداخل `server_name` بررسی می‌شوند. تغییرات با `nginx -t` اعتبارسنجی شده و با `systemctl reload nginx` (بدون قطع ارتباط سایر سایت‌ها) اعمال می‌گردند.
3. **بکاپ زمان‌بندی‌شده اختصاصی:** کران‌جاب فقط در فایل `/etc/cron.d/sogand-beauty` (ساعت ۰۳:۰۰ بامداد، نگهداری ۱۴ روزه در `/opt/sogand-beauty/backups`) ثبت می‌شود و به crontab شخصی روت دست زده نمی‌شود.

---

## ۴. اتصال پنل پیامک (Kavenegar / SMS.ir) و درگاه پرداخت (ZarinPal / Zibal)

می‌توانید از گزینه‌های **۶** و **۷** داخل منوی `sudo sogand-beauty` استفاده کنید یا مستقیماً فایل `/opt/sogand-beauty/config/.env.production` را ویرایش نمایید:

### الف) سرویس پیامک خط خدماتی (Lookup / Verify)
- الگوهای استاندارد برای عبور از لغو ۱۱ مخابرات:
  - `sogand-otp` (کد تایید ورود)
  - `sogand-booking` (کد پیگیری، تاریخ/ساعت و مستر آرتیست)
  - `sogand-order` (کد سفارش، مبلغ یا کد رهگیری پستی)
  - `sogand-workshop` (کد پیگیری و شماره صندلی ورکشاپ)
- برای **کاوه‌نگار**: `SMS_PROVIDER=kavenegar` و `KAVENEGAR_API_KEY`
- برای **SMS.ir**: `SMS_PROVIDER=smsir`، `SMSIR_API_KEY` و شناسه‌های عددی `SMSIR_TEMPLATE_*`

### ب) درگاه پرداخت اینترنتی ایران
- **زرین‌پال (REST v4):**
  ```env
  APP_BASE_URL=https://sogand-beauty.ir
  PAYMENT_PROVIDER=zarinpal
  ZARINPAL_MERCHANT_ID=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
  ZARINPAL_SANDBOX=false
  ```
- **زیبال (v1):**
  ```env
  APP_BASE_URL=https://sogand-beauty.ir
  PAYMENT_PROVIDER=zibal
  ZIBAL_MERCHANT=YOUR_ZIBAL_MERCHANT_CODE
  ```
- آدرس بازگشت (Callback URL) در هر دو درگاه به‌طور خودکار برابر با `${APP_BASE_URL}/api/v1/payments/callback` تنظیم می‌شود.
