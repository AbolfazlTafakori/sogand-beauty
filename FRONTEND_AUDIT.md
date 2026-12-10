# گزارش جامع ممیزی ساختاری و UI/UX کدبیس فرانت‌اند (Sogand Salon & Academy - Gloss Dream)

این گزارش بر اساس بررسی مستقیم و خط‌به‌خط تمام ۴۲ فایل صفحه HTML در مسیر `frontend/*.html`، فایل‌های استایل و جاوااسکریپت مشترک در `frontend/src/`، فایل‌های پیکربندی در `frontend/` و مجموعه تست‌های `frontend/tests/` تدوین شده است.

---

## ۱. معماری فرانت‌اند و پشته فناوری (Frontend Architecture & Tech Stack)

### ۱.۱ فریم‌ورک و موتور قالب‌سازی (Framework & Build Engine)
- **ساختار کلی:** برنامه چندصفحه‌ای ایستا (Static Multi-Page Application / MPA) بدون استفاده از فریم‌ورک‌های SPA نظیر React یا Vue؛ هر صفحه به صورت یک سند مستقل `HTML5` به همراه منطق `Vanilla ES Modules` (`src/js/main.js`)، اسکریپت IIFE ویجت ناوبری (`src/js/navigator.js`) و اسکریپت‌های تعاملی درون‌خطی (`<script>`) پیاده‌سازی شده است.
- **باندلر و سرور توسعه:** **Vite v6.0.7** (`frontend/vite.config.js`) با `root: '.'`، پورت توسعه `3000` (`open: true`) و پیکربندی `build.rollupOptions.input` شامل دقیقاً **۴۲ نقطه ورود (Entry Point)** مجزا. خروجی کامپایل‌شده در پوشه `frontend/dist/` قرار دارد.
- **پکیج‌ها و اسکریپت‌های اجرا (`frontend/package.json`):**
  - نام بسته: `sogand-salon-frontend` (`version: "1.0.0"`, `type: "module"`).
  - اسکریپت‌ها: `dev` (`vite`)، `build` (`vite build`)، `preview` (`vite preview`)، `test` (`node --test "tests/**/*.test.js"`).
  - وابستگی‌های توسعه (`devDependencies`): `tailwindcss ^3.4.17`، `postcss ^8.4.49`، `autoprefixer ^10.4.20`، `vite ^6.0.7`.
  - وابستگی اجرایی (`dependencies`): `is-odd ^3.0.1`.
  - فایل‌های راه‌انداز ویندوز: `run.bat` (در ریشه پروژه و در `frontend/run.bat`) با منوی ۴ گزینه‌ای باز کردن مستقیم `index.html`، اجرای `npm run dev`، اجرای `npm run preview` و اجرای `npm run build`.

### ۱.۲ سیستم طراحی و CSS (CSS Framework & Design System)
- **موتور استایل‌دهی:** در `<head>` تمام ۴۲ صفحه HTML، اسکریپت CDN تیل‌ویند (`https://cdn.tailwindcss.com`) به همراه آبجکت پیکربندی درون‌خطی `tailwind.config` بارگذاری می‌شود و پس از آن فایل `frontend/src/css/theme.css` (۸۸۹ خط) اعمال می‌گردد.
- **نکته فنی در `frontend/tailwind.config.js`:** این فایل برای پیکربندی PostCSS/Tailwind تعریف شده، اما در خطوط ۱۰۴ تا ۱۰۸ یک خطای نحوی دارد؛ آکولاد آبجکت `fontFamily` در خط ۱۰۴ بسته شده و کلیدهای `"label-lg"`, `"label-md"`, `"label-sm"` با فونت `["Be Vietnam Pro", "Vazirmatn", "sans-serif"]` بیرون از `fontFamily` قرار گرفته‌اند. در عمل صفحات به دلیل لود کردن `tailwind.config` درون‌خطی از `cdn.tailwindcss.com` بدون خطا رندر می‌شوند.
- **توکن‌های رنگی طراحی (Design System Tokens در `src/css/theme.css` و `tailwind.config`):**
  - `primary`: `#b10e6b` (سرخابی تیره) | `primary-container`: `#d23284` (صورتی برند) | `primary-fixed`: `#ffd9e4` | `primary-fixed-dim`: `#ffb0cd` | `on-primary`: `#ffffff` | `on-primary-container`: `#fffbff` | `on-primary-fixed`: `#3e0022` | `on-primary-fixed-variant`: `#8c0053` | `inverse-primary`: `#ffb0cd`.
  - `secondary`: `#795649` (برنزی) | `secondary-container`: `#ffd0bf` (هلویی شامپاینی) | `secondary-fixed`: `#ffdbce` | `secondary-fixed-dim`: `#eabdac` | `on-secondary`: `#ffffff` | `on-secondary-container`: `#7a574a`.
  - `tertiary`: `#38645c` (سبز یشمی) | `tertiary-container`: `#517d75` | `tertiary-fixed`: `#bdece2` | `tertiary-fixed-dim`: `#a2d0c6` | `on-tertiary`: `#ffffff` | `on-tertiary-container`: `#f4fffb`.
  - `surface` / `background`: `#fff8f8` | `surface-dim`: `#f1d2dc` | `surface-container-lowest`: `#ffffff` | `surface-container-low`: `#fff0f3` | `surface-container`: `#ffe8ee` | `surface-container-high`: `#ffe0ea` | `surface-container-highest`: `#fadae4` | `on-surface`: `#28161d` | `on-surface-variant`: `#574048`.
  - `outline`: `#8b7079` | `outline-variant`: `#debec8` | `error`: `#ba1a1a` | `error-container`: `#ffdad6`.
  - رنگ‌های تزئینی برند (در `tailwind.config.js`): `rosegold: "#E5B8A8"`، `lilac: "#EDE9FE"`، `aqua: "#CCFBF1"`.
- **کامپوننت‌های پایه CSS در `src/css/theme.css`:**
  - پوسته لایه‌ای: `.app-shell`، `.app-header` (ارتفاع متغیر `--header-height: 72px`، `backdrop-filter: blur(16px)`)، `.app-container`، `.app-main`، `.app-footer`.
  - مقیاس تایپوگرافی: `h1/.type-h1`، `h2/.type-h2`، `h3/.type-h3`، `h4/.type-h4`، `p/.type-body`، `.type-body-sm`، `.type-muted`، `.type-caption`.
  - دکمه‌ها: `.btn` با اندازه‌های `.btn-sm` (`36px`)، `.btn-md/.btn-default` (`42px`)، `.btn-lg` (`48px`)، `.btn-pill` و واریانت‌های `.btn-primary`، `.btn-secondary`، `.btn-outline`، `.btn-ghost`، `.btn-danger`.
  - فرم‌ها و لیست‌ها: `.form-group`، `.form-label`، `.input-field`، `.select-field`، `.textarea-field`، `.form-helper`، `.option-row` (با حالت `.active` و `:has(input:checked)`).
  - کارت‌ها و نشان‌ها: `.card`، `.card-elevated`، `.card-interactive`، `.card-grid`، `.badge` با واریانت‌های `.badge-primary`، `.badge-secondary`، `.badge-success`، `.badge-gold`، `.badge-warning`، `.badge-danger`، `.badge-brand`.
  - اسلایدر بازه‌ای دوگانه: `.dual-range-input` (ایزوله‌سازی `pointer-events` برای تامب‌های حداقل/حداکثر قیمت در فروشگاه).
  - ریسپانسیو موبایل (`@media (max-width: 639.98px)`): حداقل ارتفاع `44px` برای دکمه‌ها و فیلدهای ورودی، اندازه فونت `16px !important` برای جلوگیری از زوم خودکار Safari، حداقل `20px × 20px` برای `checkbox` و `radio`، و تبدیل مودال‌های دارای کلاس `.modal-responsive` و `.modal-sheet` به Bottom Sheet تمام‌عرض با حداکثر ارتفاع `90vh`.

### ۱.۳ کتابخانه آیکون‌ها و فونت‌ها (Icons & Typography)
- **آیکون‌ها:**
  - فونت آیکون **Google Material Symbols Outlined** (`https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200`) با کلاس `.material-symbols-outlined` و جهت اجباری `direction: ltr` در `src/css/theme.css`.
  - آیکون‌های SVG خطی (Inline SVG) در دکمه‌های سبد خرید و پروفایل هدر، و در نمودارهای صفحه `admin-reception.html` و برخی المان‌های داخلی صفحات.
  - ایموجی‌های یونیکد در متن دکمه‌ها، توست‌ها و بنرها (نظیر `🌸`, `✨`, `📞`, `🎓`, `🏅`, `👩‍🎨`).
- **فونت‌ها:**
  - فونت فارسی **Vazirmatn** (وزن‌های `300`, `400`, `500`, `600`, `700`, `800`, `900`) از Google Fonts که با قانون سراسری `* { font-family: 'Vazirmatn', sans-serif !important; }` در `src/css/theme.css` روی تمام تگ‌ها و فرم‌ها اعمال می‌شود (به جز کلاس‌های Material Symbols).
  - ایزوله‌سازی اعداد، کدهای رهگیری و مبالغ: کلاس‌های `.bidi-ltr`، `.price-val`، `.num-val`، `.num-latin` با `direction: ltr !important; unicode-bidi: isolate; font-variant-numeric: tabular-nums;`.

### ۱.۴ تنظیمات RTL و وضعیت تم روشن/تاریک (RTL & Theme Setup)
- **جهت‌چینی و زبان:** تمام ۴۲ صفحه HTML دارای `<html dir="rtl" lang="fa">` هستند و `src/css/theme.css` نیز `direction: rtl; text-align: right;` را روی `html` و `body` تنظیم می‌کند.
- **تم روشن/تاریک:** گرچه `darkMode: "class"` در `tailwind.config` صفحات و `tailwind.config.js` تعریف شده است، اما در هیچ‌یک از ۴۲ فایل HTML کلاس `dark:` یا دکمه تغییر تم (Theme Switcher) و تغییر زبان (Language Switcher) وجود ندارد. رابط کاربری به‌صورت یکدست در تم روشن آلاباستر صورتی (`#fff8f8` / `#fdf8fa`) طراحی شده است (با بخش‌ها و توست‌های کنتراست‌بالای تیره مانند `.bg-slate-900` و پلیر ویدیوی تیره).

### ۱.۵ مدیریت وضعیت و ماژول‌های مشترک جاوااسکریپت (State Management & Security)
- در `frontend/src/js/main.js` (نسخه `2.0.0`, ۵۶۹ خط):
  - **`Security`:**
    - `sanitizeHTML(str)`: پاک‌سازی ورودی در برابر XSS با تبدیل کاراکترهای `<`, `>`, `&`, `"`, `'`.
    - `validateIranianMobile(phone)`: اعتبارسنجی شماره موبایل ایران با الگوی `^09\d{9}$` پس از نرمال‌سازی پیش‌شماره‌های `+98` و `0098`.
    - `formatToman(amount)`: قالب‌بندی عددی به زبان فارسی (`fa-IR`) با پسوند `تومان`.
    - `toPersianDigits(n)`: تبدیل ارقام لاتین `0-9` به ارقام فارسی `۰-۹`.
  - **`CartStore`:**
    - مبتنی بر `localStorage` با کلید `'sogand_cart_items'` و پشتیبان حافظه موقت `_memoryItems` (در محیط Node/تست).
    - دارای ۲ آیتم پیش‌فرض (`_defaultItems`): `olaplex-no3` (قیمت `2,450,000` تومان، تعداد `1`) و `keratin-gold-service` (قیمت `500,000` تومان، تعداد `1`).
    - متدهای `getItems()`، `saveItems(items)`، `addItem(item)`، `removeItem(id)`، `updateQuantity(id, delta)`، `getTotalPrice()` و `updateBadges()` (به‌روزرسانی شمارنده روی لینک سبد خرید در هدر و انتشار رویداد `CustomEvent('sogand_cart_updated')` روی `window`).
  - **`showToast(message, type)`:** سیستم نمایش بنر اعلان شناور (کلاس `.sogand-toast-banner`) برای وضعیت‌های `'success'`، `'error'` و `'info'`.
  - **`initApp()`:** اجرا هنگام `DOMContentLoaded` برای راه‌اندازی گارد ضد ارسال مضاعف (Anti-Double-Submit با صفت `data-submitting` به مدت `1200ms` روی دکمه‌ها و لینک‌های رزرو)، اتصال خودکار دکمه‌های خرید (`افزودن به سبد` / `خرید آنلاین` / `ثبت سفارش`)، اجرای کنترلرهای صفحه بر اساس `window.location.pathname` (`setupCartPage`, `setupBookingWizard`, `setupHairQuiz`, `setupPosCashier`, `setupAdminReception`)، راه‌اندازی کشوی موبایل (`setupMobileDrawer`) و نوار پایین موبایل (`setupBottomNav`).
- در `frontend/src/js/navigator.js` (۲۵۹ خط): تزریق خودکار ویجت شناور دسترسی سریع به ۲۷ صفحه اولیه دیزاین سیستم (`#sogand-nav-widget` و `#sogand-nav-modal`) با کلید میانبر `Ctrl+K` و `Esc`.
- وضعیت‌های اختصاصی صفحات با `localStorage` (مانند `'sogand_wishlist_items'` برای علاقه‌مندی‌ها) یا متغیرهای محلی در اسکریپت `<script>` هر صفحه مدیریت می‌شوند.

### ۱.۶ نقشه کامل پوشه‌ها و مسیرها (Folder & Route Map)

#### ساختار پوشه‌های پروژه (`D:\Project File\Sogand Salon`)
- `run.bat` و `.gitignore`
- `frontend/package.json`, `frontend/package-lock.json`, `frontend/vite.config.js`, `frontend/tailwind.config.js`, `frontend/README.md`, `frontend/run.bat`, `frontend/manifest.json`, `frontend/pages_manifest.json`
- `frontend/src/css/theme.css`: استایل پایه و سیستم طراحی سراسری.
- `frontend/src/js/main.js`: هسته کلاینت (`Security`, `CartStore`, `showToast`, کنترلرهای صفحه، کشوی موبایل، داک پایین).
- `frontend/src/js/navigator.js`: ویجت شناور جستجو و جابه‌جایی سریع میان ۲۷ صفحه مرجع.
- `frontend/*.html`: **۴۲ فایل صفحه اجرایی** (۲۶ صفحه عمومی/کاربری/آکادمی + ۱۶ صفحه مدیریت/عملیات).
- `frontend/raw_designs/`: آرشیو ۲۷ فایل HTML خام خروجی Google Stitch (`01_50a765411f33477183deda8130984198.html` تا `27_ef14b05cc5ef405593be71331f81c477.html`).
- `frontend/dist/`: خروجی بیلد تجاری Vite شامل ۴۲ فایل HTML کامپایل‌شده و دارایی‌های `assets/navigator-A7K8gSgK.css` و `assets/navigator-BKZO_1fL.js`.
- `frontend/scripts/`: ۴۶ اسکریپت پایتونی کمکی برای بازسازی، بازبینی کنتراست، اتصال لینک‌ها و ممیزی UI.
- `frontend/tests/`: ۹ فایل تست خودکار مبتنی بر `node:test`:
  - `tests/e2e/dom-audit.test.js`
  - `tests/e2e/link-integrity.test.js`
  - `tests/integration/booking-wizard.test.js`
  - `tests/integration/bottom-nav.test.js`
  - `tests/integration/mobile-drawer.test.js`
  - `tests/integration/responsive-viewport.test.js`
  - `tests/integration/shop-wishlist.test.js`
  - `tests/unit/cart.test.js`
  - `tests/unit/security.test.js`

#### جدول نگاشت کامل مسیرهای اجرایی (۴۲ صفحه در `vite.config.js`)
| ردیف | کلید Vite | مسیر URL / نام فایل | گروه کاربری | نوع پوسته (Shell) |
|---|---|---|---|---|
| 1 | `main` | `/index.html` | عمومی و برند | Public Shell (Header + Footer + Drawer + BottomNav) |
| 2 | `services` | `/services.html` | خدمات و نوبت‌دهی | Public Shell + Sidebar فیلتر کاتالوگ |
| 3 | `serviceDetail` | `/service-detail.html` | خدمات و نوبت‌دهی | Public Shell |
| 4 | `booking` | `/booking.html` | خدمات و نوبت‌دهی | Public Shell |
| 5 | `bridalPackages` | `/bridal-packages.html` | خدمات و نوبت‌دهی | Public Shell |
| 6 | `hairQuiz` | `/hair-quiz.html` | خدمات و نوبت‌دهی | Public Shell |
| 7 | `therapyCompare` | `/therapy-compare.html` | خدمات و نوبت‌دهی | Public Shell |
| 8 | `shop` | `/shop.html` | فروشگاه هوم‌کر | Public Shell + Sidebar فیلتر فروشگاه |
| 9 | `shopHomecare` | `/shop-homecare.html` | فروشگاه هوم‌کر | Public Shell |
| 10 | `productDetail` | `/product-detail.html` | فروشگاه هوم‌کر | Public Shell |
| 11 | `cart` | `/cart.html` | فروشگاه و پرداخت | Public Shell |
| 12 | `paymentCallback` | `/payment-callback.html` | فروشگاه و پرداخت | Public Shell |
| 13 | `auth` | `/auth.html` | احراز هویت مشتری | Public Shell |
| 14 | `userDashboard` | `/user-dashboard.html` | داشبورد مشتری | Public Shell + User Dashboard Sidebar |
| 15 | `vipClub` | `/vip-club.html` | باشگاه مشتریان | Public Shell |
| 16 | `reviewRewards` | `/review-rewards.html` | باشگاه مشتریان | Public Shell |
| 17 | `careersModels` | `/careers-models.html` | استخدام و مدل | Public Shell |
| 18 | `courses` | `/courses.html` | آکادمی و آموزش | Public Shell |
| 19 | `academyPlayer` | `/academy-player.html` | آکادمی و آموزش | Public Shell + LMS Playlist Sidebar |
| 20 | `workshopBooking` | `/workshop-booking.html` | آکادمی و آموزش | Public Shell |
| 21 | `academyExam` | `/academy-exam.html` | آکادمی و آموزش | Public Shell + Exam Aside |
| 22 | `gallery` | `/gallery.html` | عمومی و برند | Public Shell |
| 23 | `contact` | `/contact.html` | عمومی و برند | Public Shell |
| 24 | `blog` | `/blog.html` | عمومی و برند | Public Shell |
| 25 | `blogPost` | `/blog-post.html` | عمومی و برند | Public Shell + Article Aside |
| 26 | `pwaInstall` | `/pwa-install.html` | عمومی و برند | Public Shell |
| 27 | `adminLogin` | `/admin-login.html` | ورود مدیریت و پرسنل | Admin Login Topbar + Centered Auth Card |
| 28 | `adminReception` | `/admin-reception.html` | پنل مدیریت | Admin Sidebar Shell (بدون Header/Footer عمومی) |
| 29 | `adminQuickBooking` | `/admin-quick-booking.html` | پنل مدیریت | Admin Sidebar Shell |
| 30 | `adminCalendar` | `/admin-calendar.html` | پنل مدیریت | Admin Sidebar Shell |
| 31 | `adminServices` | `/admin-services.html` | پنل مدیریت | Admin Sidebar Shell |
| 32 | `adminOrders` | `/admin-orders.html` | پنل مدیریت | Admin Sidebar Shell |
| 33 | `adminCms` | `/admin-cms.html` | پنل مدیریت | Admin Sidebar Shell |
| 34 | `adminRoles` | `/admin-roles.html` | پنل مدیریت | Admin Sidebar Shell |
| 35 | `posCashier` | `/pos-cashier.html` | صندوق و مالی | Admin Sidebar Shell |
| 36 | `clientCrm` | `/client-crm.html` | پرونده مشتریان | Admin Sidebar Shell |
| 37 | `clientProfile` | `/client-profile.html` | پرونده مشتریان | Admin Sidebar Shell |
| 38 | `staffShifts` | `/staff-shifts.html` | مدیریت پرسنل | Admin Sidebar Shell |
| 39 | `staffPortal` | `/staff-portal.html` | مدیریت پرسنل | Admin Sidebar Shell |
| 40 | `staffCommission` | `/staff-commission.html` | مدیریت پرسنل | Admin Sidebar Shell |
| 41 | `inventory` | `/inventory.html` | انبار متریال | Admin Sidebar Shell |
| 42 | `inventoryAdvanced` | `/inventory-advanced.html` | انبار متریال | Admin Sidebar Shell |

---

## ۲. کامپوننت‌های چیدمان سراسری (Global Layout Components / Shared Shell)

در کل پروژه دو پوسته اصلی و یک پوسته ورود مستقل وجود دارد. تمامی ۲۶ صفحه عمومی از هدر، کشوی موبایل، فوتر و داک پایین یکسان پیروی می‌کنند و ۱۵ صفحه عملیاتی ادمین بدون هدر/فوتر عمومی و با سایدبار مدیریتی یکپارچه ساخته شده‌اند.

### ۲.۱ هدر چسبان عمومی (Public Sticky Header / Topbar)
این کامپوننت (`<header class="app-header ... h-[72px]">`) در بالای تمام ۲۶ صفحه عمومی قرار دارد (ارتفاع ثابت `72px`، پس‌زمینه `bg-white/90 backdrop-blur-md`، حاشیه پایینی `border-[#debec8]/50`). اجزا از راست به چپ (شروع RTL به پایان RTL):
1. **بلوک لوگو و هویت برند (RTL Start):** لینک `<a href="index.html">` شامل تصویر لوگو `36px × 36px`، عنوان `سالن و آکادمی سوگند` (`text-base font-extrabold`) و زیرعنوان `مرکز تخصصی مو، ناخن و مژه` (مخفی در موبایل با `hidden sm:inline`).
2. **منوی ناوبری دسکتاپ (`<nav aria-label="ناوبری اصلی">` با `hidden lg:flex gap-6`):** شامل ۵ لینک اصلی:
   - `صفحه اصلی` (`index.html`)
   - `خدمات سالن` (`services.html`)
   - `فروشگاه هوم‌کر` (`shop.html`)
   - `آکادمی` (`courses.html`)
   - `گالری نمونه‌کارها` (`gallery.html`)
   - *وضعیت فعال:* صفحه جاری با کلاس `bg-[#d23284]/10 text-[#d23284] font-bold` متمایز می‌شود و مگا‌منو، اینپوت جستجو، زنگ نوتیفیکیشن یا سوئیچ تم/زبان در این هدر وجود ندارد.
3. **کلاستر دکمه‌های عملیاتی (RTL End):**
   - **دکمه سبد خرید (`<a href="cart.html">` با `hidden md:inline-flex w-11 h-11`):** آیکون SVG کیف خرید به همراه بج شمارنده مرکزی `.header-cart-badge` (`2` به صورت پیش‌فرض در HTML که توسط `CartStore.updateBadges()` با ارقام فارسی به‌روزرسانی می‌شود).
   - **دکمه حساب کاربری (`<a href="user-dashboard.html">` با `hidden md:inline-flex w-11 h-11`):** آیکون SVG پروفایل کاربر.
   - **دکمه CTA اصلی (`<a href="booking.html">` با `hidden md:flex h-10 px-4 bg-[#d23284]`):** متن `رزرو آنلاین نوبت` + آیکون `calendar_month`.
   - **دکمه همبرگری موبایل (`<button id="mobileMenuBtn" data-mobile-menu-btn>` با `lg:hidden w-11 h-11`):** آیکون `menu` که تابع `window.toggleMobileNav()` را فراخوانی می‌کند.
4. **ایراد ساختاری مشاهده‌شده در هدر ۲۶ صفحه:** در انتهای تگ `#mobileNavBackdrop` یک تگ اضافی `</div>` وجود دارد که باعث بسته شدن پیش‌ازموعد یا عدم توازن جزئی تگ بسته در داخل `<header>` می‌شود.

### ۲.۲ منوی کشویی موبایل (Mobile Navigation Drawer)
در تمام ۲۶ صفحه عمومی بلافاصله درون `<header>` تعریف شده و توسط `setupMobileDrawer()` در `src/js/main.js` کنترل می‌شود:
- **پس‌زمینه محوشونده (`#mobileNavBackdrop`):** لایه `fixed inset-0 bg-slate-900/50 backdrop-blur-xs z-40 hidden`؛ با کلیک روی آن کشو بسته می‌شود.
- **پنل کشویی (`#mobileNavDrawer` با `w-80 max-w-[85vw]` در سمت راست `right-0` و `translate-x-full`):**
  1. **هدر کشو:** لوگو `32px × 32px` + عنوان `سالن و آکادمی سوگند` + زیرعنوان `مرکز تخصصی مو و زیبایی` + دکمه بستن `#closeMobileNavBtn` (`✕`).
  2. **دکمه اقدام سریع:** لینک تمام‌عرض `رزرو آنلاین نوبت` (`booking.html`) با آیکون `calendar_month`.
  3. **لیست لینک‌های پیمایشی (`<nav aria-label="منوی موبایل">`):**
     - `صفحه اصلی` (`index.html` - آیکون `home`)
     - `خدمات سالن` (`services.html` - آیکون `spa`)
     - `فروشگاه هوم‌کر` (`shop.html` - آیکون `shopping_bag`)
     - `آکادمی` (`courses.html` - آیکون `school`)
     - `گالری نمونه‌کارها` (`gallery.html` - آیکون `photo_library`)
     - `تست هوشمند مو` (`hair-quiz.html` - آیکون `psychology_alt`)
     - `باشگاه مشتریان VIP` (`vip-club.html` - آیکون `loyalty`)
     - `مجله تخصصی` (`blog.html` - آیکون `menu_book`)
     - `تماس و شعب` (`contact.html` - آیکون `call`)
     - جداکننده افقی (`border-t`) + `حساب کاربری من` (`user-dashboard.html` - آیکون `account_circle`).
  4. **فوتر کشو:** متن `مرکز تخصصی مو و زیبایی سوگند`.

### ۲.۳ نوار ناوبری پایین موبایل (Mobile Bottom Navigation Dock)
در انتهای `<body>` تمام ۲۶ صفحه عمومی (`#mobileBottomNav`, مخفی در دسکتاپ با `md:hidden`, برای جبران ارتفاع آن `body` دارای `pb-20 md:pb-0` است) قرار دارد و در `setupBottomNav()` صفحه فعال را تشخیص می‌دهد:
1. `صفحه اصلی` (`href="index.html"`, `data-nav-item="home"`, آیکون `home`)
2. `فروشگاه` (`href="shop.html"`, `data-nav-item="shop"`, آیکون `shopping_bag`)
3. **دکمه شناور مرکزی:** `رزرو نوبت` (`href="booking.html"`, `data-nav-item="booking"`, دایره `w-12 h-12 -mt-5` با گرادیان صورتی و آیکون `calendar_month`)
4. `آکادمی` (`href="courses.html"`, `data-nav-item="academy"`, آیکون `school`)
5. `حساب من` (`href="user-dashboard.html"`, `data-nav-item="profile"`, آیکون `person`)

### ۲.۴ سایدبارها (User & Admin Sidebars)

#### الف) سایدبارهای بخش عمومی و کاربری
- **سایدبار داشبورد کاربر (`user-dashboard.html` — `<aside class="lg:col-span-3 ...">`):**
  کاربران عادی در پنل کاربری `user-dashboard.html` سایدبار زیر را از بالا به پایین در اختیار دارند:
1. **کارت پروفایل کاربر:** آواتار دایره‌ای `64px × 64px` با حرف `س` و نقطه سبز وضعیت آنلاین، نام `سارا محمدی`، شماره موبایل `09123456789` و نشان `عضو طلایی گلس دریم` (آیکون `workspace_premium`).
2. **باکس پیشرفت امتیاز باشگاه (Loyalty Progress Box):** عنوان `امتیازات باشگاه:` با مقدار `۴۵۰ شکوفه`، نوار پیشرفت `۹۰٪`، متن `تا سطح پلاتینیوم (VIP+)` با `۵۰ امتیاز` باقی‌مانده، و دکمه لینک `مشاهده جوایز و قوانین باشگاه` (`vip-club.html`).
3. **منوی عمودی داشبورد (تخت بدون زیرمنوی توکشو):**
   - `نوبت‌های فعال من` (`#appointments` - آیکون `calendar_month` - بج شمارنده `۱`)
   - `سفارش‌های هوم‌کر` (`#orders` - آیکون `shopping_bag` - بج شمارنده `۱`)
   - `لیست علاقه‌مندی‌های من` (`#wishlist` - آیکون `favorite` - بج شمارنده پویا `#wishlistSidebarCount` با مقدار اولیه `۰`)
   - `دوره‌های من در آکادمی` (`#academy` - آیکون `school` - بج شمارنده `۲`)
   - `پرونده تشخیصی مو` (`#hair-record` - آیکون `biotech`)
   - `ثبت نظر و دریافت هدیه` (`review-rewards.html` - آیکون `rate_review`)
   - خط جداکننده + `خروج از حساب` (`auth.html` - آیکون `logout`).
- **سایدبارهای محتوایی/فیلتر در ۶ صفحه عمومی دیگر (`<aside>`):** علاوه بر `user-dashboard.html`، صفحات `services.html` (سایدبار فیلتر خدمات)، `shop.html` و `shop-homecare.html` (سایدبار فیلتر فروشگاه)، `blog-post.html` (ستون کناری مقاله)، `academy-player.html` (لیست پخش دروس LMS) و `academy-exam.html` (پنل ناوبری سوالات آزمون) نیز دارای ستون `<aside>` اختصاصی هستند که جزئیات کامل آن‌ها در بخش ۳ برای هر صفحه مستند شده است.

#### ب) سایدبار یکپارچه پنل مدیریت (Admin Sidebar Shell — مشترک در ۱۵ صفحه ادمین به جز `admin-login.html`)
تمامی ۱۵ صفحه عملیاتی ادمین از چیدمان `max-w-[1440px]` دو ستونه (`aside` با عرض `lg:w-64` چسبان در راست + `main` در چپ) بدون هدر و فوتر عمومی استفاده می‌کنند. ساختار سایدبار از بالا به پایین:
1. **هدر برند سایدبار:** نشان مربعی `SD`، عنوان `سالن و آکادمی سوگند` و زیرعنوان `پنل مدیریت یکپارچه سالن`.
2. **دکمه اقدام اصلی (Primary CTA):** `📞 ثبت سریع نوبت تلفنی` (`href="admin-quick-booking.html"`، آیکون `add_call`).
3. **منوی ناوبری ۱۴ گانه (تک‌سطحی بدون بخش‌های جمع‌شونده/Collapsible و بدون شمارنده):**
   1. `داشبورد پذیرش` (`admin-reception.html` - آیکون `grid_view`)
   2. `ثبت سریع نوبت تلفنی` (`admin-quick-booking.html` - آیکون `phone_in_talk`)
   3. `تقویم و نوبت‌دهی` (`admin-calendar.html` - آیکون `calendar_month`)
   4. `تعرفه خدمات و تخفیف‌ها` (`admin-services.html` - آیکون `design_services`)
   5. `سفارشات فروشگاه هوم‌کر` (`admin-orders.html` - آیکون `local_shipping`)
   6. `مدیریت محتوا و مقالات (CMS)` (`admin-cms.html` - آیکون `post_add`)
   7. `صندوق و پوز فروش` (`pos-cashier.html` - آیکون `payments`)
   8. `پرونده کلاینت‌ها (CRM)` (`client-crm.html` - آیکون `perm_contact_calendar`)
   9. `شیفت و حضور پرسنل` (`staff-shifts.html` - آیکون `schedule`)
   10. `پورتال آرتیست` (`staff-portal.html` - آیکون `badge`)
   11. `پورسانت و مالی` (`staff-commission.html` - آیکون `price_change`)
   12. `انبار و ملزومات` (`inventory.html` - آیکون `inventory_2`)
   13. `فرمولاسیون و میلی‌گرم` (`inventory-advanced.html` - آیکون `science`)
   14. `مدیران و دسترسی‌ها (RBAC)` (`admin-roles.html` - آیکون `admin_panel_settings`)
4. **ویجت فوتر سایدبار (Staff Identity & Actions):**
   - باکس هویت کارمند واردشده (مقداردهی استاتیک در سورس صفحات):
     - **حالت ۱ (۱۱ صفحه):** نمایش آواتار حرف `س`، نام `سارا افشار` و نقش `مدیر داخلی سالن` در صفحات `admin-calendar.html`، `admin-quick-booking.html`، `admin-reception.html`، `client-crm.html`، `client-profile.html`، `inventory.html`، `inventory-advanced.html`، `pos-cashier.html`، `staff-commission.html`، `staff-portal.html` و `staff-shifts.html`.
     - **حالت ۲ (۴ صفحه):** نمایش نام `سوگند احمدی` و نقش `مالک سالن (Super Admin)` در صفحات `admin-cms.html`، `admin-orders.html`، `admin-roles.html` و `admin-services.html`.
   - دکمه‌های دوتایی پایین: `سایت عمومی` (`href="index.html"` - آیکون `public`) و `خروج امن` (`href="admin-login.html"` - آیکون `logout`).

#### ج) نوار بالای صفحه ورود مدیریت (`admin-login.html`)
این صفحه به جای سایدبار و هدر عمومی، یک نوار برندینگ ۶۴ پیکسلی (`<nav>`) شامل لوگو و عنوان `پرتال مدیریت سالن و آکادمی سوگند` (`Gloss Dream Internal Enterprise Portal`) و دکمه `← بازگشت به وب‌سایت عمومی` (`index.html`) دارد.

### ۲.۵ فوتر سراسری (Public Persistent Footer)
در پایین تمام ۲۶ صفحه عمومی (`<footer class="app-footer bg-[#ffe8ee] border-t border-[#debec8]/60">`) قرار دارد و از شبکه ۴ ستونه (`grid-cols-1 md:grid-cols-2 lg:grid-cols-4`) و نوار کپی‌رایت زیرین تشکیل شده است (بدون فرم خبرنامه و بدون آیکون‌های شبکه‌های اجتماعی). بررسی دقیق کد صفحات نشان می‌دهد **۲ واریانت فوتر** در سایت وجود دارد:

#### واریانت A: فوتر استاندارد شعبه زعفرانیه (۲۰ صفحه)
در ۲۰ صفحه `academy-exam.html`، `academy-player.html`، `auth.html`، `booking.html`، `bridal-packages.html`، `careers-models.html`، `cart.html`، `hair-quiz.html`، `index.html`، `product-detail.html`، `pwa-install.html`، `review-rewards.html`، `service-detail.html`، `services.html`، `shop.html`، `shop-homecare.html`، `therapy-compare.html`، `user-dashboard.html`، `vip-club.html` و `workshop-booking.html` رندر می‌شود (صفحات `auth.html` و `user-dashboard.html` تنها روی تصویر لوگوی ستون ۱ ویژگی‌های `width="36" height="36"` و `shrink-0` اضافه دارند):
1. **ستون ۱ (برند و اعتبار):** لوگو + عنوان `سالن و آکادمی سوگند`، متن معرفی مرکز و آکادمی، و بج تاییدیه `دارای سرتیفیکیت رسمی QAL انگلیس` (آیکون `verified`).
2. **ستون ۲ (`خدمات تخصصی سالن`):** ۵ لینک:
   - `نانوبوتاکس و هیدروتراپی مو` (`services.html`)
   - `رنگ و لایت روسی، آمبره و بالیاژ` (`services.html`)
   - `کراتین گیاهی بدون قرنطینه` (`services.html`)
   - `پکیج‌های فوق تخصصی عروس VIP` (`bridal-packages.html`)
   - `مقایسه هوشمند تراپی‌های مو` (`therapy-compare.html`)
3. **ستون ۳ (`آکادمی و آموزش`):** ۵ لینک:
   - `سامانه آموزش مجازی هنرجویان` (`academy-player.html`)
   - `ورکشاپ‌های تخصصی حضوری` (`workshop-booking.html`)
   - `آزمون جامع و استعلام مدارک` (`academy-exam.html`)
   - `ثبت‌نام مدل آموزشی و جذب همکار` (`careers-models.html`)
   - `باشگاه مشتریان و امتیازات شکوفه` (`vip-club.html`)
4. **ستون ۴ (`ارتباط و ساعات کاری`):**
   - ساعت کاری (`schedule`): `شنبه تا پنج‌شنبه: ۱۰:۰۰ الی ۱۹:۰۰`
   - شماره تماس (`phone`): `۰۲۱ - ۲۲ ۰۰ ۰۰ ۰۰`
   - آدرس (`location_on`): `تهران، زعفرانیه، خیابان آصف، مجتمع تجاری لوکس`
   - دکمه CTA تمام‌عرض: `رزرو فوری نوبت سالن` (`booking.html` با آیکون `arrow_back`).
5. **نوار زیرین (Sub-footer Bottom Bar):**
   - متن کپی‌رایت: `© ۱۴۰۳ تمامی حقوق مادی و معنوی متعلق به سالن زیبایی و آکادمی سوگند می‌باشد.`
   - ۳ لینک انتهایی: `نصب اپلیکیشن سالن (PWA)` (`pwa-install.html`)، `قوانین و حریم خصوصی` (`vip-club.html`)، `ورود پرسنل و مدیریت سالن` (`admin-login.html`).

#### واریانت B: فوتر شعبه فرشته / برج نماد الهیه (۶ صفحه)
در ۶ صفحه `blog.html`، `blog-post.html`، `contact.html`، `courses.html`، `gallery.html` و `payment-callback.html` با محتوای اختصاصی زیر رندر می‌شود:
1. **ستون ۱ (برند و اعتبار):** تصویر لوگو با ابعاد `36×36` + عنوان `سالن و آکادمی سوگند`، معرفی تخصصی احیا، صافی، کراتین، رنگ روسی و آکادمی بین‌المللی و بج `دارای سرتیفیکیت رسمی QAL انگلیس`.
2. **ستون ۲ (`خدمات تخصصی سالن`):** ۵ لینک شامل ۴ لینک اول مشترک با واریانت A و لینک پنجم `گالری نمونه‌کارهای قبل و بعد` (`gallery.html`).
3. **ستون ۳ (`آکادمی و آموزش`):** ۵ لینک: `کاتالوگ دوره‌های آموزشی` (`courses.html`)، `سامانه آموزش مجازی هنرجویان` (`academy-player.html`)، `ورکشاپ‌های تخصصی حضوری` (`workshop-booking.html`)، `آزمون جامع و استعلام مدارک` (`academy-exam.html`) و `ثبت‌نام مدل آموزشی و جذب همکار` (`careers-models.html`).
4. **ستون ۴ (`ارتباط و ساعات کاری`):**
   - ساعت کاری (`schedule`): `شنبه تا پنج‌شنبه: ۱۰:۰۰ الی ۲۰:۰۰`
   - شماره تماس (`phone` با `dir="ltr"`): `021 - 22 01 85 40`
   - آدرس (`location_on`): `تهران، فرشته، برج نماد الهیه، طبقه ۴ VIP`
   - لینک متنی `مشاهده آدرس دقیق شعب و مسیریابی` (`contact.html` با آیکون `arrow_back`) و دکمه تمام‌عرض `.btn-primary` با عنوان `رزرو فوری نوبت سالن` (`booking.html`).
5. **نوار زیرین (Sub-footer Bottom Bar):**
   - متن کپی‌رایت: `© ۱۴۰۳ تمامی حقوق مادی و معنوی متعلق به سالن و آکادمی تخصصی سوگند است.`
   - ۳ لینک انتهایی: `قوانین و ضمانت ۱ ساله` (`contact.html`)، `مجله تریکولوژی` (`blog.html`)، `ورود پرسنل اداری` (`admin-login.html`).

### ۲.۶ لایه‌های شناور و همپوشانی سراسری (Global Overlays, Toasts & Widgets)
1. **ویجت ناوبری شناور ۲۷ صفحه (`src/js/navigator.js`):**
   - در تمامی صفحات (به جز نبود آن اگر اسکریپت لود نشود، در ۴۲ صفحه لینک شده است) یک دکمه شناور ثابت در گوشه پایین-راست (`#sogand-nav-trigger` داخل `#sogand-nav-widget`) با متن `🌸 فهرست ۲۷ صفحه طرح` و بج `۲۷ صفحه` رندر می‌شود.
   - با کلیک یا فشردن `Ctrl+K` / `Cmd+K` مودال `#sogand-nav-modal` باز می‌شود که شامل: هدر مودال + دکمه بستن `#sogand-nav-close`، نوار تب‌های دسته‌بندی (`همه صفحات (۲۷)`، `مشتریان و خدمات (۱۵)`، `آکادمی و آموزش (۴)`، `مدیریت و پرسنل (۸)`)، اینپوت جستجو `#sogand-nav-search` (`placeholder="جستجوی صفحه..."`)، گرید کارت‌های ۲۷ صفحه (`#sogand-nav-grid` با هایلایت `صفحه کنونی شما`) و فوتر راهنمای کلید `Esc` است. (توجه: ۱۵ صفحه اضافه شده در فاز بعدی مثل `auth.html`, `user-dashboard.html`, `admin-login.html`, `admin-roles.html`, `admin-services.html`, `admin-orders.html`, `admin-cms.html`, `admin-quick-booking.html`, `client-profile.html`, `payment-callback.html`, `courses.html`, `gallery.html`, `contact.html`, `blog.html`, `blog-post.html` در این لیست ۲۷ تایی ثبت نشده‌اند).
2. **سیستم اعلان سراسری Toast (`window.showToast` در `src/js/main.js`):**
   - بنر کپسولی `.sogand-toast-banner` در بالای صفحه (`fixed top-24 left-1/2 -translate-x-1/2 z-[9999999]`) برای نمایش پیام‌های `success` (`🌸`)، `error` (`⚠️`) و `info` (`ℹ️`) به مدت `3.2` ثانیه.
   - علاوه بر توست سراسری، چندین صفحه سیستم توست محلی اختصاصی خود (از جمله `#dashboardToast`، `#receptionToast`، `#calendarToast`، `#quickBookingToast`، `#ordersToast`، `#staffToast`، `#portalToast`، `#toastNotification`، `#commissionToast`، `#inventoryToast` و `#weighingToast`) را در گوشه پایین-چپ (`fixed bottom-6 left-6`) تعریف کرده‌اند که در بخش مربوط به هر صفحه دقیقاً مستند شده است.
3. **نورپردازی پس‌زمینه محیطی (Ambient Lighting Accents):**
   - در ابتدای `<body>` صفحات، دو دایره بلور تزئینی غیرتعاملی (`aria-hidden="true"`, `pointer-events-none fixed inset-0 z-0`) با کلاس‌های `bg-pink-100/50 blur-3xl` و `bg-rose-100/30 blur-3xl` قرار دارد.
4. **وضعیت‌های لودینگ و خطای سراسری:** کامپوننت Loader یا Error Boundary سراسری در `src/js/main.js` وجود ندارد و وضعیت‌های خطا/خالی به‌صورت محلی درون صفحات (مانند `#wishlistEmptyState` در `user-dashboard.html` یا پیام خطای اعتبارسنجی موبایل در فرم‌ها) پیاده‌سازی شده‌اند.

---

## ۳. تحلیل صفحه‌به‌صفحه بخش عمومی، مشتریان، احراز هویت و آکادمی (۲۶ صفحه)

*(یادآوری: تمام ۲۶ صفحه این بخش دارای پوسته مشترک هدر چسبان، کشوی موبایل، فوتر ۴ ستونه و داک پایین موبایل هستند که در بخش ۲ مستند شدند؛ در زیر ساختار دقیق بخش `<main>`، `<aside>`های اختصاصی، مودال‌ها و اسکریپت‌های هر صفحه به ترتیب بصری از بالا به پایین آمده است.)*

### ۳.۱ صفحه اصلی سالن و آکادمی — `/index.html`
- **مسیر URL و فایل منبع:** `/index.html` (یا `/`) — `frontend/index.html` (۶۹۸ خط)
- **پوسته و لینک فعال ناوبری:** لینک `صفحه اصلی` در هدر و `صفحه اصلی` (`data-nav-item="home"`) در داک موبایل با `aria-current="page"` فعال است.
- **بخش‌های بصری (از بالا به پایین درون `<main>`):**
  1. **بخش ۱ — هیرو و نمایشگر تعاملی قبل/بعد (`Hero & Interactive Transformation Showcase`):**
     - کارت سفید `rounded-3xl` با چیدمان ۱۲ ستونی (`lg:col-span-7` در راست برای متن و `lg:col-span-5` در چپ برای اسلایدر):
     - **ستون راست:** بج وضعیت نقطه‌دار `سالن زیبایی و آکادمی تخصصی سوگند (گَلَس دریم)`، تیتر `h1` (`درخشش ابریشمی و شاین شیشه‌ای؛ معجزه احیای سلامت تارهای موی شما`)، پاراگراف توضیح خدمات تریکولوژی، نانوریباندینگ و فیلرتراپی در شمال تهران، دو دکمه CTA (`رزرو آنلاین وقت مشاوره و نوبت` به `booking.html` با آیکون `calendar_month` و `کوئیز هوشمند آنالیز مو` به `hair-quiz.html` با آیکون `psychology`)، و شبکه ۳ ستونه شاخص اعتماد (Trust KPIs):
       - کارت KPI ۱: `+۵,۲۰۰` — `کلاینت راضی در سال جاری`
       - کارت KPI ۲: `۱۰۰٪` — `تضمین سلامت بدون فرمالدئید`
       - کارت KPI ۳: `۱۲ ماه` — `ماندگاری با گارانتی کتبی`
     - **ستون چپ (اسلایدر تعاملی قبل/بعد `#comparison-container`):** کانتینر `aspect-[4/5]` با دو تصویر لایه‌لایه (`After Treatment` و `#before-layer` / `#before-img` با عرض اولیه `50%`)، دستگیره قابل کشیدن `#slider-handle` (آیکون `drag_indicator`)، دو بج روی تصویر (`بعد از کراتین (شاین)` در راست و `قبل از درمان (وز)` در چپ) و راهنمای `اسلایدر را بکشید تا نتیجه قبل و بعد را مقایسه کنید`.
  2. **بخش ۲ — کاتالوگ خدمات منتخب (`Signature Services Catalog`):**
     - هدر بخش: برچسب `لاین‌های تخصصی سالن`، تیتر `h2` (`خدمات منتخب و پرطرفدار گلس دریم`) و لینک `مشاهده همه ۱۸ خدمت تخصصی` به `services.html`.
     - گرید ۴ ستونه کارت‌های خدمات (`grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6`):
       1. **کارت ۱:** تصویر `aspect-[4/3]` + بج `نانوریباندینگ`، عنوان `کراتین ابریشمی و بوتاکس درمانی`، توضیح کوتاه، قیمت `از ۲,۴۰۰,۰۰۰ ت` و لینک `رزرو نوبت` (`booking.html`).
       2. **کارت ۲:** تصویر + بج `رنگ و لایت`، عنوان `بالیاژ روسی و آمبره ژورنالی`، توضیح کوتاه، قیمت `از ۳,۲۰۰,۰۰۰ ت` و لینک `رزرو نوبت` (`booking.html`).
       3. **کارت ۳:** تصویر + بج `پکیج عروس`، عنوان `استودیو رویال و میکاپ عروس VIP`، توضیح کوتاه، قیمت `از ۸,۵۰۰,۰۰۰ ت` و لینک `مشاهده پکیج‌ها` (`bridal-packages.html`).
       4. **کارت ۴:** تصویر + بج `اسپا و ناخن`، عنوان `کاشت ناخن روسی و پدیکور اسپا`، توضیح کوتاه، قیمت `از ۷۵۰,۰۰۰ ت` و لینک `رزرو نوبت` (`booking.html`).
  3. **بخش ۳ — بنر آکادمی و کارگاه‌ها (`#academy-section`):**
     - کادر `rounded-3xl` با تصویر پس‌زمینه کمرنگ (`opacity-15`) و گرادیان، چیدمان ۱۲ ستونی:
     - **ستون راست (۸ ستون):** بج `🎓 آکادمی بین‌المللی گلس دریم + مدرک معتبر CPD انگلستان`، تیتر `h2` (`ورکشاپ‌های جامع تخصصی احیا، صافی و رنگ مو`)، پاراگراف معرفی آموزش اسپات‌پلیر و کارگاه الهیه، و دو دکمه (`رزرو صندلی در ورکشاپ بعدی` به `workshop-booking.html` با آیکون `chair` و `ورود به سامانه آموزش مجازی` به `academy-player.html` با آیکون `play_circle`).
     - **ستون چپ (۴ ستون):** کارت شیشه‌ای `سرتیفیکیت بین‌المللی` با ایموجی `🏅` و توضیح امکان استعلام آنلاین کد مدرک در سامانه QAL.
  4. **بخش ۴ — نظرات مشتریان و باشگاه وفاداری دختران صورتی (`Client Testimonials & Pink Club Loyalty`):**
     - شبکه ۱۲ ستونی دو بخشی (`lg:col-span-7` و `lg:col-span-5`):
     - **پنل راست (نظرات مشتریان):** هدر با عنوان `تجربه مراجعین و نظرات کلاینت‌ها` و امتیاز `۴.۹۵ از ۵.۰` (ستاره پر `star`)، شبکه دو ستونه کارت نظر:
       - کارت نظر ۱: `مینا شمس‌آبادی` (`۲ روز پیش`) + متن تجربه بوتاکس سرد.
       - کارت نظر ۲: `دکتر آناهیتا فرهمند` (`۱ هفته پیش`) + متن تجربه مواد بدون بو.
       - دکمه لینک تمام‌عرض پایین کارت: `ثبت نظر و دریافت امتیاز وفاداری` (`review-rewards.html` با آیکون `redeem`).
     - **پنل چپ (بنر باشگاه وفاداری):** عنوان `🌸 باشگاه وفاداری دختران صورتی`، متن توضیح امتیاز شکوفه، باکس سفید سطح عضویت (`سطح عضویت فعلی: دختر شکوفه‌ای (Blossom Girl)` و `پاداش ورود اولیه: ۵۰۰ امتیاز خوش‌آمدگویی`) و دکمه `مشاهده پنل باشگاه مشتریان VIP` (`vip-club.html` با آیکون `loyalty`).
- **فرم‌ها و جداول:** این صفحه فاقد فرم، ورودی متنی و جدول است.
- **کنترل‌های تعاملی و اسکریپت‌ها:** اسلایدر مقایسه قبل/بعد `#comparison-container` با پشتیبانی کامل از رویدادهای ماوس (`mousedown`, `mousemove`, `mouseup`) و لمس (`touchstart`, `touchmove`, `touchend`) و تنظیم خودکار عرض `#before-img` هنگام `resize`.


### ۳.۲ گالری نمونه‌کارهای قبل و بعد — `/gallery.html`
- **مسیر URL و فایل منبع:** `/gallery.html` — `frontend/gallery.html` (۱۰۳۹ خط)
- **پوسته و لینک فعال ناوبری:** لینک `گالری نمونه‌کارها` در هدر دسکتاپ با `aria-current="page"` فعال است؛ فوتر از نوع دوم (شامل لینک `گالری نمونه‌کارهای قبل و بعد` و آدرس شعبه فرشته، برج نماد الهیه و لینک `ورود پرسنل اداری`) است.
- **بخش‌های بصری (از بالا به پایین درون `<main>`):**
  1. **بخش هیرو و معرفی پورتفولیو:**
     - بج کپسولی `آلبوم رسمی نتایج واقعی بدون افکت و فیلتر` (آیکون `auto_awesome`)
     - تیتر `h1`: `شاهکار هنر احیا، تریکولوژی و کراتین مو`
     - پاراگراف توضیح ثبت تصاویر با لنز ماکرو در سالن VIP و ضمانت ۱۲ ماهه
     - ردیف ۳ نشان اعتماد (Trust Badges): `بیش از ۳۵۰۰ نمونه موفق` (`verified`)، `۱۰۰٪ مواد گیاهی بدون بو و گاز` (`spa`)، `ضمانت‌نامه کتبی ۱ ساله ماندگاری` (`security`).
  2. **نوار فیلتر دسته‌بندی تکنیک‌ها (`aria-label="فیلتر تکنیک‌ها"`):** ۶ دکمه فیلتر با فراخوانی `filterGallery(category, this)`:
     - `همه نمونه‌ها (۸)` (`all`، پیش‌فرض فعال `.active`)
     - `نانو کلاژن و صافی` (`collagen`)
     - `بوتاکس و پروتئین سرد` (`botox`)
     - `خاویارتراپی و اسپا` (`caviar`)
     - `رنگ و لایت روسی` (`color`)
     - `اکستنشن موی طبیعی` (`extension`)
  3. **گرید ۸ کارته پورتفولیو (`#galleryGrid` با گرید ۱ تا ۴ ستونه):** هر کارت (`<article class="gallery-item" data-category="...">`) دارای ناحیه تصویری تقسیم‌شده دو بخشی `قبل` / `بعد` (با آیکون‌های نمادین روی پس‌زمینه رنگی تیره و لایه هاور `zoom_in` با متن `بزرگنمایی و پرونده تریکولوژی` که `openLightbox(id)` را باز می‌کند)، تگ دسته‌بندی، مدت اجرا، عنوان `h3`، توضیح ۲ خطی، نام مستر، دکمه آیکون اطلاعات (`info` برای باز کردن لایت‌باکس) و لینک `رزرو این متد` (`booking.html`):
     1. **کارت ۱ (`collagen`):** عنوان `احیا موی به شدت سوخته با نانو کلاژن برزیلی` — قبل: `دکلره سوخته` (`کشسانی ۱۰۰٪`) | بعد: `احیا ابریشمی` (`شاین آینه‌ای ۱۰۰٪`) | بج: `نانو کلاژن` | زمان: `۳ ساعت و نیم` | مستر: `سوگند احمدی`.
     2. **کارت ۲ (`collagen`):** عنوان `صافی شلاق شیشه‌ای بدون آسیب برای موهای با بافت ضخیم` — قبل: `فر ریز آفریقایی` (`تراکم بالا و وز`) | بعد: `صافی شیشه‌ای` (`ماندگاری ۱۲ ماه`) | بج: `کراتین صافی` | زمان: `۴ ساعت` | مستر: `پریناز کاظمی`.
     3. **کارت ۳ (`botox`):** عنوان `درمان هیدراتاسیون و پروتئین سرد بدون تغییر حالت طبیعی مو` — قبل: `خشک و کدر` (`شکننده و بی‌آب`) | بعد: `هیدراته عمیق` (`انعطاف و لطافت`) | بج: `بوتاکس سرد` | زمان: `۲ ساعت` | مستر: `مهسا نوری`.
     4. **کارت ۴ (`caviar`):** عنوان `خاویارتراپی لوکس و مایکرومیست اوزون برای تقویت ریشه و ساقه` — قبل: `موخوره سه‌شاخه` (`نوک‌های تکه‌تکه`) | بعد: `پک خاویار سلطنتی` (`کوتیکول بسته و براق`) | بج: `اسپا و خاویار` | زمان: `۱ ساعت و نیم` | مستر: `مریم سعادتی`.
     5. **کارت ۵ (`color`):** عنوان `تکنیک بالیاژ روسی کانتورینگ چهره و پلاتینه مرواریدی` — قبل: `پایه زرد و خردلی` (`رنگ تیره ناهمگون`) | بعد: `بالیاژ روسی شنی` (`بدون رفله نارنجی`) | بج: `رنگ و لایت` | زمان: `۵ ساعت` | مستر: `سوگند احمدی`.
     6. **کارت ۶ (`extension`):** عنوان `اکستنشن مایکرو بیوتی با موی ۱۰۰٪ طبیعی سرچیده ازبکستان` — قبل: `کم‌پشت و کوتاه` (`حجم ناکافی`) | بعد: `۲۰۰ شاخه لیزری` (`۱۰۰٪ موی طبیعی`) | بج: `اکستنشن لیزری` | زمان: `۳ ساعت` | مستر: `پریناز کاظمی`.
     7. **کارت ۷ (`color`):** عنوان `پاک‌کردن رنگ شرابی و حنا بدون آسیب و رسیدن به بلوند اروپایی` — قبل: `رنگ شرابی تیره` (`پیگمنت قرمز ماندگار`) | بعد: `بلوند کرمی بژ` (`بدون یک تار سوختگی`) | بج: `ریموو رنگ تیره` | زمان: `۴ ساعت و نیم` | مستر: `سوگند احمدی`.
     8. **کارت ۸ (`botox`):** عنوان `پلکس‌تراپی و احیای اورژانسی برای موهای در آستانه قطع شدن` — قبل: `مات و دهیدراته` (`تخلخل بحرانی`) | بعد: `فست‌ریپیر پیوند` (`تراکم فیبر مو`) | بج: `فست‌ریپیر فوری` | زمان: `۲ ساعت` | مستر: `مهسا نوری`.
  4. **بنر دعوت به مشاوره رایگان (`Free Consultation CTA Banner`):** آیکون `help_outline`، تیتر `h2`: `هنوز در انتخاب تکنیک مناسب موی خود تردید دارید؟`، پاراگراف توضیحی و دو دکمه (`شروع آنالیز هوشمند مو (۲ دقیقه)` به `hair-quiz.html` و `ارسال عکس مو برای مشاوره VIP` به `contact.html`).
- **مودال پرونده تریکولوژی (`#galleryLightboxModal`):**
  - هدر مودال: آیکون `medical_information`، عنوان `#modalTitle` و دکمه بستن (`close` -> `closeLightboxDirect()`).
  - بدنه مودال: باکس دو ستونه مقایسه وضعیت اولیه (`#modalBeforeDesc`) و نتیجه نهایی (`#modalAfterDesc`)، گرید ۴ کارت مشخصات فنی (`درجه تخریب ساقه` -> `#modalDamage`، `مواد اصلی به کار رفته` -> `#modalProduct`، `مدت زمان فرایند` -> `#modalDuration`، `ماندگاری تضمینی` -> `#modalWarranty`) و باکس گزارش تکنیکال مستر تریکولوژی (`#modalNotes`).
  - فوتر مودال: لینک `درخواست مشاوره رایگان با این مستر` (`contact.html`)، دکمه `بستن` و دکمه `رزرو نوبت برای این متد` (`booking.html`).
- **فرم‌ها و جداول:** این صفحه فاقد فرم و جدول است.

### ۳.۳ تماس با ما، شعب VIP و مشاوره رایگان — `/contact.html`
- **مسیر URL و فایل منبع:** `/contact.html` — `frontend/contact.html` (۶۳۹ خط)
- **پوسته و لینک فعال ناوبری:** لینک `تماس و شعب` در کشوی موبایل موجود است؛ در هدر دسکتاپ هیچ لینکی فعال نیست.
- **بخش‌های بصری (از بالا به پایین درون `<main>`):**
  1. **هیرو صفحه:** بج `پاسخگویی و مشاوره تخصصی در سالن و آکادمی` (`support_agent`)، تیتر `h1`: `شعب VIP، اطلاعات تماس و مشاوره تریکولوژی` و پاراگراف معرفی شعب فرشته و الهیه.
  2. **گرید ۲ ستونه کارت شعب (`2 Branch Cards`):**
     - **کارت شعبه ۱ (`سالن زیبایی و هیر اسپا سوگند فرشته`):** بج `شعبه ۱ (VIP کلاینت‌ها و خدمات مو)`، آیکون `content_cut`، آدرس (`تهران، خیابان فرشته (شهید فیاضی)، بعد از خیابان بوسنی هرزگوین، پلاک ۴۲، برج سناتور، طبقه ۵، واحد VIP`)، دو شماره تماس (`021 - 22 01 85 40` و `0912 - 123 4567` با لینک `tel:`)، ساعت کاری (`شنبه تا پنج‌شنبه: ۱۰:۰۰ الی ۲۰:۰۰ (جمعه‌ها با رزرو قبلی)`)، باکس امکانات رفاهی (۴ مورد: `پارکینگ اختصاصی رایگان`، `اتاق آنالیز و مشاوره خصوصی`، `کافی‌بار و پذیرایی نوشیدنی`، `دستگاه تصفیه هوای کراتین`)، و ۳ دکمه عملیات (`مسیریابی در نشان` به `https://neshan.org`، `گوگل‌مپ (Google Maps)` به `https://maps.google.com` و `رزرو نوبت در فرشته` به `booking.html`).
     - **کارت شعبه ۲ (`آکادمی تریکولوژی و آموزش سوگند الهیه`):** بج `شعبه ۲ (آکادمی بین‌المللی و آموزش)`، آیکون `workspace_premium`، آدرس (`تهران، الهیه، انتهای خیابان مریم شرقی، پلاک ۱۸، ساختمان تخصصی سوگند، طبقه ۲ و ۳ (ورکشاپ سنتر)`)، دو شماره تماس (`021 - 22 05 77 90` و `0919 - 876 5432`)، ساعت کاری (`شنبه تا چهارشنبه: ۹:۰۰ الی ۱۸:۰۰ (ویژه هنرجویان)`)، باکس امکانات آموزشی (۴ مورد: `سالن تمرین عملی مجهز به ۳۰ یونیت`، `دستگاه‌های تریکولوژی و میکروسکوپ مو`، `دفتر صدور مدارک بین‌المللی QAL`، `تامین رایگان مدل زنده برای هنرجو`)، و ۳ دکمه عملیات (`مسیریابی در نشان`، `گوگل‌مپ (Google Maps)` و `مشاهده دوره‌های آکادمی` به `courses.html`).
  3. **بخش فرم درخواست آنالیز و مشاوره رایگان مو:** کادر `max-w-4xl` با بج `مشاوره آنلاین و مستقیم`، تیتر `h2`: `درخواست آنالیز و مشاوره رایگان مو` و فرم `#consultationForm`.
  4. **بخش ۴ ستونه شرایط خدمات و ضمانت‌نامه ۱ ساله:** تیتر `h2`: `شرایط شفاف خدمات و ضمانت‌نامه ۱ ساله سوگند بیوتی` و ۴ کارت شماره‌دار:
     - کارت ۱: `تضمین ۱۰۰٪ اصالت مواد`
     - کارت ۲: `ضمانت‌نامه کتبی ۱۲ ماهه`
     - کارت ۳: `تست رایگان الاستیسیته`
     - کارت ۴: `حق تغییر یا لغو نوبت` (تا ۲۴ ساعت پیش از موعد بدون جریمه)
- **فرم‌ها و ورودی‌ها (`#consultationForm`):**
  - **اکشن فرم:** `onsubmit="handleConsultationSubmit(event)"` (پاسخ سمت کلاینت بدون endpoint بک‌اند؛ با نمایش باکس `#formSuccessAlert` و ریست فرم).
  - فیلد ۱: `نام و نام خانوادگی کلاینت *` | نوع `text` | `required` | placeholder: `"مثال: سحر رادمنش"`.
  - فیلد ۲: `شماره تماس (جهت تماس یا پیام در واتس‌اپ) *` | نوع `tel` (`dir="ltr"`) | `required` | placeholder: `"۰۹۱۲XXXXXXX"`.
  - فیلد ۳: `وضعیت فعلی سلامت مو *` | نوع `select` | ۵ گزینه: `طبیعی بدون رنگ و آسیب` (`virgin`)، `دکلره شده و دارای کشسانی یا سوختگی` (`bleached`)، `رنگ شده تیره / دارای حنا یا رنگ شرابی` (`colored`)، `خشک، وز و دارای موخوره` (`dry`)، `فر ریز طبیعی با تمایل به صافی شیشه‌ای` (`curly`).
  - فیلد ۴: `خدمت یا متد مورد نظر *` | نوع `select` | ۶ گزینه: `احیا و کراتین نانو کلاژن` (`keratin`)، `بوتاکس سرد و پروتئین‌تراپی` (`botox`)، `خاویارتراپی و هیدروتراپی اسپا` (`caviar`)، `رنگ، بالیاژ روسی و آمبره` (`color`)، `اکستنشن لیزری با موی طبیعی` (`extension`)، `نمی‌دانم، نیاز به راهنمایی مستر دارم` (`advice`).
  - فیلد ۵: `ارسال تصویر وضعیت فعلی مو (اختیاری جهت تشخیص دقیق‌تر)` | نوع `file` (`#hairPhotoInput` با `accept="image/*"`, با کلاس `hidden` درون ناحیه drag-and-drop؛ نکته UX: در کد HTML کلیک روی باکس `div` به `hairPhotoInput.click()` متصل نشده و پیش‌نمایش فایل آپلودشده نیز پیاده‌سازی نشده است).
  - فیلد ۶: `توضیحات تکمیلی یا سابقه حساسیت` | نوع `textarea` (`rows="3"`) | placeholder: `"توضیحاتی مانند سابقه دکلره قبلی، حساسیت تنفسی یا پوست سر حساس..."`.
  - دکمه ثبت: `type="submit"` با عنوان `ثبت درخواست مشاوره رایگان` (همراه متن اطمینان محرمانگی و آیکون `lock`).
- **وضعیت پیام موفقیت:** باکس `#formSuccessAlert` که پس از ثبت فرم از حالت `hidden` خارج می‌شود.

### ۳.۴ مجله تخصصی تریکولوژی — `/blog.html`
- **مسیر URL و فایل منبع:** `/blog.html` — `frontend/blog.html` (۵۸۷ خط)
- **پوسته و لینک فعال ناوبری:** در هدر دسکتاپ لینک فعالی ندارد؛ در کشوی موبایل لینک `مجله تخصصی` موجود است.
- **بخش‌های بصری (از بالا به پایین درون `<main>`):**
  1. **هیرو مجله:** بج `دانشنامه علمی سلامت مو، تریکولوژی بالینی و هوم‌کر` (`menu_book`)، تیتر `h1`: `مجله تخصصی و آکادمیک تریکولوژی سوگند` و توضیح کوتاه.
  2. **بخش مقاله برگزیده ماه (`Featured Hero Article`):**
     - کارت ۱۲ ستونی دو بخشی: ستون چپ (`lg:col-span-5`) باکس تصویری گرادیانی بنفش/صورتی با بج `✨ برگزیده سردبیر`، آیکون `star` و `spa`، عنوان `پروتکل طلایی هوم‌کر`، نام نویسنده `مستر سوگند احمدی` و `۶ دقیقه مطالعه`؛ ستون راست (`lg:col-span-7`) تگ `مراقبت‌های خانگی (Homecare)`، تاریخ `۲ آبان ۱۴۰۳`، شمارنده `بیش از ۵,۴۰۰ بازدید`، عنوان `h2`، خلاصه مقاله، آواتار نویسنده (`سو`) و دکمه CTA `مطالعه مقاله کامل` (`blog-post.html`).
  3. **نوار فیلتر دسته‌بندی مقالات (`aria-label="دسته‌بندی مقالات"`):** ۶ دکمه پیلی: `همه مقالات (۷)`، `تریکولوژی و درمان مو`، `مراقبت هوم‌کر`، `کراتین و صافی`، `انتخاب رنگ و لایت`، `آموزش و آکادمی`. (*نکته فنی:* این دکمه‌ها فاقد `onclick` یا اسکریپت فیلترینگ هستند و تنها به‌صورت استاتیک رندر می‌شوند.)
  4. **گرید ۳ ستونه ۶ کارت مقاله (`6 Rich Article Cards`):** هر کارت دارای برچسب موضوعی، زمان مطالعه، تیتر `h3`، خلاصه ۳ خطی، نام نویسنده و لینک `مطالعه مقاله` به `blog-post.html`:
     1. `تفاوت اصلی بوتاکس مو و کراتین چیست و کدام برای شما مناسب‌تر است؟` (برچسب `تریکولوژی` | `۵ دقیقه مطالعه` | `مستر مهسا نوری`)
     2. `علت خشکی نوک موها بعد از دکلره و نحوه درمان فوری با خاویارتراپی` (برچسب `اسپا و احیا` | `۴ دقیقه مطالعه` | `مستر مریم سعادتی`)
     3. `۵ اشتباه مرگبار در شستشوی موهای کراتین شده با شامپوهای معمولی` (برچسب `هوم‌کر تخصصی` | `۷ دقیقه مطالعه` | `دکتر سوگند احمدی`)
     4. `نانوپلاستیا چیست؟ متد نوین احیا بدون فرمالدئید برای بانوان حساس و باردار` (برچسب `صافی ارگانیک` | `۶ دقیقه مطالعه` | `مستر پریناز کاظمی`)
     5. `پروتکل هوم‌کر تابستانه: محافظت از موهای رنگ‌شده در برابر کلر استخر و آفتاب` (برچسب `رنگ و لایت` | `۵ دقیقه مطالعه` | `مستر سوگند احمدی`)
     6. `چگونه یک هیرتراپیست حرفه‌ای شویم؟ نقشه راه ورود به بازار کار سالن‌های VIP` (برچسب `آموزش آکادمی` | `۸ دقیقه مطالعه` | `مدیریت آکادمی سوگند`)
  5. **باکس عضویت در خبرنامه (`Newsletter Subscription Box`):** آیکون `mark_email_read`، تیتر `h2`: `عضویت در خبرنامه هفتگی تریکولوژی و مراقبت مو`، توضیح و فرم تک‌فیلدی.
- **فرم‌ها و ورودی‌ها (فرم خبرنامه):**
  - فیلد: بدون برچسب جداگانه | نوع `text` | `required` | placeholder: `"شماره موبایل یا ایمیل شما..."`.
  - دکمه ثبت: `type="submit"` با عنوان `عضویت در خبرنامه` (با `onsubmit` نمایش `alert(...)` مرورگر).

### ۳.۵ جزئیات مقاله مجله تریکولوژی — `/blog-post.html`
- **مسیر URL و فایل منبع:** `/blog-post.html` — `frontend/blog-post.html` (۶۲۳ خط)
- **پوسته و چیدمان:** پوسته عمومی به همراه مسیر راهنما (Breadcrumbs) و چیدمان ۲ ستونه (`lg:col-span-8` بدنه مقاله در راست + `<aside class="lg:col-span-4 lg:sticky lg:top-24">` سایدبار مقاله در چپ).
- **بخش‌های بصری (از بالا به پایین درون `<main>`):**
  1. **مسیر راهنما (`nav aria-label="مسیر راهنما"`):** `صفحه اصلی` (`index.html`) / `مجله تخصصی` (`blog.html`) / `مراقبت‌های هوم‌کر` / `راهنمای جامع مراقبت‌های خانگی پس از کراتین`.
  2. **ستون اصلی مقاله (`<article class="lg:col-span-8">`):**
     - **هدر و متادیتا (`.article-header`):** بج `پروتکل رسمی کلینیکال هوم‌کر` (`spa`)، تیتر `h1`، آواتار `سو` و مشخصات `نگارش توسط: دکتر سوگند احمدی` (`۲ آبان ۱۴۰۳`)، زمان مطالعه `۶ دقیقه مطالعه` و آمار `۵,۴۲۰ بازدید`.
     - **بنر تصویری شاخص:** باکس گرادیانی تیره با آیکون `sanitizer`، تیتر `h2`: `پروتکل حفظ کوتیکول مو در حمام منزل`.
     - **باکس فهرست مطالب (`Table of Contents Box`):** آیکون `format_list_bulleted` و لیست شماره‌دار ۶ لینک لنگر (`#section-1` تا `#section-5` و `#section-faq`).
     - **بدنه مقاله:** شامل ۵ بخش سرفصل‌دار (`h2` برای `#section-1` تا `#section-5`)، لیست بولت‌دار ۳ موردی، باکس نکته طلایی (`نکته طلایی از زبان مستر سوگند:`) و بخش پرسش‌های متداول (`#section-faq` شامل ۲ آکاردئون `<details>`: ۱- `آیا می‌توان با موی کراتین شده به استخر رفت؟` و ۲- `چند وقت یک‌بار باید موهایم را بشویم؟`).
     - **ایراد کنتراست مشاهده‌شده در کد (`blog-post.html` خطوط ۳۰۰، ۳۳۲ و ۳۳۹):** در باکس نکته طلایی با پس‌زمینه زرد روشن (`bg-amber-50`) و در هر دو تگ `<p>` داخل `<details>` با پس‌زمینه طوسی روشن (`bg-slate-50`)، کلاس `text-white/90` به اشتباه قرار گرفته که باعث سفید شدن متن روی زمینه روشن و افت شدید خوانایی می‌شود.
     - **بخش دیدگاه‌ها و پرسش‌های کاربران:** تیتر `دیدگاه‌ها و پرسش‌های کاربران (۲ نظر)`، ۲ کارت دیدگاه موجود همراه با کادر پاسخ مستر/پشتیبانی (`فرشته ناصری` + پاسخ مستر سوگند، `مهناز صادقی` + پاسخ پشتیبانی تریکولوژی) و فرم ثبت دیدگاه جدید.
  3. **ستون سایدبار چسبان (`<aside class="lg:col-span-4">`):** دارای ۳ ویجت:
     - **ویجت ۱ — پیشنهاد محصول هوم‌کر:** بج `پیشنهاد تریکولوژیست`، باکس تصویر نمادین `پکیج هوم‌کر تخصصی K-Pro`، عنوان `پک کامل مراقبت خانگی بعد از کراتین فلورا اکتیو`، قیمت خط‌خورده `۲,۱۰۰,۰۰۰` و قیمت فعلی `۱,۸۵۰,۰۰۰ تومان`، و دکمه `خرید فوری` (`cart.html`).
     - **ویجت ۲ — دعوت به رزرو سریع:** آیکون `calendar_month`، تیتر `موهای شما نیاز به احیا یا کراتین دارد؟` و دکمه `رزرو آنلاین نوبت سالن` (`booking.html`).
     - **ویجت ۳ — مقالات مرتبط و پیشنهادی:** ۳ لینک مقاله با برچسب و زمان مطالعه که همگی به `blog.html` متصل هستند.
- **فرم‌ها و ورودی‌ها (فرم ثبت دیدگاه جدید در مقاله):**
  - **اکشن فرم:** `onsubmit="event.preventDefault(); alert(...); event.target.reset();"`
  - فیلد ۱: بدون `<label>` | نوع `text` | `required` | placeholder: `"نام شما *"`.
  - فیلد ۲: بدون `<label>` | نوع `text` | `required` | placeholder: `"شماره تماس یا ایمیل (منتشر نمی‌شود) *"`.
  - فیلد ۳: بدون `<label>` | نوع `textarea` (`rows="3"`) | `required` | placeholder: `"متن پیام یا سوال شما..."`.
  - دکمه ثبت: `type="submit"` با عنوان `ثبت دیدگاه`.

### ۳.۶ راهنمای نصب وب‌اپلیکیشن (PWA) — `/pwa-install.html`
- **مسیر URL و فایل منبع:** `/pwa-install.html` — `frontend/pwa-install.html` (۵۲۱ خط)
- **بخش‌های بصری (از بالا به پایین درون `<main>`):**
  1. **باکس هیرو و سوئیچر سیستم‌عامل:** آیکون گرادیانی `install_mobile`، تیتر `h1`: `نصب وب‌اپلیکیشن اختصاصی سالن سوگند (PWA)`، پاراگراف معرفی و دو دکمه تب سوئیچر سیستم‌عامل:
     - `#tab-ios`: `راهنمای آیفون (iOS / Safari)` (`switchOSTab('ios')`)
     - `#tab-android`: `راهنمای اندروید (Android / Chrome)` (`switchOSTab('android')`)
  2. **گرید ۲ ستونه کارت‌های راهنمای گام‌به‌گام نصب:**
     - **کارت راهنمای iOS (`#ios-guide`):** هدر `مراحل ۳ گانه نصب در مرورگر Safari آیفون:` + بج `iOS` + ۳ کارت مرحله شماره‌دار (۱- `دکمه اشتراک‌گذاری (Share) را لمس کنید`، ۲- `گزینه Add to Home Screen را انتخاب کنید`، ۳- `لمس دکمه Add در گوشه بالا`).
     - **کارت راهنمای Android (`#android-guide`):** هدر `مراحل ۳ گانه نصب در مرورگر Chrome اندروید:` + بج `Android` + ۳ کارت مرحله شماره‌دار (۱- `منوی سه نقطه کروم را باز کنید`، ۲- `گزینه Install App یا افزودن به صفحه اصلی`، ۳- `تأیید نصب اپلیکیشن`).
  3. **نوار تعاملی اعلان‌ها و کپی لینک:** آیکون `notifications_active`، عنوان `فعال‌سازی نوتیفیکیشن یادآوری نوبت و تخفیف‌ها` همراه بج وضعیت `#notif-badge` (`غیرفعال`)، دکمه `کپی لینک وب‌اپ` (`#copy-btn-label` -> `copyPwaUrl()` برای کپی آدرس `https://app.glossdream.ir`) و دکمه `فعال‌سازی نوتیفیکیشن` (`#notif-cta` -> `requestNotificationAccess()`).
  4. **کادر پیام پاداش (`#reward-unlocked`):** در حالت اولیه `hidden` است و پس از کلیک روی فعال‌سازی نوتیفیکیشن با پیام `🎉 تبریک! نوتیفیکیشن‌های سالن با موفقیت متصل شدند و ۱۰۰ امتیاز شکوفه هدیه به کیف پول شما اضافه شد!` نمایش داده می‌شود.
- **نکته فنی مشاهده‌شده در `pwa-install.html`:** اسکریپت صفحه قبل از تگ بسته دوم `</main>` قرار گرفته و یک `</main>` اضافی در خط ۴۰۱ وجود دارد. همچنین تابع `requestNotificationAccess()` صرفاً وضعیت بصری DOM را تغییر می‌دهد و API مرورگر `Notification.requestPermission()` را فراخوانی نمی‌کند.

### ۳.۷ کاتالوگ جامع خدمات و منوی زیبایی — `/services.html`
- **مسیر URL و فایل منبع:** `/services.html` — `frontend/services.html` (۱۴۶۳ خط)
- **پوسته و لینک فعال ناوبری:** لینک `خدمات سالن` در هدر دسکتاپ با `aria-current="page"` فعال است. (نکته ساختاری: این صفحه علاوه بر `<main class="app-main">`, یک `<main class="lg:col-span-9">` تو در تو برای ستون شبکه کارت‌ها دارد.)
- **بخش‌های بصری (از بالا به پایین درون `<main>`):**
  1. **کارت هیرو و جستجوی آنی (`Top Hero & Live Search Bar`):**
     - بج وضعیت نقطه‌دار: `منوی VIP و لوکس‌ترین متدهای روز دنیا ۱۴۰۳ | تضمین ۱۰۰٪ اصالت مواد`
     - تیتر `h1`: `منوی تخصصی خدمات زیبایی و احیای مو گِلَس دریم`
     - پاراگراف توضیحی
     - **نوار جستجوی زنده:** آیکون SVG ذره‌بین، اینپوت `#serviceSearchInput` (`type="text"`, `autocomplete="off"`, placeholder: `"جستجوی هوشمند خدمت، لاین تخصصی یا تکنیک مورد نظر..."`)، دکمه پاک‌سازی `#clearSearchBtn` (`aria-label="پاک کردن جستجو"`, مخفی هنگام خالی بودن)، و دکمه باز کردن مودال فیلتر پیشرفته `#openSmartFilterBtn` (`فیلتر هوشمند` همراه با نقطه نشانگر فعال `#filterIndicatorDot`).
     - **تگ‌های پیشنهاد سریع جستجو:** برچسب `جستجوهای پرطرفدار:` و ۴ دکمه `.quick-filter-btn`: `کراتین برزیلی` (`data-search="کراتین"`)، `بالیاژ روسی` (`data-search="بالیاژ"`)، `پدیکور نمک دریایی` (`data-search="پدیکور"`)، `بوتاکس سرد` (`data-search="بوتاکس"`).
  2. **نوار پیل‌های دسته‌بندی افقی (`#categoryTabsContainer`):** ۹ دکمه `.category-pill`:
     1. `همه لاین‌ها (۸)` (`data-category="all"`, پیش‌فرض فعال)
     2. `کراتین و احیا` (`data-category="keratin"`)
     3. `بوتاکس و پروتئین` (`data-category="botox"`)
     4. `رنگ و لایت ژورنالی` (`data-category="color"`)
     5. `کوتاهی و موخوره‌گیری` (`data-category="haircut"`)
     6. `شینیون و براشینگ` (`data-category="styling"`)
     7. `کاشت و دیزاین ناخن` (`data-category="nail"`)
     8. `مژه و ابرو` (`data-category="lash"`)
     9. `فیشیال و اسپا` (`data-category="skincare"`)
  3. **چیدمان ۱۲ ستونی کاتالوگ (`12-Column Services Layout`):**
     - **ستون راست — سایدبار دسته‌بندی لاین‌ها (`<aside class="lg:col-span-3 sticky top-24">`):**
       - هدر: آیکون ارلنمایر + `لاین‌های تخصصی` + برچسب `۸ سرویس فعال`.
       - لیست ۹ دکمه همگام‌سازی‌شده با پیل‌های افقی (`#sidebarCategoryList`): `همه لاین‌های سالن` (`۸ سرویس`)، `کراتین و نانوریباندینگ` (`۱ مدل`)، `بوتاکس سرد و کلاژن` (`۱ مدل`)، `رنگ، لایت و آمبره` (`۱ مدل`)، `اسپا، پدیکور و فیشیال` (`۱ مدل`)، `کاشت و دیزاین ناخن` (`۱ مدل`)، `مژه و ابروی تخصصی` (`۱ مدل`)، `کوتاهی و موخوره‌گیری` (`۱ مدل`)، `شینیون و استایلینگ` (`۱ مدل`).
       - باکس پایین سایدبار (`امکانات رایگان سالن:`): ۳ ردیف آیکون‌دار (`local_cafe` پذیرایی اختصاصی بار صورتی، `wifi` اینترنت پرسرعت کلاینت‌ها، `health_and_safety` تست مو با تریکوسکوپ دیجیتال).
     - **ستون چپ — نوار ابزار و گرید خدمات (`lg:col-span-9`):**
       - **نوار شمارنده و مرتب‌سازی (`#resultsToolbarLeft`):** متن `لیست لاین‌های تخصصی`، بج شمارنده `#resultsCountBadge` (`۸ سرویس منتخب`)، کانتینر چیپ‌های فیلتر فعال `#activeFilterBadgesContainer`، بج پشتیبان `#smartFilterActiveBadge` و دکمه حذف `#removeSmartFilterPill`، و منوی بازشوی مرتب‌سازی `#serviceSortSelect` (`<select>`) با ۴ گزینه: `محبوب‌ترین خدمات (پیش‌فرض)` (`rating`)، `ارزان‌ترین تعرفه پایه (صعودی)` (`price-asc`)، `لوکس‌ترین و VIP‌ترین تعرفه (نزولی)` (`price-desc`)، `کوتاه‌ترین زمان اجرا` (`duration`).
       - **گرید ۳ ستونه کارت‌های خدمات (`#servicesGrid` شامل ۸ کارت `.service-card` هم‌ارتفاع):** هر کارت شامل تصویر `aspect-[4/3]`، دو بج گوشه بالا-راست و بالا-چپ، مدت اجرا، امتیاز ستاره‌ای، تیتر `h3`، توضیح ۲ خطی، قیمت با `.price-val` و دکمه `رزرو نوبت` (`booking.html` با آیکون `calendar_today`):
         1. **کارت ۱ (`keratin`):** `کراتین ابریشمی نانو (نانوریباندینگ)` — بج‌ها: `پرطرفدارترین` و `نانو کریستال` | مدت: `۳ الی ۴ ساعت` | امتیاز: `۴.۹` | قیمت: `۲,۴۰۰,۰۰۰ تومان`.
         2. **کارت ۲ (`botox`):** `بوتاکس درمانی سرد و پروتئین‌تراپی` — بج‌ها: `احیای فوق‌سریع` و `سرد و بدون اتو` | مدت: `۲ ساعت` | امتیاز: `۴.۸` | قیمت: `۱,۸۵۰,۰۰۰ تومان`.
         3. **کارت ۳ (`color`):** `بالیاژ روسی و کالرمِلتینگ ژورنالی` — بج‌ها: `متد روسی ۱۴۰۳` و `بدون آسیب پلکس` | مدت: `۴ الی ۶ ساعت` | امتیاز: `۵.۰` | قیمت: `۳,۲۰۰,۰۰۰ تومان`.
         4. **کارت ۴ (`skincare`):** `فیشیال تخصصی هیدروپیلینگ و اسپا` — بج‌ها: `کابین تخصصی اسکین` و `دستگاه ۷ کاره` | مدت: `۹۰ دقیقه` | امتیاز: `۴.۹` | قیمت: `۱,۴۰۰,۰۰۰ تومان`.
         5. **کارت ۵ (`nail`):** `کاشت ناخن بیبی‌بومر و ژلیش روسی` — بج‌ها: `استریل مدیکال` و `لاکژل کهکشانی` | مدت: `۲ ساعت` | امتیاز: `۴.۸` | قیمت: `۷۵۰,۰۰۰ تومان`.
         6. **کارت ۶ (`lash`):** `اکستنشن مژه تار به تار مگاوالیوم` — بج‌ها: `تار ابریشمی کره` و `چسب ضدحساسیت` | مدت: `۲.۵ ساعت` | امتیاز: `۴.۹` | قیمت: `۹۲۰,۰۰۰ تومان`.
         7. **کارت ۷ (`haircut`):** `کوتاهی ژورنالی و موخوره‌گیری تخصصی` — بج‌ها: `قیچی حرارتی آلمان` و `حفظ قد مو` | مدت: `۱ ساعت` | امتیاز: `۴.۷` | قیمت: `۶۵۰,۰۰۰ تومان`.
         8. **کارت ۸ (`styling`):** `شینیون خطی اروپایی و براشینگ مجلسی` — بج‌ها: `استایل VIP` و `ماندگاری ۴۸ ساعته` | مدت: `۱ الی ۱.۵ ساعت` | امتیاز: `۴.۹` | قیمت: `۱,۱۰۰,۰۰۰ تومان`.
       - **وضعیت خالی بدون نتیجه (`#noResultsState`):** نمایش آیکون ذره‌بین، تیتر `خدمتی با این مشخصات یافت نشد!`، توضیح و دکمه `#resetFiltersBtn` (`نمایش همه خدمات`).
- **مودال فیلتر هوشمند و پیشرفته (`#smartFilterModal` / `#smartFilterModalCard`):**
  - هدر مودال: آیکون تنظیمات، عنوان `فیلتر هوشمند و پیشرفته خدمات سالن`، زیرعنوان و دکمه بستن `#closeSmartFilterModal`.
  - فیلدها و گروه‌های فیلتر درون مودال:
    1. `محدوده قیمت (تومان)` (`#smartFilterPriceGroup`): ۳ دکمه تک‌انتخابی `.smart-price-btn`: `زیر ۲ میلیون تومان` (`under-2m`)، `۲ تا ۴ میلیون تومان` (`2m-4m`)، `بالای ۴ میلیون تومان` (`above-4m`).
    2. `مدت زمان اجرا` (`#smartFilterDurationGroup`): ۳ دکمه تک‌انتخابی `.smart-duration-btn`: `کمتر از ۱ ساعت` (`under-1h`)، `۱ تا ۳ ساعت` (`1h-3h`)، `بیش از ۳ ساعت` (`above-3h`).
    3. `ویژگی‌ها و متریال تخصصی`: ۴ چک‌باکس `.smart-feature-checkbox`: `مواد ۱۰۰٪ گیاهی بدون بو و گاز` (`herbal`)، `ضمانت کتبی ۱ ساله ماندگاری` (`guarantee`)، `بدون نیاز به قرنطینه` (`no-quarantine`)، `مناسب موهای کشسان و دکلره‌شده` (`bleached`).
    4. `سطح صافی و احیا` (`#smartFilterStraightnessGroup`): ۳ دکمه تک‌انتخابی `.smart-straightness-btn`: `صافی ۱۰۰٪ شیشه‌ای` (`glass-straight`)، `احیا تخصصی تار مو` (`deep-repair`)، `فقط احیا و درمان اسکالپ` (`scalp-therapy`).
  - فوتر مودال: دکمه `حذف همه فیلترها` (`#resetSmartFilterBtn`) و دکمه `اعمال فیلترهای پیشرفته` (`#applySmartFilterBtn`).
- **کنترل‌های تعاملی و اسکریپت‌ها:** همگام‌سازی کامل بین پیل‌های افقی و دکمه‌های سایدبار، فیلتر زنده با جستجو و ویژگی‌های ترکیبی، ساخت داینامیک چیپ‌های حذف هر فیلتر، مرتب‌سازی DOM بر اساس `data-rating` / `data-price` / `data-duration`، و بسته شدن مودال با کلیک بیرون و کلید `Escape`.

### ۳.۸ جزئیات خدمت کراتین و احیای ابریشمی — `/service-detail.html`
- **مسیر URL و فایل منبع:** `/service-detail.html` — `frontend/service-detail.html` (۶۱۹ خط)
- **پوسته و لینک فعال ناوبری:** لینک `خدمات سالن` در هدر دسکتاپ با `aria-current="page"` فعال است.
- **بخش‌های بصری (از بالا به پایین درون `<main>`):**
  1. **کارت هدر خدمت و مسیر راهنما:**
     - بردکرامب (`aria-label="Breadcrumb"`): `خانه` (`index.html`) / `خدمات تخصصی مو` (`services.html`) / `کراتین و صافی ابریشمی نانوریباندینگ`.
     - بج تاج `👑 برترین پروتکل درمانی و احیای فوق‌تخصصی مو در خاورمیانه`، تیتر `h1`: `کراتین نانوپروتئینه و صافی شیشه‌ای ۱۰۰٪ با ماندگاری یک‌ساله` و پاراگراف توضیح.
     - ۳ بج وضعیت در سمت چپ: `متریال ارگانیک بدون فرمالدئید`، `رضایت ۹۹.۴٪ کلاینت‌ها` (ستاره) و `مدت: ۳ الی ۴ ساعت` (`schedule`).
  2. **چیدمان ۱۲ ستونی بنتو (`Main Two-Column Bento Layout`):**
     - **ستون راست (۸ ستون):**
       1. **کارت تغییر قبل/بعد (`Transformation Before/After Bento`):** هدر `معجزه درخشش شیشه‌ای (Glass Hair Mirror Effect)` + بج `تکنیک اختصاصی گلَس دریم` + دو تصویر کنار هم (`قبل از تراپی (وز و آسیب‌دیده)` و `بعد از نانوریباندینگ (شاین ۱۰۰٪)`).
       2. **کارت مراحل اجرای پروتکل (`4-Step Protocol Workflow Card`):** گرید ۲×۲ شامل ۴ باکس شماره‌دار:
          - `۱. اسکن میکروسکوپی و تریکولوژی`
          - `۲. سم‌زدایی و باز کردن کوتیکول`
          - `۳. تزریق نانوذرات کلاژن و کراتین`
          - `۴. تثبیت لیزری و سیلدینگ حرارتی`
       3. **کارت سوالات پرتکرار (`#faq-container`):** عنوان `سوالات پرتکرار مراجعین:` و ۲ کارت سوال/جواب ایستا (`ماندگاری کراتین نانوریباندینگ چقدر است؟` و `آیا بعد از انجام کراتین قرنطینه وجود دارد؟`).
     - **ستون چپ چسبان (۴ ستون — ماشین‌حساب هزینه `#calculator-form`):**
       - هدر: `محاسبه آنلاین هزینه خدمت` + بج `برآورد دقیق`.
       - فیلدهای رادیویی محاسبه‌گر (داخل `#length-options`, `#density-options`, `#condition-options`):
         - گروه `length` (`قد موهای شما:`): `کوتاه تا سرشانه` (`value="0"`, `checked`)، `متوسط تا بند سوتین` (`value="400000"`)، `بلند تا گودی کمر` (`value="800000"`)، `خیلی بلند تا باسن` (`value="1200000"`).
         - گروه `density` (`حجم و تراکم مو:`): `کم‌پشت` (`value="0"`, `checked`)، `متوسط` (`value="300000"`)، `پرپشت` (`value="600000"`).
         - گروه `condition` (`وضعیت آسیب مو:`): `طبیعی و نچرال` (`value="0"`, `checked`)، `رنگ‌شده یا آسیب متوسط` (`value="250000"`)، `دکلره سوخته یا کشسان (نیاز به پلکس پلاس)` (`value="500000"`).
       - نمایشگر مبلغ نهایی (`#final-price-display`): `۲,۴۰۰,۰۰۰ تومان` (با توضیح `بیعانه ۳۰٪ در درگاه`).
       - دکمه CTA: `رزرو آنلاین نوبت این خدمت` (`booking.html` با آیکون `calendar_today`).
       - متن زیر دکمه: `مشاوره و تست رایگان تار مو در ابتدای جلسه` (`check_circle`).
- **ایراد فنی مشاهده‌شده در اسکریپت `service-detail.html` (خطوط ۵۰۱ تا ۵۸۳):** اسکریپت صفحه برای اتصال رویداد کلیک به کلاس‌های قدیمی `.length-btn`, `.density-btn`, `.cond-btn` نوشته شده است، در حالی که HTML فعلی از `<input type="radio">` استفاده می‌کند و فاقد این کلاس‌هاست؛ در نتیجه تغییر رادیوباتن‌ها قیمت `#final-price-display` را تغییر نمی‌دهد و مقدار اولیه `currentDensityExtra = 400000` باعث می‌شود قیمت نمایش‌داده‌شده در لود اولیه به اشتباه به `۲,۸۰۰,۰۰۰` تغییر یابد. همچنین تابع `toggleFaq` در HTML به هیچ دکمه‌ای متصل نیست.

### ۳.۹ ویزارد ۴ مرحله‌ای رزرو نوبت آنلاین — `/booking.html`
- **مسیر URL و فایل منبع:** `/booking.html` — `frontend/booking.html` (۱۲۵۷ خط)
- **پوسته و لینک فعال ناوبری:** در داک موبایل دکمه مرکزی `رزرو نوبت` (`data-nav-item="booking"`) با رینگ صورتی فعال است.
- **بخش‌های بصری (از بالا به پایین درون `<main>`):**
  1. **هدر صفحه و نوار ۴ مرحله‌ای پیشرفت (`4-Step Progress Cards`):**
     - آیکون `calendar_month`، تیتر `h1`: `رزرو آنلاین و هوشمند نوبت سالن سوگند`، توضیح و بج چشمک‌زن `ظرفیت محدود هفته جاری`.
     - ۴ کارت وضعیت مرحله:
       - `مرحله ۱: خدمت و متخصص` (`تکمیل شده` — سبز با تیک `check`)
       - `مرحله ۲: روز و سانس زمانی` (`در حال انتخاب` — صورتی فعال با آیکون `calendar_today`)
       - `مرحله ۳: مشخصات و مشاوره` (`در انتظار` — طوسی)
       - `مرحله ۴: فاکتور و بیعانه` (`در انتظار` — طوسی)
  2. **نوار خلاصه انتخاب فعال (`Active Selection Summary Pill`):** نمایش خدمت برگزیده `#header-service-title` (`کراتین و صافی شیشه‌ای ابریشمی (گلس هیر لوکس)`), نام مستر `#header-master-title` (`نگار رحیمی (شعبه VIP فرشته)`) و دکمه `#btn-open-service-modal` (`تغییر خدمت یا مستر`).
  3. **چیدمان ۱۲ ستونی اصلی (۸ ستون راست برای انتخاب تاریخ/ساعت/فرم + ۴ ستون چپ برای فاکتور):**
     - **بخش تقویم نوبت‌ها (`#calendar-days-grid`):** هدر `#calendar-month-heading` (`تقویم نوبت‌های اردیبهشت ۱۴۰۳`)، دکمه‌های ماه قبل (`#btn-prev-month`) و ماه بعد (`#btn-next-month`) همراه با بج ماه جاری (`#current-month-badge` بین `اردیبهشت ۱۴۰۳` و `خرداد ۱۴۰۳`)، سرستون ۷ روز هفته (`شنبه` تا `جمعه` قرمز)، و گرید روزها شامل ۲ روز غیرفعال ماه قبل (`۳۰`, `۳۱`)، روزهای ۱ تا ۲۶ (۲۲ دکمه `.cal-day-btn` قابل انتخاب و ۴ روز جمعه غیرفعال با برچسب `تعطیل` برای روزهای ۵، ۱۲، ۱۹ و ۲۶؛ روز `۱۷` به صورت پیش‌فرض انتخاب‌شده است).
     - **بخش انتخاب سانس زمانی (`#time-slot-heading`):**
       - نوبت صبح (`۱۰:۰۰ الی ۱۳:۳۰`): ۴ باکس شامل ۳ دکمه آزاد (`۱۰:۰۰ صبح`، `۱۱:۰۰ صبح`، `۱۲:۳۰ ظهر`) و ۱ سانس پر خط‌خورده (`۱۱:۳۰ صبح` با برچسب `رزرو شد`).
       - نوبت عصر (`۱۴:۳۰ الی ۱۹:۰۰`): ۴ باکس شامل ۳ دکمه آزاد (`۱۴:۳۰ عصر` انتخاب‌شده پیش‌فرض با آیکون `check_circle`، `۱۶:۰۰ عصر`، `۱۹:۰۰ عصر`) و ۱ سانس پر خط‌خورده (`۱۷:۳۰ عصر` با برچسب `رزرو شد`).
     - **مرحله ۳ — مشخصات مراجع و تایید هویت پیامکی (`#step-3-client-info`):**
       - بج `تایید فوری ۲ دقیقه‌ای` و باکس راهنمای سبز/صورتی (`verified_user`).
       - فرم مشخصات و OTP (جزئیات فیلدها در بخش فرم‌ها).
     - **باکس مشخصات مو و آپلود تصویر (`Consultation & Upload Box`):**
       - ناحیه آپلود بصری `بارگذاری تصویر مو یا مدل ژورنالی دلخواه 📸` (`JPG, PNG`, حداکثر ۵ مگابایت — فاقد `<input type="file">` متصل) و فیلد `textarea` یادداشت برای متخصص.
     - **ستون چپ چسبان — کارت فاکتور شفاف رزرو (`Transparent Invoice Card`):**
       - هدر `فاکتور شفاف رزرو` (`receipt_long`) و بج `نوبت VIP`.
       - لیست خلاصه: `تاریخ مراجعه` (`#invoice-date`), `ساعت حضور` (`#invoice-time`), `مستر مسئول` (`#invoice-master`), `شعبه سالن` (`#invoice-branch`: `فرشته (رز گلد)`).
       - تفکیک مالی: `هزینه پایه تخمینی خدمت` (`#invoice-base-price`: `۲,۸۵۰,۰۰۰ تومان`), `مبلغ بیعانه تضمین صندلی` (`#invoice-deposit`: `۴۰۰,۰۰۰ تومان`), `مانده تسویه در سالن` (`#invoice-balance`: `۲,۴۵۰,۰۰۰ تومان`).
       - باکس ضمانت `تضمین ۱۰۰٪ سلامت مو با گارانتی ترمیم رایگان` (`verified_user`).
       - دکمه نهایی `#finalConfirmBtn` (`تایید نهایی و پرداخت بیعانه (۴۰۰,۰۰۰ تومان)`) و متن سیاست لغو تا ۲۴ ساعت قبل.
- **فرم‌ها و ورودی‌ها در صفحه و مودال:**
  - **فیلدهای مرحله ۳ و مشاوره:**
    1. `نام و نام خانوادگی مراجع *` (`#client-name`) | نوع `text` | `required`, پیش‌فرض `"سارا محمدی"`, placeholder: `"مثال: سارا محمدی"` | اعتبارسنجی JS حداقل ۳ کاراکتر.
    2. `شماره تلفن همراه *` (`#client-phone`) | نوع `tel` (`dir="ltr"`, `maxlength="11"`) | `required`, پیش‌فرض `"09123456789"`, placeholder: `"09123456789"` | اعتبارسنجی با `Security.validateIranianMobile()` و دکمه `#btn-send-booking-otp` (`ارسال کد تایید سریع`).
    3. باکس OTP پنج‌رقمی (`#booking-otp-box` با تایمر `#booking-timer` نمایش‌دهنده `01:59` که ایستا است): ۵ اینپوت `type="text"`, `maxlength="1"`, `inputmode="numeric"` با کلاس `.b-otp-input` و مقادیر پیش‌فرض `7`, `3`, `9`, `1`, `5`، همراه با پیام `#otp-status-msg` و دکمه `#btn-verify-booking-otp` (`بررسی مجدد کد`).
    4. `یادداشت برای متخصص (سابقه دکلره، رنگ مشکی، حساسیت یا شرایط خاص):` | نوع `textarea` (`rows="3"`) | اختیاری | placeholder: `"مثال: حدود ۶ ماه پیش رنگ قهوه‌ای تیره گذاشتم، انتهای ساقه کمی کشسانی دارد..."`.
  - **فیلدهای مودال انتخاب خدمت و مستر (`#serviceMasterModal`):**
    1. انتخاب لاین تخصصی مو (`name="modal_service"`, ۵ گزینه رادیویی در `#modal-service-options`):
       - `keratin_gold`: `کراتین و صافی شیشه‌ای ابریشمی (گلس هیر)` — `۲,۸۵۰,۰۰۰ تومان` (بیعانه `۴۰۰,۰۰۰`)
       - `nanobotox_olaplex`: `نانوبوتاکس + اولاپلکس تراپی ترکیبی (VIP)` — `۲,۸۰۰,۰۰۰ تومان` (بیعانه `۴۰۰,۰۰۰`)
       - `balayage_russian`: `بالیاژ روسی و کالرملتینگ ژورنالی` — `۳,۶۰۰,۰۰۰ تومان` (بیعانه `۵۰۰,۰۰۰`)
       - `protein_cold`: `پروتئین‌تراپی سرد و کلاژن‌تراپی روسی` — `۲,۱۵۰,۰۰۰ تومان` (بیعانه `۳۰۰,۰۰۰`)
       - `filler_silk`: `فیلرتراپی ابریشم و خاویارتراپی (بلک گلد)` — `۱,۹۵۰,۰۰۰ تومان` (بیعانه `۳۰۰,۰۰۰`)
    2. انتخاب مستر متخصص (`name="modal_master"`, ۳ گزینه رادیویی در `#modal-master-options`):
       - `negar`: `نگار رحیمی` (`مستر ارشد احیا`)
       - `sogand`: `استاد سوگند احمدی` (`مدیریت آکادمی`)
       - `mona`: `مونا کاظمی` (`تکنیک روسی`)
    3. دکمه‌های مودال: `انصراف` (`#btn-cancel-service-modal`) و `تایید و اعمال انتخاب` (`#btn-save-service-modal`).
- **کنترل‌های تعاملی و ذخیره‌سازی:** همگام‌سازی خودکار با نتیجه `hair-quiz.html` از طریق کلید `localStorage.getItem('selectedQuizFormula')`؛ با کلیک روی `#finalConfirmBtn` کد پیگیری تصادفی با فرمت `SOG-XXXXXX` ساخته شده و آبجکت `appointmentData` در `localStorage` با کلید `'sogand_active_booking'` ذخیره و کاربر به `payment-callback.html` هدایت می‌شود. (نکته: `src/js/main.js` نیز تابع `setupBookingWizard()` را روی این صفحه اجرا می‌کند که روی `.border-primary-container` و دکمه‌های مشابه شنونده اضافه می‌کند.)


### ۳.۱۰ پکیج‌های عروس و VIP — `/bridal-packages.html`
- **مسیر URL و فایل منبع:** `/bridal-packages.html` — `frontend/bridal-packages.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان سراسری + کشوی ناوبری موبایل.
  2. **کارت هرو عروس (`Top Hero Section`):**
     - بج نشاندار `استودیو رویال عروس گلَس دریم • کالکشن ۲۰۲۵` (`verified`)، تیتر `H1`: `درخشش رویایی در به‌یادماندنی‌ترین شب زندگی‌تان 👑✨`، زیرعنوان معرفی استودیو و سوئیت VIP.
     - ۲ دکمه انکر: `مشاهده و انتخاب پکیج‌ها` (`#bridal-packages`) و `رزرو مشاوره حضوری VIP با ولکام درینک` (`#consultation-suite`).
     - ۳ باکس متریک عمودی سمت چپ: `+۱,۲۰۰` (`عروس درخشان در ۵ سال گذشته` — `workspace_premium`)، `۱۰۰٪ VIP` (`سوئیت مستر اختصاصی همراه با آتلیه` — `room_service`) و `آسودگی کامل` (`تست کامل میکاپ قبل از روز مراسم` — `brush`).
  3. **شبکه ۳ کارت متقارن پکیج‌های عروس (`#bridal-packages`):**
     - تیتر `H2`: `پکیج‌های انحصاری عروس سال ۲۰۲۵`، چیدمان ۳ ستونه `grid-cols-1 md:grid-cols-3`:
       1. `پکیج سیلور رویال عروس` (بج `سیلور رویال` | `سطح کلاسیک`): ۴ مورد ویژگی با تیک `check_circle` (میکاپ نچرال اروپایی `Estée Lauder`، شینیون یا براشینگ هالیوودی، نصب تور/تاج/اکسسوری، کاشت موقت مژه تکی و فرم‌دهی ابرو)، مبلغ `۸,۵۰۰,۰۰۰ تومان` و دکمه `انتخاب پکیج سیلور` به `booking.html`.
       2. `پکیج گلدن پرنسس VIP` (کادر برجسته `border-2 border-[#d23284]` با بج شناور `پرطرفدارترین انتخاب عروس‌ها ✨`، بج `گلدن پرنسس` | `سطح پریمیوم`): ۵ مورد ویژگی شامل کلیه خدمات سیلور رویال، فیشیال و آبرسانی یک روز قبل مراسم، کاشت/ژلیش مانیکور و پدیکور روسی عروس، جلسه تست کامل میکاپ و هیر استایل، سوئیت اختصاصی با پذیرایی بار صورتی، مبلغ `۱۲,۸۰۰,۰۰۰ تومان` و دکمه `رزرو پکیج گلدن پرنسس` به `booking.html`.
       3. `پکیج دایموند امپریال سوپر VIP` (بج `دایموند VIP` | `سطح امپریال`): ۴ مورد ویژگی شامل کلیه خدمات گلدن پرنسس، اجرای مستقیم توسط مستر آرتیست بین‌المللی، پروتکل کامل اسپا/ماساژ ریلکسی/حمام شیر و عسل، اعزام دستیار تا تالار برای تاچ‌آپ نهایی، مبلغ `۱۸,۵۰۰,۰۰۰ تومان` و دکمه `انتخاب پکیج دایموند` به `booking.html`.
  4. **فرم مشاوره حضوری VIP (`#consultation-suite`):** هدر کارت با بج `مشاوره رایگان و بدون تعهد` و فرم ۴ ستونه.
  5. **فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav`.
- **فرم‌ها و ورودی‌ها (`#consultation-suite form`):**
  1. `نام و نام خانوادگی عروس خانم:` | `type="text"` | `required` | placeholder: `"مثلاً: نیلوفر کمالی"`.
  2. `شماره موبایل جهت هماهنگی:` | `type="tel"` | `required` | placeholder: `"0912..."`.
  3. `تاریخ تقریبی مراسم عقد یا عروسی:` | `type="text"` | اختیاری | placeholder: `"مثلاً: شهریور ۱۴۰۴"`.
  4. `نوشیدنی خوش‌آمدگویی مورد علاقه:` (`#welcome-drink select`) | `<select>` شامل ۴ گزینه: `آیس لاته وانیلی صورتی`، `دمنوش آرام‌بخش بهارنارنج و گل‌سرخ`، `اسموتی توت‌فرنگی ارگانیک` و `چای ماسالا با هل`.
  5. دکمه ارسال: `type="submit"` با برچسب `ثبت درخواست وقت مشاوره VIP` (آیکون `calendar_month`).
- **نکته پیاده‌سازی و کنترل‌های تعاملی:** هیچ اسکریپت اختصاصی در صفحه وجود ندارد؛ تگ `<form>` فاقد ویژگی‌های `action`، `onsubmit` یا ویژگی `name` روی فیلدهاست و در صورت ارسال، تنها صفحه را مجدد بارگذاری می‌کند بدون ثبت یا نمایش پیام.

### ۳.۱۱ تست تشخیصی و آنالیز هوشمند مو — `/hair-quiz.html`
- **مسیر URL و فایل منبع:** `/hair-quiz.html` — `frontend/hair-quiz.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان سراسری + کشوی ناوبری موبایل.
  2. **کارت هرو و استپر پیشرفت (`Top Hero & Stepper Box`):**
     - بج `🌸 سامانه هوشمند تریکولوژی و آنالیز دیجیتال تار مو`، تیتر `H1`: `تست تشخیصی مو: کشف روتین و تراپی اختصاصی شما در ۲ دقیقه`.
     - نوار پیشرفت ایستا: عنوان `مرحله ۲ از ۴: آنالیز عمق آسیب و مواد شیمیایی` (`auto_awesome`)، برچسب `۵۰٪ تکمیل شده`، نوار گرادیان به عرض `50%` و ۴ گام زیرنویس (`۱. نوع و بافت مو ✓`، `۲. میزان آسیب`، `۳. هدف و خروجی`، `۴. نسخه و نوبت`).
  3. **چیدمان ۱۲ ستونی آزمون و آنالیز زنده:**
     - **ستون راست (`lg:col-span-7` — ۳ کارت پرسش + دکمه‌های ناوبری):**
       - **کارت سوال ۱ — `وضعیت فعلی و میزان آسیب تارهای موهات چطوره؟`:** بج `الزامی` و گرید ۲×۲ از ۴ کارت رادیویی (`#damage-level-group` با `.damage-card`):
         1. `data-damage-level="level-4"` (`checked` پیش‌فرض): `کشسان، سوخته و آسیب‌دیده با دکلره ⚡` — بج `سطح آسیب: بحرانی (درجه ۴)` — آیکون `electric_bolt`.
         2. `data-damage-level="level-3"`: `خشک، کدر، پف‌دار و دارای وز زیاد 🌿` — بج `سطح آسیب: متوسط (درجه ۳)` — آیکون `eco`.
         3. `data-damage-level="level-2"`: `موخوره و شکنندگی بر اثر اتو و براشینگ 🔥` — بج `سطح آسیب: خفیف (درجه ۲)` — آیکون `local_fire_department`.
         4. `data-damage-level="level-1"`: `سالم ولی نیازمند درخشش آینه‌ای ✨` — بج `سطح آسیب: مینیمال (درجه ۱)` — آیکون `diamond`.
       - **کارت سوال ۲ — `سابقه اعمال مواد شیمیایی روی موها در ۱ سال اخیر؟`:** گرید ۴ ستونه (`#chemical-history-group` با `.chemical-card`):
         1. `data-chemical-history="bleached"`: `دکلره مداوم` (`بیش از ۲ بار` — `format_color_reset`).
         2. `data-chemical-history="balayage"` (`checked` پیش‌فرض): `بالیاژ و آمبره` (`ساقه و نوک` — `palette`).
         3. `data-chemical-history="henna-dark"`: `مشکی یا حنا` (`پیگمنت سنگین` — `spa`).
         4. `data-chemical-history="natural"`: `طبیعی (نچرال)` (`بدون رنگ` — `nature_people`).
       - **کارت سوال ۳ — `اولویت اصلی شما در خروجی سالن چیست؟`:** ۳ ردیف رادیویی (`name="priority_outcome"`):
         1. `value="max_straight"`: `صافی ۱۰۰٪ شلاقی ژاپنی و شیشه‌ای` (شماره `۱`).
         2. `value="balanced_repair"` (`checked` پیش‌فرض): `ترکیب طلایی: ۸۰٪ احیا + ۵۰٪ صافی نرم مخملی` (شماره `۲`).
         3. `value="curl_revival"`: `احیای فوق عمیق و ضخیم‌سازی بدون تغییر حالت فر` (شماره `۳`).
       - **نوار دکمه‌های پایین سوالات:** دکمه `مرحله قبلی` (`type="button"`) و لینک `ثبت پاسخ‌ها و مرحله نهایی` به `booking.html`.
     - **ستون چپ چسبان (`lg:col-span-5 sticky top-24` — کارت `آنالیز زنده هوش مصنوعی سوگند`):**
       - هدر با بج سبز `#ai-match-rate` (پیش‌فرض `۹۶٪ تطابق قطعی`).
       - باکس سنجش تخلخل (`Porosity Gauge Box`): برچسب `#ai-porosity-label` (`تخلخل بسیار بالا (Extreme Porosity)`)، نوار پیشرفت `#ai-porosity-bar` (`width: 92%`) و ۲ شاخص `#ai-keratin-deficiency` (`کمبود کراتین: ۸۴٪`) و `#ai-dehydration` (`دهیدراتگی کوتیکول: ۷۸٪`).
       - باکس `فرمولاسیون و تراپی پیشنهادی سالن:` شامل عنوان `#ai-formula-title`، بج `#ai-formula-badge`، توضیحات `#ai-formula-desc`، باکس یادداشت شیمیایی `#ai-chemical-note`، ۲ زیرکارت متریک (`#ai-repair-rate` و `#ai-straight-rate`) و ردیف `#ai-estimated-price`.
       - دکمه `#btn-book-quiz-formula` (`رزرو این فرمولاسیون اختصاصی`) و زیرنویس `مشاوره حضوری و تست تار مو در سالن رایگان می‌باشد.`
  4. **توست اختصاصی (`#quizToast`):** با `#quizToastIcon` و `#quizToastMsg`.
  5. **فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav`.
- **ورودی‌ها و منطق اسکریپت زنده:**
  - تمامی ورودی‌های سوال ۱ (`damage_status`)، سوال ۲ (`chemical_history`) و سوال ۳ (`priority_outcome`) از نوع `radio` هستند.
  - انتخاب سوال ۱ توسط نگاشت ۴ حالتی `damageData` تمام فیلدهای کارت سمت چپ را بین مقادیر زیر به‌روزرسانی می‌کند:
    - `level-4`: تخلخل `92%` (`کمبود کراتین: ۸۴٪` / `دهیدراتگی کوتیکول: ۷۸٪`)، فرمول `نانوبوتاکس + اولاپلکس تراپی ترکیبی (فرمول VIP)`، احیا `۹۵٪ تضمینی`، صافی `۶۰٪ نرم ابریشمی`، تعرفه `۲,۸۰۰,۰۰۰ تومان` (`۹۶٪ تطابق قطعی`).
    - `level-3`: تخلخل `74%` (`۶۸٪` / `۷۲٪`)، فرمول `نانوکراتین ابریشمی برزیلی + هیدروتراپی عمیق` (بج `پرفروش‌ترین`)، احیا `۹۰٪ تضمینی`، صافی `۹۵٪ شیشهای`، تعرفه `۳,۴۰۰,۰۰۰ تومان` (`۹۸٪ تطابق قطعی`).
    - `level-2`: تخلخل `52%` (`۴۵٪` / `۵۸٪`)، فرمول `پروتئینتراپی سرد + کلاژنتراپی و موخورهگیری روسی` (بج `سبک و طبیعی`)، احیا `۹۲٪ تضمینی`، صافی `۷۵٪ طبیعی`، تعرفه `۲,۱۵۰,۰۰۰ تومان` (`۹۴٪ تطابق قطعی`).
    - `level-1`: تخلخل `28%` (`۲۰٪` / `۲۵٪`)، فرمول `فیلرتراپی ابریشم و خاویارتراپی بلک گلد (Glass Hair)` (بج `شاین لوکس`)، احیا `۱۰۰٪ ویتامینه`، صافی `۱۰۰٪ شاین آینهای`، تعرفه `۱,۹۵۰,۰۰۰ تومان` (`۹۹٪ تطابق قطعی`).
  - انتخاب سوال ۲ توسط `chemicalNotes` متن `#ai-chemical-note` را برای ۴ حالت `bleached`، `balayage`، `henna-dark` و `natural` تغییر می‌دهد.
  - کلیک روی `#btn-book-quiz-formula` آبجکت `packagePayload` (شامل `formulaTitle`، `damageLevel`، `chemicalHistory`، `priceFormatted`، `priceRaw`، `depositFormatted: '۴۰۰,۰۰۰ تومان'`، `depositRaw: 400000`، `specialNote`) را در `localStorage` با کلید `'selectedQuizFormula'` ذخیره کرده، `#quizToast` را نمایش داده و پس از `800ms` به `booking.html` منتقل می‌شود.
  - **نقایص پیاده‌سازی:** رادیوباتن‌های سوال ۳ (`priority_outcome`) و دکمه `مرحله قبلی` هیچ شنونده یا عملکردی در اسکریپت صفحه ندارند و لینک `ثبت پاسخ‌ها و مرحله نهایی` مستقیماً به `booking.html` می‌رود بدون ذخیره کردن `selectedQuizFormula` در `localStorage`.

### ۳.۱۲ مقایسه هوشمند تراپی‌های مو — `/therapy-compare.html`
- **مسیر URL و فایل منبع:** `/therapy-compare.html` — `frontend/therapy-compare.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان سراسری + کشوی ناوبری موبایل.
  2. **کارت هرو مقایسه (`Top Hero Card`):** بج `هوشمندترین سامانه تریکولوژی و انتخاب تراپی در ایران 🔬✨` (`biotech`)، تیتر `H1`: `ابزار مقایسه زنده خدمات احیا و صافی مو`، پاراگراف توضیحی و نوار ۳ برچسب رنگی `متدهای انتخاب‌شده:` شامل `نانو کراتین برزیلی` (صورتی)، `بوتاکس سرد ابریشمی` (آبی) و `پروتئین‌تراپی کلاژن پلاس` (سبز).
  3. **کارت جدول ماتریس مقایسه (`Side-by-Side Comparison Matrix Card`):** هدر کارت با تیتر `H2` (`ماتریس مقایسه مشخصات بالینی و نتایج`) و دکمه لینک `کوئیز هوشمند مو` به `hair-quiz.html`، followed by جدول با حداقل عرض `700px`.
  4. **بنر دعوت به کوئیز هوشمند (`AI Recommendation Banner`):** کارت گرادیان صورتی با آیکون `psychology`، تیتر `هنوز مردد هستید کدام متد مناسب شماست؟` و دکمه CTA `شروع تست هوشمند مو` به `hair-quiz.html`.
  5. **فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav`.
- **جداول و لیست‌ها (`table` مقایسه ۴ ستونی × ۱۰ ردیف داده):**
  - ستون‌ها: `شاخص ارزیابی` | `نانو کراتین برزیلی` | `بوتاکس سرد کلاژن` | `پروتئین‌تراپی پلاس`
  - ردیف‌ها:
    1. `میزان صافی (شلاقی)`: `۱۰۰٪ صافی لخت شیشه‌ای` | `۵۰٪ الی ۶۰٪ (طبیعی و خوش‌حالت)` | `۷۰٪ الی ۸۰٪ (صافی مخملی)`
    2. `میزان احیا و بازسازی`: `۸۵٪ احیای کوتیکول` | `۱۰۰٪ رفع کشسانی و سوختگی` | `۹۰٪ ضخیم‌سازی تار نازک`
    3. `ماندگاری بالینی`: `۱۰ تا ۱۴ ماه` | `۴ تا ۶ ماه` | `۶ تا ۸ ماه`
    4. `میزان شاین و درخشش`: `بسیار بالا (آینه‌ای Mirror)` | `طبیعی و ابریشمی` | `درخشان و براق`
    5. `تغییر پایه رنگ مو`: `۱ الی ۲ درجه روشن‌تر می‌شود` | `بدون هیچ‌گونه تغییر رنگ` | `نیم الی ۱ درجه روشن‌تر`
    6. `مناسب برای موی دکلره`: `نیاز به تست تریکولوژی قبلی` | `بسیار عالی (پیشنهاد شماره ۱)` | `عالی برای موی دکلره پایه ۷-۸`
    7. `زمان اجرای کار در سالن`: `۳ تا ۴ ساعت` | `۱.۵ تا ۲ ساعت` | `۲ تا ۳ ساعت`
    8. `نوع اتوکشی`: `اتوکشی میلی‌متری حرارت بالا` | `بدون اتوکشی یا باد سشوار` | `اتوکشی سبک با درجه متوسط`
    9. `هزینه پایه میانگین`: `۲,۴۰۰,۰۰۰ تومان` | `۱,۸۵۰,۰۰۰ تومان` | `۲,۱۰۰,۰۰۰ تومان`
    10. `رزرو آنلاین نوبت`: ۳ دکمه `رزرو کراتین`، `رزرو بوتاکس` و `رزرو پروتئین` (هر سه لینک مستقیم به `booking.html`).
- **فرم‌ها و اسکریپت‌ها:** بدون فرم و بدون `<script>` اختصاصی (مقایسه ایستا است و امکان افزودن/حذف ستون در UI پیاده‌سازی نشده).

### ۳.۱۳ فروشگاه تخصصی محصولات هوم‌کر — `/shop.html`
- **مسیر URL و فایل منبع:** `/shop.html` — `frontend/shop.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **استایل و هدر:** تگ `<style>` درون‌صفحه‌ای برای `.dual-range-input` (تعریف رنگ `#d23284` برای دستگیره‌های رنج در کروم/فایرفاکس)، هدر چسبان سراسری و کشوی ناوبری موبایل.
  2. **بنر تمام‌عرض هرو و جستجو (`Full-Width Hero Banner`):**
     - بج `محصولات ۱۰۰٪ اورجینال سالنی با برچسب اصالت تریکولوژی`، تیتر `H1`: `بوتیک تخصصی هوم‌کر و مراقبت خانگی مو`.
     - نوار جستجوی زنده `#shopSearchInput` همراه با ۴ دکمه تگ سریع `.quick-search-btn`: `شامپو بدون سولفات` (`data-term="شامپو"`)، `روغن آرگان خالص` (`آرگان`)، `ماسک کلاژن برزیلی` (`کلاژن`) و `اولاپلکس No.3` (`اولاپلکس`).
     - ۳ کارت ویژگی اعتماد: `ضمانت ۱۰۰٪ اصالت کالا` (`verified`)، `ارسال سریع ۲ ساعته در تهران` (`local_shipping`) و `امتیاز باشگاه مشتریان` (`card_giftcard`).
  3. **نوار دسته‌بندی روتین‌های تخصصی (`#categoryPillsContainer`):** زیرتیتر ثابت `#categorySubtitle` (`۸ محصول فعال`) و ۶ دکمه `.category-pill`:
     1. `همه محصولات (۸)` (`data-category="all"`, فعال پیش‌فرض)
     2. `مراقبت بعد از کراتین و پروتئین (۳)` (`data-category="keratin"` — نکته: در کد HTML تعداد واقعی کارت‌های دارای `data-category="keratin"` برابر ۴ کارت ۱، ۲، ۴ و ۵ است)
     3. `تثبیت رنگ و لایت ضدزردی (۱)` (`data-category="color"`)
     4. `روغن‌های ارگانیک و سرم درخشش (۱)` (`data-category="oil"`)
     5. `روتین موهای فر و مجعد Curly Method (۱)` (`data-category="curly"`)
     6. `اسکراب و لایه‌بردار اسکالپ (۱)` (`data-category="scalp"`)
  4. **چیدمان ۱۲ ستونی سایدبار فیلتر و گرید محصولات:**
     - **ستون راست چسبان (`aside.lg:col-span-3 sticky top-24` — فیلترهای هوشمند):**
       - هدر با دکمه `#clearFiltersBtn` (`پاک کردن همه`).
       - بخش چک‌باکس `برندهای سالنی معتبر` (`#brandFilterList` — همه `checked` به صورت پیش‌فرض): `olaplex` (`۱`)، `honma` (`۱`)، `moroccanoil` (`۱`)، `k-pro` (`۱`)، `floractive` (`۱`)، `kerastase` (`۲`) و `gloss-dream` (`۱`).
       - بخش محدوده قیمت (`#shopPriceFilterWidget`): باکس نمایش `#priceMinDisplay` (`۳۵۰,۰۰۰ تومان`) و `#priceMaxDisplay` (`۴,۵۰۰,۰۰۰ تومان`)، اسلایدر دوطرفه با `dir="ltr"` شامل `#priceRangeProgress` و دو ورودی `#priceRangeMin`/`#priceRangeMax` (`min="350000"`, `max="4500000"`, `step="50000"`).
       - کارت تبلیغاتی پایین سایدبار: `مشاوره رایگان انتخاب محصول` (`psychology_alt`) با لینک `شروع تست هوشمند مو` به `hair-quiz.html`.
     - **ستون چپ (`lg:col-span-9` — نوار مرتب‌سازی و گرید ۸ کارت):**
       - **نوار ابزار مرتب‌سازی (`#shopSortToolbar`):** ۴ دکمه `.shop-sort-btn`: `پرفروش‌ترین‌ها` (`bestselling`)، `جدیدترین` (`newest`)، `ارزان‌ترین` (`price-asc`)، `گران‌ترین` (`price-desc`) همراه با شمارنده زنده `#productCountBadge` (`نمایش ۸ از ۸ محصول هوم‌کر`).
       - **گرید محصولات (`#productsGrid` — ۸ کارت `<article class="product-card">`):** هر کارت دارای تصویر، ۲ بج گوشه راست، دکمه قلب علاقه‌مندی `[data-wishlist-btn]` گوشه چپ، نام برند، عنوان `H3`، توضیح ۲ خطی، امتیاز ستاره + تعداد نظر + حجم/رنگ، قیمت قبلی خط‌خورده + قیمت فعلی، بج امتیاز شکوفه و دکمه `افزودن به سبد خرید` (`onclick="addToCart(...)"`):
         1. `data-id="1"` (`olaplex`, `keratin`, امتیاز `۴.۹` از ۱۲۴ نظر، `۱۰۰ میلی‌لیتر`): `کرم پرفکتور ترمیم پیوندهای مو No.3 Hair Perfector` — `۱,۹۸۰,۰۰۰` ← `۱,۷۹۰,۰۰۰ تومان` (`+۸۵ امتیاز شکوفه`).
         2. `data-id="2"` (`honma`, `keratin`, امتیاز `۵.۰` از ۳۴۰ نظر، `۳۰۰ میلی‌لیتر`): `شامپو هوم‌کر بدون سولفات تثبیت کراتین توکیو` — `۱,۲۵۰,۰۰۰` ← `۱,۰۸۰,۰۰۰ تومان` (`+۵۰ امتیاز شکوفه`).
         3. `data-id="3"` (`moroccanoil`, `oil`, امتیاز `۴.۹` از ۲۱۵ نظر، `۱۰۰ میلی‌لیتر`): `روغن آرگان خالص مراکشی با فینیش گلس (Glass Mirror)` — `۲,۱۵۰,۰۰۰` ← `۱,۹۵۰,۰۰۰ تومان` (`+۹۰ امتیاز شکوفه`).
         4. `data-id="4"` (`k-pro`, `keratin`, امتیاز `۴.۸` از ۱۶۰ نظر، `۵۰۰ گرم`): `ماسک کلاژن و پروتئین‌ساز ابریشمی عمیق` — `۱,۶۸۰,۰۰۰` ← `۱,۴۸۰,۰۰۰ تومان` (`+۷۰ امتیاز شکوفه`).
         5. `data-id="5"` (`floractive`, `keratin`, امتیاز `۴.۷` از ۹۲ نظر، `۲۵۰ میلی‌لیتر`): `اسپری دوفاز نانومحافظ ضد حرارت و ضد موخوره` — `۹۵۰,۰۰۰` ← `۸۲۰,۰۰۰ تومان` (`+۴۰ امتیاز شکوفه`).
         6. `data-id="6"` (`gloss-dream`, `curly`, امتیاز `۵.۰` از ۱۸۸ نظر، `رنگ: صورتی گلبهی`): `روبالشتی ابریشم طبیعی ۲۲ موم ضد اصطکاک و وزی` — `۱,۸۵۰,۰۰۰` ← `۱,۵۵۰,۰۰۰ تومان` (`+۸۰ امتیاز شکوفه`).
         7. `data-id="7"` (`kerastase`, `color`, امتیاز `۴.۹` از ۱۴۲ نظر، `۲۰۰ میلی‌لیتر`): `ماسک بنفش ضد زردی و احیای بلوند بلوند ابسولو` — `۳,۲۰۰,۰۰۰` ← `۲,۸۵۰,۰۰۰ تومان` (`+۱۲۰ امتیاز شکوفه`).
         8. `data-id="8"` (`kerastase`, `scalp`, امتیاز `۴.۸` از ۹۸ نظر، `۲۵۰ میلی‌لیتر`): `اسکراب دریایی تصفیه‌کننده و اکسیژن‌رسان کف سر` — `۲,۴۰۰,۰۰۰` ← `۲,۱۰۰,۰۰۰ تومان` (`+۹۵ امتیاز شکوفه`).
       - **حالت خالی (`#noProductsFound`):** مخفی به‌طور پیش‌فرض، شامل آیکون `inventory_2`، پیام `محصولی با فیلترهای انتخابی یافت نشد!` و دکمه `نمایش همه محصولات` (`onclick="resetAllShopFilters()"`).
  5. **توست (`#shopToast`)، فوتر و نوار موبایل:** `#shopToast`، فوتر سراسری (نسخه A — زعفرانیه) و `#mobileBottomNav`.
- **فرم‌ها و ورودی‌ها:**
  1. `#shopSearchInput` | `type="text"` | placeholder: `"جستجوی نام محصول، برند (اولاپلکس، کراستاس...)، یا نوع نیاز مو..."`.
  2. ۷ چک‌باکس `.brand-checkbox` (`olaplex` تا `gloss-dream`).
  3. `#priceRangeMin` و `#priceRangeMax` | `type="range"` | `min="350000"`, `max="4500000"`, `step="50000"`.
- **کنترل‌های تعاملی و نکات پیاده‌سازی:**
  - علاقه‌مندی‌ها از طریق `SOGAND_PRODUCTS_CATALOG` در `localStorage` با کلید `WISHLIST_STORAGE_KEY = 'sogand_wishlist_items'` ذخیره و بین صفحات `shop.html` و `user-dashboard.html` همگام‌سازی می‌شوند (`syncWishlistUI` و توابع `window.getWishlistItems`/`saveWishlistItems` برای تست).
  - تابع `addToCart(title)` صرفاً عدد `.header-cart-badge` در DOM را افزایش داده و `#shopToast` نمایش می‌دهد؛ آیتم را در `CartStore` (`localStorage` کلید `'sogand_cart_items'` در `main.js`) ذخیره نمی‌کند و اگر هیچ برند تیک‌خورده‌ای نباشد (`activeBrands.length === 0`) همه برندها را نمایش می‌دهد. همچنین هیچ‌یک از کارت‌های محصول لینک به `product-detail.html` ندارند.

### ۳.۱۴ فروشگاه اختصاصی مراقبت خانگی (چیدمان ثانویه هوم‌کر) — `/shop-homecare.html`
- **مسیر URL و فایل منبع:** `/shop-homecare.html` — `frontend/shop-homecare.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان سراسری + کشوی ناوبری موبایل.
  2. **بنر لوکس هرو (`Top Hero Luxury Banner`):**
     - ستون راست (`lg:col-span-7`): بج `راز ماندگاری ۲ برابری کراتین، بوتاکس و پروتئین مو` (`auto_awesome`)، تیتر `H1`: `محصولات اورجینال مراقبت خانگی؛ حفظ شاین آینه‌ای و نرمی ابریشمی موها`، ۴ بج مزایا (`ضمانت اصالت ۱۰۰٪`، `فاقد سولفات و وگان`، `ارسال رایگان بالای ۷۰۰ ت`، `مشاوره تریکولوژی`) و ۲ دکمه انکر (`مشاهده پکیج طلایی هوم‌کر` به `#featured-bundle` و `جستجو در محصولات تکی` به `#products-section`).
     - ستون چپ (`lg:col-span-5`): تصویر سرم با کارت شناور `تست اصالت با بارکد QR` (`پلمپ و هولوگرام رسمی برزیلی`).
  3. **نوار پیل‌های روتین هوشمند (`Smart Routine Filter Pills`):** ۶ دکمه ایستا: `همه محصولات (۲۴)`، `مخصوص موهای کراتین و بوتاکس (فری‌سولفات)`، `مخصوص موهای رنگ و دکلره (ضدزردی)`، `سرم کریستال و دوفاز محافظ حرارتی`، `روغن کوتیکول و تقویت ناخن` و `سرم‌های رشد مژه و ابرو`.
  4. **باکس باندل ویژه (`#featured-bundle`):**
     - تصویر چپ با ۲ بج (`۱۵٪ تخفیف ویژه مراجعین سالن ✨` و `تضمین شاین تا ۶ ماه 💎`).
     - بخش معرفی `پک کامل مراقبت طلایی بعد از کراتین (Gold Keratin After-Care Bundle)`: ۳ زیرکارت اقلام پک (`شامپو فری سولفات` ۵۰۰ میل، `ماسک مغذی کلاژن` ۵۰۰ میل، `اسپری دوفاز شاین`)، کادر کهربایی هدیه `شانه چوبی دندانه درشت آنتی‌استاتیک ضد گره مو 🎁`، قیمت خط‌خورده `۲,۲۰۰,۰۰۰` ← `۱,۸۷۰,۰۰۰ تومان` (بج `سود: ۳۳۰,۰۰۰ ت`) و دکمه `افزودن پک به سبد خرید ✨`.
  5. **بخش ۱۲ ستونی کاتالوگ (`#products-section`):**
     - **سایدبار فیلتر (`aside.lg:col-span-3 sticky top-24`):** دکمه `پاک کردن`، ورودی جستجو (`placeholder="نام محصول یا برند..."`)، ۳ چک‌باکس دسته‌بندی (`شامپو و ماسک مو (۱۲)` تیک‌خورده، `سرم، روغن و دوفاز (۸)`، `کیت‌های بازسازی پلکس (۴)`) و ۴ چک‌باکس برند (`Olaplex (آمریکا) (۶)` تیک‌خورده، `K-Pro (برزیل) (۵)`، `Braé Professional (۴)`، `Moroccanoil (۳)`).
     - **بخش محصولات (`<main class="lg:col-span-9">` تودرتو داخل `<main class="app-main">`):**
       - نوار بالایی با شمارنده `۶ کالا` و منوی `<select>` مرتب‌سازی ۴ گزینه‌ای (`محبوب‌ترین و پرفروش‌ترین`، `جدیدترین‌ها`، `ارزان‌ترین به گران‌ترین`، `گران‌ترین به ارزان‌ترین`).
       - گرید ۶ کارت محصول با بج حجم، بج برچسب، برند/امتیاز و دکمه سبد خرید (`add_shopping_cart`):
         1. `شامپو فری سولفات اولاپلکس No.4` (`OLAPLEX • آمریکا`, `۲۵۰ میل`, `باند بیلدینگ`, امتیاز `۵.۰`, `۹۸۰,۰۰۰ تومان`).
         2. `ماسک موی احیاکننده کلاژن K-Pro` (`K-PRO • برزیل`, `۵۰۰ گرم`, `کلاژن پلاس`, امتیاز `۴.۹`, `۱,۱۵۰,۰۰۰ تومان`).
         3. `سرم دوفاز و اسپری شاین Braé` (`BRAÉ • برزیل`, `۲۶۰ میل`, `محافظ حرارت`, امتیاز `۴.۸`, `۸۹۰,۰۰۰ تومان`).
         4. `روغن آرگان درمانی موروکان اویل` (`MOROCCANOIL`, `۱۰۰ میل`, `روغن آرگان`, امتیاز `۵.۰`, `۱,۴۵۰,۰۰۰ تومان`).
         5. `شامپو سیلور لورآل پروفشنال` (`L'ORÉAL • فرانسه`, `۳۰۰ میل`, `ضد زردی`, امتیاز `۴.۷`, `۷۶۰,۰۰۰ تومان`).
         6. `روغن اکسیر التیم کراستاس رز` (`KÉRASTASE • فرانسه`, `۱۰۰ میل`, `لوکس رز`, امتیاز `۵.۰`, `۱,۸۵۰,۰۰۰ تومان`).
  6. **باکس سوالات متداول (`#faq-accordion`):** ۲ کارت باز و ایستا (بدون دکمه باز/بسته‌شو) برای پرسش درباره شامپو فری‌سولفات و کد QR اصالت کالا.
  7. **فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav`.
- **کنترل‌های تعاملی و ایرادات ساختاری:** این صفحه فاقد هرگونه تگ `<script>` درون‌صفحه‌ای است؛ بنابراین پیل‌های روتین، جستجو، چک‌باکس‌ها، دکمه `پاک کردن`، سورت `<select>` و دکمه‌های سبد خرید کاملاً غیرعملکردی و ایستا هستند. همچنین `<main class="lg:col-span-9">` به‌صورت نامعتبر داخل `<main class="app-main">` قرار گرفته و کارت‌های ۵ و ۶ (`L'Oréal` و `Kérastase`) در فهرست برندهای سایدبار تعریف نشده‌اند.

### ۳.۱۵ صفحه جزئیات محصول — `/product-detail.html`
- **مسیر URL و فایل منبع:** `/product-detail.html` — `frontend/product-detail.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان با فعال بودن لینک `فروشگاه هوم‌کر` + کشوی ناوبری موبایل.
  2. **نوار مسیر راهنما و عملیات سریع (`Top Breadcrumb & Quick Actions Bar`):** مسیر `خانه / فروشگاه هوم‌کر / اولاپلکس No.3 پرفکتور ترمیم پیوندها`، دکمه `#wishlist-btn` (`افزودن به علاقه‌مندی‌ها`) و دکمه `اشتراک‌گذاری` (`share` بدون هندلر).
  3. **استیج اصلی ۱۲ ستونی محصول (`Main Product Stage`):**
     - **ستون راست (`lg:col-span-7` — مشخصات و خرید):**
       - نوار بج‌ها: `✨ پیشنهاد مستر احیا و تریکولوژیست گلَس دریم`، `بچ کد اورجینال کالیفرنیا (USA)` (`verified`) و شناسه `شناسه: OLX-89304-US`.
       - تیتر `H1`: `کرم پلکس‌تراپی و پرفکتور ترمیم پیوندهای ساقه مو No.3` با زیرعنوان انگلیسی `Olaplex Hair Perfector No.3 Bond Rebuilder — Intensive Treatment`.
       - باکس امتیاز و رضایت: `۵.۰` (`۱۲۴ نظر تأیید شده کلاینت‌ها`) و `۹۸٪ خریداران رضایت کامل داشته‌اند`.
       - متن توضیحات مولکولی محصول.
       - انتخاب حجم (`#volume-picker`): ۲ دکمه `۱۰۰ میلی‌لیتر (سایز مصرف استاندارد خانگی)` (فعال) و `۲۵۰ میلی‌لیتر (سایز سالنی - اقتصادی)`.
       - ردیف کنترل خرید: شمارنده تعداد (`#qty-minus`, `#qty-display` با مقدار اولیه `۱`, `#qty-plus`)، قیمت خط‌خورده `۱,۶۵۰,۰۰۰` ← `۱,۳۸۰,۰۰۰ تومان` همراه با بج `۱۵٪ تخفیف` و دکمه `#add-to-cart-btn` (`افزودن به سبد خرید`).
     - **ستون چپ (`lg:col-span-5` — گالری و ضمانت):** تصویر اصلی `#main-product-img` با بج `پرفروش‌ترین هوم‌کر` و ۳ کارت کوچک ضمانت زیر تصویر (`ضمانت اصالت`، `کد رجیستری` و `پلمپ اورجینال`).
  4. **کارت تب‌ها و راهنما (`Standalone Tabs & Specifications Card`):** نوار تب `#productTabs` با ۴ دکمه `onclick="switchProductTab(..., this)"`: `راهنمای مصرف و پروتکل` (`#tab-usage`)، `ترکیبات شیمیایی و فرمولاسیون` (`#tab-ingredients`)، `نظرات خریداران (۱۲۴)` (`#tab-reviews`) و `سوالات متداول` (`#tab-faq`)، به همراه بخش ۴ مرحله‌ای ثابت `طرز استفاده تخصصی در خانه:`.
  5. **فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav` (آیتم `فروشگاه` فعال).
- **کنترل‌های تعاملی و باگ‌های کد:**
  - `#qty-plus`/`#qty-minus` بین `۱` تا `۴` تغییر می‌کند و با `#wishlist-btn` آیکون قلب را بین `FILL 0` و `FILL 1` جابجا می‌کند.
  - کلیک روی `#add-to-cart-btn` فقط انیمیشن موقت متن دکمه (`در حال افزودن به کیف صورتی...` ← `با موفقیت افزوده شد ✨`) را نمایش می‌دهد و `.header-cart-badge` یا `CartStore` را به‌روز نمی‌کند.
  - دو باگ اسکریپتی ناشی از تغییر ساختار نیمه‌کاره وجود دارد: (۱) اسکریپت `initGlossProductPage` روی کلاس‌های `.thumb-btn`، `.vol-btn` و `.tab-pane` شنونده می‌گذارد که هیچ‌کدام در HTML وجود ندارند، بنابراین انتخاب `۲۵۰ میلی‌لیتر` عمل نمی‌کند؛ (۲) تابع `switchProductTab` فقط ظاهر دکمه تب را عوض می‌کند و هیچ پنلی برای ترکیبات، نظرات یا سوالات متداول وجود ندارد که نمایش دهد.

### ۳.۱۶ سبد خرید هوشمند و نوبت‌های من — `/cart.html`
- **مسیر URL و فایل منبع:** `/cart.html` — `frontend/cart.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان با فعال بودن `فروشگاه هوم‌کر` و بج ثابت `2` + کشوی ناوبری موبایل.
  2. **کارت گیمیفیکیشن و استپر بالای صفحه (`Top Gamification & Stepper Card`):**
     - معرفی `باشگاه مشتریان دختران صورتی`، بج `+۳۵۰ امتیاز شکوفه هدیه`، پیام `تنها ۴۲۰,۰۰۰ تومان تا دریافت بن رایگان «براشینگ سلطنتی و هیدراتاسیون مو» فاصله دارید! ✨` و نوار پیشرفت `۷۵٪` (`w-3/4`) با ایموجی `🌸`.
     - استپر ۳ مرحله‌ای: `۱ سبد خرید` (فعال)، `۲ اطلاعات رزرو` و `۳ تأیید نهایی`.
  3. **چیدمان ۱۲ ستونی سبد خرید:**
     - **ستون راست (`lg:col-span-8` — اقلام سبد):**
       - نوار هشدار نگهداشت سانس: آیکون `alarm` با متن `تا ۱۴:۴۲ دقیقه دیگر` (ایستا).
       - **کارت قلم ۱ — خدمت سالن (`بیعانه نوبت کراتین ابریشمی و بوتاکس درمانی مو`):** برچسب تصویر `خدمت سالن VIP`، بج‌های `نوبت تأیید شده` و `شعبه الهیه`، دکمه ضربدر حذف (`close`)، باکس جزئیات ۴ بخشی (`پنج‌شنبه، ۲۰ اردیبهشت ۱۴۰۳`، `ساعت ۱۵:۰۰ (مدت: ۱۸۰ دقیقه)`، `مستر آرتیست: نگار رادفر`، `پکیج پذیرایی بار صورتی رایگان`) و قیمت `۱,۲۰۰,۰۰۰` ← `۸۵۰,۰۰۰ تومان` (بج `بیعانه رزرو قطعی`).
       - **کارت قلم ۲ — دوره آکادمی (`مسترکلاس جامع و بین‌المللی نانوریباندینگ و فیلرتراپی مو ۲۰۲۴`):** برچسب تصویر `آکادمی بین‌المللی`، بج‌های `دوره آنلاین + کارگاه حضوری` و `ظرفیت ۴ نفر باقی‌مانده`، دکمه ضربدر حذف (`close`)، باکس ویژگی ۴ بخشی (مدرک CPD انگلستان، دسترسی اسپات‌پلیر، ارسال کیت، ۶ ماه منتورینگ) و قیمت `۴,۸۰۰,۰۰۰` ← `۳,۶۵۰,۰۰۰ تومان` (بج `تخفیف پیش‌ثبت‌نام`).
       - **باکس پیشنهاد افزودنی (`Add-on Upsell Bar`):** `پک مسافرتی سرم ترمیم‌کننده آرگان مراکشی` به قیمت `۲۹۰,۰۰۰ تومان` همراه با دکمه `افزودن به سبد`.
     - **ستون چپ چسبان (`lg:col-span-4 sticky top-24` — پیش‌فاکتور):**
       - کارت `خلاصه پیش‌فاکتور` با بج `۲ قلم انتخابی`: ردیف‌های `جمع بهای خدمات و دوره‌ها: ۶,۰۰۰,۰۰۰ تومان`، `تخفیف کمپین تابستانه: - ۱,۵۰۰,۰۰۰ تومان` و `مالیات بر ارزش افزوده و بیمه: رایگان (مهمان آکادمی)`.
       - باکس امتیاز شکوفه: تاگل `#points-switch` (`type="checkbox"`, `checked`) با متن `خرج ۶۵۰ امتیاز شکوفه` / `کسر ۶۵,۰۰۰ تومان از مبلغ کل` و برچسب `فعال شد`.
       - فیلد کد تخفیف: اینپوت متنی با مقدار پیش‌فرض `"GLOSS-GIRL"` (`placeholder="کد تخفیف..."`)، دکمه `اعمال` و پیام تایید `کد هدیه دختران گلس دریم اعمال شد (۱۰٪ کسر شد)`.
       - مبلغ نهایی قابل پرداخت: `#final-price` برابر `۴,۰۵۰,۰۰۰ تومان` (نکته محاسباتی: `۸۵۰,۰۰۰ + ۳,۶۵۰,۰۰۰ = ۴,۵۰۰,۰۰۰` پس از کسر ۱۰٪ کد تخفیف می‌شود `۴,۰۵۰,۰۰۰` و ۶۵,۰۰۰ تومان تاگل فعال `#points-switch` در عدد ایستا کسر نشده است).
       - دکمه CTA `ادامه جهت تسویه‌حساب امن` (لینک به `payment-callback.html`) و نشان `اتصال رمزنگاری شده ۲۵۶ بیتی شاپرک`.
       - کارت پشتیبانی زیر فاکتور: `نیاز به هماهنگی خاص دارید؟` با دکمه `گفتگو` متصل به واتس‌اپ `https://wa.me/989120000000`.
  4. **بخش ۴ کارت اعتماد و ضمانت پایین صفحه:** `تضمین ۱۰۰٪ اصالت و کیفیت`، `امکان تغییر نوبت تا ۴۸ ساعت`، `درگاه پرداخت امن بانکی` و `صدور آنی سرتیفیکیت معتبر`.
  5. **فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav` (آیتم `فروشگاه` فعال).
- **کنترل‌های تعاملی:** این صفحه هیچ تگ `<script>` درون‌صفحه‌ای ندارد و فقط اسکریپت عمومی `main.js` روی آن بارگذاری می‌شود؛ دکمه‌های حذف آیتم، افزودن upsell و دکمه `اعمال` کد تخفیف بدون `#coupon-input` و کلاس `.qty-plus`/`.qty-minus` عملکرد پویایی ندارند.

### ۳.۱۷ رسید پرداخت بانکی و وضعیت تراکنش — `/payment-callback.html`
- **مسیر URL و فایل منبع:** `/payment-callback.html` — `frontend/payment-callback.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان سراسری (بدون لینک فعال) + کشوی ناوبری موبایل.
  2. **مسیر راهنما (`Breadcrumb`):** `صفحه اصلی / رزرو و نوبت‌دهی / رسید پرداخت الکترونیک`.
  3. **سوییچر تعاملی تغییر وضعیت پیش‌نمایش (`switchReceiptState`):** دکمه‌های `#btn-state-success` (`پرداخت موفق (پیش‌فرض)`) و `#btn-state-failed` (`خطا در پرداخت (تست)`).
  4. **حالت A — رسید پرداخت موفق (`#state-success`، نمایش پیش‌فرض):**
     - بنر بالایی: آیکون تیک `verified`، بج `تراکنش شاپرک تایید شد`، تیتر `H1`: `پرداخت شما با موفقیت انجام شد!` و اطلاع‌رسانی ارسال پیامک به شماره `0912***4567`.
     - گرید ۴ باکس KPI تراکنش: `کد رهگیری نوبت سالن` (`SOG-849201`)، `شماره ارجاع بانکی (RRN)` (`982374102938`)، `شماره کارت پرداخت‌کننده` (`۶۰۳۷-****-****-۴۸۱۲`) و `تاریخ و زمان ثبت` (`۱۴۰۳/۰۸/۰۵ — ۱۱:۴۲:۱۸`).
     - جدول/کارت جزئیات نوبت (`بیعانه پرداخت‌شده`): خدمت `کراتین نانوپروتئینه و احیای ابریشمی (لاین شاین شیشه‌ای)` (`مستر آرتیست: نگار رحیمی • قد مو: تا سرشانه • شعبه فرشته`)، مبلغ کل `۳,۲۰۰,۰۰۰ تومان`، تاریخ `پنج‌شنبه ۱۰ آبان ۱۴۰۳ — ساعت ۱۱:۰۰`، بیعانه کسرشده `۵۰۰,۰۰۰- تومان` و `مانده قابل پرداخت در صندوق سالن (پوز): ۲,۷۰۰,۰۰۰ تومان`.
     - ۳ دکمه عملیات: `دانلود و چاپ فاکتور رسمی (PDF)` (`onclick="window.print()"`), `افزودن به تقویم گوشی` (`onclick="alert(...)"`) و لینک `ورود به پنل کاربری من` به `user-dashboard.html`.
  5. **حالت B — خطا در پرداخت (`#state-failed`، مخفی در حالت پیش‌فرض):**
     - بنر بالایی: آیکون `error`، بج `خطای شماره ۱۰۴ شاپرک`، تیتر `H2`: `تراکنش ناموفق بود یا لغو گردید!`.
     - کادر کهربایی `تضمین استرداد وجه شبکه شاپرک:` (عودت حداکثر ظرف `۷۲ ساعت کاری`).
     - کادر رزرو موقت صندلی (`نوبت انتخابی شما به مدت ۱۵ دقیقه رزرو موقت باقی می‌ماند: پنج‌شنبه ۱۰ آبان — ساعت ۱۱:۰۰` با بج تایمر ایستا `زمان باقی‌مانده: ۱۱:۴۵`).
     - ۲ دکمه عملیات: لینک `تماس با پشتیبانی پذیرش (۰۲۱۲۲۰۱۸۵۴۰)` (`tel:02122018540`) و دکمه `تلاش مجدد با درگاه پشتیبان` به `booking.html`.
  6. **فوتر و نوار موبایل:** **فوتر نسخه B** (شعبه فرشته برج نماد الهیه، ساعت `۱۰:۰۰ الی ۲۰:۰۰`، تلفن `021 - 22 01 85 40`، لینک `contact.html` و `blog.html` و `admin-login.html`) + `#mobileBottomNav`.
- **فرم‌ها و اسکریپت:** بدون فرم ورودی؛ تابع `switchReceiptState(state)` به‌صورت تعاملی کلاس `hidden` را بین `#state-success` و `#state-failed` جابجا کرده و استایل فعال را روی `#btn-state-success` / `#btn-state-failed` تنظیم می‌کند.

### ۳.۱۸ ورود و عضویت پیامکی اعضا — `/auth.html`
- **مسیر URL و فایل منبع:** `/auth.html` — `frontend/auth.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان سراسری (بدون آیتم فعال دسکتاپ) + کشوی ناوبری موبایل.
  2. **ناحیه احراز هویت متمرکز (`max-w-md mx-auto`):**
     - **بج و تیتر بالایی:** بج `سامانه اعضای سالن و آکادمی سوگند (گلس دریم)`، تیتر `H1`: `ورود به حساب کاربری` و زیرنویس دسترسی یکپارچه به نوبت‌ها، سوابق، خریدها و دوره‌ها.
     - **کارت اصلی احراز هویت:**
       - سوییچر ۲ زبانه: `#tab-otp-btn` (`ورود سریع پیامکی (OTP)`) و `#tab-register-btn` (`ثبت‌نام تکمیلی اعضا`).
       - محتوای تب ۱ (`#tab-otp-content`): شامل گام اول `#otp-step-phone` (ورودی موبایل و دکمه `#send-otp-btn`) و گام دوم `#otp-step-verify` (باکس شماره `#display-phone` با دکمه `#edit-phone-btn`، پنج باکس کد ۵ رقمی `.otp-input`، تایمر ایستا `#countdown-timer` روی `01:45` + دکمه `#resend-code-btn` غیرفعال، و دکمه `#confirm-otp-btn`).
       - محتوای تب ۲ (`#tab-register-content`، مخفی در حالت پیش‌فرض): فرم ۴ فیلدی + باکس راهنمای بنفش/صورتی هدیه `با ثبت‌نام، ۵۰ شکوفه امتیاز باشگاه VIP بلافاصله به حسابتان اضافه می‌شود!` و دکمه `#register-submit-btn`.
       - نوار ۳ کارت اعتماد در پایین کارت: `رمزنگاری SSL` (`lock`)، `ورود بدون پسورد` (`verified`) و `ورود ۵ ثانیه‌ای` (`flash_on`) + متن پذیرش قوانین.
     - **دکمه میانبر دمو زیر کارت:** لینک `مشاهده مستقیم داشبورد مشتری (سارا محمدی)` متصل به `user-dashboard.html`.
  3. **فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav` (آیتم `حساب من` فعال).
- **فرم‌ها و ورودی‌ها:**
  - **تب ورود OTP (`#tab-otp-content`):**
    1. `شماره تلفن همراه` (`#login-mobile`) | `type="tel"` (`dir="ltr"`, `maxlength="11"`) | پیش‌فرض `"09123456789"`, placeholder: `"09123456789"` | اعتبارسنجی `phone.length < 10` با `alert(...)`.
    2. `کد ۵ رقمی تایید` (۵ فیلد `.otp-input`) | `type="text"`, `maxlength="1"`, `inputmode="numeric"` | مقادیر پیش‌فرض `5`, `8`, `2`, `4`, `9` | حرکت خودکار فوکوس روبه‌جلو در تایپ و برگشت با `Backspace`.
    3. دکمه‌های `#send-otp-btn` (`دریافت کد تایید یکبار مصرف`) و `#confirm-otp-btn` (`تایید و ورود به حساب کاربری`).
  - **تب ثبت‌نام تکمیلی (`#tab-register-content`):**
    1. `نام و نام خانوادگی` (`#reg-fullname`) | `type="text"` | بدون `required` | placeholder: `"مثال: سارا محمدی"`.
    2. `شماره تلفن همراه` (`#reg-mobile`) | `type="tel"` (`dir="ltr"`) | بدون `required` | placeholder: `"0912xxxxxxx"`.
    3. `کد ملی (اختیاری جهت آکادمی)` (`#reg-national`) | `type="text"` (`dir="ltr"`) | اختیاری | placeholder: `"۰۰۱۲۳۴۵۶۷۸"`.
    4. `تاریخ تولد (هدیه VIP)` (`#reg-birthdate`) | `type="text"` | اختیاری | placeholder: `"۱۳۷۸/۰۵/۱۲"`.
    5. دکمه `#register-submit-btn`: `ایجاد حساب و دریافت هدیه`.
- **کنترل‌های تعاملی و نکات پیاده‌سازی:** کلیک روی `#confirm-otp-btn` و `#register-submit-btn` بدون بررسی صحت کد OTP یا پر بودن فیلدهای ثبت‌نام، مستقیماً کاربر را به `user-dashboard.html` منتقل می‌کند؛ همچنین شمارنده `01:45` صرفاً متن ایستا است و تایمر معکوس فعال ندارد.

### ۳.۱۹ داشبورد کاربری و پرونده زیبایی مشتری — `/user-dashboard.html`
- **مسیر URL و فایل منبع:** `/user-dashboard.html` — `frontend/user-dashboard.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان سراسری + کشوی ناوبری موبایل.
  2. **کارت خوش‌آمدگویی بالایی (`Top Welcome Card`):** تیتر `H1`: `خوش‌آمدید، سارا محمدی عزیز ✨`، بج `عضویت فعال` و ۲ دکمه عملیات سریع: `رزرو نوبت جدید` (`booking.html`) و `تست آنلاین مو` (`hair-quiz.html`).
  3. **چیدمان ۱۲ ستونی پنل کاربری:**
     - **ستون راست چسبان (`aside.lg:col-span-3 lg:sticky lg:top-24`):**
       - پروفایل کاربر: آواتار حروفی `س` (`64x64px`) با نقطه سبز وضعیت آنلاین، نام `سارا محمدی`، موبایل `09123456789` و نشان `عضو طلایی گلس دریم`.
       - باکس پیشرفت وفاداری: امتیاز `۴۵۰ شکوفه`، نوار پیشرفت `90%`، `تا سطح پلاتینیوم (VIP+): ۵۰ امتیاز` و لینک `مشاهده جوایز و قوانین باشگاه` به `vip-club.html`.
       - فهرست ۷ پیوند منوی عمودی: `نوبت‌های فعال من` (`#appointments`، بج `۱`)، `سفارش‌های هوم‌کر` (`#orders`، بج `۱`)، `لیست علاقه‌مندی‌های من` (`#wishlist`، بج `#wishlistSidebarCount` با مقدار اولیه `۰`)، `دوره‌های من در آکادمی` (`#academy`، بج `۲`)، `پرونده تشخیصی مو` (`#hair-record`)، `ثبت نظر و دریافت هدیه` (`review-rewards.html`) و `خروج از حساب` (`auth.html`).
     - **ستون چپ (`section.lg:col-span-9`):**
       1. **ردیف ۴ کارت KPI آماری:**
          - `نوبت‌های پیش‌رو`: `۱ نوبت فعال` (`تایید قطعی سالن`)
          - `امتیازات شکوفه`: `۴۵۰ امتیاز` (`ارزش: ۲۲۵,۰۰۰ تومان`)
          - `سفارشات هوم‌کر`: `۱ سفارش` (`تحویل به شرکت پست`)
          - `دوره‌های آکادمی`: `۲ دوره فعال` (`آموزش مجازی هنرجویان`)
       2. **کارت نوبت فعال VIP (`#appointments`):** هدر `نوبت فعال رزرو شده VIP` با بج `رزرو تایید شده با بیعانه`؛ جزئیات `کراتین بوتاکس پرایم + هیدروژن‌تراپی و کلاژن‌سازی مو` (کد رهگیری `SOG-849201`، شعبه `فرشته (رز گلد)`، بیعانه `۴۰۰,۰۰۰ تومان`)؛ گرید ۴ ستونی (`دوشنبه ۲۸ آبان ۱۴۰۳`، `۱۴:۳۰ عصر`، `الهام حسینی`، `۳ ساعت`)؛ و ۳ دکمه عملیات: `لوکیشن سالن` (`https://maps.google.com`)، `#cancel-booking-btn` (`لغو نوبت`) و `#reschedule-btn` (`تغییر زمان نوبت`).
       3. **ردیف دو کارته سفارش و دوره (`Orders & Academy`):**
          - کارت `#orders` (`آخرین سفارش هوم‌کر`): بج `تحویل به پست`، شماره `#ORD-7392`، نام `پکیج احیا و شاین خانگی مو (شامپو بدون سولفات + ماسک کلاژن آرگان)`، کد رهگیری پستی `۲۹۸۳۷۱۹۲`، مبلغ `۱,۲۸۰,۰۰۰ تومان`، تاریخ `۲۳ آبان ۱۴۰۳` و دکمه `مشاهده فاکتور کامل` به `cart.html`.
          - کارت `#academy` (`دوره‌های من در آکادمی`): بج `آموزش فعال`، عنوان `دوره جامع تکنیک روسی، صافی شیشه‌ای و ابریشم‌سازی`، نوار پیشرفت `۷۰٪ تکمیل شده` (`۱۴ جلسه از ۲۰ جلسه`) و دکمه `ادامه تماشای کلاس` به `academy-player.html`.
       4. **بخش علاقه‌مندی‌ها (`#wishlist`):** شمارنده `#wishlistCountBadge` / `#wishlistCountText`، لینک `فروشگاه هوم‌کر` (`shop.html`)، حالت خالی `#wishlistEmptyState` (پیام + دکمه به `shop.html`) و گرید `#wishlistGrid` که از `localStorage` رندر می‌شود.
       5. **کارت پرونده هوشمند سلامت مو (`#hair-record`):** لینک `تکرار تست آنلاین مو ←` به `hair-quiz.html`، تشخیص `موهای دکلره‌شده، تخلخل بالا با کم‌آبی ساقه` (بج `آسیب‌دیدگی متوسط (گرید ۲)`)، پروتکل پیشنهادی بوتاکس پرایم + هیدروژن‌تراپی سرد و ۲ دکمه `مقایسه اثرات تراپی‌ها` (`therapy-compare.html`) و `مشاهده محصولات نسخه هوم‌کر` (`shop-homecare.html`).
  4. **توست اختصاصی (`#dashboardToast`)، فوتر و نوار موبایل:** `#dashboardToast`، فوتر سراسری (نسخه A — زعفرانیه) و `#mobileBottomNav` (آیتم `حساب من` فعال).
- **کنترل‌های تعاملی و همگام‌سازی:**
  - لیست علاقه‌مندی‌ها با کلید `sogand_wishlist_items` در `localStorage` و رویداد `storage` بین تب‌ها همگام می‌شود (`renderWishlistDashboard`, `removeFromWishlist`, `addWishlistItemToCart`). نکته: `addWishlistItemToCart` صرفاً `.header-cart-badge` DOM را افزایش می‌دهد و آیتم را به `CartStore` اضافه نمی‌کند.
  - کلیک روی `#reschedule-btn` پس از تایید `confirm(...)` به `booking.html` منتقل می‌شود و `#cancel-booking-btn` دیالوگ `confirm` و سپس `alert` استرداد بیعانه طی ۳ ساعت نمایش می‌دهد.

### ۳.۲۰ باشگاه مشتریان VIP و جوایز شکوفه — `/vip-club.html`
- **مسیر URL و فایل منبع:** `/vip-club.html` — `frontend/vip-club.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان سراسری + کشوی ناوبری موبایل.
  2. **کارت نمای کلی سطح وفاداری (`Top Loyalty Tier Overview Card`):**
     - بج `🌸 باشگاه وفاداری اختصاصی دختران صورتی (Pink Blossom Club)`، تیتر `H1`: `امتیاز شکوفه جمع کنید، خدمات لوکس رایگان هدیه بگیرید ✨`.
     - کارت موجودی امتیاز سمت چپ: شمارنده `#userPointsCounter` (`۱,۴۵۰`)، نوار پیشرفت `#pointsProgressBar` (`72.5%`)، برچسب `#currentTierLabel` (`سطح: رز طلایی (Gold Rose)`) و `#diamondDeficitLabel` (`۵۵۰ تا سطح الماس`).
  3. **چیدمان ۱۲ ستونی جوایز و قوانین:**
     - **ستون راست (`lg:col-span-7` — کاتالوگ هدایا `#rewardsCatalogGrid`):** بج `۴ پاداش آماده دریافت` و ۴ کارت `.reward-card`:
       1. `#rewardCard-1` (`500` امتیاز): `براشینگ سلطنتی و هیدراتاسیون مو` (`face_retouching_natural`) — دکمه `#rewardBtn-1`.
       2. `#rewardCard-2` (`800` امتیاز): `مانیکور روسی و اسکراب دستان` (`dry`) — دکمه `#rewardBtn-2`.
       3. `#rewardCard-3` (`1200` امتیاز): `کارت تخفیف ۵۰۰ هزار تومانی هوم‌کر` (`shopping_bag`) — دکمه `#rewardBtn-3`.
       4. `#rewardCard-4` (`2000` امتیاز): `جلسه کامل فیشیال و اسکین‌کر طلا` (`soap`) — دکمه `#rewardBtn-4` (متن پیش‌فرض `۵۵۰ امتیاز دیگر نیاز دارید`).
     - **ستون چپ (`lg:col-span-5` — کد معرف و راهنمای سطوح):**
       - باکس معرفی دوستان: توضیح پاداش `+۳۰۰ امتیاز شکوفه` + ۱۰٪ تخفیف دوست، کادر کد `GLOSS-SARA-98` و دکمه `#copyRefBtn` (`کپی کد`).
       - باکس `راهنمای سطوح وفاداری:` شامل ۳ ردیف: `سطح ۱: دختر شکوفه‌ای (Blossom)` (`۰ تا ۹۹۹` — ۵٪ تخفیف — `پاس شد ✓`)، `سطح ۲: رز طلایی (Gold Rose)` (`۱,۰۰۰ تا ۱,۹۹۹` — ۱۰٪ تخفیف + ولکام درینک — `سطح فعلی شما`) و `سطح ۳: دایموند کویین (Diamond Queen)` (`۲,۰۰۰+` — ۱۵٪ تخفیف + سوئیت VIP — `قفل`).
  4. **۲ مودال تعاملی، توست (`#vipToast`)، فوتر و نوار موبایل:**
     - **مودال صدور کوپن (`#rewardCouponModal`):** نمایش عنوان `#couponModalTitle`، وضعیت کسر امتیاز، باکس کد تصادفی `#couponModalCode` (مانند `VIP-BRUSH-749`) با دکمه `#copyCouponCodeBtn` (`کپی کد`)، تاریخ انقضا (`۳۰ خرداد ۱۴۰۳ (۴۵ روز مهلت)`) و دکمه انتقال به `booking.html`.
     - **مودال راهنمای کسب امتیاز (`#pointsGuideModal`):** هنگام کمبود امتیاز باز می‌شود؛ نمایش نام جایزه (`#guideModalTitle`) و کسری دقیق (`#guideModalDeficit`) + ۳ روش کسب امتیاز (`معرفی دوست جدید +۳۰۰` با `#guideCopyRefBtn`، `ثبت نظر و عکس +۱۵۰` به `review-rewards.html`، `خرید محصول یا خدمات +۲۰۰/میلیون` به `shop.html`/`booking.html`).
     - فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav` (آیتم `حساب من` فعال).
- **کنترل‌های تعاملی:** موتور کامل جاوااسکریپت (`currentPoints = 1450`) با قابلیت کسر امتیاز، تولید کد کوپن تصادفی ۳ رقمی با پیشوند، به‌روزرسانی پویای سطح کاربر و پیشرفت، باز کردن مجدد کوپن صادرشده در کلیک دوم، کپی به کلیپ‌بورد با fallback از طریق `document.execCommand('copy')` و بستن مودال‌ها با کلید `Escape`.

### ۳.۲۱ ثبت نظر و پاداش بازخورد — `/review-rewards.html`
- **مسیر URL و فایل منبع:** `/review-rewards.html` — `frontend/review-rewards.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان سراسری + کشوی ناوبری موبایل.
  2. **کارت معرفی و پاداش بالایی (`Top Loyalty & Header Reward Counter Card`):** بج `✨ صدای شما، راهنمای ماست`، تیتر `H1`: `ثبت تجربه و دریافت جایزه ۲۰۰ امتیاز شکوفه` و باکس پاداش `#headerRewardCounter` (`+۲۰۰ امتیاز`).
  3. **چیدمان ۱۲ ستونی فرم ثبت نظر و اطلاعات کناری:**
     - **ستون راست (`lg:col-span-7` — فرم نظر):**
       - بخش انتخاب امتیاز با ۵ دکمه ایموجی (`#ratingCardsContainer`): `😍 عالی`، `😊 بسیار خوب` (فعال پیش‌فرض)، `😐 متوسط`، `🙁 ضعیف` و `😡 ناراضی`.
       - بخش برچسب‌های تمجید (`#complimentTagGroup` — ۴ دکمه `.compliment-pill` با قابلیت انتخاب چندتایی): `شاین و براقی فوق‌العاده مو`، `مواد بدون بو و سوزش چشم`، `برخورد گرم و پذیرایی بار صورتی` و `وقت‌شناسی و سرعت اجرای کار`.
       - باکس متن بازخورد با شمارنده کاراکتر `#charCounter` (`۰ / ۵۰۰ کاراکتر`) و `#reviewTextInput`.
       - تیک رضایت انتشار عمومی (`#consentToggle`).
       - دکمه `#submitReviewBtn` (`ارسال بازخورد و ثبت ۲۰۰ امتیاز شکوفه`) و کادر `#successToast`.
     - **ستون چپ (`lg:col-span-5`):**
       - کارت `نحوه خرج امتیازات شکوفه:` (۳ نکته: هر ۱۰۰ امتیاز = ۱۰,۰۰۰ تومان، قابل استفاده در سبد خرید، تبدیل به بن هوم‌کر).
       - کارت `آخرین نظرات تایید شده:` شامل ۲ کارت نظر نمونه (`سحر امینی` ★★★★★، `هستی تهرانی` ★★★★★).
  4. **فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav` (آیتم `حساب من` فعال).
- **فرم‌ها، ورودی‌ها و باگ‌های کد:**
  1. دکمه‌های `#ratingCardsContainer` فاقد `eventListener` هستند و کلیک روی سایر ایموجی‌ها حالت فعال را جابجا نمی‌کند.
  2. دکمه‌های `.compliment-pill` وضعیت `data-selected` و تیک سبز را تغییر می‌دهند.
  3. `#reviewTextInput` | `textarea` بدون ویژگی `maxlength="500"` (تایپ بیش از ۵۰۰ کاراکتر محدود نمی‌شود؛ فقط `#charCounter` عدد طول را نشان می‌دهد).
  4. `#consentToggle` | `type="checkbox"` | `checked` پیش‌فرض.
  5. **باگ نمایش توست موفقیت:** المنت `#successToast` در HTML دارای کلاس `hidden` است اما اسکریپت هنگام کلیک روی `#submitReviewBtn` پس از `800ms` تنها کلاس‌های `translate-y-32` و `opacity-0` را حذف می‌کند و کلاس `hidden` را برنمی‌دارد، بنابراین `#successToast` نمایش داده نمی‌شود.

### ۳.۲۲ ثبت‌نام مدل آموزشی و استخدام پرسنل — `/careers-models.html`
- **مسیر URL و فایل منبع:** `/careers-models.html` — `frontend/careers-models.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان با فعال بودن `آکادمی` + کشوی ناوبری موبایل.
  2. **کارت هرو و سوییچر تب لغزان (`#slidingTabContainer`):**
     - بج `جذب مدل ورکشاپ و استخدام مستر آرتیست در شعبه الهیه` و تیتر `H1`: `همکاری با سالن و آکادمی تخصصی سوگند ✨`.
     - کنترل دوحالته دارای اندیکاتور متحرک `#active-tab-indicator`: تب `#tab-model-btn` (`ثبت‌نام مدل موی ورکشاپ`) و تب `#tab-career-btn` (`استخدام و ارسال رزومه کاری`).
  3. **چیدمان ۱۲ ستونی مزایا و فرم‌ها:**
     - **ستون راست (`lg:col-span-5` — مزایا و شرایط):**
       - کارت `مزایای مدل شدن در ورکشاپ:` (`auto_awesome`، ۴ مورد تیک‌دار از احیای رایگان/هزینه ناچیز تا پک هدیه هوم‌کر).
       - کارت `شرایط شغلی و مزایای همکاری:` (`badge`، ۳ مورد با نشان `verified` در شعبه الهیه، پورسانت بالا و پرداخت هفتگی).
     - **ستون چپ (`lg:col-span-7` — دو بخش فرم):**
       - بخش ۱ (`#model-section`): هدر با بج پالس‌دار `ظرفیت محدود` و فرم `#model-application-form`.
       - بخش ۲ (`#career-section`، مخفی در حالت پیش‌فرض): هدر با بج `جذب فوری همکار` و فرم `#career-application-form`.
  4. **مودال موفقیت (`#success-modal`)، توست (`#toast-notification`)، فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav`.
- **فرم‌ها و ورودی‌ها:**
  - **فرم ثبت‌نام مدل (`#model-application-form` `novalidate`):**
    1. `نام و نام خانوادگی *` (`#model-name-input`) | `type="text"` | `required`, بررسی JS خالی نبودن | placeholder: `"مثلاً: سارا نوری"`.
    2. `شماره موبایل جهت هماهنگی واتس‌اپ *` (`#model-mobile-input`) | `type="tel"` | `required`, بررسی JS طول `>= 10` | placeholder: `"09123456789"`.
    3. `سابقه کارهای قبلی روی مو *` (`#model-hair-history`) | `<select>` | ۴ گزینه: `bleached` (`دکلره شده یا رنگ روشن (آسیب‌دیده)`), `natural` (`موی کاملاً طبیعی و نچرال`), `color-only` (`رنگ تیره بدون دکلره`), `henna-black` (`رنگ مشکی پرکلاغی یا حنا`).
    4. `قد حدودی موها *` (`#model-hair-length`) | `<select>` | ۴ گزینه: `short` (`کوتاه تا روی شانه`), `medium` (`متوسط تا بند لباس زیر`), `long` (`بلند تا گودی کمر`), `very-long` (`بسیار بلند (زیر باسن)`).
    5. ۳ ناحیه Drag-and-Drop آپلود عکس مو (`#upload-box-1` / `#upload-input-1` `عکس روبه‌رو مو`، `#upload-box-2` / `#upload-input-2` `عکس از نوک ساقه`، `#upload-box-3` / `#upload-input-3` `عکس از پشت سر`) | `type="file"`, `accept="image/*"` | الزامی بودن هر سه تصویر در ارسال JS، همراه با پیش‌نمایش تصویر با `URL.createObjectURL` و دکمه حذف `.remove-upload-btn`.
    6. دکمه ارسال `#submit-model-btn`: `ارسال مشخصات و عکس مو جهت بررسی استاد سوگند`.
  - **فرم استخدام و ارسال رزومه (`#career-application-form` `novalidate`):**
    1. `نام و نام خانوادگی *` (`#career-name-input`) | `type="text"` | `required` | placeholder: `"مثلاً: نگار عباسی"`.
    2. `شماره تماس (موبایل) *` (`#career-phone-input`) | `type="tel"` | `required`, طول `>= 10` | placeholder: `"09123456789"`.
    3. `انتخاب سمت شغلی مورد نظر *` (`#career-role-select`) | `<select>` | ۵ گزینه: `master` (`مستر آرتیست احیا و کراتین مو`), `assistant` (`دستیار و پشتیبان لاین کراتین`), `colorist` (`متخصص رنگ و لایت‌های ژورنالی`), `reception` (`مسئول پذیرش و منشی VIP سالن`), `admin` (`مدیریت داخلی و امور هماهنگی`).
    4. `سابقه کار مفید (سال) *` (`#career-exp-select`) | `<select>` | ۴ گزینه: `under-1` (`کمتر از ۱ سال`), `1-3` (`۱ الی ۳ سال`), `3-5` (`۳ الی ۵ سال`), `above-5` (`بیش از ۵ سال`).
    5. `پیج کاری اینستاگرام یا لینک نمونه‌کارها` (`#career-instagram-input`) | `type="text"` | اختیاری | placeholder: `"@instagram_id"`.
    6. `آشنایی با دستگاه‌ها و تکنیک‌ها` (`#career-skills-input`) | `type="text"` | اختیاری | placeholder: `"مثلاً: ماکرومیست، مایکرومیست اوزون، فوتون‌تراپی"`.
    7. `رزومه کاری PDF / پورتفولیو نمونه‌کارها *` (`#resume-upload-box` / `#resume-upload-input`) | `type="file"`, `accept=".pdf,image/*,.doc,.docx"` | حداکثر حجم ذکرشده ۱۰ مگابایت، الزامی در اعتبارسنجی JS همراه با نمایش نام فایل `#resume-file-name` و دکمه `.remove-resume-btn`.
    8. دکمه ارسال `#submit-career-btn`: `ارسال فرم استخدام و رزومه کاری`.

### ۳.۲۳ کاتالوگ دوره‌های آموزشی آکادمی — `/courses.html`
- **مسیر URL و فایل منبع:** `/courses.html` — `frontend/courses.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان با فعال بودن لینک `آکادمی` + کشوی ناوبری موبایل.
  2. **مسیر راهنما (`Breadcrumb`):** `صفحه اصلی / آکادمی و دوره‌های آموزشی`.
  3. **بنر تمام‌عرض هرو آکادمی (`Full-Width Hero Banner`):**
     - پس‌زمینه تصویر محوشده همراه با بج `آکادمی بین‌المللی سوگند — تحت نظارت QAL انگلستان و سازمان فنی و حرفه‌ای`، تیتر `H1`: `کاتالوگ جامع دوره‌های تخصصی احیا، تریکولوژی و رنگ مو`.
     - ۳ آمار کلیدی درون هرو: `+۱,۴۵۰ هنرجوی فارغ‌التحصیل`، `۱۰۰٪ پشتیبانی نامحدود مربی` و `QAL مدرک بین‌المللی انگلستان`.
  4. **نوار فیلتر دسته‌بندی دوره‌ها (`Category Filter Pills`):** ۴ دکمه `.course-filter-btn` با تابع `filterCourses(category, this)`:
     - `همه دوره‌ها (۶)` (`all` — فعال)
     - `مسترکلاس‌های حضوری VIP (۳)` (`vip`)
     - `دوره‌های ویدیویی آفلاین LMS (۲)` (`lms`)
     - `ورکشاپ‌های ۱ روزه آپدیت (۱)` (`workshop`)
  5. **شبکه ۶ کارت دوره (`12-Column Course Grid` — ۳ ستون در دسکتاپ):**
     1. `مسترکلاس جامع صفر تا صد صافی، احیا و تریکولوژی` — بج `حضوری VIP`، مدرس `استاد سوگند احمدی`، مدت `۳ روز کامل (۳۰ ساعت عملی)`، مدرک `QAL انگلیس + فنی‌حرفه‌ای`، تگ‌ها (`تکنیک شاین شیشه‌ای`، `متریال‌شناسی بدون بو`، `مدل زنده اختصاصی`)، `۱۴,۸۰۰,۰۰۰ تومان` (`پرداخت در ۴ قسط بدون کارمزد`)، دکمه `رزرو صندلی و ثبت‌نام ورکشاپ` به `workshop-booking.html`.
     2. `دوره جامع ویدیویی فرمولاسیون شیمیایی و متریال‌شناسی` — بج `آنلاین آفلاین (LMS)`، مدرس `دکتر بهناز صبوری`، مدت `۲۴ اپیزود Full HD (دسترسی دائمی)`، `گواهینامه دیجیتال آکادمی سوگند`، تگ‌ها (`شناخت پیوندها`، `تست الاستیسیته`، `جزوه فرمولاسیون PDF`)، `۳,۸۵۰,۰۰۰ تومان` (`دسترسی فوری پس از خرید`)، دکمه `مشاهده سرفصل‌ها و پلیر آنلاین` به `academy-player.html`.
     3. `مسترکلاس تکنیک‌های روز رنگ و لایت روسی و بالیاژ ایرتاچ` — بج `حضوری VIP`، مدرس `مستر مونا کاظمی`، مدت `۲ روز عملی روی مدل زنده (۱۶ ساعت)`، `سرتیفیکیت معتبر آکادمی سوگند`، تگ‌ها (`تکنیک AirTouch`، `پوشش ۱۰۰٪ سفیدی`، `کاسه ترکیب متریال`)، `۱۱,۵۰۰,۰۰۰ تومان` (`امکان پرداخت اقساطی`)، دکمه به `workshop-booking.html`.
     4. `دوره تخصصی درمان اسکالپ، اوزون‌تراپی و درمان ریزش مو` — بج `آنلاین با وبینار`، مدرس `استاد پریا طاهری`، مدت `۱۶ جلسه ویدیویی + ۲ وبینار رفع اشکال`، `مدرک سرتیفیکیت بین‌المللی`، تگ‌ها (`دستگاه میکرومیست`، `درمان شوره و چربی`، `تجویز هوم‌کر`)، `۴,۲۰۰,۰۰۰ تومان` (`پشتیبانی ۶ ماهه تلگرامی`)، دکمه به `academy-player.html`.
     5. `ورکشاپ آپدیت تکنیک‌های اتوکشی نانو و سرعت‌بخشی` — بج `ورکشاپ ۱ روزه فشرده`، مدرس `استاد سوگند احمدی`، مدت `۱ روز کامل (۸ ساعت متمرکز)`، `تاییدیه آپدیت مهارت سالن`، تگ‌ها (`کشش زاویه‌ای`، `کاهش زمان اتوکشی`، `بدون آسیب`)، `۴,۸۰۰,۰۰۰ تومان` (`ویژه همکاران و آرایشگران شاغل`)، دکمه به `workshop-booking.html`.
     6. `دوره جامع اکستنشن موی طبیعی با کراتین لیزری و بافت` — بج `حضوری خصوصی`، مدرس `مستر شیوا رضایی`، مدت `۲ روز (۱۵ ساعت عملی با کیت ابزار)`، `مدرک QAL انگلستان`، تگ‌ها (`دستگاه لیزری نانو`، `نصب موی طبیعی ۱۰۰٪`، `ریمو بدون آسیب`)، `۹,۹۰۰,۰۰۰ تومان` (`همراه با اهدای کیت کامل دستگاه`)، دکمه به `workshop-booking.html`.
  6. **بنر سامانه استعلام مدرک و آزمون (`Quick Certificate Verification Banner`):** آیکون `workspace_premium`، توضیح بررسی اصالت مدرک `QAL` و دکمه `ورود به سامانه استعلام و آزمون` به `academy-exam.html`.
  7. **فوتر و نوار موبایل:** **فوتر نسخه B** (شعبه فرشته، ساعت `۱۰:۰۰ الی ۲۰:۰۰`، `021 - 22 01 85 40`) + `#mobileBottomNav` (آیتم `آکادمی` فعال).
- **کنترل‌های تعاملی و باگ پیاده‌سازی:** تابع `filterCourses(category, btnElement)` تنها ظاهر دکمه‌های پیل را تغییر می‌دهد و هیچ دسته‌بندی یا مخفی‌سازی روی ۶ کارت دوره اعمال نمی‌کند (کارت‌ها فاقد ویژگی `data-category` هستند).

### ۳.۲۴ سامانه آموزش مجازی و پلیر تخصصی LMS — `/academy-player.html`
- **مسیر URL و فایل منبع:** `/academy-player.html` — `frontend/academy-player.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **استایل و هدر:** انیمیشن CSS `@keyframes spotDrmFloat` برای واترمارک متحرک `.spotplayer-drm-watermark`، هدر چسبان با فعال بودن `آکادمی` و کشوی ناوبری موبایل.
  2. **کارت بالای دوره و پیشرفت (`Top Course Header & Progress Bar Card`):**
     - مسیر راهنما: `خانه / آکادمی گلس دریم / پخش آنلاین مسترکلاس تخصصی`.
     - بج `🎓 مسترکلاس جامع و بین‌المللی نانوریباندینگ و فیلرتراپی مو ۱۴۰۳` و تیتر `H1` پویا `#mainLessonTitle` (پیش‌فرض: `جلسه ۴: تکنیک تزریق نانوذرات پروتئین و کالیبراسیون حرارتی اتوکشی`).
     - نوار پیشرفت دوره (`#courseProgressText` برابر `۴۸٪`, `#courseProgressBar`) و دکمه‌های ناوبری `#prevLessonBtn` (`جلسه قبلی`) و `#nextLessonBtn` (`جلسه بعدی` / در جلسه ۵: `شرکت در آزمون مدرک`).
  3. **چیدمان ۱۲ ستونی LMS:**
     - **ستون راست (`lg:col-span-8` — پلیر ویدیویی + ۳ تب تعاملی):**
       - **کانتینر ویدیوپلیر شبیه‌سازی‌شده (`#videoContainer`):** تصویر پوستر `#videoPoster`، واترمارک متحرک DRM (`#drmWatermark`: `USER: SARA-9842 | SPOTPLAYER DRM`)، بج پخش زنده `#playingBadge`، دکمه پخش مرکزی `#centerPlayBtn`، تایم‌لاین تعاملی `#videoTimelineContainer` با `#videoProgressFill`/`#videoSeekbar`/`#videoSeekbarThumb`، کنترل پخش/توقف `#playerPlayPauseBtn`، کنترل صدا و اسلایدر `#volumeSlider`، تایمر `#videoTimerText` (`۰۴:۱۲ / ۲۴:۲۰`)، دکمه تغییر سرعت `#playbackSpeedBtn` (`1x` ← `1.25x` ← `1.5x` ← `2x`)، بج `HD 1080p` و دکمه تمام‌صفحه `#playerFullscreenBtn`.
       - **کارت ۳ زبانه زیر پلیر (`switchCourseTab`):**
         - **تب ۱ — `جزوه و یادداشت‌های جلسه` (`#tab-btn-notes` / `#tab-content-notes`، پیش‌فرض فعال):** ستون نکات کلیدی `#lessonNotesTitle` و `#lessonNotesList` + کارت دانلود `جزوه PDF فرمولاسیون و جدول دما` (`۲.۴ مگابایت`, `downloadLessonPDF()`)؛ و در ستون مقابل باکس ثبت یادداشت زمان‌دار (`#currentNoteTimestamp`, `#studentNoteInput`, دکمه `ذخیره یادداشت در پرونده آموزشی`, و لیست یادداشت‌ها `#savedNotesContainer`).
         - **تب ۲ — `پرسش و پاسخ با استاد` (`#tab-btn-qa` با شمارنده `#qaTabCounter` روی `(۱۴)` / `#tab-content-qa`):** فرم طرح پرسش (`#askQuestionInput`, دکمه `ارسال سوال برای استاد`) و لیست `#qaThreadList` شامل ۳ پرسش و پاسخ پیش‌فرض (`فاطمه موسوی`، `زهرا حسینی`، `سمیرا نادری` با پاسخ تاییدشده استاد سوگند احمدی).
         - **تب ۳ — `ارسال تمرین عملی روی مدل` (`#tab-btn-assignment` / `#tab-content-assignment`):** بنر الزام تایید تمرین عملی برای آزمون QAL، باکس وضعیت تمرین قبلی `#assignmentStatusBox` (`وضعیت تمرین جلسه ۳: تایید شده توسط استاد سوگند (نمره عملی: ۹۵ از ۱۰۰)` با بج `عالی`) و فرم `#assignmentForm`.
     - **ستون چپ چسبان (`aside.lg:col-span-4 sticky top-24` — سرفصل‌ها و آزمون):**
       - عنوان `سرفصل‌های دوره (۵ جلسه تخصصی)` (`۲:۳۰ ساعت ویدیو`)، اسکرول داخلی `max-h-[82vh]`.
       - آکاردئون ۱ (`فصل ۱: تریکولوژی و شناخت کورتکس` — `#ch1-content`): `#lessonItem-1` (`۱۸:۴۰`), `#lessonItem-2` (`۲۲:۱۵`), `#lessonItem-3` (`۳۰:۰۰`).
       - آکاردئون ۲ (`فصل ۲: کار با متریال و اتوکشی` — `#ch2-content`): `#lessonItem-4` (`۲۴:۲۰` — فعال پیش‌فرض), `#lessonItem-5` (`۲۵:۱۰` — آیکون قفل).
       - دکمه پایین سایدبار: `شرکت در آزمون صدور مدرک بین‌المللی QAL` به `academy-exam.html`.
  4. **توست (`#toastNotification`)، فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav` (آیتم `آکادمی` فعال).
- **فرم‌ها و ورودی‌ها (تب‌های یادداشت، پرسش و تمرین `#assignmentForm`):**
  1. یادداشت شخصی: `#studentNoteInput` (`textarea`, placeholder: `"نکته مهم استاد در این ثانیه از ویدیو را یادداشت کنید..."`) — ثبت با `saveStudentNote()`.
  2. پرسش از استاد: `#askQuestionInput` (`textarea`, placeholder: `"سوال خود را با ذکر دقیق جزئیات جنس مو و نوع مواد مطرح فرمایید..."`) — ثبت با `submitInstructorQuestion()` و افزایش `#qaTabCounter`.
  3. فرم تمرین عملی (`#assignmentForm` `novalidate`):
     - `۱. عکس قبل از کار *` (`#assign-dropzone-before` / `#assign-input-before`) | `type="file"`, `accept="image/*"` | الزامی در JS همراه پیش‌نمایش `#assign-preview-before` و دکمه `.remove-assign-btn`.
     - `۲. عکس بعد از اتوکشی و شستشو *` (`#assign-dropzone-after` / `#assign-input-after`) | `type="file"`, `accept="image/*"` | الزامی در JS.
     - `ترکیب و گرم مواد مصرفی هنرجو *` (`#assignmentFormulaInput`) | `type="text"` | `required`, پیش‌فرض `"۶۰ گرم نانوپروتئین + ۱۰ گرم پلکس شماره ۱"`.
     - `دمای اتوکشی و تعداد کشش *` (`#assignmentTempInput`) | `type="text"` | `required`, پیش‌فرض `"۲۰۰ درجه سانتی‌گراد - ۱۲ بار کشش"`.
     - دکمه ارسال `#submitAssignmentBtn`: تغییر `#assignmentStatusBox` به `در صف داوری`.
- **باگ‌های تعاملی پلیر ویدیو:**
  - تابع `downloadLessonPDF()` در عمل فایل متنی (`type: 'text/plain'`) را با پسوند `.pdf` دانلود می‌کند.
  - بین HTML و اسکریپت پلیر چند ناهماهنگی ID/نام وجود دارد: HTML از `oninput="seekVideoSlider(this.value)"` استفاده می‌کند که چنین تابعی تعریف نشده (`seekVideo` تعریف شده ولی متصل نیست)، نوار پیشرفت ویدیو `#videoProgressFill` است اما `updatePlayerUI()` دنبال `#videoProgressBar` می‌گردد، و دکمه پخش در `togglePlayPause()` دنبال `#centerPlayIcon` و `#controlPlayIcon` می‌گردد در حالی که در HTML شناسه `#centerPlaySvg` و `#playerPlayPauseIcon` قرار دارد. با این حال شورتکات‌های کیبورد (`Space`، `ArrowRight` +۱۰ث، `ArrowLeft` -۱۰ث، `M`، `F`)، تغییر درس‌ها (`1` تا `5`) و ثبت یادداشت/سوال/تمرین کار می‌کنند.

### ۳.۲۵ رزرو صندلی ورکشاپ حضوری VIP — `/workshop-booking.html`
- **مسیر URL و فایل منبع:** `/workshop-booking.html` — `frontend/workshop-booking.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان با فعال بودن `آکادمی` + کشوی ناوبری موبایل.
  2. **کارت هرو و تایمر معکوس (`Top Hero Section & Countdown Card`):**
     - بج `ثبت‌نام دوره جامع خرداد ۱۴۰۴ • ظرفیت محدود صندلی‌های VIP`، تیتر `H1`: `ورکشاپ تخصصی نانوریباندینگ و فیلرتراپی مو ۲۰۲۵ 🎓`.
     - تایمر معکوس زنده (`initCountdown`): ۴ باکس `#countdown-days` (`۰۲`), `#countdown-hours` (`۱۴`), `#countdown-mins` (`۳۵`), `#countdown-secs` (`۴۸`).
  3. **چیدمان ۱۲ ستونی نقشه صندلی و ثبت‌نام:**
     - **ستون راست (`lg:col-span-5` — نقشه صندلی + سرفصل‌ها):**
       - کارت `#seat-picker-section` (`نقشه صندلی‌های ورکشاپ` با بج `#available-seats-badge`: `فقط ۵ صندلی خالی`):
         - ردیف اول VIP (`۳,۹۵۰,۰۰۰ تومان`): ۴ دکمه `A1` (`آزاد`), `A2` (`انتخاب شما` — فعال پیش‌فرض), `A3` (`آزاد`) و `A4` (`disabled` — `رزرو شده`).
         - ردیف دوم عمومی (`۳,۶۵۰,۰۰۰ تومان`): ۴ دکمه `B1` (`آزاد`), `B2` (`آزاد`), `B3` (`disabled` — `رزرو شده`) و `B4` (`آزاد`).
         - کارت خلاصه صندلی انتخابی (`#selected-seat-card`): عنوان `#selected-seat-name`، توضیح `#selected-seat-subtitle` و مبلغ `#selected-seat-price`.
       - کارت `سرفصل‌های آموزشی دوره:` (۴ سرفصل تیک‌دار از تریکولوژی تا کالیبراسیون حرارت اتو).
     - **ستون چپ (`lg:col-span-7` — `#registration-form`):** هدر کارت (`مرحله نهایی پیش از درگاه`)، نوار هشدار مخفی `#form-alert` و فرم `#workshopForm`.
  4. **فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav` (باگ کلاس فعال هم‌زمان روی `فروشگاه`, `رزرو نوبت` و `آکادمی` در HTML خام پیش از اجرای `main.js`).
- **فرم و ورودی‌ها (`#workshopForm` `novalidate`):**
  1. `نام و نام خانوادگی هنرجو: *` (`#student-name`) | `type="text"` | `required`, بررسی طول `>= 3` در JS | placeholder: `"مثلاً: مریم احمدی"`.
  2. `شماره موبایل جهت فعال‌سازی لایسنس: *` (`#student-phone`) | `type="tel"` (`dir="ltr"`) | `required`, تبدیل اعداد فارسی/عربی و Regex `/^09\d{9}$/` | placeholder: `"09123456789"`.
  3. `کد ملی (جهت صدور سرتیفیکیت رسمی): *` (`#student-national-id`) | `type="text"` (`dir="ltr"`, `maxlength="10"`) | `required`, Regex `/^\d{10}$/` | placeholder: `"0012345678"`.
  4. `نام لاتین (مطابق پاسپورت برای مدرک CPD):` (`#student-latin-name`) | `type="text"` (`dir="ltr"`) | اختیاری | placeholder: `"Maryam Ahmadi"`.
  5. انتخاب نوع پرداخت (`name="payment_type"`, ۲ کارت رادیویی در `#payment-radio-group`):
     - `full` (`#payment-type-full` / `#payment-card-full` — فعال پیش‌فرض): `پرداخت نقدی با تخفیف کامل` (بج `تخفیف ۴۰۰ ت`، کسر `400,000` تومان از قیمت صندلی).
     - `deposit` (`#payment-type-deposit` / `#payment-card-deposit`): `پرداخت بیعانه ثبت‌نام` (`1,000,000` تومان پیش‌پرداخت و محاسبه خودکار مانده در سالن).
  6. باکس خلاصه صورت‌حساب (`#payment-status-badge`، `#pricing-breakdown-text`، `#payable-amount`)، دکمه ارسال `#submit-btn` (`ورود به درگاه امن بانکی و رزرو صندلی`) و نشان‌های اعتماد شاپرک/صدور فاکتور آنی.
- **کنترل‌های تعاملی:** تغییر صندلی یا نحوه پرداخت کل مبالغ خلاصه را زنده به‌روز می‌کند؛ پس از تایید اعتبارسنجی، رکورد `bookingRecord` در `localStorage` و `sessionStorage` با کلید `'sogand_workshop_booking'` (و همچنین `latest_order_amount` و `latest_order_type = 'workshop'`) ذخیره شده و کاربر بعد از `1200ms` به `payment-callback.html` هدایت می‌شود.

### ۳.۲۶ آزمون آنلاین نهایی و پیش‌نمایش مدرک CPD — `/academy-exam.html`
- **مسیر URL و فایل منبع:** `/academy-exam.html` — `frontend/academy-exam.html`
- **بخش‌های بصری (بالا به پایین):**
  1. **هدر و ناوبری:** هدر چسبان با فعال بودن `آکادمی` + کشوی ناوبری موبایل.
  2. **کارت وضعیت و تایمر آزمون (`Top Exam Progress / Timer Bar Card`):**
     - بج `🏅 سامانه آزمون تئوری و تکنیکال صدور مدرک بین‌المللی CPD انگلستان`، تیتر `H1`: `آزمون جامع ارزیابی صلاحیت مستری نانوریباندینگ و پلکس‌تراپی`.
     - تایمر معکوس مشکی `#quizTimer` (شروع از `۱۸:۴۵`) و شمارنده پیشرفت (`#examQuestionBadge`: `سوال ۱۲ از ۲۰`، `#examProgressPct`: `(۶۰٪ تکمیل)`).
  3. **چیدمان ۱۲ ستونی آزمون:**
     - **ستون راست (`lg:col-span-8` — سوال فعال و گزینه‌ها):**
       - هدر سوال: شماره `#questionNumBadge` (`۱۲`)، دسته‌بندی `#questionCategoryTitle` و دکمه صوتی `#playAudioBtn` (`شنیدن فایل صوتی سوال`).
       - متن سوال `#questionText`، شبکه ۴ گزینه‌ای رادیویی `#optionsGrid` (داینامیک از آرایه ۲۰ سوالی `EXAM_QUESTIONS`؛ سوالات ۱ تا ۱۱ به صورت پیش‌فرض پاسخ‌داده‌شده در `userAnswers` هستند).
       - یادداشت فنی دانشجو `#studentTechnicalNotes` (`textarea` اختیاری، ذخیره به ازای هر سوال در `userNotes[q.id]`).
       - دکمه‌های ناوبری `#prevQuestionBtn` (`سوال قبلی (۱۱)`) و `#nextQuestionBtn` (`ثبت و سوال بعدی (۱۳)` / در سوال ۲۰: `ثبت پاسخ و بازبینی نهایی`).
     - **ستون چپ چسبان (`aside.lg:col-span-4 sticky top-24` — نقشه سوالات و پیش‌نمایش مدرک):**
       - کارت `نقشه سوالات آزمون:` شامل شمارنده `#answeredCountBadge` (`۱۱ پاسخ داده شده`) و گرید ۲۰ دکمه‌ای `#questionMapGrid` (`jumpToQuestion(0..19)`).
       - کارت پیش‌نمایش مدرک (`#certContainer`): وضعیت `#certStatusBadge` (`در انتظار اتمام آزمون`)، فیلد `#latinNameInput`، کارت پیش‌نمایش `#certWidgetCard` (`CERTIFICATE OF COMPLETION`، `#certStudentName` با مقدار `SARA AFSHAR`، و استمپ مخفی `#certVerificationStamp` شامل نمره `#certGradeText` و کد `CPD-UK-VERIFIED: #SOG-2024-8849`)، و دکمه `#finalSubmitBtn` (`ارسال نهایی و پایان آزمون`).
  4. **توست داینامیک (`#examToast`)، فوتر و نوار موبایل:** فوتر سراسری (نسخه A — زعفرانیه) + `#mobileBottomNav` (آیتم `آکادمی` فعال).
- **فرم‌ها، ورودی‌ها و کنترل‌های تعاملی:**
  - `#optionsGrid input[name="exam_question_<id>"]` | `type="radio"` | ذخیره آنی در `userAnswers[q.id]` و نمایش `#examToast`.
  - `#studentTechnicalNotes` | `textarea` | اختیاری | placeholder: `"دلایل علمی انتخاب خود را بنویسید..."`.
  - `#latinNameInput` | `type="text"` | پیش‌فرض `"SARA AFSHAR"`, placeholder: `"SARA AFSHAR"` | تبدیل آنی به حروف بزرگ روی `#certStudentName`.
  - `#playAudioBtn`: تولید بوق سینوسی `587.33 Hz` به مدت `0.8` ثانیه با Web Audio API و نمایش عنوان صوت در توست.
  - `#finalSubmitBtn` (`submitExam()`): در صورت پاسخ کمتر از ۱۵ سوال تایید `confirm(...)` می‌گیرد؛ تایمر را متوقف کرده و نمره را با فرمول `Math.max(85, Math.round((correctCount / 20) * 100))` محاسبه می‌کند (تضمین نمره قبولی حداقل ۸۵٪) و استمپ مدرک را نمایش می‌دهد؛ دکمه تبدیل به `مدرک بین‌المللی صادر گردید (دانلود PDF)` می‌شود (بدون عملیات دانلود واقعی روی کلیک پس از صدور).


---

## ۴. بررسی عمیق پنل مدیریت و عملیات (Admin & Operations Panel Deep-Dive)

بخش پنل مدیریت شامل **۱۶ صفحه** است که با احتساب صفحه احراز هویت پرسنل (`admin-login.html`)، کلیه ۱۵ صفحه عملیاتی دیگر از سایدبار مشترک مدیریتی (`<aside>` چسبان سمت راست با ۱۴ لینک تک‌سطحی شرح‌داده‌شده در بخش ۲.۴) استفاده می‌کنند. تفاوت هویت پروفایل سایدبار در سورس صفحات مختلف قابل مشاهده است؛ به‌طوری که در ۱۱ صفحه پروفایل روی `سارا افشار / مدیر داخلی سالن` و در ۴ صفحه (`admin-services.html`، `admin-orders.html`، `admin-cms.html` و `admin-roles.html`) روی `سوگند احمدی / مالک سالن (Super Admin)` تنظیم شده است.

### ۴.۱ صفحه ورود پرسنل و مدیریت سالن (`admin-login.html`)

- **آدرس مسیر و فایل منبع:** `/admin-login.html` ← [admin-login.html](file:///D:/Project%20File/Sogand%20Salon/frontend/admin-login.html)
- **ساختار کلی و متادیتا:** دارای متاتگ `noindex, nofollow` برای جلوگیری از ایندکس شدن پرتال داخلی، پس‌زمینه مجهز به حباب‌های نورانی (Ambient Lighting Blobs) و فاقد سایدبار مشترک یا فوتر عمومی سایت.
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (`<nav>` با ارتفاع `64px`):** شامل عنوان دوزبانه `پرتال مدیریت سالن و آکادمی سوگند` / `Gloss Dream Internal Enterprise Portal` در یک سو و لینک بازگشت `← بازگشت به وب‌سایت عمومی` به مقصد `index.html` در سوی دیگر.
  2. **کارت مرکزی احراز هویت (`max-w-md`):**
     - هدر کارت شامل آیکون `admin_panel_settings` و عنوان اصلی `<h1>` با متن `ورود پرسنل و مدیریت سالن`.
     - **انتخاب‌گر سریع نقش (Role Pills با کلاس `.role-pill`):** سه دکمه/تب انتخاب نقش که به‌صورت پیش‌فرض `#role-reception` فعال است و کلیک روی هرکدام مقدار `#admin-username` را تغییر می‌دهد:
       1. `#role-reception`: متن `پذیرش و صندوق` ← تنظیم `#admin-username` به `reception.saadati`
       2. `#role-owner`: متن `مدیریت ارشد` ← تنظیم `#admin-username` به `director.sogand`
       3. `#role-stylist`: متن `مستر تخصصی` ← تنظیم `#admin-username` به `master.hosseini`
     - **فرم ورود (`#admin-login-form`):** با رویداد `onsubmit="event.preventDefault(); window.location.href='admin-reception.html';"` (هدایت مستقیم کلاینت‌ساید بدون اتصال به API سرور).
     - **سوئیچر دسترسی سریع دمو (Quick Demo Switcher):** شامل ۳ لینک مستقیم تست برای ورود به محیط‌های مختلف پنل:
       - `پذیرش (خانم سعادتی)` ← `admin-reception.html`
       - `تقویم و نوبت‌ها` ← `admin-calendar.html`
       - `صندوق POS` ← `pos-cashier.html`
  3. **ردیف امنیت فوتر کارت:** نمایش اطلاعات فنی شبیه‌سازی‌شده شامل `IP: 192.168.1.104 • Node: SOGAND-SRV-01 • TLS 1.3`.
- **فرم‌ها و فیلدهای ورودی (`#admin-login-form`):**
  1. **شناسه کاربری (`#admin-username`):** برچسب `شناسه کاربری یا کد پرسنلی` | نوع `text` | جهت `dir="ltr"` | اجباری (`required`) | مقدار پیش‌فرض `value="reception.saadati"` | `placeholder="reception.saadati"`
  2. **گذرواژه (`#admin-password`):** برچسب `گذرواژه امن` به همراه لینک `فراموشی رمز؟` (`#`) | نوع `password` | جهت `dir="ltr"` | اجباری (`required`) | مقدار پیش‌فرض `value="••••••••••••"`
  3. **کد تایید دو مرحله‌ای (`#admin-2fa`):** برچسب `کد اعتبارسنجی دو مرحله‌ای (2FA OTP)` به همراه نشان `Google Authenticator` | نوع `text` | جهت `dir="ltr"` | محدودیت `maxlength="7"` | مقدار پیش‌فرض `value="491 820"` | `placeholder="000 000"`
  4. **ماندگاری نشست (`#remember-me`):** برچسب `به مدت ۳۰ روز در این مرورگر وارد بمان` | نوع `checkbox` | وضعیت پیش‌فرض `checked`
  5. **دکمه ارسال (Submit):** متن `ورود امن به پنل مدیریت سالن` همراه با آیکون `login` (بدون دکمه لغو).
- **کنترل‌های تعاملی و وضعیت‌ها:** جابجایی بین `.role-pill` مقدار فیلد نام کاربری را به شکل زنده جایگزین می‌کند؛ کل فرم دارای مقادیر آماده ورود دمو است تا کاربر تنها با یک کلیک وارد `admin-reception.html` شود. لینک `فراموشی رمز؟` دارای `href="#"` است.

---

### ۴.۲ داشبورد میز پذیرش و مدیریت روزانه (`admin-reception.html`)

- **آدرس مسیر و فایل منبع:** `/admin-reception.html` ← [admin-reception.html](file:///D:/Project%20File/Sogand%20Salon/frontend/admin-reception.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سارا افشار / مدیر داخلی سالن`).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار عملیات بالایی (Top Action Bar):**
     - نشان وضعیت: `پایش زنده و هوشمند شعبه فرشته • سالن و آکادمی VIP`
     - عنوان اصلی `<h1>`: `سلام سارا عزیز ✨`
     - زیرعنوان وضعیتی: `کلیه ۸ یونیت بیوتی فعال بوده و ۲ کارگاه حضوری در جریان است`
     - سه دکمه فراخوان مودال:
       - `#openExpenseModalBtn`: `ثبت هزینه متریال`
       - `#openCertificateModalBtn`: `صدور مدرک هنرجو`
       - `#openReceptionBookingModalBtn`: `ثبت نوبت تلفنی / حضوری`
  2. **شبکه ۴ کارت شاخص کلیدی (KPI Cards):**
     - کارت ۱: `درآمد خالص امروز سالن` — مقدار `#kpiDailyRevenue` (`۲۸,۴۵۰,۰۰۰` تومان با برچسب `#kpiRevenueLabel`) و نشان `۱۸٪+ رشد`
     - کارت ۲: `نوبت‌های تکمیل شده امروز` — مقدار `#kpiAppointmentsCount` (`۲۴` / `نوبت (۴ سانس مانده)`) و نشان `۸۵٪ پر`
     - کارت ۳: `مصرف مواد نانوکراتین` — مقدار `۱,۳۴۰ گرم (توزین دقیق)` و نشان `موجودی امن`
     - کارت ۴: `امتیاز تجربه مشتریان` — مقدار `۴.۹۸ از ۵.۰ (۱۸ نظر)` و نشان `۱۰۰٪ رضایت`
  3. **کارت نمودار تحلیلی درآمد (`#chartWrapper` / `#revenueChartSvg`):**
     - دارای کنترل بازه زمانی سه‌حالته (`switchTimeframe(...)`): `امروز` (`day`)، `هفته` (`week`) و `ماه` (`month`). تغییر بازه، علاوه بر نمودار، مقدار `#kpiDailyRevenue` را به ترتیب بین `۲۸,۴۵۰,۰۰۰` (روز)، `۱۹۲,۸۰۰,۰۰۰` (هفته) و `۷۸۰,۴۰۰,۰۰۰` (ماه) و متن `#kpiRevenueLabel` را تغییر می‌دهد.
     - نمودار برداری SVG (`viewBox="0 0 800 240"`) مقایسه‌گر دو منحنی Bezier: منحنی اول `درآمد خدمات احیا و سالن` (`#d23284`) و منحنی دوم `شهریه آکادمی و ورکشاپ` (`#3b82f6`).
     - دارای راهنمای شناور و خط عمودی تعاملی روی هاور (`#chartTooltip` و `#hoverGuideLine`).
  4. **بخش جدول نوبت‌های جاری شیفت (`نوبت‌های جاری شیفت امروز سالن`):**
     - لینک هدر جدول: `مشاهده در تقویم کامل` ← `admin-calendar.html`
     - بدنه جدول با شناسه `#receptionAppointmentsTableBody`.
- **جدول نوبت‌های جاری (`#receptionAppointmentsTableBody`):**
  - **ستون‌ها (۷ ستون):** ۱. `ساعت سانس` | ۲. `نام کلاینت` | ۳. `خدمت درخواستی` | ۴. `مستر آرتیست` | ۵. `مبلغ فاکتور` | ۶. `وضعیت پرداخت` | ۷. `عملیات`
  - **ردیف‌های اولیه ثبت‌شده:**
    - ردیف ۱: `۱۰:۰۰ - ۱۳:۰۰` | `سحر رادمنش` | `نگار رادفر` | `۲,۴۰۰,۰۰۰ ت` | لینک‌های `پرونده` (`client-profile.html?client=sahar`) و `فاکتور`/`تسویه نهایی` (`pos-cashier.html`)
    - ردیف ۲: `۱۳:۳۰ - ۱۵:۳۰` | `دکتر بهناز صبوری` | `مهسا تهرانی` | `۱,۸۵۰,۰۰۰ ت` | لینک‌های `پرونده` (`client-profile.html?client=behnaz`) و `فاکتور`/`تسویه نهایی` (`pos-cashier.html`)
    - ردیف ۳: `۱۶:۰۰ - ۲۰:۰۰` | `مونا حسینی (عروس VIP)` | `آیدا مقدم` | `۱۲,۸۰۰,۰۰۰ ت` | لینک‌های `پرونده` (`client-profile.html?client=mona`) و `فاکتور`/`تسویه نهایی` (`pos-cashier.html`)
  - بدون کنترل فیلتر، جستجو یا صفحه‌بندی در این جدول.
- **مودال‌ها و فرم‌های ورودی (۳ مودال + اعلان `#receptionToast`):**
  1. **مودال ثبت نوبت تلفنی/حضوری (`#receptionBookingModal` / فرم `#receptionBookingForm`):**
     - `#receptionClientName`: نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="پروانه صادقی"` | `placeholder="مثلاً پروانه صادقی"`
     - `#receptionClientPhone`: نوع `text` | جهت `dir="ltr"` | اجباری (`required`) | مقدار پیش‌فرض `value="۰۹۱۲۳۴۵۶۷۸۹"` | `placeholder="۰۹۱۲۳۴۵۶۷۸۹"`
     - `#receptionServiceLine`: نوع `select` با ۴ گزینه (`نانوریباندینگ و فیلرتراپی مو`، `بوتاکس سرد کلاژن و اسپا`، `رنگ و لایت بالیاژ ژورنالی`، `پکیج کامل خدمات VIP عروس`)
     - `#receptionArtist`: نوع `select` با ۴ گزینه (`نگار رادفر`، `مهسا تهرانی`، `آیدا مقدم`، `سحر نوری`)
     - `#receptionTimeSlot`: نوع `select` با ۳ گزینه (`۱۱:۳۰ - ۱۳:۳۰`، `۱۴:۰۰ - ۱۷:۰۰`، `۱۷:۳۰ - ۲۰:۳۰`)
     - `#receptionPrice`: نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="۲,۶۰۰,۰۰۰"`
     - باکس اطلاع‌رسانی ثابت بیعانه: `۵۰۰,۰۰۰ تومان (ثبت کارتخوان)`
     - دکمه‌ها: انصراف `#cancelReceptionBookingBtn` | ثبت `#submitReceptionBookingBtn` (ردیف جدید را به ابتدای `#receptionAppointmentsTableBody` اضافه می‌کند، `#kpiAppointmentsCount` را یک واحد افزایش می‌دهد و `#receptionToast` را نمایش می‌دهد).
  2. **مودال صدور مدرک هنرجو (`#issueCertificateModal` / فرم `#certificateForm`):**
     - `#certStudentNameFa`: نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="رها فرهمند"` (همگام‌سازی زنده با `#previewNameFa`)
     - `#certStudentNameEn`: نوع `text` | جهت `dir="ltr"` | اجباری (`required`) | مقدار پیش‌فرض `value="Raha Farahmand"`
     - `#certCourseTitle`: نوع `select` با ۳ گزینه (همگام‌سازی زنده با `#previewCourse`)
     - `#certScore`: نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="۹۶ از ۱۰۰ (عالی - Grade A+)"`
     - `#certSerial`: نوع `text` | جهت `dir="ltr"` | اجباری (`required`) | مقدار پیش‌فرض `value="QAL-UK-884291"`
     - کارت پیش‌نمایش زنده گواهینامه (`#certPreviewCard`)
     - دکمه‌ها: انصراف `#cancelCertificateBtn` | ثبت `#submitCertificateBtn` (بستن مودال و نمایش `#receptionToast`).
  3. **مودال ثبت هزینه متریال (`#expenseLogModal` / فرم `#expenseForm`):**
     - `#expenseTitle`: نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="خرید پارت جدید پلکس اولاپلکس No.1"`
     - `#expenseAmount`: نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="۴,۸۵۰,۰۰۰"`
     - `#expenseCategory`: نوع `select` (۴ گزینه)
     - `#expensePaymentSource`: نوع `select` (۳ گزینه)
     - `#expenseReceiptInput`: نوع `file` (`accept="image/*"`) به‌صورت مخفی، متصل به دکمه `#triggerExpenseReceiptBtn` و نمایش وضعیت در `#expenseReceiptLabel`
     - دکمه‌ها: انصراف `#cancelExpenseBtn` | ثبت `#submitExpenseBtn` (بستن مودال و نمایش `#receptionToast`).
- **نقص فنی مشاهده‌شده در سورس:** ردیف‌های جدیدی که از طریق `#receptionBookingForm` به‌صورت داینامیک به جدول اضافه می‌شوند، لینک دکمه `پرونده` را به `client-crm.html` تنظیم می‌کنند؛ در حالی که ردیف‌های اولیه جدول به `client-profile.html?client=...` لینک شده‌اند.

---

### ۴.۳ تقویم و جدول زمان‌بندی نوبت‌ها (`admin-calendar.html`)

- **آدرس مسیر و فایل منبع:** `/admin-calendar.html` ← [admin-calendar.html](file:///D:/Project%20File/Sogand%20Salon/frontend/admin-calendar.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سارا افشار`).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (Top Bar):**
     - عنوان اصلی `<h1>`: `تقویم و جدول زمان‌بندی نوبت‌ها 📅`
     - دکمه نشانگر تاریخ جاری `#datePickerBadgeBtn`: نمایش `#currentCalendarDateText` (`پنج‌شنبه، ۲۰ اردیبهشت ۱۴۰۳`) که کلیک روی آن `openDatePickerModal()` را فراخوانی می‌کند.
     - دکمه `#blockSlotBtn`: `بلاک زمان ناهار/نظافت` ← فراخوانی `openBlockTimeModal()`
     - دکمه اصلی `#topQuickBookingBtn`: `+ ثبت سریع نوبت تلفنی` ← فراخوانی `openQuickPhoneBookingModal()`
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `ظرفیت سانس‌های امروز:` — مقدار `#kpiCapacityVal` (`۸۵٪`) و زیرمتن `#kpiCapacitySub` (`(۲۸ از ۳۲ سانس)`)
     - کارت ۲: `یونیت‌های فعال در شیفت:` — `۸ صندلی بیوتی`
     - کارت ۳: `مجموع دریافتی بیعانه‌ها:` — `#kpiDepositVal` (`۱۲,۲۰۰,۰۰۰` تومان)
     - کارت ۴: `کنسلی یا جابجایی:` — `۰ مورد در ۴۸ ساعت گذشته`
  3. **جدول تایم‌لاین ستونی مستر آرتیست‌ها (`تایم‌لاین ستونی مستر آرتیست‌ها`):**
     - راهنمای رنگی بالای جدول (Legend): `رزرو قطعی`، `در انتظار مراجعه`، `بلاک شده`.
- **جدول ماتریس زمان‌بندی (Columns × Time Rows):**
  - **ستون‌ها (۵ ستون):**
    1. `ساعت`
    2. `نگار رادفر (لاین احیا)` (شناسه `negar`)
    3. `مهسا تهرانی (لاین بوتاکس)` (شناسه `mahsa`)
    4. `آیدا مقدم (رنگ و بالیاژ)` (شناسه `aida`)
    5. `نیلوفر رستمی (ناخن و اسپا)` (شناسه `niloufar`)
  - **ردیف‌های ساعتی (۵ ردیف):**
    - `row-1000` (ساعت ۱۰:۰۰): کارت‌های رزرو اولیه (`.appointment-card`) برای `سحر رادمنش` (`negar`)، `مریم حسینی` (`mahsa`)، `مونا حسینی` (`aida`) و `ساناز پیروز` (`niloufar`).
    - `row-1200` (ساعت ۱۲:۰۰): اسلات‌های آزاد.
    - `row-1400` (ساعت ۱۴:۰۰): بنر یکپارچه `colspan="4"` با متن `بازه استراحت ناهار، نظافت و استریلیزاسیون ابزار سالن`.
    - `row-1600` (ساعت ۱۶:۰۰): کارت رزرو اولیه `زهرا کریمی` زیر ستون `mahsa` و اسلات‌های آزاد در سایر ستون‌ها.
    - `row-1900` (ساعت ۱۹:۰۰): اسلات‌های آزاد.
  - **سلول‌های خالی (`.empty-slot-btn`):** متن پیش‌فرض `سانس آزاد برای رزرو` و در حالت هاور `+ ثبت نوبت` که با کلیک روی هر سلول، `openQuickPhoneBookingModalForSlot(...)` را با مستر و ساعت همان خانه باز می‌کند. کلیک روی کارت‌های `.appointment-card` مودال ویرایش را باز می‌کند.
- **مودال‌ها و فرم‌های ورودی (۵ ساختار مودال + `#calendarToast`):**
  1. **مودال ثبت سریع نوبت تلفنی (`#quickPhoneBookingModal` / فرم `#quickPhoneBookingForm`):**
     - `#phoneBookingClientName`: نوع `text` | اجباری (`required`)
     - `#phoneBookingClientPhone`: نوع `tel` | جهت `dir="ltr"` | اجباری (`required`)
     - `#phoneBookingService`: نوع `select` (۶ گزینه خدمت)
     - `#phoneBookingMaster`: نوع `select` با ۴ گزینه (`negar`, `mahsa`, `aida`, `niloufar`)
     - `#phoneBookingDate`: نوع `text` | مقدار پیش‌فرض `value="۱۴۰۳/۰۲/۲۰"`
     - `#phoneBookingTimeSlot`: نوع `select` با ۴ گزینه (`1000`, `1200`, `1600` انتخاب‌شده پیش‌فرض, `1900`)
     - `#phoneBookingDepositAmount`: نوع `text` | مقدار پیش‌فرض `value="۵۰۰,۰۰۰"`
     - `#phoneBookingPaymentMethod`: نوع `select` (`کارت به کارت`، `پوز سالن`، `نقدی`)
  2. **مودال بلاک زمان (`#blockTimeModal` / فرم `#blockTimeForm`):**
     - `#blockStaffTarget`: نوع `select` با ۵ گزینه (`all`, `negar`, `mahsa`, `aida`, `niloufar`)
     - `#blockTimeSlot`: نوع `select` با ۴ گزینه (`1200`, `1400` انتخاب‌شده پیش‌فرض, `1600`, `1900`)
     - `#blockTitleSelect`: نوع `select` (۳ گزینه عنوان بلاک)
     - `#blockNoteInput`: نوع `text` (اختیاری)
  3. **مودال انتخاب تاریخ (`#calendarDatePickerModal`):**
     - دکمه‌های ناوبری ماه (`navigateCalendarMonth(-1)` و `navigateCalendarMonth(1)`) و تب‌های `#tabMonthOrdibehesht` / `#tabMonthKhordad`.
     - شبکه ۷ستونه تقویم `#calendarMonthGrid`: جمعه‌ها غیرفعال، روزهای قبل از ۱۹ اردیبهشت غیرفعال (پیش از راه‌اندازی)، روزهای غیرفعال دیگر نیازمند تایید فعال‌سازی از طریق `handleInactiveDayClick` و روزهای فعال بارگذاری‌کننده داده‌های `CALENDAR_SCHEDULES` یا تولید خودکار برنامه روزانه و به‌روزرسانی KPIها و تایم‌لاین.
  4. **مودال ویرایش / حذف نوبت (`#editAppointmentModal` / فرم `#editAppointmentForm`):**
     - فیلدهای مخفی: `#editOriginalTime` و `#editOriginalMaster`
     - `#editClientName`: نوع `text` | اجباری (`required`)
     - `#editClientPhone`: نوع `tel` | اجباری (`required`)
     - `#editServiceSelect`: نوع `select` (۸ گزینه)
     - `#editMasterSelect`: نوع `select` (۴ گزینه)
     - `#editTimeSlotSelect`: نوع `select` (۴ گزینه)
     - `#editAppointmentDate`: نوع `text` | فقط‌خواندنی (`readonly`) | مقدار `value="۱۴۰۳/۰۲/۲۰"`
     - `#editStatusSelect`: نوع `select` با ۴ وضعیت (`confirmed`, `waiting`, `completed`, `cancelled`)
     - `#editDepositAmount`: نوع `text`
     - `#editPaymentMethod`: نوع `select` (۴ گزینه)
     - `#editNoteInput`: نوع `text`
     - دکمه‌ها: حذف نوبت (`deleteActiveAppointment()` که سلول را دوباره به اسلات آزاد بازمی‌گرداند) و ذخیره تغییرات (در صورت تغییر مستر یا ساعت، کارت را بین ردیف‌ها و ستون‌ها جابجا می‌کند).
  5. **مودال `#hairModal` و جای‌نگه‌دارهای `#booking-modal` / `#course-modal`:** در کد صفحه توابع `openClientHairModal`، `closeHairModal` و `toggleQuickModal` برای `#hairModal` تعریف شده‌اند؛ همچنین المان‌های خالی `#booking-modal` و `#course-modal` در انتهای صفحه قرار دارند.
- **نقص‌های فنی مشاهده‌شده در سورس:** در فرم ثبت سریع (`#quickPhoneBookingForm`) هنگام درج کارت جدید، تاریخ به‌صورت ثابت `'۱۴۰۳/۰۲/۲۰'` (به‌جای `activeCalendarDate`) ثبت شده و مقادیر KPI به‌صورت هاردکد به `'۸۸٪'` و `'۱۲,۷۰۰,۰۰۰'` بازنویسی می‌شوند؛ همچنین `#editAppointmentDate` به‌صورت `readonly` با مقدار ثابت `۱۴۰۳/۰۲/۲۰` باقی می‌ماند.

---

### ۴.۴ کنسول ثبت سریع نوبت اپراتوری (`admin-quick-booking.html`)

- **آدرس مسیر و فایل منبع:** `/admin-quick-booking.html` ← [admin-quick-booking.html](file:///D:/Project%20File/Sogand%20Salon/frontend/admin-quick-booking.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سارا افشار`). چیدمان اصلی ۱۲ستونه شامل فرم ۸ستونه (`lg:col-span-8` با `#quickBookingForm`) و ستون ۴ستونه چسبان (`lg:col-span-4 sticky`) برای خلاصه نوبت و وضعیت آرتیست‌ها.
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار عملیاتی بالا (Top Operational Bar):**
     - نشان سرعت: `کنسول پرسرعت اپراتور منشی (ثبت در کمتر از ۱۵ ثانیه)`
     - عنوان اصلی `<h1>`: `ثبت سریع نوبت اپراتوری (تلفنی / حضوری / دایرکت)`
     - نشان اپراتور فعال: `اپراتور فعال: مریم سعادتی (شیفت صبح)`
     - لینک‌های بازگشت سریع به `admin-reception.html` و `admin-calendar.html`.
  2. **ستون اصلی فرم (`#quickBookingForm` - ۵ بخش متوالی):**
     - **بخش ۱ - کانال ورودی نوبت:** رادیوهای انتخاب با نام `bookingSource` شامل ۴ گزینه: `phone` (`📞 تماس تلفنی` انتخاب پیش‌فرض `checked`)، `walkin`، `social` و `vip`.
     - **بخش ۲ - استعلام پرونده کلاینت (CRM Lookup):**
       - ورودی جستجو و دکمه `استعلام پرونده CRM` (`searchClient()`)، باکس پیش‌نمایش `#clientPreviewBox` (نمایش `سارا محمدی` با عضویت Golden Club و `۴۵۰` امتیاز به همراه لینک به `client-profile.html?client=sahar`) و چک‌باکس ثبت مشتری جدید (`#isNewClientCheck` با فراخوانی `toggleNewClientFields()`).
     - **بخش ۳ - انتخاب خدمات چندگانه، مستر و کابین:**
       - چک‌باکس‌های چندانتخابی خدمات با نام `name="services"`: `keratin` (`۳,۲۰۰,۰۰۰` تومان، ۳ ساعت، `checked`)، `nail` (`۶۵۰,۰۰۰` تومان، ۱ ساعت، `checked`)، `color` (`۴,۵۰۰,۰۰۰` تومان، ۴ ساعت) و `hydro` (`۱,۸۰۰,۰۰۰` تومان، ۱.۵ ساعت).
       - انتخاب‌گر مستر `#masterStylistSelect` (`sanaz`, `niloufar`, `mona`, `parasto`) و انتخاب‌گر کابین `#cabinSelect` (`c1`, `c2`, `n1`, `b1`).
     - **بخش ۴ - انتخاب تاریخ و ساعت سانس:**
       - گروه قرص‌های تاریخ سریع `#datePillsGroup`: `امروز - پنج‌شنبه ۲۰ اردیبهشت`، `فردا - جمعه ۲۱ اردیبهشت`، `شنبه ۲۲ اردیبهشت` و دکمه `#otherDatesBtn` (`سایر روزها...` بازکننده مودال `#quickBookingDatePickerModal`).
       - شبکه ساعت‌های پویا `#timeSlotsGrid`: بارگذاری ۶ بازه زمانی به‌ازای هر روز از آبجکت `DATE_TIME_SLOTS` به همراه چک‌باکس مجوز تداخل/ظرفیت `#overrideCapacity`.
     - **بخش ۵ - روش دریافت بیعانه و یادداشت اپراتور:**
       - رادیوهای `depositMethod` شامل ۴ گزینه: `vip_exempt` (انتخاب پیش‌فرض `checked`)، `sms_link`، `card_transfer` و `pos_cash`.
       - فیلد متنی `#operatorNotes` برای یادداشت محرمانه اپراتور.
  3. **ستون چسبان کناری (`lg:col-span-4 sticky`):**
     - **کارت خلاصه زنده نوبت (Sticky Summary Card):** نمایشگر زنده `#summaryClientName`، `#summarySource`، `#summaryServices`، `#summaryMaster`، `#summaryDateTime`، `#summaryDeposit`، `#summaryTotalPrice` (پیش‌فرض `۳,۸۵۰,۰۰۰ تومان`)، چک‌باکس `#sendSmsNotification` (`checked`)، دکمه اصلی `ثبت قطعی نوبت در تقویم سالن` (`handleCommitQuickBooking()` همراه با اعلان `#quickBookingToast`) و دکمه پاک‌سازی `پاک کردن و نوبت بعدی` (`resetForm()`).
     - **مینی‌بورد وضعیت لحظه‌ای آرتیست‌ها (Stylists Availability Mini-Board):** ۴ ردیف وضعیتی شامل `ساناز فلاح` (آزاد تا ۱۵:۰۰)، `نیلوفر راد` (مشغول تا ۱۶:۳۰)، `مونا احمدی` (آزاد) و `شیدا کامرانی` (شیفت عصر ۱۶:۰۰).
- **فهرست دقیق فیلدهای فرم (`#quickBookingForm`) و مودال تاریخ:**
  1. `bookingSource`: نوع `radio` (۴ گزینه: `phone`, `walkin`, `social`, `vip`) — مقدار پیش‌فرض `phone`
  2. `#clientSearchInput`: نوع `text` | مقدار پیش‌فرض `value="09121234567"`
  3. `#isNewClientCheck`: نوع `checkbox` | فراخوانی `toggleNewClientFields()`
  4. `services`: نوع `checkbox` (۴ گزینه: `keratin`, `nail`, `color`, `hydro`؛ دو مورد اول `checked`)
  5. `#masterStylistSelect`: نوع `select` (`sanaz`, `niloufar`, `mona`, `parasto`)
  6. `#cabinSelect`: نوع `select` (`c1`, `c2`, `n1`, `b1`)
  7. تاریخ و ساعت: دکمه‌های `#datePillsGroup` و گزینه‌های دینامیک `#timeSlotsGrid`
  8. `#overrideCapacity`: نوع `checkbox`
  9. `depositMethod`: نوع `radio` (۴ گزینه: `vip_exempt`, `sms_link`, `card_transfer`, `pos_cash`) — مقدار پیش‌فرض `vip_exempt`
  10. `#operatorNotes`: نوع `textarea` (`rows="2"`)
  11. `#sendSmsNotification`: نوع `checkbox` | پیش‌فرض `checked`
  12. **مودال تقویم تاریخ‌های بیشتر (`#quickBookingDatePickerModal`):** شبکه ماهانه اردیبهشت و خرداد (`ordibehesht` / `khordad`) که کلیک روی روزها `selectDateFromModal(...)` را اجرا می‌کند.

---

### ۴.۵ مدیریت تعرفه خدمات، بیعانه‌ها و کدهای تخفیف (`admin-services.html`)

- **آدرس مسیر و فایل منبع:** `/admin-services.html` ← [admin-services.html](file:///D:/Project%20File/Sogand%20Salon/frontend/admin-services.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (هویت پروفایل در این صفحه روی `سوگند احمدی / مالک سالن (Super Admin)` تغییر یافته است).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی:** عنوان اصلی `<h1>` با متن `تعرفه خدمات سالن، درصد بیعانه و کدهای تخفیف` به همراه ۲ دکمه بازکننده مودال‌های `addPromoModal` و `addServiceModal`.
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `۲۴ خدمت` / زیرمتن `۱۰۰٪ آماده رزرواسیون`
     - کارت ۲: `۹۵ دقیقه` / زیرمتن `۴۵ الی ۲۴۰`
     - کارت ۳: `۲۵٪` / زیرمتن `ضمانت عدم کنسلی نوبت`
     - کارت ۴: `۳ کمپین` / زیرمتن `پاییزه + عروس VIP`
  3. **جدول ۱ - نرخ‌نامه و مدت زمان خدمات (`نرخ‌نامه و مدت زمان خدمات سالن`):**
     - دارای قرص‌های فیلتر دسته‌بندی: `all` (`همه (۲۴)`)، `keratin`، `therapy`، `color` و `haircut`.
  4. **جدول ۲ - کمپین‌ها و کدهای تخفیف (`کمپین‌ها و کدهای تخفیف فعال (Promo Codes)`).**
- **جداول و ستون‌ها:**
  - **جدول نرخ‌نامه خدمات (۸ ستون × ۵ ردیف داده‌ای):**
    - **ستون‌ها:** ۱. `کد و نام خدمت` | ۲. `دسته‌بندی` | ۳. `مدت زمان` | ۴. `تعرفه کل (تومان)` | ۵. `بیعانه الزامی` | ۶. `آرتیست‌های مجاز` | ۷. `وضعیت رزرو آنلاین` | ۸. `عملیات`
    - **ردیف‌ها:** `SRV-101` (`۴,۲۰۰,۰۰۰` تومان / `۲۱۰` دقیقه)، `SRV-102` (`۲,۸۰۰,۰۰۰` تومان / `۱۲۰` دقیقه)، `SRV-103` (`۱,۹۵۰,۰۰۰` تومان / `۹۰` دقیقه)، `SRV-104` (`۵,۸۰۰,۰۰۰` تومان / `۲۴۰` دقیقه)، `SRV-105` (`۱,۶۰۰,۰۰۰` تومان / `۷۵` دقیقه).
    - **عملیات هر ردیف:** کلید سوئیچ وضعیت رزرو آنلاین (`role="switch"` با فراخوانی `toggleServiceOnline(this)`) و دکمه `ویرایش` (`openEditServiceModal(...)`).
  - **جدول کدهای تخفیف (۷ ستون × ۳ ردیف):**
    - **ستون‌ها:** ۱. `کد تخفیف` | ۲. `میزان تخفیف` | ۳. `حداقل فاکتور` | ۴. `تاریخ اعتبار` | ۵. `تعداد مصرف` | ۶. `وضعیت` | ۷. `عملیات`
    - **ردیف‌ها:** `AUTUMN1403` (`۱۵٪`)، `VIPBRIDE` (`۲۰٪`) و `HOMECARE10` (`۱۰٪`) — هر ردیف دارای دکمه کپی کد با `alert` جاوااسکریپت.
- **مودال‌ها و فرم‌های ورودی (۳ مودال؛ همگی با `onsubmit="event.preventDefault(); alert(...); closeModal(...)"`):**
  1. **مودال افزودن خدمت جدید (`#addServiceModal` - ۵ فیلد):**
     - نام خدمت: نوع `text` | اجباری (`required`)
     - دسته‌بندی: نوع `select` با ۵ گزینه
     - مدت زمان: نوع `number` | اجباری (`required`)
     - قیمت پایه: نوع `text` | اجباری (`required`)
     - درصد بیعانه: نوع `number` (`min="10"`, `max="100"`) | اجباری (`required`)
  2. **مودال افزودن کد تخفیف (`#addPromoModal` - ۴ فیلد):**
     - کد تخفیف (حروف بزرگ انگلیسی): اجباری (`required`)
     - درصد تخفیف: نوع `number` (`min="1"`, `max="100"`) | اجباری (`required`)
     - حداقل مبلغ فاکتور: نوع `text`
     - سقف تعداد مصرف: نوع `number`
  3. **مودال ویرایش خدمت (`#editServiceModal` - ۵ فیلد با مقداردهی خودکار):**
     - `#editServiceName`، `#editServiceCategory`، `#editServiceDuration`، `#editServicePrice` و `#editServiceDeposit`.
- **نقص‌ها و محدودیت‌های عملکردی مشاهده‌شده:** تب فیلتر `haircut` (کوپ و براشینگ) با هیچ‌یک از ۵ ردیف موجود در بدنه `#servicesTableBody` تطابق ندارد و خروجی خالی برمی‌گرداند؛ علاوه بر این، هیچ‌یک از ۳ مودال داده‌ها را در DOM/جدول ذخیره نمی‌کنند و تنها پس از `alert` بسته می‌شوند.

---

### ۴.۶ مدیریت سفارشات فروشگاه هوم‌کر و وضعیت ارسال (`admin-orders.html`)

- **آدرس مسیر و فایل منبع:** `/admin-orders.html` ← [admin-orders.html](file:///D:/Project%20File/Sogand%20Salon/frontend/admin-orders.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سوگند احمدی / مالک سالن (Super Admin)`).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی:** عنوان اصلی `<h1>` با متن `مدیریت سفارشات فروشگاه هوم‌کر و وضعیت ارسال` و دکمه اصلی `#openNewOrderModalBtn` (`+ ثبت سفارش جدید`).
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `سفارشات ثبت شده امروز` — `#kpiTodayOrdersCount` (`۱۸ سفارش` / `۱۲,۴۰۰,۰۰۰ تومان`)
     - کارت ۲: `در انتظار پردازش و بسته‌بندی` — `#kpiPendingOrdersCount` (`۶ مرسوله`)
     - کارت ۳: `ارسال شده با پیک (تهران)` — `۸ مرسوله`
     - کارت ۴: `تحویل تیپاکس و پست` — `۴ بسته`
  3. **بخش جدول سفارشات (`#ordersTableSection`) و نوار پایین جدول (`#ordersTableFooter`).**
- **جدول، فیلترها، جستجو و صفحه‌بندی:**
  - **تب‌های فیلتر وضعیت (`#orderStatusFilters` - ۵ تب):**
    - `all` (همه) با شمارنده `#filterCountAll` (`۴۲`)
    - در انتظار پردازش (`۶` مورد در آرایه داده `#ORD-8423` تا `#ORD-8418`)
    - ارسال شده (`۲۸` مورد در آرایه داده `#ORD-8417` تا `#ORD-8390`)
    - تحویل شده (`#filterCountDelivered` با متن `۶`؛ باوجود ۵ ردیف واقعی `#ORD-8389` تا `#ORD-8385` در دیتاست)
    - مرجوعی (`۳` مورد در آرایه داده `#ORD-8384` تا `#ORD-8382`)
  - **باکس جستجو (`#orderSearchInput`):** جستجوی زنده بر اساس کد سفارش، نام مشتری، شماره تماس و اقلام فاکتور.
  - **ستون‌های جدول (۸ ستون):** ۱. `کد سفارش و تاریخ` | ۲. `مشتری و شماره تماس` | ۳. `اقلام فاکتور` | ۴. `مبلغ پرداختی` | ۵. `وضعیت پرداخت` | ۶. `روش و کد رهگیری ارسال` | ۷. `وضعیت پردازش` | ۸. `عملیات` (دکمه بازکننده جزئیات `openOrderModal`)
  - **صفحه‌بندی:** ثابت `ITEMS_PER_PAGE = 25`، نمایش بازه در `#ordersRangeLabel` و دکمه‌های صفحه در `#ordersPagination`.
  - **نوار ابزار پایین جدول (`#ordersTableFooter`):** شامل ۲ دکمه عملیاتی: `#printPostalLabelsBtn` (`چاپ برچسب‌های پستی امروز`) و `#exportExcelBtn` (`خروجی اکسل` با تولید فایل `.csv` دارای BOM UTF-8 با نام `orders_report_1403.csv`).
- **مودال‌ها و فرم‌های ورودی (۳ مودال + اعلان `#ordersToast`):**
  1. **مودال چاپ برچسب‌های پستی (`#printPostalLabelsModal` / `#printablePostalLabelsSheet`):** رندر ۴ برچسب استاندارد A4 مربوط به سفارش‌های `#ORD-8421`، `#ORD-8420`، `#ORD-8419` و `#ORD-8422` به همراه دکمه `پرینت برچسب‌ها (A4)` (`window.print()`).
  2. **مودال مشاهده آدرس و جزئیات ارسال (`#viewAddressModal`):** نمایش کد سفارش، روش ارسال، نام گیرنده، شماره تماس، آدرس کامل و اقلام سفارش همراه با دو دکمه `کپی آدرس` و `چاپ برچسب پستی`.
  3. **مودال ثبت سفارش جدید (`#addNewOrderModal` / فرم `#newOrderForm`):**
     - `#newOrderCustomerName`: نوع `text` | اجباری (`required`)
     - `#newOrderCustomerPhone`: نوع `tel` | جهت `dir="ltr"` | اجباری (`required`)
     - `#newOrderProductSelect`: نوع `select` با ۸ محصول دارای صفت `data-price` (تغییر انتخاب به‌طور خودکار `#newOrderAmount` را به‌روز می‌کند)
     - `#newOrderAmount`: نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `۱,۴۵۰,۰۰۰`
     - `#newOrderPaymentStatus`: نوع `select` با ۳ گزینه (`online_success`, `card_to_card`, `cod`)
     - `#newOrderShippingMethod`: نوع `select` با ۳ گزینه (`courier`, `tipax`, `post`)
     - `#newOrderAddress`: نوع `textarea` (`rows="2"`)
     - **عملکرد ثبت (`handleNewOrderSubmit`):** سفارش جدید را با `unshift` به ابتدای آرایه `ALL_ORDERS` می‌افزاید، شمارنده‌های `#filterCountAll`، `#filterCountPending` و `#kpiPendingOrdersCount` را به‌روز می‌کند و جدول را به صفحه ۱ برمی‌گرداند.
- **ناهمگونی داده‌ای مشاهده‌شده:** دیتاست `ALL_ORDERS` دارای ۴۲ سفارش (۶ در انتظار + ۲۸ ارسال‌شده + ۵ تحویل‌شده + ۳ مرجوعی = ۴۲) است، اما شمارنده `#filterCountDelivered` مقدار `۶` را نمایش می‌دهد و مجموع شمارنده‌های ۴ وضعیت فرعی ۴۳ می‌شود در حالی که `#filterCountAll` عدد `۴۲` را نشان می‌دهد.

---

### ۴.۷ مدیریت محتوای وبلاگ، گالری، آکادمی و دیدگاه‌ها (`admin-cms.html`)

- **آدرس مسیر و فایل منبع:** `/admin-cms.html` ← [admin-cms.html](file:///D:/Project%20File/Sogand%20Salon/frontend/admin-cms.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری با پروفایل `سوگند احمدی / مالک سالن (Super Admin)`.
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (Top Bar):** شامل ۳ دکمه میانبر جابجایی سریع به تب‌های محتوایی صفحه.
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `۱۸ مقاله سئو`
     - کارت ۲: `۴۲ نمونه کار`
     - کارت ۳: `۷ نظر جدید`
     - کارت ۴: `۲۴,۵۰۰ بازدید`
  3. **نوار تب‌های چهارگانه (`switchTab(...)`):**
     - `#tab-btn-blog` ← نمایش `#tab-blog`
     - `#tab-btn-gallery` ← نمایش `#tab-gallery`
     - `#tab-btn-courses` ← نمایش `#tab-courses`
     - `#tab-btn-reviews` ← نمایش `#tab-reviews`
  4. **محتوای تب ۱ - ویرایشگر و مدیریت مقالات وبلاگ (`#tab-blog`):**
     - فرم انتشار و ویرایش مقاله (`#blogPostForm`) همراه با دکمه پیش‌نمایش لینک‌شده به `blog-post.html`، دکمه ذخیره پیش‌نویس (`saveDraft()`) و دکمه انتشار مقاله (`publishArticle()`).
     - جعبه تنظیمات متای سئو (SEO Meta Box) با پیش‌نمایش زنده نتیجه جستجوی گوگل (Google SERP Preview).
     - جدول مقالات منتشرشده وبلاگ (دارای ۳ ردیف).
  5. **محتوای تب ۲ - مدیریت گالری نمونه‌کارهای قبل و بعد (`#tab-gallery`):**
     - باکس‌های آپلود تصویر قبل و بعد و فرم اطلاعات نمونه‌کار.
  6. **محتوای تب ۳ - جدول وضعیت دوره‌ها و ورکشاپ‌های آکادمی (`#tab-courses`):**
     - جدول لیست دوره‌های آکادمی و وضعیت ظرفیت هر دوره.
  7. **محتوای تب ۴ - صف تایید دیدگاه‌ها و ویرایشگر بنر صفحه اصلی (`#tab-reviews`):**
     - باکس `دیدگاه‌های جدید مراجعین در صف تایید (Moderation Queue)` با نشان `۳ نظر در انتظار تایید` و کارت‌های دیدگاه (۲ کارت قابل مشاهده در DOM: `سارا رادمنش (کلاینت شعبه فرشته)` ۵ ستاره و `فرشته مقیمی (خریدار پکیج K-Pro)` ۵ ستاره)، هر یک با دکمه‌های `تایید و انتشار` و `رد دیدگاه` (حذف کارت از DOM با `.closest('.p-4').remove()` و نمایش `alert`).
     - باکس `تنظیمات نوار اعلان و بنر بالای صفحه اصلی`.
- **فرم‌ها و فیلدهای ورودی:**
  1. **فرم مقاله وبلاگ (`#blogPostForm` در `#tab-blog`):**
     - `#postTitle`: عنوان مقاله (ورودی متنی)
     - `#postSlug`: نامک URL (Slug)
     - انتخاب‌گر دسته‌بندی (`select`) و انتخاب‌گر نویسنده (`select`)
     - فیلد زمان مطالعه
     - Dropzone تصویر کاور مقاله (به‌صورت `<div>` استاتیک و فاقد `<input type="file">`)
     - چکیده مقاله (`textarea`)
     - نوار ابزار ویرایشگر متنی (Rich Toolbar با دکمه‌های استاتیک غیرتعاملی)
     - `#articleBody`: بدنه Markdown مقاله (`textarea` با `rows="10"`)
     - بخش SEO Meta Box: `#metaTitle`، `#metaKeywords` و `#metaDescription` (`maxlength="160"` با شمارنده `#metaDescCount`) به همراه پیش‌نمایش SERP گوگل
     - دکمه‌ها: لینک پیش‌نمایش `blog-post.html` | `saveDraft()` | دکمه انتشار (`publishArticle()` که یک `alert` با نام مقاله نمایش می‌دهد).
  2. **فرم گالری قبل/بعد (`#tab-gallery`):**
     - دو Dropzone تصاویر `قبل/بعد` (فاقد `<input type="file">`)، عنوان نمونه‌کار، `select` لاین تخصصی، `select` آرتیست، فیلد متریال مصرفی، مدت زمان اجرا و گارانتی.
  3. **فرم تنظیمات نوار اعلان (`#tab-reviews`):** با `onsubmit="event.preventDefault(); alert('تنظیمات بنرهای سایت ذخیره شد.');"`
     - `متن نوار اعلان صورتی بالای سایت`: نوع `text` | مقدار پیش‌فرض `value="🌸 جشنواره پاییزی احیا و کراتین مو: تا ۲۰٪ تخفیف ویزیت رایگان تریکولوژی"`
     - `لینک مقصد نوار اعلان`: نوع `text` | جهت `dir="ltr"` | مقدار پیش‌فرض `value="booking.html"`
     - دکمه ارسال: `ذخیره تنظیمات عمومی سایت` (`type="submit"`)
- **جداول صفحه (`admin-cms.html`):**
  - **جدول مقالات منتشرشده (`#tab-blog`):** شامل ۳ ردیف داده مقاله.
  - **جدول دوره‌های آکادمی (`#tab-courses`):** ردیف‌های ثبت‌شده شامل دوره تخصصی احیا (لینک `courses.html` با وضعیت `ثبت‌نام باز است`)، `ورکشاپ کالریست شو: تکنیک‌های نوین رنگ و بالیاژ روسی` (`حضوری VIP`، مدرس `مستر پریناز کاظمی`، `۶,۸۰۰,۰۰۰`، ظرفیت `۱۰ / ۱ صندلی`، وضعیت `در آستانه تکمیل`، لینک `courses.html`) و `دوره آنلاین تریکولوژی و شناخت آناتومی تار مو` (`مجازی LMS`، مدرس `دکتر سوگند احمدی`، `۲,۹۰۰,۰۰۰`، ظرفیت `نامحدود (۱۴۰ هنرجو)`، وضعیت `فعال در پلیر`، لینک `academy-player.html`).
- **نقص‌ها و موارد استاتیک مشاهده‌شده:** Dropzoneهای کاور وبلاگ و قبل/بعد گالری فاقد `<input type="file">` واقعی هستند و نوار ابزار ویرایشگر مقاله عملکرد واقعی ندارد؛ همچنین نشان بالای صف نظرات عبارت `۳ نظر در انتظار تایید` را نمایش می‌دهد در حالی که تنها ۲ کارت دیدگاه در HTML رندر شده است.

---

### ۴.۸ مدیریت دسترسی‌ها و سطوح کاربری پرسنل — RBAC (`admin-roles.html`)

- **آدرس مسیر و فایل منبع:** `/admin-roles.html` ← [admin-roles.html](file:///D:/Project%20File/Sogand%20Salon/frontend/admin-roles.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری با پروفایل `سوگند احمدی / مالک سالن (Super Admin)`.
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (Top Bar):** شامل شمارنده `۴ حساب فعال` و نشان سطح دسترسی `سطح دسترسی: مالک سالن (Super Admin)`.
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `۴` (تعداد مدیران و منشی‌ها)
     - کارت ۲: `۱۲` (حساب‌های پورتال مسترها)
     - کارت ۳: `۶` (نشست‌های فعال)
     - کارت ۴: `تغییر دسترسی منشی` (رویداد اخیر)
  3. **بخش ۱ - فرم تعریف حساب و ماتریس دسترسی پرسنل جدید (`#newAdminForm`).**
  4. **بخش ۲ - لیست افقی کاربران اداری و کلیدهای تغییر وضعیت (۴ ردیف کاربر).**
  5. **بخش ۳ - گزارش ممیزی امنیتی (Security Audit Trail):** شامل ۳ ردیف لاگ رویداد و دکمه `بروزرسانی`.
- **فرم‌ها و فیلدهای ورودی:**
  1. **فرم افزودن پرسنل جدید (`#newAdminForm` با فراخوانی `handleSaveAccount()`):**
     - `#staffFullName`: نام و نام خانوادگی (اجباری برای `handleSaveAccount`)
     - `#staffMobile`: شماره موبایل (اجباری برای `handleSaveAccount`)
     - `#staffUsername`: نام کاربری (اجباری برای `handleSaveAccount`)
     - `#staffPassword`: رمز عبور
     - **انتخاب نقش کاربری (`staffRole` - ۴ رادیوباتن):** `receptionist` (پذیرش و منشی)، `cashier` (صندوق‌دار)، `branch_manager` (مدیر شعبه) و `academy_admin` (مدیر آکادمی)
     - **چک‌باکس‌های ماتریس مجوزها (۶ چک‌باکس):** `#perm_calendar`، `#perm_pos`، `#perm_inventory`، `#perm_financial`، `#perm_excel` و `#perm_pricing`
     - **عملکرد ثبت:** فیلدهای `#staffFullName`، `#staffMobile` و `#staffUsername` را بررسی کرده، اعلان `#staffToast` را با متن تایید نمایش می‌دهد و فرم را ریست می‌کند (ردیف جدیدی به لیست رندر‌شده زیرین اضافه نمی‌کند).
  2. **مودال ویرایش حساب پرسنل (`#editStaffModal` / فرم `#editStaffForm` با فراخوانی `saveStaffChanges()`):**
     - فیلد مخفی `#editStaffOriginalName`
     - `#editStaffName`، `#editStaffMobile`، `#editStaffCode` و `#editStaffRole` (`select`)
     - **بخش `ماتریس مجوزهای دسترسی` (۵ چک‌باکس):**
       - `#edit_perm_calendar` (`ثبت و تقویم نوبت‌ها`)
       - `#edit_perm_pos` (`صندوق و تسویه POS`)
       - `#edit_perm_crm` (`مشاهده سوابق و پرونده CRM`)
       - `#edit_perm_inventory` (`انبار و متریال مصرفی`)
       - `#edit_perm_financial` (`دسترسی به گزارش‌های مالی کلان و سود و زیان سالن`)
     - دکمه‌ها: `انصراف` (`closeEditStaffModal()`) و `ذخیره تغییرات پرسنل` (`type="submit"` ← بسته شدن مودال و نمایش `#staffToast`).
- **تحلیل UI مبتنی بر نقش و سطح دسترسی (Role / Permission-Based UI Differences):**
  - **محافظت سطح مالک در جدول کاربران:** در فهرست ۴ کاربر فعال:
    - ردیف ۱: `سوگند احمدی` (کد `ADMIN-001` — نقش Super Admin) **فاقد** کلید سوئیچ غیرفعال‌سازی است و به‌جای آن نشان ثابت `دسترسی دائمی (غیرقابل تغییر)` را نمایش می‌دهد تا امکان قفل شدن حساب مالک اصلی وجود نداشته باشد.
    - ردیف ۲: `مریم سعادتی` (کد `REC-002`) دارای کلید وضعیت `.staff-toggle` (`toggleStaffStatus`)
    - ردیف ۳: `پریناز کاظمی` (کد `REC-003`) دارای کلید وضعیت `.staff-toggle`
    - ردیف ۴: `مهسا نوری` (کد `FIN-001`) دارای کلید وضعیت `.staff-toggle`
  - **تفاوت بین حساب مالک و مدیر داخلی در کل پنل:** در سایدبار مشترک ۱۵ صفحه پنل مدیریت، دو پروفایل متمایز به‌صورت استاتیک در سورس هر صفحه قرار داده شده است (`سارا افشار / مدیر داخلی سالن` در صفحات پذیرش، تقویم، نوبت سریع و پورتال پرسنل؛ در برابر `سوگند احمدی / مالک سالن (Super Admin)` در صفحات تعرفه‌ها، سفارشات، CMS و RBAC)، اما **هیچ منطق فرانت‌اندی برای پنهان‌سازی یا مسدودسازی لینک‌های ۱۴گانه `<aside>` بر اساس نقش کاربر وجود ندارد**؛ به‌طور خاص در صفحه `staff-portal.html` نیز آرتیست همچنان تمامی لینک‌های مدیریتی از جمله `مدیران و دسترسی‌ها (RBAC)` را در سایدبار خود می‌بیند.
  - **محدودیت شبیه‌سازی در مودال ویرایش:** تابع `openEditStaffModal` مقادیر پیش‌فرض ۵ چک‌باکس مجوز را بر اساس شرط‌های نقش (`role === 'cashier' || role === 'owner'` و `role === 'academy_admin' || role === 'owner'` و `role === 'owner'`) مقداردهی می‌کند و تغییرات ذخیره‌شده (`saveStaffChanges()`) به‌صورت دائمی روی کارت کاربر ذخیره یا بازخوانی نمی‌شود.

---

### ۴.۹ پورتال شخصی آرتیست (`staff-portal.html`)

- **آدرس مسیر و فایل منبع:** `/staff-portal.html` ← [staff-portal.html](file:///D:/Project%20File/Sogand%20Salon/frontend/staff-portal.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری؛ پروفایل پایین سایدبار به‌صورت استاتیک روی `سارا افشار / مدیر داخلی سالن` باقی مانده است و تمامی ۱۴ لینک مدیریتی (شامل `مدیران و دسترسی‌ها (RBAC)`) بدون فیلتر سطح دسترسی قابل مشاهده هستند، در حالی که محتوای اصلی صفحه متعلق به `نگار رادفر` است.
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (Top Bar):**
     - عنوان اصلی `<h1>`: `پورتال شخصی آرتیست: نگار رادفر 👩‍🎨` و زیرمتن `مدیریت نوبت‌های اختصاصی، ثبت عکس‌های قبل/بعد و محاسبه درآمد و پورسانت آنلاین.`
     - **دکمه و منوی کشویی وضعیت حضور (`#attendanceStatusBtn` و `#attendanceDropdown`):** نمایش وضعیت پیش‌فرض `حضور فعال (در حال کار)`، چراغ سبز تپنده `#attendanceStatusDot` و کرنومتر زنده شمارنده ساعت کاری `#liveStopwatch` (شروع از `۰۱:۴۵:۳۷` با افزایش خودکار در هر ثانیه تا زمانی که وضعیت `active` باشد). منوی بازشونده دارای ۳ گزینه تغییر وضعیت (`setAttendanceStatus`):
       - `حضور فعال (در حال کار)` (`active` — ادامه شمارنده)
       - `بازه استراحت / ناهار` (`break` — توقف شمارنده و تغییر رنگ به زرد)
       - `پایان شیفت و خروج` (`clockout` — تغییر رنگ به قرمز و نمایش پیام ثبت خروج در `#portalToast`)
     - **دکمه مخفی‌سازی/نمایش پورسانت (`#toggleCommissionBtn` با آیکون `#commissionEyeIcon`):** جابجایی نمایش مبلغ پورسانت `#commissionValue` با ماسک نقطه‌ای `#commissionHidden` (`••••••••`).
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `نوبت‌های امروز من:` ← `۳` / `کلاینت (۱ مورد در حال اجرا)`
     - کارت ۲: `پورسانت خالص قابل تسویه:` ← `#commissionValue` با مقدار `۲,۶۵۰,۰۰۰` تومان (و جایگزین مخفی `#commissionHidden`)
     - کارت ۳: `امتیاز رضایت کلاینت‌های من:` ← `۵.۰` / `از ۵.۰ (۴۸ نظر)`
     - کارت ۴: `انعام‌های ثبت‌شده امروز:` ← `۱۸۰,۰۰۰` تومان
  3. **بخش جدول برنامه امروز آرتیست (`کلاینت‌های سانس امروز نگار رادفر` — نشان `۳ نوبت`).**
- **جدول کلاینت‌های امروز آرتیست:**
  - **ستون‌ها (۶ ستون):** ۱. `ساعت` | ۲. `نام کلاینت` | ۳. `خدمت` | ۴. `وضعیت ساقه مو` | ۵. `سهم آرتیست (۴۰٪)` | ۶. `عکس قبل/بعد`
  - **ردیف‌ها (۳ ردیف):**
    - ردیف ۱ (`#photoCell-sahar`): `۱۰:۰۰` | `سحر رادمنش` (`0912-345-6789`) | `نانوریباندینگ و ابریشم‌سازی` | نشان `دکلره آسیب‌دیده (پایه ۹)` | `۹۶۰,۰۰۰ ت` | دکمه `ثبت عکس` (`openBeforeAfterModal`)
    - ردیف ۲ (`#photoCell-maryam`): `۱۴:۳۰` | `مریم حسینی` (`0919-876-5432`) | `بوتاکس گرم و فیلرتراپی مو` | نشان `خشک، کدر و دهیدراته` | `۶۴۰,۰۰۰ ت` | دکمه `ثبت عکس`
    - ردیف ۳ (`#photoCell-farnoosh`): `۱۷:۰۰` | `فرنوش پیروز` (`0935-111-2233`) | `پروتئین‌تراپی کلاژن روسی` | نشان `فریز، وز و الاستیسیته بالا` | `۸۵۰,۰۰۰ ت` | دکمه `ثبت عکس`
- **مودال بارگذاری تصاویر قبل و بعد (`#beforeAfterPhotoModal` / فرم `#beforeAfterPhotoForm`):**
  - **هدر مودال:** عنوان `#photoModalTitle` (`ثبت تصاویر قبل و بعد از خدمات تخصصی (پرونده مشتری: ...)`), زیرمتن `مستندسازی پرونده موی کلاینت جهت محاسبه پورسانت و تضمین کیفیت احیا` و دکمه بستن (`closeBeforeAfterModal()`).
  - **فیلدهای فرم (`#beforeAfterPhotoForm`):**
    1. `#photoTargetCellId`: نوع `hidden` (نگهداری شناسه سلول جدول برای جایگزینی دکمه با نشان سبز `✓ تصاویر ثبت شد (مشاهده)` پس از ارسال)
    2. `#beforePhotoInput`: برچسب `۱. تصویر قبل از کار (موی آسیب‌دیده / خام):` (نشان متنی `الزامی` در برچسب، بدون attribute HTML `required`) | نوع `file` (`accept="image/*"`) مخفی در Dropzone با پیش‌نمایش زنده (`#beforePhotoPreview` از طریق `FileReader`) و دکمه حذف تصویر (`removeImagePreview`)
    3. `#afterPhotoInput`: برچسب `۲. تصویر بعد از اتمام کار (شاین و احیا):` (نشان متنی `الزامی` در برچسب، بدون attribute HTML `required`) | نوع `file` (`accept="image/*"`) مخفی در Dropzone با پیش‌نمایش زنده (`#afterPhotoPreview`) و دکمه حذف تصویر
    4. `#photoModalNotes`: برچسب `توضیحات، فرمول مصرفی و درجه حرارت اتوکشی:` | نوع `textarea` (`rows="3"`) | `placeholder="مثال: ترکیب ۵۰ میل نانوریباندینگ گلد + ۱۵ قطره روغن آرگان خالص، مکث ۴۵ دقیقه، اتوکشی با دمای ۲۱۰ درجه در ۸ ضرب یکنواخت..."`
    5. دکمه‌ها: `انصراف` (`closeBeforeAfterModal()`) و ارسال `بارگذاری و ذخیره در پرونده کلاینت` (`type="submit"` ← تغییر ظاهر سلول جدول به نشان سبز تاییدشده، ریست پیش‌نمایش‌ها و نمایش `#portalToast`).
- **اعلان شناور (`#portalToast`):** نمایش پیام‌های موفقیت/اطلاع در پایین سمت چپ با زمان محو شدن ۴ ثانیه (`showPortalToast`).

---

### ۴.۱۰ مدیریت شیفت‌ها، تقویم حضور و مرخصی پرسنل (`staff-shifts.html`)

- **آدرس مسیر و فایل منبع:** `/staff-shifts.html` ← [staff-shifts.html](file:///D:/Project%20File/Sogand%20Salon/frontend/staff-shifts.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سارا افشار / مدیر داخلی سالن`).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (Top Bar):**
     - عنوان اصلی `<h1>`: `مدیریت شیفت‌ها، تقویم حضور و مرخصی پرسنل ⏰` و زیرمتن `سامانه پایش ساعات کاری آرتیست‌ها، دستیاران و پذیرش شعبه الهیه و سالن آموزش.`
     - دو دکمه عملیاتی: `#leaveBlockBtn` (`ثبت مرخصی یا بلاک شیفت` ← `openLeaveBlockModal()`) و `#newShiftBtn` (`+ تعریف شیفت جدید` ← `openNewShiftModal()`).
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `پرسنل حاضر در شیفت امروز:` ← `#kpiActiveStaff` (`۱۲` نفر فعال)
     - کارت ۲: `ساعات اضافه کاری هفته:` ← `#kpiOvertime` (`۴۲` ساعت)
     - کارت ۳: `مرخصی‌های تایید شده:` ← `#kpiApprovedLeaves` (`۲` نفر در ماه جاری)
     - کارت ۴: `نرخ پوشش شیفت‌ها:` ← `#kpiCoverageRate` (`۱۰۰٪` بدون تداخل)
  3. **بخش برنامه کاری هفتگی پرسنل (`#timelineContainer`):**
     - هدر جدول: عنوان `برنامه کاری هفتگی پرسنل (اردیبهشت ۱۴۰۳)` و نشان `هفته سوم ماه`.
- **جدول ماتریس شیفت‌های هفتگی (`#scheduleTable`):**
  - **ستون‌ها (۸ ستون):** ۱. `نام همکار` | ۲. `سمت و لاین` | ۳. `شنبه` | ۴. `یکشنبه` | ۵. `دوشنبه` | ۶. `سه‌شنبه` | ۷. `چهارشنبه` | ۸. `پنج‌شنبه`
  - **ردیف‌های اولیه (۵ ردیف همکار با سلول‌های قابل کلیک `openCellShiftEdit`):**
    1. `نگار رادفر` (`مستر احیا`): شنبه تا چهارشنبه `۱۰ - ۱۸` | پنج‌شنبه `۱۰ - ۲۰ (VIP)`
    2. `مهسا تهرانی` (`استاد آکادمی`): شنبه، یکشنبه، سه‌شنبه، چهارشنبه `۱۲ - ۲۰` | دوشنبه `آف هفتگی` | پنج‌شنبه `ورکشاپ عملی`
    3. `آیدا مقدم` (`رنگ و بالیاژ`): شنبه تا سه‌شنبه `۱۰ - ۱۹` | چهارشنبه `آف هفتگی` | پنج‌شنبه `۱۰ - ۲۰`
    4. `پریناز کاظمی` (`سرپرست پذیرش`): شنبه تا چهارشنبه `۱۴ - ۲۱` | پنج‌شنبه `آف هفتگی`
    5. `سارا افشار` (`مدیر داخلی`): شنبه تا چهارشنبه `۰۹ - ۱۷` | پنج‌شنبه `۰۹ - ۱۵`
  - کلیک روی هر سلول روز هفته، `#newShiftModal` را در حالت ویرایش همان همکار و همان روز (`openCellShiftEdit`) باز می‌کند.
- **مودال‌ها و فرم‌های ورودی (۲ مودال + `#toastNotification`):**
  1. **مودال تعریف / ویرایش شیفت (`#newShiftModal` / فرم `#newShiftForm` با `submitNewShift()`):**
     - `#shiftStaffSelect`: نوع `select` | اجباری (`required`) | ۵ گزینه (`نگار رادفر`، `مهسا تهرانی`، `آیدا مقدم`، `پریناز کاظمی`، `سارا افشار` همراه با صفات `data-role` و `data-badge`)
     - `#shiftLineSelect`: نوع `select` با ۵ گزینه لاین/یونیت (`لاین VIP احیا و کراتین (صندلی ۱ تا ۳)`، `لاین تخصصی رنگ، بالیاژ و لایت`، `آکادمی و کارگاه آموزشی تخصصی`، `میز پذیرش، صف و صندوق`، `اتاق اسپا، اسکالپ و هیدروتراپی`)
     - `#shiftPatternSelect` (مخفی) به همراه ۶ دکمه الگو (`.shift-pattern-btn`): `عادی (۱۰-۱۸)` (`10-18` پیش‌فرض)، `کامل (۱۰-۲۰)` (`10-20`)، `صبح (۰۹-۱۵)` (`09-15`)، `عصر (۱۴-۲۰)` (`14-20`)، `ویژه VIP` (`vip`) و `آف هفتگی` (`off` که کانتینر `#exactHoursContainer` را مخفی می‌کند)
     - `#shiftStartTime`: نوع `text` | مقدار پیش‌فرض `value="۱۰:۰۰"` | `placeholder="۱۰:۰۰"`
     - `#shiftEndTime`: نوع `text` | مقدار پیش‌فرض `value="۱۸:۰۰"` | `placeholder="۱۸:۰۰"`
     - روزهای هفته (`#shiftDaysContainer` - ۶ قرص قابل کلیک `.shift-day-pill` حاوی چک‌باکس مخفی `name="shiftDays"`): `شنبه` تا `چهارشنبه` (`checked`) و `پنج‌شنبه` (انتخاب‌نشده)
     - دکمه‌ها: `انصراف` و `ثبت و افزودن به تقویم هفتگی` (`type="submit"` ← بروزرسانی سلول‌های ردیف موجود در `#scheduleTable` یا ساخت ردیف جدید و افزایش `#kpiActiveStaff`).
  2. **مودال ثبت مرخصی یا بلاک شیفت (`#leaveBlockModal` / فرم `#leaveBlockForm` با `submitLeaveBlock()`):**
     - `#leaveStaffSelect`: نوع `select` | اجباری (`required`) | ۵ همکار
     - `#selectedLeaveType` (مخفی با مقدار پیش‌فرض `daily-off`) به همراه ۳ کارت انتخاب (`.leave-type-card`): `مرخصی روزانه (آف کامل)` (`daily-off`)، `مرخصی ساعتی / تاخیر مجاز` (`hourly-leave`) و `بلاک جهت ورکشاپ / ماموریت` (`workshop-block`)
     - بخش شرطی `#hourlyTimeRangeRow` (تنها با انتخاب `hourly-leave` نمایان می‌شود): `#leaveStartTime` (`text`, `value="۱۰:۰۰"`, `placeholder="شروع: ۱۰:۰۰"`) و `#leaveEndTime` (`text`, `value="۱۳:۰۰"`, `placeholder="پایان: ۱۳:۰۰"`)
     - `#leaveDaySelect`: نوع `select` با ۶ روز (`شنبه` تا `پنج‌شنبه`؛ `دوشنبه` پیش‌فرض)
     - `#leaveDateInput`: نوع `text` | مقدار پیش‌فرض `value="دوشنبه ۲۱ اردیبهشت ۱۴۰۳"`
     - `#blockOnlineBooking`: نوع `checkbox` | پیش‌فرض `checked` (مسدودسازی رزرو آنلاین)
     - `#leaveReasonText`: نوع `textarea` (`rows="2"`) | مقدار پیش‌فرض `مرخصی استحقاقی روزانه با تایید مدیریت سالن` (بسته به نوع مرخصی تغییر خودکار می‌یابد)
     - دکمه‌ها: `انصراف` و `تایید مرخصی و بروزرسانی تقویم` (`type="submit"` ← تغییر متن سلول در `#scheduleTable` و افزایش `#kpiApprovedLeaves`).

---

### ۴.۱۱ سامانه تسویه‌حساب مالی و پورسانت پرسنل (`staff-commission.html`)

- **آدرس مسیر و فایل منبع:** `/staff-commission.html` ← [staff-commission.html](file:///D:/Project%20File/Sogand%20Salon/frontend/staff-commission.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سارا افشار / مدیر داخلی سالن`).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (Top Bar):**
     - عنوان اصلی `<h1>`: `سامانه تسویه‌حساب مالی و پورسانت پرسنل 💰` و زیرمتن `محاسبه سهم درصدی آرتیست‌ها، کسر بهای متریال مصرفی و گزارشات واریز شبا و پایا.`
     - دو دکمه: `#exportPayaExcelBtn` (`خروجی اکسل و پایا بانکی` ← `exportPayaBankCsv()` با تولید CSV دارای BOM به نام `paya_settlement_ordibehesht_1403.csv`) و `#bulkSettlementBtn` (`تسویه گروهی دوره جاری` ← `openBulkSettlementModal()`).
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `کل فروش ناخالص ماه:` ← `۱۸۴,۰۰۰,۰۰۰` تومان
     - کارت ۲: `کل پورسانت پرداختی:` ← `#kpiTotalPaidCommission` (`۷۳,۶۰۰,۰۰۰` تومان (۴۰٪))
     - کارت ۳: `سود خالص سالن:` ← `۱۱۰,۴۰۰,۰۰۰` تومان (۶۰٪)
     - کارت ۴: `تسویه‌نشده در انتظار تایید:` ← `#kpiPendingSettlement` (`۱۲,۴۰۰,۰۰۰`) با زیرمتن `#kpiPendingSub` (`تومان (۲ آرتیست)`)
  3. **بخش جدول پورسانت (`تفکیک کارکرد و پورسانت پرسنل در دوره جاری` — بازه `۱ الی ۲۰ اردیبهشت ۱۴۰۳`).**
- **جدول تفکیک کارکرد (`#commissionTableBody`):**
  - **ستون‌ها (۷ ستون):** ۱. `نام آرتیست` | ۲. `تعداد نوبت` | ۳. `کل فروش ناخالص` | ۴. `درصد پورسانت` | ۵. `کسورات مواد` | ۶. `پورسانت خالص` | ۷. `وضعیت پرداخت`
  - **ردیف‌ها (۴ آرتیست):**
    1. `نگار رادفر` (`لاین تخصصی احیا و پروتئین`): `۳۲ نوبت` | `۷۶,۸۰۰,۰۰۰ ت` | `۴۰٪` | `- ۲,۴۰۰,۰۰۰ ت` | `۲۸,۳۲۰,۰۰۰ ت` | `واریز پایا شد ✓`
    2. `مهسا تهرانی` (`لاین بوتاکس و درمان مو`): `۲۴ نوبت` | `۴۵,۰۰۰,۰۰۰ ت` | `۴۰٪` | `- ۱,۲۰۰,۰۰۰ ت` | `۱۶,۸۰۰,۰۰۰ ت` | `واریز پایا شد ✓`
    3. `آیدا مقدم` (`لاین رنگساژ و بالیاژ روسی` — ردیف `.pending-settlement-row`): `۱۸ نوبت` | `۵۷,۶۰۰,۰۰۰ ت` | `۳۵٪` | `- ۳,۱۰۰,۰۰۰ ت` | `۷,۴۰۰,۰۰۰ ت` | `در انتظار تایید`
    4. `نیلوفر رستمی` (`لاین ناخن، پدیکور و اسپا` — ردیف `.pending-settlement-row`): `۳۰ نوبت` | `۲۰,۰۰۰,۰۰۰ ت` | `۳۰٪` | `- ۱,۰۰۰,۰۰۰ ت` | `۵,۰۰۰,۰۰۰ ت` | `در انتظار تایید`
- **مودال تسویه گروهی (`#bulkSettlementModal` / فرم `#bulkSettlementForm`) + `#commissionToast`:**
  - **خلاصه مبالغ:** مجموع پورسانت معوق `۱۲,۴۰۰,۰۰۰ تومان` (`۲ آرتیست در انتظار تایید`) و لیست تفکیک شماره شبا (`IR820120000000001234567890` به نام آیدا مقدم `۷,۴۰۰,۰۰۰ ت` و `IR440170000000009876543210` به نام نیلوفر رستمی `۵,۰۰۰,۰۰۰ ت`).
  - **فیلدهای فرم:**
    1. `#settlementBankGateway`: برچسب `انتخاب درگاه بانکی / سامانه انتقال:` | نوع `select` با ۳ گزینه (`بانک سامان`، `بانک ملت`، `بانک ملی`)
    2. `#adminPinInput`: برچسب `رمز امنیتی مدیر مالی / Super Admin (PIN):` | نوع `password` | اجباری (`required`) | `maxlength="6"` | مقدار پیش‌فرض `value="۱۲۳۴"` | `placeholder="کد تایید ۴ یا ۶ رقمی"`
    3. دکمه‌ها: `انصراف` (`closeBulkSettlementModal()`) و ارسال `تایید نهایی و دستور انتقال پایا` (`type="submit"` ← تبدیل تمام `.settlement-status-cell` به `واریز پایا شد ✓`، تغییر `#kpiPendingSettlement` به `۰`، افزایش `#kpiTotalPaidCommission` به `۸۶,۰۰۰,۰۰۰` و تغییر وضعیت `#bulkSettlementBtn` به سبز و نمایش `#commissionToast`).
- **ناهمگونی‌های داده‌ای مشاهده‌شده در سورس:** مجموع فروش ناخالص ۴ ردیف جدول برابر با `۱۹۹,۴۰۰,۰۰۰` تومان است در حالی که KPI بالای صفحه عدد `۱۸۴,۰۰۰,۰۰۰` را نمایش می‌دهد؛ همچنین مبلغ پورسانت خالص `آیدا مقدم` در جدول و مودال `۷,۴۰۰,۰۰۰` تومان درج شده اما در تابع خروجی CSV (`exportPayaBankCsv`) مبلغ `۱۷,۰۶۰,۰۰۰` خروجی گرفته می‌شود.

---

### ۴.۱۲ سامانه مدیریت ارتباط با مشتریان و لیست پرونده‌ها (`client-crm.html`)

- **آدرس مسیر و فایل منبع:** `/client-crm.html` ← [client-crm.html](file:///D:/Project%20File/Sogand%20Salon/frontend/client-crm.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سارا افشار / مدیر داخلی سالن`).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (Top Bar):**
     - عنوان اصلی `<h1>`: `پرونده مراجعین و سامانه مدیریت مشتریان (CRM) 📋` و زیرمتن `سوابق تریکولوژی، آنالیز میکروسکوپی مو، سابقه رنگ و دکلره، و امتیازات باشگاه وفاداری کلاینت‌ها.`
     - باکس جستجو (فیلد `type="text"` با `placeholder="جستجوی نام یا شماره موبایل..."` بدون شناسه `id` و بدون اسکریپت فیلتر) و دکمه `+ پرونده جدید` (`window.openNewDossierModal()`).
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `کل پرونده‌های ثبت‌شده:` ← `۱,۴۲۰` نفر کلاینت
     - کارت ۲: `نرخ بازگشت مشتری (Retention):` ← `۷۸٪` مراجعات ماهانه
     - کارت ۳: `اعضای سطح طلایی و VIP:` ← `۳۴۰` نفر
     - کارت ۴: `ارزش میانگین کلاینت (LTV):` ← `۲,۱۰۰,۰۰۰` تومان در سال
  3. **بخش جدول پرونده‌های فعال (`لیست کلاینت‌های وفادار و پرونده‌های فعال` — زیرعنوان `نمایش ۱۰ پرونده اخیر`) و لنگر مخفی `#consentToggle` (`type="checkbox"` با لاگ کنسول).**
- **جدول کلاینت‌ها:**
  - **ستون‌ها (۷ ستون):** ۱. `کلاینت` | ۲. `شماره تماس` | ۳. `سطح باشگاه` | ۴. `آخرین خدمت دریافتی` | ۵. `تاریخ مراجعه` | ۶. `موجودی امتیاز` | ۷. `عملیات`
  - **ردیف‌ها (۳ ردیف):**
    1. `سحر رادمنش` | `09121112233` | `رز طلایی` | `نانوریباندینگ و فیلرتراپی` | `۱۴۰۳/۰۲/۲۰` | `۱,۴۵۰ 🌸` | دکمه `مشاهده پرونده ۳۶۰°` (`client-profile.html?client=sahar`)
    2. `دکتر بهناز صبوری` | `09124445566` | `دایموند VIP` | `بوتاکس سرد کلاژن و اسپا` | `۱۴۰۳/۰۲/۱۸` | `۲,۸۰۰ 🌸` | دکمه `مشاهده پرونده ۳۶۰°` (`client-profile.html?client=behnaz`)
    3. `مونا حسینی` | `09127778899` | `عروس رویال` | `پکیج گلدن پرنسس عروس` | `۱۴۰۳/۰۲/۱۵` | `۳,۵۰۰ 🌸` | دکمه `مشاهده پرونده ۳۶۰°` (`client-profile.html?client=mona`)
- **مودال ایجاد پرونده جدید (`#newDossierModal` / فرم `#newDossierForm` با `window.submitNewDossier()`):**
  - `#modalClientName`: برچسب `نام و نام خانوادگی کلاینت *` | نوع `text` | اجباری (`required`) | `placeholder="مثال: رویا کمالی"`
  - `#modalClientPhone`: برچسب `شماره همراه کلاینت *` | نوع `tel` | جهت `dir="ltr"` | اجباری (`required`) | `placeholder="09123456789"`
  - `#modalHairType`: برچسب `نوع و ساختار مو (Hair Type) *` | نوع `select` با ۴ گزینه (`نازک و آسیب‌دیده با دکلره`، `وز و فر طبیعی و مجعد`، `نچرال، لخت و بدون رنگ`، `ضخیم، مقاوم و زبر`)
  - بخش `هشدارهای بالینی و حساسیت‌ها (Allergy Check)` شامل ۳ چک‌باکس: `#modalAllergyBleach`، `#modalAllergyFormaldehyde` و `#modalPatchTestPassed` (`checked`)
  - `#modalInitialNotes`: برچسب `یادداشت اولیه کارشناس تریکولوژی سالن:` | نوع `textarea` (`rows="2"`) | `placeholder="توضیحات تمایلات کلاینت، تاریخچه تراپی‌های قبلی در سایر سالن‌ها..."`
  - دکمه‌ها: `انصراف` و ارسال `افتتاح و مشاهده پرونده ۳۶۰°` (`type="submit"` ← نمایش `alert` و ریدایرکت به `client-profile.html`).
- **نقص‌های فنی و ساختاری مشاهده‌شده:** باکس جستجوی بالای صفحه عملکرد جاوااسکریپتی ندارد؛ جدول با وجود عبارت `نمایش ۱۰ پرونده اخیر` تنها ۳ ردیف دارد؛ و پس از بسته شدن `</main></div>` تگ‌های اضافی و بسته نشده `</div></div></main>` به همراه کامنت خالی `<!-- 3. PERSISTENT STICKY FOOTER -->` در کد HTML باقی مانده است.

---

### ۴.۱۳ پرونده جامع ۳۶۰ درجه کلاینت (`client-profile.html`)

- **آدرس مسیر و فایل منبع:** `/client-profile.html` ← [client-profile.html](file:///D:/Project%20File/Sogand%20Salon/frontend/client-profile.html) (پشتیبانی از پارامتر URL `?client=sahar|behnaz|mona`)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سارا افشار / مدیر داخلی سالن`).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی و سوئیچر پرونده (Top Action & Switcher Header Bar):**
     - مسیر راهنما (Breadcrumb): `سامانه CRM مشتریان` (`client-crm.html`) / `لیست کلاینت‌ها` (`client-crm.html`) / `#breadcrumbClientName` (`پرونده تخصصی: سحر رادمنش (#CRM-1042)`)
     - دکمه‌های سوئیچ سریع کلاینت (`switchClient`): `#tabBtn_sahar` (`سحر رادمنش (رز طلایی)` فعال پیش‌فرض)، `#tabBtn_behnaz` (`دکتر بهناز صبوری (دایموند VIP)`) و `#tabBtn_mona` (`مونا حسینی (عروس رویال)`)
     - دکمه‌های عملیاتی هدر: `چاپ خلاصه پرونده` (`window.print()`)، `+ ثبت جلسه جدید` (اسکرول به `#newSessionFormSection`) و `📞 ثبت نوبت جدید` (`admin-quick-booking.html`)
  2. **ردیف هویت کلاینت و هشدارهای بالینی (۱۲ ستون — ۸ + ۴ ستون):**
     - **کارت هویت و آمار (۸ ستون):** آواتار حروفی (`#clientAvatarLetter`)، عنوان `<h1>` (`#clientFullName`: `سحر رادمنش`)، نشان سطح باشگاه (`#clientTierBadge`: `رز طلایی`)، کد (`#clientCrmCode`: `#CRM-1042`)، موبایل (`#clientPhone`: `09121112233`)، تاریخ تولد (`#clientBirthdate`: `متولد ۱۵ شهریور ۱۳۷۴`) و ۳ باکس آمار:
       - `ارزش کل مراجعات (LTV):` ← `#clientLtv` (`۱۸,۴۵۰,۰۰۰ تومان`)
       - `تعداد مراجعات سالن:` ← `#clientVisits` (`۹ نوبت تکمیل‌شده`)
       - `سابقه خوش‌حسابی:` ← `نرخ کنسلی: ۰٪ (عالی)`
     - **کارت هشدار بالینی و حساسیت پوستی (۴ ستون با `#clinicalAlertsList`):** وضعیت تست پچ (`منفی (کاملاً ایمن ✓)`)، سابقه دکلره سنگین (`#clientBleachHistory`: `دارد (۴ ماه پیش)`)، باکس هشدار آلرژی (`#clientAllergyNotes`) و تاریخ آخرین پایش (`۱۴۰۳/۰۲/۲۰`).
  3. **شبکه ۴ کارت شاخص فنی تریکولوژی (Trichology Metrics):**
     - کارت ۱: `تخلخل کورتکس تار مو` ← `#metricPorosityValue` (`تخلخل بالا (۷۵٪)`)، نوار پیشرفت `#metricPorosityBar` (`75%`) و توضیح `#metricPorosityDesc`
     - کارت ۲: `الاستیسیته و کشسانی` ← `#metricElasticityValue` (`متوسط رو به بهبود`)، نوار `#metricElasticityBar` (`65%`) و توضیح `#metricElasticityDesc`
     - کارت ۳: `اسکالپ و ترشح سبوم` ← `#metricScalpValue` (`چرب با پوسته خفیف`)، نوار `#metricScalpBar` (`55%`) و توضیح `#metricScalpDesc`
     - کارت ۴: `ضخامت تار و تحمل حرارت` ← `#metricThermalValue` (`تار نازک (حداکثر ۱۹۰ درجه)`)، نوار `#metricThermalBar` (`45%`) و توضیح `#metricThermalDesc`
  4. **چیدمان اصلی دو ستونه (۱۲ ستون — ۷ + ۵ ستون چسبان):**
     - **ستون راست (۷ ستون):**
       - **کارت تایم‌لاین جلسات و فرمولاسیون (`#sessionsTimelineContainer` با نشان `#sessionCountBadge`):** شامل ۲ جلسه اولیه (`جلسه ۲`: `نانوریباندینگ و فیلرتراپی مو` مورخ `۱۴۰۳/۰۲/۲۰` به مبلغ `۳,۸۰۰,۰۰۰ تومان` توسط مستر `نگار رحیمی` به مدت `۳.۵ ساعت`؛ و `جلسه ۱`: `دکلره و بالیاژ روسی + اولاپلکس‌تراپی` مورخ `۱۴۰۲/۱۱/۱۰` به مبلغ `۴,۲۰۰,۰۰۰ تومان` توسط مستر `الناز شاکردوست` به مدت `۴ ساعت`). هر جلسه شامل متادیتای فرمول دقیق آزمایشگاهی، تنظیمات حرارتی و یادداشت مستر است.
       - **کارت آلبوم فتوتریکوگرام میکروسکوپی (`آلبوم مقایسه‌ای بالینی و اسکن میکروسکوپی کوتیکول` با نشان `بهبود ساختاری ۸۵٪`):** نمایش ۲ کارت مقایسه `قبل از تراپی (Before)` (`۱۴۰۳/۰۲/۲۰`) و `۱۰ روز پس از تراپی (After)` (`۱۴۰۳/۰۲/۳۰`) با اسکن‌های شبیه‌سازی‌شده `۵۰۰x`، به همراه Dropzone `+ افزودن تصویر یا اسکن میکروسکوپی جدید به پرونده` (با رویداد `onclick` نمایش `alert`).
     - **ستون چسبان چپ (۵ ستون — `lg:sticky lg:top-6`):**
       - **بخش فرم ثبت سریع جلسه جدید (`#newSessionFormSection` / فرم `#addSessionForm`)**
       - **کارت نسخه مراقبت خانگی فعال (`نسخه مراقبت خانگی (Homecare) فعال` با نشان `۳ محصول تجویزشده`):** لیست ۳ محصول (`شامپو فری‌سولفات K-Pro (۵۰۰ml)` وضعیت `فعال`، `ماسک پروتئینه داخل حمام خاویار` وضعیت `فعال`، `سرم آرگان ضدحرارت و درخشان‌کننده` وضعیت `نیاز به شارژ`) و دکمه لینک `تمدید یا ارسال پیامک لینک خرید` ← `shop.html`.
       - **کارت وضعیت مالی و باشگاه شکوفه:** نشان `#loyaltyPointsBadge` (`۱,۶۵۰ شکوفه 🌸`)، ردیف‌های `#financeTotalPaid` (`۱۸,۴۵۰,۰۰۰ تومان`)، وضعیت بدهی (`تسویه کامل (۰ بدهی)`)، کد اختصاصی (`VIP-SAHAR-15`) و ارزش نقدی امتیازات (`۱۶۵,۰۰۰ تومان`).
- **فرم و فیلدهای ورودی (`#addSessionForm` با `window.handleAddNewSession()`):**
  1. `#newTreatmentType`: برچسب `نوع خدمت یا تراپی انجام‌شده *` | نوع `select` با ۵ گزینه (`بوتاکس سرد کلاژن و پلکس‌تراپی`، `نانوریباندینگ و فیلرتراپی`، `هیدروتراپی و اوزون‌تراپی مو`، `رنگساژ روسی و بالیاژ`، `اسپا و اسکراب اسکالپ`)
  2. `#newStylistMaster`: برچسب `مستر مسئول *` | نوع `select` با ۴ گزینه (`نگار رحیمی`، `ساناز فلاح`، `الناز شاکردوست`، `مهسا تهرانی`)
  3. `#newThermalSetting`: برچسب `دمای اتو / دستگاه *` | نوع `text` | مقدار پیش‌فرض `value="۱۹۰ درجه سانتی‌گراد"`
  4. `#newFormulaText`: برچسب `فرمول دقیق مواد و ترکیب گرمی *` | نوع `text` | اجباری (`required`) | `placeholder="مثال: ۳۰ گرم بوتاکس فلوراکتیو + ۱۰ گرم پلکس + ۵ میل سرم"`
  5. `#newSessionNotes`: برچسب `یادداشت بالینی و توصیه‌های بعدی مستر:` | نوع `textarea` (`rows="2"`) | `placeholder="وضعیت کورتکس، واکنش به مواد و تاریخ جلسه بعدی..."`
  6. دکمه ارسال: `ثبت در پرونده الکترونیک کلاینت` (`type="submit"` ← افزودن کارت جدید به بالای `#sessionsTimelineContainer`، تغییر `#sessionCountBadge` به `۳ جلسه ثبت‌شده`، نمایش `alert` و ریست فرم).
- **محدودیت تعاملی مشاهده‌شده:** با تعویض کلاینت (`switchClient`)، داده‌های هویتی، آلرژی، ۴ شاخص تریکولوژی و باشگاه مشتریان تغییر می‌کنند اما لیست تاریخچه جلسات (`#sessionsTimelineContainer`)، آلبوم میکروسکوپی و نسخه هوم‌کر همچنان برای سحر رادمنش ثابت می‌مانند. همچنین دکمه افزودن اسکن میکروسکوپی صرفاً یک `alert` استاتیک است.

---

### ۴.۱۴ صندوق پوز فروش و صدور فاکتور (`pos-cashier.html`)

- **آدرس مسیر و فایل منبع:** `/pos-cashier.html` ← [pos-cashier.html](file:///D:/Project%20File/Sogand%20Salon/frontend/pos-cashier.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سارا افشار / مدیر داخلی سالن`).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (Top Bar):**
     - عنوان اصلی `<h1>`: `صندوق پوز فروش و صدور فاکتور 💳` و زیرمتن `ثبت دریافتی خدمات سالن، دوره‌های آکادمی و محصولات هوم‌کر همراه با چاپ آنی فاکتور مالیاتی.`
     - نشان وضعیت سمت چپ: `صندوق فعال: شماره ۱ (شعبه الهیه)`.
  2. **چیدمان ۱۲ستونه صندوق (۷ ستون انتخاب آیتم + ۵ ستون پیش‌فاکتور چسبان `sticky top-24`):**
     - **ستون راست (`lg:col-span-7`) - انتخابگر خدمات و محصولات:**
       - هدر با عنوان `انتخاب خدمات و محصولات:` و ورودی جستجو (`type="text"` با `placeholder="جستجو با بارکد یا نام..."`).
       - شبکه کارت‌های افزودن سریع (۶ کارت قابل‌مشاهده):
         1. `کراتین ابریشمی نانو` (`لاین احیای مو`) — `۲,۴۰۰,۰۰۰ ت` (`+ افزودن`)
         2. `بوتاکس سرد کلاژن` (`لاین پروتئین‌تراپی`) — `۱,۸۵۰,۰۰۰ ت` (`+ افزودن`)
         3. `بالیاژ روسی و لایت` (`لاین رنگ و مش`) — `۳,۲۰۰,۰۰۰ ت` (`+ افزودن`)
         4. `اولاپلکس No.3 (هوم‌کر)` (`محصول مصرف خانگی`) — `۱,۳۸۰,۰۰۰ ت` (`+ افزودن`)
         5. `شامپو فری‌سولفات K-Pro` (`محصول ۵۰۰ میل`) — `۹۸۰,۰۰۰ ت` (`+ افزودن`)
         6. `ورکشاپ نانوریباندینگ` (`دوره آکادمی حضوری`) — `۳,۶۵۰,۰۰۰ ت` (`+ افزودن`)
     - **ستون چپ (`lg:col-span-5 sticky top-24`) - پیش‌فاکتور جاری صندوق (`INV-8492`):**
       - فیلد متنی `نام کلاینت / شماره اشتراک:` (`type="text"`, مقدار پیش‌فرض `value="سحر رادمنش (09121112233)"`, `placeholder="نام مشتری یا شماره موبایل..."`)
       - لیست اقلام جاری سبد (۲ ردیف ثابت): `کراتین ابریشمی نانو` (`آرتیست: نگار رادفر` / `۲,۴۰۰,۰۰۰ ت`) و `شامپو فری‌سولفات K-Pro` (`تعداد: ۱ عدد` / `۹۸۰,۰۰۰ ت`)
       - تفکیک مبلغ: `جمع اقلام: ۳,۳۸۰,۰۰۰ ت` | `تخفیف باشگاه مشتریان (۱۰٪): - ۳۳۸,۰۰۰ ت` | `مبلغ کل قابل تسویه: ۳,۰۴۲,۰۰۰ ت`
       - دکمه تسویه (`type="button"`): `ارسال به دستگاه کارت‌خوان پوز (سامان)` با آیکون `point_of_sale`.
- **وضعیت تعامل‌پذیری (Static UI Stub):** این صفحه هیچ تگ `<script>` اختصاصی و هیچ رویداد `onclick` یا شناسه `id` برای اقلام، جستجو یا دکمه ارسال به کارت‌خوان ندارد و تمامی بخش‌ها در حال حاضر ماکاپ استاتیک هستند. همچنین در خط ۳۴۰ فایل سورس یک کامنت خالی `<!-- 3. PERSISTENT STICKY FOOTER -->` بدون تگ فوتر وجود دارد.

---

### ۴.۱۵ مدیریت انبار، کنترل موجودی و سفارش کالا (`inventory.html`)

- **آدرس مسیر و فایل منبع:** `/inventory.html` ← [inventory.html](file:///D:/Project%20File/Sogand%20Salon/frontend/inventory.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سارا افشار / مدیر داخلی سالن`).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (Top Bar):**
     - عنوان اصلی `<h1>`: `مدیریت انبار، کنترل موجودی و سفارش کالا 📦` و زیرمتن `پایش آنلاین تعداد محصولات سالنی و هوم‌کر، نقطه سفارش مجدد و تاریخ انقضای متریال مصرفی.`
     - لینک به پایش میلی‌گرمی: `پایش میلی‌گرمی فرمولاسیون` ← `inventory-advanced.html`
     - دکمه بازکننده مودال ورود کالا: `#openGoodsEntryModalBtn` (`ثبت فاکتور ورود کالا`).
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `کل تنوع اقلام موجود:` ← `#kpiTotalItems` (`۱۴۲` قلم کالا)
     - کارت ۲: `اقلام در وضعیت بحرانی:` ← `۳` قلم زیر حداقل موجودی
     - کارت ۳: `ارزش کل ریالی انبار:` ← `۳۴۰,۰۰۰,۰۰۰` تومان
     - کارت ۴: `سفارشات در حال ارسال:` ← `۲` پارت جدید از برزیل
  3. **بخش جدول موجودی انبار (`موجودی انبار مرکزی شعبه الهیه`).**
- **جدول موجودی انبار (`#inventoryTableBody`):**
  - **کنترل جستجو:** فیلد زنده `#inventorySearchInput` (`type="text"`, `placeholder="فیلتر بر اساس نام کالا..."`) که بر اساس تطابق متنی کلیه ستون‌ها (`tr.textContent`) ردیف‌ها را فیلتر می‌کند.
  - **ستون‌ها (۷ ستون):** ۱. `کد انبار (SKU)` | ۲. `نام کالا` | ۳. `دسته‌بندی` | ۴. `موجودی فعلی` | ۵. `حداقل آلارم` | ۶. `وضعیت تامین` | ۷. `عملیات`
  - **ردیف‌های اولیه (۳ ردیف):**
    1. `OLX-N3-100` | `اولاپلکس No.3 هیر پرفکتور` | `هوم‌کر` | `۱۸ عدد` | `۵ عدد` | `موجودی امن ✓` | دکمه `ویرایش` (فاقد رویداد جاوااسکریپت)
    2. `KPRO-COL-500` | `ماسک کلاژن K-Pro برزیلی` | `مصرف سالنی` | `۲ عدد` | `۴ عدد` | `نیاز به سفارش فوری!` | دکمه `سفارش کالا` (فاقد رویداد جاوااسکریپت)
    3. `BRAE-SER-260` | `سرم دوفاز محافظ حرارت Braé` | `هوم‌کر` | `۱۴ عدد` | `۶ عدد` | `موجودی امن ✓` | دکمه `ویرایش` (فاقد رویداد جاوااسکریپت)
- **مودال ثبت فاکتور ورود کالا (`#goodsEntryModal` / فرم `#goodsEntryForm`) + `#inventoryToast`:**
  1. `#entrySupplier`: برچسب `شرکت تامین‌کننده / بازرگانی` | نوع `select` با ۴ گزینه (`شرکت واردکننده اولاپلکس (پیشگامان زیبایی)`، `هومن توکیو - بازرگانی متریال اورجینال ژاپن`، `نمایندگی رسمی برزیل کاکائو بیوتی کیش`، `کی‌پرو ایتالیا - شرکت آروین طب`)
  2. `#entryInvoiceNumber`: برچسب `شماره فاکتور / حواله ورود` | نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="INV-1403-882"` | `placeholder="مثلاً INV-1403-882"`
  3. `#entryInvoiceDate`: برچسب `تاریخ ثبت فاکتور` | نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="۱۴۰۳/۰۲/۲۸"`
  4. `#entryItemCategory`: برچسب `دسته‌بندی در انبار` | نوع `select` با ۳ گزینه (`مصرف سالنی`، `هوم‌کر`، `ابزار و تجهیزات`)
  5. `#entryItemName`: برچسب `نام کامل کالا / متریال` | نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="بوتاکس مو کلاژن ریچس هیر"` | `placeholder="مثلاً بوتاکس مو کلاژن ریچس هیر"`
  6. `#entryItemSku`: برچسب `کد انبار (SKU)` | نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="RCH-BTX-1000"` | `placeholder="RCH-BTX-1000"`
  7. `#entryItemQuantity`: برچسب `تعداد واحد ورودی` | نوع `number` (`min="1"`) | اجباری (`required`) | مقدار پیش‌فرض `value="12"`
  8. `#entryItemMinAlarm`: برچسب `حداقل نقطه سفارش (آلارم)` | نوع `number` (`min="1"`) | اجباری (`required`) | مقدار پیش‌فرض `value="4"`
  9. `#entryItemUnitPrice`: برچسب `قیمت خرید هر واحد (تومان)` | نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="۲,۴۰۰,۰۰۰"`
  10. دکمه‌ها: انصراف `#cancelGoodsEntryBtn` (و دکمه ضربدر `#closeGoodsEntryModalBtn`) | ارسال `#submitGoodsEntryBtn` (`ثبت و بروزرسانی موجودی انبار` — در صورت وجود SKU در جدول، تعداد را با عدد فعلی جمع می‌زند و در غیر این صورت ردیف جدیدی به ابتدای `#inventoryTableBody` افزوده و `#kpiTotalItems` را یک واحد افزایش می‌دهد).

---

### ۴.۱۶ پایش میلی‌گرمی و فرمولاسیون تخصصی مواد مصرفی (`inventory-advanced.html`)

- **آدرس مسیر و فایل منبع:** `/inventory-advanced.html` ← [inventory-advanced.html](file:///D:/Project%20File/Sogand%20Salon/frontend/inventory-advanced.html)
- **ساختار چیدمان و سایدبار مشترک:** دارای `<aside>` سراسری (پروفایل سایدبار: `سارا افشار / مدیر داخلی سالن`).
- **بخش‌های بصری (به ترتیب از بالا به پایین):**
  1. **نوار بالایی (Top Bar):**
     - عنوان اصلی `<h1>`: `پایش میلی‌گرمی و فرمولاسیون تخصصی مواد مصرفی 🔬` و زیرمتن `ثبت نسبت‌های ترکیب کراتین، بوتاکس و پلکس با ترازوی دیجیتال جهت حذف پرت و تضمین کیفیت احیا.`
     - دو دکمه: دکمه `اسکن بارکد متریال` (استاتیک بدون اسکریپت) و دکمه `#openWeighingModalBtn` (`ثبت توزین کاسه رنگ/کراتین`).
  2. **شبکه ۴ کارت KPI:**
     - کارت ۱: `مصرف امروز متریال کراتین:` ← `#kpiTodayKeratin` (`۱,۸۵۰` گرم)
     - کارت ۲: `نرخ پرت و ضایعات متریال:` ← `۰.۸٪` (`(استاندارد: زیر ۲٪)`)
     - کارت ۳: `فرمول‌های ثبت‌شده در شیفت:` ← `#kpiFormulasCount` (`۱۸` ترکیب توزین شده)
     - کارت ۴: `صرفه‌جویی ناشی از کنترل وزن:` ← `۴,۲۰۰,۰۰۰` تومان در هفته
  3. **بخش جدول لاگ توزین (`لاگ توزین دقیق مواد مصرفی کلاینت‌های امروز` — `ترازوی هوشمند کابین متریال`).**
- **جدول لاگ توزین (`#weighingTableBody`):**
  - **ستون‌ها (۷ ستون):** ۱. `ساعت` | ۲. `آرتیست` | ۳. `نام کلاینت` | ۴. `فرمول و نسبت ترکیب` | ۵. `وزن خالص مصرفی` | ۶. `باقی‌مانده در کاسه` | ۷. `امتیاز بهره‌وری`
  - **ردیف‌های اولیه (۲ ردیف):**
    1. `۱۰:۱۵` | `نگار رادفر` | `سحر رادمنش` | `۷۰g نانوکراتین + ۱۵g پلکس No.1 + ۱۰g بوتاکس` | `۹۵ گرم` | `۲ گرم (عالی)` | `۹۸٪ بهره‌وری`
    2. `۱۳:۴۰` | `مهسا تهرانی` | `دکتر بهناز صبوری` | `۶۰g بوتاکس کلاژن + ۲۰g سرم هیالورونیک` | `۸۰ گرم` | `۱ گرم (عالی)` | `۹۹٪ بهره‌وری`
- **مودال توزین دیجیتال (`#precisionWeighingModal` / فرم `#precisionWeighingForm`) + `#weighingToast`:**
  - **شبیه‌ساز نمایشگر ترازوی دیجیتال بلوتوثی:** نمایشگر سیاه‌رنگ با متن وضعیت `ترازوی دیجیتال متصل: SmartScale BT-402 (کابین ۱)`، نمایشگر عدد زنده `#scaleDisplayDigits` (پیش‌فرض `۶۵.۰۰` گرم) و دکمه `#tareScaleBtn` (`TARE / صفر` که عدد را به‌مدت ۸۰۰ میلی‌ثانیه روی `۰۰.۰۰` صفر کرده و سپس به وزن ورودی برمی‌گرداند).
  - **فیلدهای فرم (`#precisionWeighingForm`):**
    1. `#weighingArtist`: برچسب `آرتیست مجری خدمت` | نوع `select` با ۴ گزینه (`نگار رادفر`، `مهسا تهرانی`، `آیدا مقدم`، `سحر نوری`)
    2. `#weighingClient`: برچسب `نام کلاینت / شماره پرونده` | نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="نیلوفر احمدی"` | `placeholder="مثلاً نیلوفر احمدی"`
    3. `#weighingFormula`: برچسب `شرح فرمول و نسبت ترکیب` | نوع `text` | اجباری (`required`) | مقدار پیش‌فرض `value="۵۰g نانوکراتین پرفکت لیس + ۱۵g اولاپلکس No.1"`
    4. `#weighingNetWeight`: برچسب `وزن خالص محاسبه‌شده توسط ترازو (گرم)` | نوع `number` (`step="0.5"`, `min="1"`) | اجباری (`required`) | مقدار پیش‌فرض `value="65"` (تغییر آن به‌صورت زنده `#scaleDisplayDigits` را به‌روزرسانی می‌کند)
    5. `#weighingResidue`: برچسب `تخمین باقی‌مانده در کاسه` | نوع `text` | مقدار پیش‌فرض `value="۱.۵ گرم (عالی)"`
    6. دکمه‌ها: انصراف `#cancelWeighingBtn` (و `#closeWeighingModalBtn`) | ارسال `#submitWeighingBtn` (`ثبت نهایی توزین در لاگ امروز` ← ثبت ساعت فعلی سیستم به ارقام فارسی، افزودن ردیف به بالای `#weighingTableBody`، جمع وزن خالص با `#kpiTodayKeratin`، افزایش `#kpiFormulasCount` و نمایش `#weighingToast`).
