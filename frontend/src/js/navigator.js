/**
 * Sogand Salon & Academy (Gloss Dream) - Screen Navigator Widget
 * Enables instant switching and previewing across all 27 pixel-perfect screens.
 */
(function() {
  const PAGES = [
    // Customer Experience & Salon
    { idx: 11, filename: "index.html", cat: "customer", catName: "مشتریان و خدمات", title: "صفحه اصلی سالن و آکادمی", desc: "لندینگ پیج اصلی با معرفی لاین‌ها، بنتو گرید، رزرو آنلاین و باشگاه مشتریان" },
    { idx: 26, filename: "services.html", cat: "customer", catName: "مشتریان و خدمات", title: "کاتالوگ جامع خدمات و منوی زیبایی", desc: "لیست کامل لاین‌های احیا، رنگ، کوپ، ناخن، مژه و استایلینگ با تعرفه قیمت" },
    { idx: 3, filename: "service-detail.html", cat: "customer", catName: "مشتریان و خدمات", title: "جزئیات خدمت کراتین و احیای ابریشمی", desc: "اطلاعات تکمیلی، مراحل درمان شیشه‌ای، مواد ارگانیک، گارانتی و فرم رزرو" },
    { idx: 12, filename: "booking.html", cat: "customer", catName: "مشتریان و خدمات", title: "ویزارد ۴ مرحله‌ای رزرو نوبت آنلاین", desc: "انتخاب خدمت، انتخاب مستر و آرتیست، تقویم و ساعت، و درگاه پرداخت ودیعه" },
    { idx: 7, filename: "shop.html", cat: "customer", catName: "مشتریان و خدمات", title: "فروشگاه تخصصی محصولات و متریال مو", desc: "ماسک مو، روغن‌های درمانی، شامپوهای فاقد سولفات و متریال اورجینال" },
    { idx: 6, filename: "shop-homecare.html", cat: "customer", catName: "مشتریان و خدمات", title: "محصولات مراقبت خانگی بعد از تراپی", desc: "پکیج‌های هوم‌کر خانگی جهت حفظ ماندگاری یکساله کراتین و دکلره" },
    { idx: 14, filename: "product-detail.html", cat: "customer", catName: "مشتریان و خدمات", title: "جزئیات محصول اولاپلکس No.3", desc: "پرفکتور ترمیم پیوندهای دی‌سولفیدی مو، مشخصات مصرف، دیدگاه‌ها و خرید" },
    { idx: 1, filename: "cart.html", cat: "customer", catName: "مشتریان و خدمات", title: "سبد خرید هوشمند و نوبت‌های من", desc: "مدیریت سبد خرید کالاها، مشاهده نوبت‌های رزروشده و فاکتور نهایی" },
    { idx: 10, filename: "hair-quiz.html", cat: "customer", catName: "مشتریان و خدمات", title: "تست هوشمند مشاوره و آنالیز مو", desc: "کوئیز تریکولوژی دیجیتال، عارضه‌یابی تار مو و تجویز لاین مناسب" },
    { idx: 17, filename: "therapy-compare.html", cat: "customer", catName: "مشتریان و خدمات", title: "مقایسه زنده و هوشمند تراپی‌های مو", desc: "جدول تطبیقی تفاوت ماندگاری، درصد صافی و احیای کراتین، بوتاکس و پروتئین" },
    { idx: 21, filename: "bridal-packages.html", cat: "customer", catName: "مشتریان و خدمات", title: "پکیج‌های عروس و VIP گلَس دریم", desc: "سرویس‌های VIP فرمالیته، گریم عروس، شینیون ژورنالی و اسپا" },
    { idx: 20, filename: "vip-club.html", cat: "customer", catName: "مشتریان و خدمات", title: "باشگاه مشتریان VIP دختران صورتی", desc: "پرتال اعضای VIP، گردونه شانس، امتیازهای شکوفه و کوپن‌های اختصاصی" },
    { idx: 2, filename: "review-rewards.html", cat: "customer", catName: "مشتریان و خدمات", title: "ثبت نظر و پاداش باشگاه مشتریان", desc: "فرم ثبت تجربه مراجعین، امتیاز ستاره‌ای به مسترها و شارژ امتیاز شکوفه" },
    { idx: 19, filename: "pwa-install.html", cat: "customer", catName: "مشتریان و خدمات", title: "راهنمای نصب وب‌اپلیکیشن (PWA)", desc: "آموزش گام‌به‌گام نصب اپلیکیشن سالن در iOS و Android و اعلان‌های نوبت" },
    { idx: 25, filename: "careers-models.html", cat: "customer", catName: "مشتریان و خدمات", title: "ثبت‌نام مدل آموزشی و جذب همکار", desc: "فرم استخدام اساتید و دستیاران، و ثبت‌نام متقاضیان مدل رایگان خدمات" },

    // Academy & Education
    { idx: 4, filename: "academy-player.html", cat: "academy", catName: "آکادمی و آموزش", title: "پلتفرم دوره‌های تخصصی و پلیر ویدیویی", desc: "ال‌ام‌اس آکادمی، تماشای سرفصل‌های آموزشی با کیفیت 4K و یادداشت‌برداری" },
    { idx: 16, filename: "workshop-booking.html", cat: "academy", catName: "آکادمی و آموزش", title: "ثبت‌نام ورکشاپ حضوری VIP و رزرو صندلی", desc: "نقشه صندلی‌های سالن همایش، انتخاب جایگاه VIP، اعطای مدرک QAL انگلستان" },
    { idx: 24, filename: "academy-exam.html", cat: "academy", catName: "آکادمی و آموزش", title: "آزمون نهایی و ارسال پروژه عملی هنرجو", desc: "سامانه بارگذاری ژورنال مدل زنده هنرجویان و دریافت مدرک رسمی بین‌المللی" },

    // Admin, Staff & Inventory
    { idx: 5, filename: "admin-reception.html", cat: "admin", catName: "مدیریت و پرسنل", title: "داشبورد مدیریت و پذیرش سالن", desc: "میز پذیرش، صف نوبت‌های لحظه‌ای، وضعیت اشغال صندلی‌ها و درآمد روزانه" },
    { idx: 15, filename: "admin-calendar.html", cat: "admin", catName: "مدیریت و پرسنل", title: "تقویم نوبت‌دهی و زمان‌بندی سالن", desc: "تقویم ماهانه و روزانه رزروها، شیفت‌های سالن و وضعیت کنسلی‌ها" },
    { idx: 18, filename: "staff-shifts.html", cat: "admin", catName: "مدیریت و پرسنل", title: "تقویم شیفت و حضور پرسنل", desc: "جدول شیفت‌بندی مسترها، ساعات کاری، مرخصی‌ها و تقویم لاین‌ها" },
    { idx: 13, filename: "staff-portal.html", cat: "admin", catName: "مدیریت و پرسنل", title: "پنل اختصاصی پرسنل و آرتیست‌ها", desc: "کارتابل هر آرتیست با نوبت‌های امروز، آلبوم کارهای انجام‌شده و امتیاز مشتری" },
    { idx: 22, filename: "client-crm.html", cat: "admin", catName: "مدیریت و پرسنل", title: "مدیریت مشتریان و پرونده زیبایی CRM", desc: "تشکیل پرونده الکترونیک، سوابق حساسیت، فرمول رنگ قبلی و عکس‌های قبل/بعد" },
    { idx: 23, filename: "pos-cashier.html", cat: "admin", catName: "مدیریت و پرسنل", title: "صندوق، تسویه حضوری و صدور فاکتور", desc: "نرم‌افزار صندوق سالن، پرداخت کارتی، اعمال بن تخفیف و چاپ فاکتور رسمی" },
    { idx: 8, filename: "staff-commission.html", cat: "admin", catName: "مدیریت و پرسنل", title: "صندوق تسویه و پورسانت پرسنل", desc: "محاسبه درصد پورسانت هر مستر، سهم سالن، انعام و گزارش ماهانه دستمزد" },
    { idx: 9, filename: "inventory.html", cat: "admin", catName: "مدیریت و پرسنل", title: "مدیریت انبار متریال و موجودی مخازن", desc: "ثبت وزن میلی‌گرمی مواد مصرفی در هر سر، موجودی اکسیدان و هشدارهای انبار" },
    { idx: 27, filename: "inventory-advanced.html", cat: "admin", catName: "مدیریت و پرسنل", title: "مدیریت پیشرفته انبار متریال", desc: "داشبورد هوشمند استهلاک مواد، گزارش پرتی رنگ مو و نمودار مصرف هفتگی" }
  ];

  function getCurrentFilename() {
    const path = window.location.pathname;
    const name = path.substring(path.lastIndexOf('/') + 1) || 'index.html';
    return name;
  }

  function initNavigator() {
    const currentFile = getCurrentFilename();

    // Container
    const root = document.createElement('div');
    root.id = 'sogand-nav-widget';
    root.setAttribute('dir', 'rtl');
    root.className = 'fixed bottom-5 right-5 z-[99999] font-["Vazirmatn",sans-serif] text-right';

    // Trigger Button
    const trigger = document.createElement('button');
    trigger.id = 'sogand-nav-trigger';
    trigger.className = 'flex items-center gap-2.5 px-4 py-2.5 rounded-full bg-gradient-to-r from-[#d23284] to-[#b10e6b] text-white shadow-[0_8px_24px_rgba(210,50,132,0.4)] hover:shadow-[0_12px_32px_rgba(210,50,132,0.6)] hover:scale-105 active:scale-95 transition-all text-sm font-bold border border-white/30 backdrop-blur-md cursor-pointer';
    trigger.innerHTML = `
      <span class="text-base animate-bounce">🌸</span>
      <span>فهرست ۲۷ صفحه طرح</span>
      <span class="bg-white/20 text-white text-[11px] px-2 py-0.5 rounded-full font-semibold">۲۷ صفحه</span>
    `;

    // Modal Overlay & Drawer
    const modal = document.createElement('div');
    modal.id = 'sogand-nav-modal';
    modal.className = 'fixed inset-0 z-[100000] bg-black/60 backdrop-blur-md hidden items-center justify-center p-3 sm:p-6 transition-opacity duration-300';
    modal.innerHTML = `
      <div class="relative w-full max-w-4xl max-h-[90vh] bg-[#fff8f8] border border-[#d23284]/30 rounded-3xl shadow-[0_24px_60px_rgba(210,50,132,0.3)] flex flex-col overflow-hidden text-[#28161d]">
        <!-- Header -->
        <div class="p-5 sm:p-6 bg-gradient-to-r from-[#ffe8ee] via-[#fff0f3] to-[#ffe0ea] border-b border-[#debec8]/60 flex items-center justify-between gap-4">
          <div class="flex items-center gap-3">
            <div class="w-11 h-11 rounded-2xl bg-gradient-to-tr from-[#d23284] to-[#ffb0cd] flex items-center justify-center text-white text-xl shadow-md">
              🌸
            </div>
            <div>
              <h2 class="text-lg sm:text-xl font-bold text-[#28161d]">سالن و آکادمی سوگند (Gloss Dream)</h2>
              <p class="text-xs sm:text-sm text-[#574048]">طراحی کامل و پیکسل به پیکسل ۲۷ صفحه تخصصی بر اساس دیزاین سیستم</p>
            </div>
          </div>
          <button id="sogand-nav-close" class="w-9 h-9 rounded-full bg-white/80 hover:bg-white text-[#574048] hover:text-[#b10e6b] flex items-center justify-center text-xl font-bold shadow-sm transition-all border border-[#debec8]">
            ✕
          </button>
        </div>

        <!-- Filter Bar -->
        <div class="p-4 bg-white/70 border-b border-[#debec8]/40 flex flex-col sm:flex-row items-center justify-between gap-3">
          <!-- Category Tabs -->
          <div class="flex items-center gap-1.5 overflow-x-auto w-full sm:w-auto pb-1 sm:pb-0" id="sogand-nav-tabs">
            <button data-cat="all" class="sogand-tab-btn active px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-[#d23284] text-white shadow-sm">
              همه صفحات (۲۷)
            </button>
            <button data-cat="customer" class="sogand-tab-btn px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-white hover:bg-[#ffe8ee] text-[#574048]">
              مشتریان و خدمات (۱۵)
            </button>
            <button data-cat="academy" class="sogand-tab-btn px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-white hover:bg-[#ffe8ee] text-[#574048]">
              آکادمی و آموزش (۴)
            </button>
            <button data-cat="admin" class="sogand-tab-btn px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-white hover:bg-[#ffe8ee] text-[#574048]">
              مدیریت و پرسنل (۸)
            </button>
          </div>

          <!-- Search Input -->
          <div class="relative w-full sm:w-64">
            <input type="text" id="sogand-nav-search" placeholder="جستجوی صفحه..." class="w-full text-xs py-2 pr-9 pl-3 rounded-full bg-white border border-[#debec8] focus:border-[#d23284] focus:outline-none focus:ring-2 focus:ring-[#d23284]/20 text-[#28161d]" />
            <span class="absolute right-3 top-2.5 text-xs text-[#8b7079]">🔍</span>
          </div>
        </div>

        <!-- Pages Grid -->
        <div class="p-4 sm:p-6 overflow-y-auto max-h-[60vh] space-y-3" id="sogand-nav-grid">
          <!-- Dynamically Populated -->
        </div>

        <!-- Footer -->
        <div class="p-3.5 bg-[#ffe8ee]/70 border-t border-[#debec8]/40 flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-[#574048]">
          <div class="flex items-center gap-2">
            <span class="inline-block w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
            <span>۲۷ صفحه آماده، واکنش‌گرا و متصل به ناوبری سراسری</span>
          </div>
          <div class="text-[11px] text-[#8b7079]">
            راهنما: با فشردن کلید <kbd class="px-1.5 py-0.5 bg-white border border-[#debec8] rounded text-[#28161d]">Esc</kbd> یا دکمه بالا پنجره بسته می‌شود.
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
      const filtered = PAGES.filter(p => {
        const matchCat = (activeCategory === 'all' || p.cat === activeCategory);
        const matchSearch = (!searchQuery || p.title.includes(searchQuery) || p.desc.includes(searchQuery) || p.filename.includes(searchQuery));
        return matchCat && matchSearch;
      });

      if (filtered.length === 0) {
        grid.innerHTML = `
          <div class="p-8 text-center text-[#8b7079] text-sm">
            صفحه‌ای با این مشخصات یافت نشد!
          </div>
        `;
        return;
      }

      filtered.forEach(p => {
        const isCurrent = (p.filename === currentFile || (currentFile === '' && p.filename === 'index.html'));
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
                <span class="w-6 h-6 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-xs font-bold flex items-center justify-center">
                  ${p.idx}
                </span>
                <span class="text-sm font-bold text-[#28161d] group-hover:text-[#b10e6b] transition-colors">
                  ${p.title}
                </span>
                <span class="text-[10px] px-2 py-0.5 rounded-full ${
                  p.cat === 'customer' ? 'bg-[#ffdad6]/60 text-[#7a574a]' :
                  p.cat === 'academy' ? 'bg-[#ede9fe] text-[#38645c]' :
                  'bg-[#ffd0bf]/60 text-[#795649]'
                }">
                  ${p.catName}
                </span>
                ${isCurrent ? '<span class="text-[10px] bg-emerald-100 text-emerald-800 font-bold px-2 py-0.5 rounded-full border border-emerald-300">صفحه کنونی شما</span>' : ''}
              </div>
              <p class="text-xs text-[#574048] line-clamp-1 mb-2">${p.desc}</p>
              <div class="flex items-center justify-between text-[11px] text-[#8b7079]">
                <code class="text-[10px] bg-[#fff8f8] px-1.5 py-0.5 rounded border border-[#debec8]/40 text-[#b10e6b]">${p.filename}</code>
                <span class="group-hover:translate-x-1 group-hover:text-[#b10e6b] font-medium transition-transform">
                  مشاهده صفحه ←
                </span>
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
      if (e.key === 'Escape' && !modal.classList.contains('hidden')) {
        closeModal();
      }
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

    tabs.forEach(tab => {
      tab.addEventListener('click', () => {
        tabs.forEach(t => {
          t.classList.remove('active', 'bg-[#d23284]', 'text-white', 'shadow-sm');
          t.classList.add('bg-white', 'text-[#574048]');
        });
        tab.classList.remove('bg-white', 'text-[#574048]');
        tab.classList.add('active', 'bg-[#d23284]', 'text-white', 'shadow-sm');
        activeCategory = tab.getAttribute('data-cat');
        renderPages();
      });
    });

    // Render initially
    renderPages();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initNavigator);
  } else {
    initNavigator();
  }
})();
