/**
 * Sogand Salon & Academy (Gloss Dream) - Complete 42-Screen Navigator Widget
 * Enables instant switching, filtering, and search across all 42 production pages.
 */
(function () {
  const PAGES = [
    // Customers, Services & Shop (19)
    { idx: 1, filename: 'index.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'صفحه اصلی سالن و آکادمی', desc: 'معرفی لاین‌ها، اسلایدر قبل/بعد، بنر آکادمی، باشگاه مشتریان و نظرات' },
    { idx: 2, filename: 'services.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'کاتالوگ جامع خدمات و منوی زیبایی', desc: 'جستجو، فیلتر پیشرفته، لاین‌های تخصصی احیا، رنگ، ناخن و اسپا' },
    { idx: 3, filename: 'service-detail.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'جزئیات خدمت کراتین و محاسبه‌گر قیمت', desc: 'برآورد هوشمند قیمت بر اساس قد، حجم و آسیب مو + پروتکل اجرایی و FAQ' },
    { idx: 4, filename: 'booking.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'ویزارد ۴ مرحله‌ای رزرو نوبت آنلاین', desc: 'انتخاب خدمت و مستر، تقویم و سانس زمانی، تایید OTP و فاکتور بیعانه' },
    { idx: 5, filename: 'bridal-packages.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'پکیج‌های عروس و VIP گلَس دریم', desc: 'پکیج‌های سیلور، گلدن پرنسس و دایموند به همراه رزرو مشاوره حضوری' },
    { idx: 6, filename: 'hair-quiz.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'تست هوشمند مشاوره و آنالیز مو', desc: 'آنالیز تریکولوژی تار مو، تخمین تخلخل و تجویز فرمولاسیون اختصاصی' },
    { idx: 7, filename: 'therapy-compare.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'مقایسه هوشمند تراپی‌های مو', desc: 'جدول تطبیقی نانو کراتین، بوتاکس سرد و پروتئین‌تراپی با هایلایت انتخابگر' },
    { idx: 8, filename: 'shop.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'فروشگاه تخصصی محصولات هوم‌کر', desc: 'اسلایدر قیمت، فیلتر برند و دسته‌بندی، علاقه‌مندی‌ها و افزودن به سبد خرید' },
    { idx: 9, filename: 'shop-homecare.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'بوتیک مراقبت خانگی بعد از تراپی', desc: 'روتین‌های تخصصی حفظ ماندگاری کراتین، باندل ویژه و سوالات متداول' },
    { idx: 10, filename: 'product-detail.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'جزئیات محصول و انتخاب حجم', desc: 'انتخاب سایز، تعداد، مشخصات شیمیایی، نظرات خریداران و افزودن به سبد' },
    { idx: 11, filename: 'cart.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'سبد خرید هوشمند و نوبت‌های من', desc: 'مدیریت اقلام، اعمال کد تخفیف و امتیاز شکوفه، تایمر رزرو و تسویه' },
    { idx: 12, filename: 'payment-callback.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'رسید پرداخت بانکی و وضعیت تراکنش', desc: 'نمایش رسید شاپرک، دانلود تقویم ICS، حالت خطا و ارجاع به داشبورد' },
    { idx: 13, filename: 'auth.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'ورود و عضویت پیامکی اعضا', desc: 'ورود سریع OTP با تایمر معکوس و فرم ثبت‌نام اعضای باشگاه مشتریان' },
    { idx: 14, filename: 'user-dashboard.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'داشبورد کاربری و پرونده زیبایی مشتری', desc: 'نوبت فعال، سفارش‌ها، علاقه‌مندی‌های همگام‌شده و پرونده سلامت مو' },
    { idx: 15, filename: 'vip-club.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'باشگاه مشتریان VIP دختران صورتی', desc: 'سطوح وفاداری، دریافت جوایز با امتیاز شکوفه و تولید کد کوپن اختصاصی' },
    { idx: 16, filename: 'review-rewards.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'ثبت نظر و پاداش بازخورد', desc: 'امتیازدهی به خدمات سالن، ثبت دیدگاه در صف تایید CMS و دریافت ۲۰۰ امتیاز' },
    { idx: 17, filename: 'careers-models.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'ثبت‌نام مدل آموزشی و استخدام پرسنل', desc: 'آپلود تصاویر مو برای مدل ورکشاپ و فرم ارسال رزومه همکاری' },
    { idx: 18, filename: 'contact.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'تماس با ما، شعب VIP و مشاوره رایگان', desc: 'اطلاعات شعب فرشته و الهیه، آپلود عکس مو و ضمانت‌نامه ۱ ساله' },
    { idx: 19, filename: 'pwa-install.html', cat: 'customer', catName: 'مشتریان و فروشگاه', title: 'راهنمای نصب وب‌اپلیکیشن (PWA)', desc: 'آموزش نصب روی iOS و Android و فعال‌سازی نوتیفیکیشن یادآور' },

    // Academy & Content (7)
    { idx: 20, filename: 'courses.html', cat: 'academy', catName: 'آکادمی و محتوا', title: 'کاتالوگ دوره‌های آموزشی آکادمی', desc: 'فهرست مسترکلاس‌های حضوری، دوره‌های آنلاین LMS و ورکشاپ‌های آپدیت' },
    { idx: 21, filename: 'academy-player.html', cat: 'academy', catName: 'آکادمی و محتوا', title: 'سامانه آموزش مجازی و پلیر LMS', desc: 'پخش ویدیوی درسی با DRM، جزوه و یادداشت‌برداری، پرسش‌وپاسخ و تمرین عملی' },
    { idx: 22, filename: 'workshop-booking.html', cat: 'academy', catName: 'آکادمی و محتوا', title: 'ثبت‌نام ورکشاپ حضوری VIP و نقشه صندلی', desc: 'انتخاب صندلی ردیف VIP یا عمومی، محاسبه تخفیف نقدی و ثبت‌نام' },
    { idx: 23, filename: 'academy-exam.html', cat: 'academy', catName: 'آکادمی و محتوا', title: 'آزمون آنلاین نهایی و مدرک CPD', desc: 'آزمون ۲۰ سوالی تایمردار با فایل صوتی و چاپ گواهینامه بین‌المللی QAL' },
    { idx: 24, filename: 'gallery.html', cat: 'academy', catName: 'آکادمی و محتوا', title: 'گالری نمونه‌کارهای قبل و بعد', desc: 'آلبوم ماکرو نتایج واقعی با فیلتر تکنیک‌ها و لایت‌باکس پرونده تریکولوژی' },
    { idx: 25, filename: 'blog.html', cat: 'academy', catName: 'آکادمی و محتوا', title: 'مجله تخصصی تریکولوژی سوگند', desc: 'مقالات علمی مراقبت مو، فیلتر دسته‌بندی و عضویت خبرنامه' },
    { idx: 26, filename: 'blog-post.html', cat: 'academy', catName: 'آکادمی و محتوا', title: 'جزئیات مقاله مجله تریکولوژی', desc: 'پروتکل‌های علمی، سوالات متداول، ثبت دیدگاه و خرید محصول پیشنهادی' },

    // Admin & Operations Panel (16)
    { idx: 27, filename: 'admin-login.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'ورود پرسنل و مدیریت سالن', desc: 'احراز هویت نقش‌محور پرسنل، مدیریت ارشد و مستر آرتیست با 2FA' },
    { idx: 28, filename: 'admin-reception.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'داشبورد میز پذیرش و مدیریت روزانه', desc: 'نمودار درآمد، لیست نوبت‌های جاری، ثبت نوبت/هزینه و صدور مدرک' },
    { idx: 29, filename: 'admin-quick-booking.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'کنسول ثبت سریع نوبت اپراتوری', desc: 'استعلام CRM و ثبت نوبت تلفنی/حضوری در تقویم سالن زیر ۱۵ ثانیه' },
    { idx: 30, filename: 'admin-calendar.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'تقویم و جدول زمان‌بندی نوبت‌ها', desc: 'تایم‌لاین ستونی آرتیست‌ها، بلاک سانس ناهار و ویرایش نوبت‌ها' },
    { idx: 31, filename: 'admin-services.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'تعرفه خدمات سالن، بیعانه و کدهای تخفیف', desc: 'مدیریت کامل نرخ‌نامه خدمات، فعال‌سازی رزرو آنلاین و کمپین‌های تخفیف' },
    { idx: 32, filename: 'admin-orders.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'مدیریت سفارشات فروشگاه و ارسال', desc: 'پیگیری ۴۲ سفارش، تغییر وضعیت و کد رهگیری، چاپ لیبل A4 و خروجی اکسل' },
    { idx: 33, filename: 'admin-cms.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'مدیریت جامع محتوا و متون سایت (CMS)', desc: 'ویرایش تمام متون سایت، شعب، وبلاگ، گالری، دوره‌ها و تایید دیدگاه‌ها' },
    { idx: 34, filename: 'admin-roles.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'مدیریت مدیران و سطوح دسترسی (RBAC)', desc: 'تعریف پرسنل، ماتریس مجوزها، مسدودسازی حساب و گزارش ممیزی امنیتی' },
    { idx: 35, filename: 'pos-cashier.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'صندوق پوز فروش و صدور فاکتور', desc: 'انتخاب آیتم و مشتری CRM، اعمال تخفیف سطح باشگاه، شبیه‌ساز پوز و چاپ فاکتور' },
    { idx: 36, filename: 'client-crm.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'مدیریت مشتریان و لیست پرونده‌ها (CRM)', desc: 'جستجوی زنده کلاینت‌ها، آمار وفاداری و افتتاح پرونده جدید ۳۶۰ درجه' },
    { idx: 37, filename: 'client-profile.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'پرونده جامع ۳۶۰ درجه کلاینت', desc: 'سوئیچ پرونده، آنالیز تریکولوژی، تاریخچه فرمول مواد، آلبوم میکروسکوپی و ثبت جلسه' },
    { idx: 38, filename: 'staff-shifts.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'مدیریت شیفت‌ها و مرخصی پرسنل', desc: 'ماتریس هفتگی شیفت آرتیست‌ها، ثبت مرخصی ساعتی/روزانه و مسدودسازی سانس' },
    { idx: 39, filename: 'staff-portal.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'پورتال شخصی آرتیست و مسترها', desc: 'کرنومتر حضور، پورسانت لحظه‌ای، جدول کلاینت‌ها و آپلود عکس قبل/بعد' },
    { idx: 40, filename: 'staff-commission.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'تسویه‌حساب مالی و پورسانت پرسنل', desc: 'محاسبه دقیق درصد سهم و کسورات مواد، تسویه گروهی پایا و خروجی CSV بانکی' },
    { idx: 41, filename: 'inventory.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'مدیریت انبار و کنترل موجودی کالا', desc: 'پایش SKU، ورود فاکتور خرید، ویرایش موجودی، ثبت سفارش تامین و هشدار آلارم' },
    { idx: 42, filename: 'inventory-advanced.html', cat: 'admin', catName: 'پنل مدیریت و عملیات', title: 'پایش میلی‌گرمی و فرمولاسیون متریال', desc: 'شبیه‌ساز ترازوی بلوتوثی با دکمه TARE، اسکنر بارکد و لاگ ترکیب گرمی' }
  ];

  if (typeof window !== 'undefined') window.SOGAND_PAGES = PAGES;

  function toFa(num) {
    const d = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
    return String(num).replace(/\d/g, (c) => d[c]);
  }

  function getCurrentFilename() {
    const path = window.location.pathname;
    return path.substring(path.lastIndexOf('/') + 1) || 'index.html';
  }

  function initNavigator() {
    const currentFile = getCurrentFilename();

    const root = document.createElement('div');
    root.id = 'sogand-nav-widget';
    root.setAttribute('dir', 'rtl');
    root.className = 'fixed bottom-5 right-5 z-[99999] font-["Vazirmatn",sans-serif] text-right print:hidden';

    const trigger = document.createElement('button');
    trigger.id = 'sogand-nav-trigger';
    trigger.type = 'button';
    trigger.className = 'flex items-center gap-2.5 px-4 py-2.5 rounded-full bg-gradient-to-r from-[#d23284] to-[#b10e6b] text-white shadow-[0_8px_24px_rgba(210,50,132,0.4)] hover:shadow-[0_12px_32px_rgba(210,50,132,0.6)] hover:scale-105 active:scale-95 transition-all text-sm font-bold border border-white/30 backdrop-blur-md cursor-pointer';
    trigger.innerHTML = `
      <span class="text-base">🌸</span>
      <span>فهرست ۴۲ صفحه سامانه</span>
      <span class="bg-white/20 text-white text-[11px] px-2 py-0.5 rounded-full font-semibold">۴۲ صفحه</span>
    `;

    const modal = document.createElement('div');
    modal.id = 'sogand-nav-modal';
    modal.className = 'fixed inset-0 z-[100000] bg-black/60 backdrop-blur-md hidden items-center justify-center p-3 sm:p-6 transition-opacity duration-300';
    modal.innerHTML = `
      <div class="relative w-full max-w-4xl max-h-[90vh] bg-[#fff8f8] border border-[#d23284]/30 rounded-3xl shadow-[0_24px_60px_rgba(210,50,132,0.3)] flex flex-col overflow-hidden text-[#28161d]">
        <div class="p-5 sm:p-6 bg-gradient-to-r from-[#ffe8ee] via-[#fff0f3] to-[#ffe0ea] border-b border-[#debec8]/60 flex items-center justify-between gap-4">
          <div class="flex items-center gap-3">
            <div class="w-11 h-11 rounded-2xl bg-gradient-to-tr from-[#d23284] to-[#ffb0cd] flex items-center justify-center text-white text-xl shadow-md">🌸</div>
            <div>
              <h2 class="text-lg sm:text-xl font-bold text-[#28161d]">سالن و آکادمی سوگند (Gloss Dream)</h2>
              <p class="text-xs sm:text-sm text-[#574048]">مرکز راهبری سریع تمام ۴۲ صفحه عمومی، فروشگاه، آکادمی و پنل مدیریت</p>
            </div>
          </div>
          <button type="button" id="sogand-nav-close" class="w-9 h-9 rounded-full bg-white/80 hover:bg-white text-[#574048] hover:text-[#b10e6b] flex items-center justify-center text-xl font-bold shadow-sm transition-all border border-[#debec8] cursor-pointer">✕</button>
        </div>

        <div class="p-4 bg-white/70 border-b border-[#debec8]/40 flex flex-col sm:flex-row items-center justify-between gap-3">
          <div class="flex items-center gap-1.5 overflow-x-auto w-full sm:w-auto pb-1 sm:pb-0" id="sogand-nav-tabs">
            <button type="button" data-cat="all" class="sogand-tab-btn active px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-[#d23284] text-white shadow-sm whitespace-nowrap cursor-pointer">همه صفحات (۴۲)</button>
            <button type="button" data-cat="customer" class="sogand-tab-btn px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-white hover:bg-[#ffe8ee] text-[#574048] whitespace-nowrap cursor-pointer">مشتریان، خدمات و فروشگاه (۱۹)</button>
            <button type="button" data-cat="academy" class="sogand-tab-btn px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-white hover:bg-[#ffe8ee] text-[#574048] whitespace-nowrap cursor-pointer">آکادمی و محتوا (۷)</button>
            <button type="button" data-cat="admin" class="sogand-tab-btn px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-white hover:bg-[#ffe8ee] text-[#574048] whitespace-nowrap cursor-pointer">پنل مدیریت و عملیات (۱۶)</button>
          </div>
          <div class="relative w-full sm:w-64">
            <input type="text" id="sogand-nav-search" placeholder="جستجوی نام صفحه یا فایل..." class="w-full text-xs py-2 pr-9 pl-3 rounded-full bg-white border border-[#debec8] focus:border-[#d23284] focus:outline-none focus:ring-2 focus:ring-[#d23284]/20 text-[#28161d]" />
            <span class="absolute right-3 top-2.5 text-xs text-[#8b7079]">🔍</span>
          </div>
        </div>

        <div class="p-4 sm:p-6 overflow-y-auto max-h-[60vh] space-y-3" id="sogand-nav-grid"></div>

        <div class="p-3.5 bg-[#ffe8ee]/70 border-t border-[#debec8]/40 flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-[#574048]">
          <div class="flex items-center gap-2">
            <span class="inline-block w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
            <span>کلیه ۴۲ صفحه واکنش‌گرا، متصل به CMS مرکزی و هماهنگ</span>
          </div>
          <div class="text-[11px] text-[#574048]">
            میانبر: <kbd class="px-1.5 py-0.5 bg-white border border-[#debec8] rounded text-[#28161d]">Ctrl+K</kbd> برای باز کردن و <kbd class="px-1.5 py-0.5 bg-white border border-[#debec8] rounded text-[#28161d]">Esc</kbd> برای بستن
          </div>
        </div>
      </div>
    `;

    document.body.appendChild(root);
    root.appendChild(trigger);
    document.body.appendChild(modal);

    const grid = modal.querySelector('#sogand-nav-grid');
    const searchInput = modal.querySelector('#sogand-nav-search');
    const closeBtn = modal.querySelector('#sogand-nav-close');
    const tabs = modal.querySelectorAll('.sogand-tab-btn');

    let activeCategory = 'all';
    let searchQuery = '';

    function renderPages() {
      grid.innerHTML = '';
      const q = searchQuery.toLowerCase();
      const filtered = PAGES.filter((p) => {
        const matchCat = activeCategory === 'all' || p.cat === activeCategory;
        const matchSearch =
          !q ||
          p.title.toLowerCase().includes(q) ||
          p.desc.toLowerCase().includes(q) ||
          p.filename.toLowerCase().includes(q);
        return matchCat && matchSearch;
      });

      if (filtered.length === 0) {
        grid.innerHTML = '<div class="p-8 text-center text-[#574048] text-sm font-semibold">صفحه‌ای با این مشخصات یافت نشد!</div>';
        return;
      }

      filtered.forEach((p) => {
        const isCurrent = p.filename === currentFile || (currentFile === '' && p.filename === 'index.html');
        const card = document.createElement('a');
        card.href = p.filename;
        card.className = `group block p-4 rounded-2xl border transition-all text-right no-underline ${
          isCurrent
            ? 'bg-gradient-to-r from-[#ffe0ea] to-[#fff0f3] border-[#d23284] shadow-[0_4px_16px_rgba(210,50,132,0.15)] ring-1 ring-[#d23284]'
            : 'bg-white hover:bg-[#fff0f3] border-[#debec8]/60 hover:border-[#d23284]/40 hover:shadow-md'
        }`;

        card.innerHTML = `
          <div class="flex items-start justify-between gap-3">
            <div class="flex-1">
              <div class="flex items-center gap-2 flex-wrap mb-1">
                <span class="w-6 h-6 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-xs font-bold flex items-center justify-center">${toFa(p.idx)}</span>
                <span class="text-sm font-bold text-[#28161d] group-hover:text-[#b10e6b] transition-colors">${p.title}</span>
                <span class="text-[10px] px-2 py-0.5 rounded-full font-semibold ${
                  p.cat === 'customer'
                    ? 'bg-[#ffdad6]/70 text-[#7a574a]'
                    : p.cat === 'academy'
                    ? 'bg-[#ede9fe] text-[#38645c]'
                    : 'bg-[#ffd0bf]/70 text-[#795649]'
                }">${p.catName}</span>
                ${isCurrent ? '<span class="text-[10px] bg-emerald-100 text-emerald-800 font-bold px-2 py-0.5 rounded-full border border-emerald-300">صفحه کنونی شما</span>' : ''}
              </div>
              <p class="text-xs text-[#574048] line-clamp-1 mb-2">${p.desc}</p>
              <div class="flex items-center justify-between text-[11px] text-[#574048]">
                <code class="text-[10px] bg-[#fff8f8] px-1.5 py-0.5 rounded border border-[#debec8]/40 text-[#b10e6b]">${p.filename}</code>
                <span class="group-hover:translate-x-1 group-hover:text-[#b10e6b] font-semibold transition-transform">مشاهده صفحه ←</span>
              </div>
            </div>
          </div>
        `;
        grid.appendChild(card);
      });
    }

    function openModal() {
      modal.classList.remove('hidden');
      modal.classList.add('flex');
      renderPages();
      setTimeout(() => searchInput.focus(), 100);
    }

    function closeModal() {
      modal.classList.remove('flex');
      modal.classList.add('hidden');
    }

    trigger.addEventListener('click', openModal);
    closeBtn.addEventListener('click', closeModal);
    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeModal();
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && !modal.classList.contains('hidden')) closeModal();
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        if (modal.classList.contains('hidden')) openModal();
        else closeModal();
      }
    });

    searchInput.addEventListener('input', (e) => {
      searchQuery = e.target.value.trim();
      renderPages();
    });

    tabs.forEach((tab) => {
      tab.addEventListener('click', () => {
        tabs.forEach((t) => {
          t.classList.remove('active', 'bg-[#d23284]', 'text-white', 'shadow-sm');
          t.classList.add('bg-white', 'text-[#574048]');
        });
        tab.classList.remove('bg-white', 'text-[#574048]');
        tab.classList.add('active', 'bg-[#d23284]', 'text-white', 'shadow-sm');
        activeCategory = tab.getAttribute('data-cat');
        renderPages();
      });
    });

    renderPages();
  }

  function isDevNavEnabled() {
    try {
      return new URLSearchParams(window.location.search).get('devnav') === '1';
    } catch {
      return false;
    }
  }

  if (isDevNavEnabled()) {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', initNavigator);
    } else {
      initNavigator();
    }
  }
})();
