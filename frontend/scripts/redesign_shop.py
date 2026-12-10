import re

with open('frontend/shop.html', 'r', encoding='utf-8') as f:
    orig = f.read()

# Extract head and header
head_end = orig.find('</head>')
head = orig[:head_end+7]

# Clean up header comments
header_match = re.search(r'(<header class="app-header.*?<!-- UNIFIED PUBLIC MAIN CONTAINER)', orig, re.DOTALL)
header_html = header_match.group(1).replace('<!-- UNIFIED PUBLIC MAIN CONTAINER', '').strip()

# Clean up any multiple header comments
header_clean = re.sub(r'(<!-- 1\. PERSISTENT STICKY HEADER.*?-->\s*)+', '<!-- PERSISTENT STICKY HEADER -->\n  ', header_html)

# Extract footer
footer_match = re.search(r'(<footer class="app-footer.*?</footer>)', orig, re.DOTALL)
footer_html = footer_match.group(1).strip()

new_shop_body_tmpl = '''__HEADER__

  <!-- UNIFIED PUBLIC MAIN CONTAINER (Apple / Linear Standard) -->
  <main class="app-main flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 relative z-10">
    
    <!-- 1. FULL-WIDTH HERO BANNER (spans full max-w-7xl) -->
    <div class="w-full mb-8 bg-gradient-to-r from-pink-50/80 via-white to-pink-50/60 p-6 sm:p-10 rounded-2xl border border-[#debec8]/40 shadow-sm text-right space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-xs font-semibold mb-2">
            <span class="w-2 h-2 rounded-full bg-[#d23284] animate-pulse"></span>
            <span>محصولات ۱۰۰٪ اورجینال سالنی با برچسب اصالت تریکولوژی</span>
          </div>
          <h1 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold text-[#28161d] leading-tight">
            بوتیک تخصصی هوم‌کر و مراقبت خانگی مو
          </h1>
          <p class="text-sm sm:text-base text-[#574048] max-w-2xl mt-1 leading-relaxed">
            محصولات تاییدشده توسط اساتید آکادمی سوگند جهت افزایش ماندگاری کراتین، بوتاکس، رنگ و لایت تا ۲ برابر.
          </p>
        </div>
      </div>

      <!-- Live Search Input & Quick Search Tags -->
      <div class="w-full max-w-3xl space-y-3">
        <div class="relative flex items-center">
          <input type="text" id="shopSearchInput" placeholder="جستجوی نام محصول، برند (اولاپلکس، کراستاس...)، یا نوع نیاز مو..." class="placeholder:text-slate-400 w-full h-12 pr-12 pl-4 rounded-xl bg-white border border-[#debec8] text-sm text-[#28161d] focus:outline-none focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 shadow-sm transition-all" />
          <span class="material-symbols-outlined absolute right-4 text-slate-400 text-[22px]">search</span>
        </div>
        
        <div class="flex items-center gap-2 flex-wrap text-xs text-[#574048]">
          <span class="font-bold text-[#28161d]">بیشترین جستجوها:</span>
          <button type="button" class="quick-search-btn px-2.5 py-1 rounded-full bg-white border border-slate-200 hover:border-[#d23284] hover:text-[#b10e6b] transition-colors cursor-pointer" data-term="شامپو">شامپو بدون سولفات</button>
          <button type="button" class="quick-search-btn px-2.5 py-1 rounded-full bg-white border border-slate-200 hover:border-[#d23284] hover:text-[#b10e6b] transition-colors cursor-pointer" data-term="آرگان">روغن آرگان خالص</button>
          <button type="button" class="quick-search-btn px-2.5 py-1 rounded-full bg-white border border-slate-200 hover:border-[#d23284] hover:text-[#b10e6b] transition-colors cursor-pointer" data-term="کلاژن">ماسک کلاژن برزیلی</button>
          <button type="button" class="quick-search-btn px-2.5 py-1 rounded-full bg-white border border-slate-200 hover:border-[#d23284] hover:text-[#b10e6b] transition-colors cursor-pointer" data-term="اولاپلکس">اولاپلکس No.3</button>
        </div>
      </div>

      <!-- 3 Trust Feature Cards -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 pt-4 border-t border-[#debec8]/40">
        <div class="flex items-center gap-3 bg-white/80 p-3.5 rounded-xl border border-slate-100">
          <span class="w-10 h-10 rounded-full bg-emerald-50 text-emerald-800 flex items-center justify-center shrink-0">
            <span class="material-symbols-outlined text-[22px]">verified</span>
          </span>
          <div class="text-right">
            <span class="text-sm font-bold text-[#28161d] block">ضمانت ۱۰۰٪ اصالت کالا</span>
            <span class="text-xs text-[#574048]">واردات مستقیم و بارکد رجیستری</span>
          </div>
        </div>

        <div class="flex items-center gap-3 bg-white/80 p-3.5 rounded-xl border border-slate-100">
          <span class="w-10 h-10 rounded-full bg-pink-50 text-[#b10e6b] flex items-center justify-center shrink-0">
            <span class="material-symbols-outlined text-[22px]">local_shipping</span>
          </span>
          <div class="text-right">
            <span class="text-sm font-bold text-[#28161d] block">ارسال سریع ۲ ساعته در تهران</span>
            <span class="text-xs text-[#574048]">بسته‌بندی امن و محرمانه VIP</span>
          </div>
        </div>

        <div class="flex items-center gap-3 bg-white/80 p-3.5 rounded-xl border border-slate-100">
          <span class="w-10 h-10 rounded-full bg-purple-50 text-purple-700 flex items-center justify-center shrink-0">
            <span class="material-symbols-outlined text-[22px]">card_giftcard</span>
          </span>
          <div class="text-right">
            <span class="text-sm font-bold text-[#28161d] block">امتیاز باشگاه مشتریان</span>
            <span class="text-xs text-[#574048]">دریافت بن تخفیف با هر خرید</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 2. CATEGORY ROUTINE PILLS (Part 1.1 Arrow 1 Fix: Full RTL flex-wrap, No Clipping) -->
    <div class="mb-8 w-full space-y-3 text-right">
      <div class="flex items-center justify-between">
        <h2 class="text-base sm:text-lg font-bold text-slate-800 flex items-center gap-2">
          <span class="material-symbols-outlined text-[#d23284] text-[20px]">category</span>
          <span>روتین‌های تخصصی بر اساس نیاز موی شما</span>
        </h2>
        <span class="text-xs text-slate-500 font-semibold" id="categorySubtitle">۸ محصول فعال</span>
      </div>

      <div class="flex flex-wrap items-center justify-start gap-2.5" id="categoryPillsContainer">
        <button type="button" data-category="all" class="category-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-bold bg-[#d23284] text-white shadow-xs transition-all whitespace-nowrap cursor-pointer">
          همه محصولات (۸)
        </button>
        <button type="button" data-category="keratin" class="category-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-all whitespace-nowrap cursor-pointer">
          مراقبت بعد از کراتین و پروتئین (۳)
        </button>
        <button type="button" data-category="color" class="category-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-all whitespace-nowrap cursor-pointer">
          تثبیت رنگ و لایت ضدزردی (۱)
        </button>
        <button type="button" data-category="oil" class="category-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-all whitespace-nowrap cursor-pointer">
          روغن‌های ارگانیک و سرم درخشش (۱)
        </button>
        <button type="button" data-category="curly" class="category-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-all whitespace-nowrap cursor-pointer">
          روتین موهای فر و مجعد Curly Method (۱)
        </button>
        <button type="button" data-category="scalp" class="category-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-all whitespace-nowrap cursor-pointer">
          اسکراب و لایه‌بردار اسکالپ (۱)
        </button>
      </div>
    </div>

    <!-- 3. SIDEBAR + PRODUCT GRID (12-Column CSS Grid) -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start w-full">
      
      <!-- RIGHT FILTER SIDEBAR (lg:col-span-3 sticky top-24) (Arrow 3 & Arrow 5) -->
      <aside class="lg:col-span-3 sticky top-24 space-y-6">
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 text-right">
          
          <!-- Filter Header -->
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-[20px] text-[#d23284]">tune</span>
              <span class="font-bold text-sm text-slate-800">فیلترهای هوشمند</span>
            </div>
            <button type="button" id="clearFiltersBtn" class="text-xs text-[#d23284] hover:text-[#b0246b] hover:underline font-bold cursor-pointer">پاک کردن همه</button>
          </div>

          <!-- Brand Checkboxes (Part 1.2 Arrow 3) -->
          <div class="space-y-3">
            <span class="text-xs font-bold text-slate-800 block">برندهای سالنی معتبر</span>
            <div class="space-y-1.5" id="brandFilterList">
              <label class="flex items-center justify-between gap-2 px-2.5 py-1.5 rounded-xl hover:bg-[#fff5f8] text-xs cursor-pointer transition-colors group">
                <div class="flex items-center gap-2.5">
                  <input type="checkbox" value="olaplex" checked class="brand-checkbox w-4 h-4 rounded border-slate-300 text-[#d23284] focus:ring-[#d23284] accent-[#d23284] cursor-pointer" />
                  <span class="font-medium text-slate-700 group-hover:text-[#d23284] transition-colors">Olaplex (اولاپلکس آمریکا)</span>
                </div>
                <span class="text-[11px] text-slate-400 bg-slate-100 group-hover:bg-pink-100 group-hover:text-[#d23284] px-2 py-0.5 rounded-full font-sans transition-colors">۱</span>
              </label>

              <label class="flex items-center justify-between gap-2 px-2.5 py-1.5 rounded-xl hover:bg-[#fff5f8] text-xs cursor-pointer transition-colors group">
                <div class="flex items-center gap-2.5">
                  <input type="checkbox" value="honma" checked class="brand-checkbox w-4 h-4 rounded border-slate-300 text-[#d23284] focus:ring-[#d23284] accent-[#d23284] cursor-pointer" />
                  <span class="font-medium text-slate-700 group-hover:text-[#d23284] transition-colors">Honma Tokyo (هونما توکیو)</span>
                </div>
                <span class="text-[11px] text-slate-400 bg-slate-100 group-hover:bg-pink-100 group-hover:text-[#d23284] px-2 py-0.5 rounded-full font-sans transition-colors">۱</span>
              </label>

              <label class="flex items-center justify-between gap-2 px-2.5 py-1.5 rounded-xl hover:bg-[#fff5f8] text-xs cursor-pointer transition-colors group">
                <div class="flex items-center gap-2.5">
                  <input type="checkbox" value="moroccanoil" checked class="brand-checkbox w-4 h-4 rounded border-slate-300 text-[#d23284] focus:ring-[#d23284] accent-[#d23284] cursor-pointer" />
                  <span class="font-medium text-slate-700 group-hover:text-[#d23284] transition-colors">Moroccanoil (موروکان‌اویل)</span>
                </div>
                <span class="text-[11px] text-slate-400 bg-slate-100 group-hover:bg-pink-100 group-hover:text-[#d23284] px-2 py-0.5 rounded-full font-sans transition-colors">۱</span>
              </label>

              <label class="flex items-center justify-between gap-2 px-2.5 py-1.5 rounded-xl hover:bg-[#fff5f8] text-xs cursor-pointer transition-colors group">
                <div class="flex items-center gap-2.5">
                  <input type="checkbox" value="k-pro" checked class="brand-checkbox w-4 h-4 rounded border-slate-300 text-[#d23284] focus:ring-[#d23284] accent-[#d23284] cursor-pointer" />
                  <span class="font-medium text-slate-700 group-hover:text-[#d23284] transition-colors">K-Pro Brasil (کی‌پرو برزیل)</span>
                </div>
                <span class="text-[11px] text-slate-400 bg-slate-100 group-hover:bg-pink-100 group-hover:text-[#d23284] px-2 py-0.5 rounded-full font-sans transition-colors">۱</span>
              </label>

              <label class="flex items-center justify-between gap-2 px-2.5 py-1.5 rounded-xl hover:bg-[#fff5f8] text-xs cursor-pointer transition-colors group">
                <div class="flex items-center gap-2.5">
                  <input type="checkbox" value="floractive" checked class="brand-checkbox w-4 h-4 rounded border-slate-300 text-[#d23284] focus:ring-[#d23284] accent-[#d23284] cursor-pointer" />
                  <span class="font-medium text-slate-700 group-hover:text-[#d23284] transition-colors">Floractive (فلوراکتیو نانو)</span>
                </div>
                <span class="text-[11px] text-slate-400 bg-slate-100 group-hover:bg-pink-100 group-hover:text-[#d23284] px-2 py-0.5 rounded-full font-sans transition-colors">۱</span>
              </label>

              <label class="flex items-center justify-between gap-2 px-2.5 py-1.5 rounded-xl hover:bg-[#fff5f8] text-xs cursor-pointer transition-colors group">
                <div class="flex items-center gap-2.5">
                  <input type="checkbox" value="kerastase" checked class="brand-checkbox w-4 h-4 rounded border-slate-300 text-[#d23284] focus:ring-[#d23284] accent-[#d23284] cursor-pointer" />
                  <span class="font-medium text-slate-700 group-hover:text-[#d23284] transition-colors">Kérastase (کراتاس فرانسه)</span>
                </div>
                <span class="text-[11px] text-slate-400 bg-slate-100 group-hover:bg-pink-100 group-hover:text-[#d23284] px-2 py-0.5 rounded-full font-sans transition-colors">۲</span>
              </label>

              <label class="flex items-center justify-between gap-2 px-2.5 py-1.5 rounded-xl hover:bg-[#fff5f8] text-xs cursor-pointer transition-colors group">
                <div class="flex items-center gap-2.5">
                  <input type="checkbox" value="gloss-dream" checked class="brand-checkbox w-4 h-4 rounded border-slate-300 text-[#d23284] focus:ring-[#d23284] accent-[#d23284] cursor-pointer" />
                  <span class="font-medium text-slate-700 group-hover:text-[#d23284] transition-colors">Gloss Dream (کالکشن ابریشم)</span>
                </div>
                <span class="text-[11px] text-slate-400 bg-slate-100 group-hover:bg-pink-100 group-hover:text-[#d23284] px-2 py-0.5 rounded-full font-sans transition-colors">۱</span>
              </label>
            </div>
          </div>

          <!-- Price Range Slider (Part 1.2 Arrow 3 Fix: Pure Persian Digits & Connected Track) -->
          <div class="space-y-3 pt-4 border-t border-slate-100">
            <div class="flex items-center justify-between text-xs">
              <span class="font-bold text-slate-800">محدوده قیمت:</span>
              <span id="priceSliderValue" class="text-[#d23284] font-extrabold font-sans">تا ۴,۵۰۰,۰۰۰ تومان</span>
            </div>
            
            <div class="relative py-2">
              <input type="range" id="priceRangeInput" min="500000" max="3500000" step="50000" value="3500000" class="w-full accent-[#d23284] cursor-pointer h-2 bg-slate-200 rounded-lg appearance-none transition-all" />
            </div>

            <div class="flex justify-between text-[11px] text-slate-400 font-sans">
              <span>۳۵۰ هزار</span>
              <span>۴,۵۰۰,۰۰۰ تومان</span>
            </div>
          </div>

          <!-- Smart Hair Quiz Promo Box (Part 1.2 Arrow 5 Fix: Gorgeous Gradient Card) -->
          <div class="bg-gradient-to-br from-[#fff0f6] to-[#ffe4ef] border border-[#f5c2da] rounded-2xl p-5 text-center shadow-sm space-y-3">
            <div class="w-12 h-12 rounded-2xl bg-white text-[#d23284] shadow-xs flex items-center justify-center mx-auto ring-4 ring-[#d23284]/15">
              <span class="material-symbols-outlined text-[26px]">psychology_alt</span>
            </div>
            <div>
              <h3 class="text-xs font-bold text-slate-900">مشاوره رایگان انتخاب محصول</h3>
              <p class="text-[11px] text-slate-600 mt-1 leading-relaxed">
                نمی‌دانید کدام هوم‌کر مناسب ساقه موهای شماست؟ با هوش مصنوعی آکادمی سوگند تست بدهید.
              </p>
            </div>
            <a href="hair-quiz.html" class="inline-flex items-center justify-center gap-1.5 w-full py-2.5 rounded-xl bg-[#d23284] text-white hover:bg-[#b0246b] text-xs font-bold transition-all shadow-xs cursor-pointer">
              <span>شروع تست هوشمند مو</span>
              <span class="material-symbols-outlined text-[16px]">arrow_back</span>
            </a>
          </div>

        </div>
      </aside>

      <!-- LEFT PRODUCT LISTING (lg:col-span-9 space-y-6) (Arrow 2 & Arrow 4) -->
      <div class="lg:col-span-9 space-y-6">
        
        <!-- Sort & Filter Toolbar (Part 1.1 Arrow 2 Fix: Modern Segmented Control) -->
        <div class="bg-white p-4 rounded-2xl border border-slate-200/80 shadow-xs flex flex-col sm:flex-row items-center justify-between gap-4 text-right">
          <div class="flex items-center gap-2.5 flex-wrap text-xs sm:text-sm" id="shopSortToolbar">
            <span class="text-slate-600 font-semibold whitespace-nowrap">مرتب‌سازی:</span>
            <div class="inline-flex items-center gap-1 p-1 bg-slate-100 rounded-xl border border-slate-200/60">
              <button type="button" data-sort="bestselling" class="shop-sort-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-[#d23284] text-white shadow-xs transition-all cursor-pointer whitespace-nowrap">
                پرفروش‌ترین‌ها
              </button>
              <button type="button" data-sort="newest" class="shop-sort-btn px-3 py-1.5 rounded-lg text-xs font-medium text-slate-600 hover:text-slate-900 transition-all cursor-pointer whitespace-nowrap">
                جدیدترین
              </button>
              <button type="button" data-sort="price-asc" class="shop-sort-btn px-3 py-1.5 rounded-lg text-xs font-medium text-slate-600 hover:text-slate-900 transition-all cursor-pointer whitespace-nowrap">
                ارزان‌ترین
              </button>
              <button type="button" data-sort="price-desc" class="shop-sort-btn px-3 py-1.5 rounded-lg text-xs font-medium text-slate-600 hover:text-slate-900 transition-all cursor-pointer whitespace-nowrap">
                گران‌ترین
              </button>
            </div>
          </div>
          <span class="text-xs text-slate-500 font-medium" id="productCountBadge">نمایش ۸ از ۸ محصول هوم‌کر</span>
        </div>

        <!-- Product Cards Grid (Part 1.3 Arrow 4 Fix: Clean White Cards, Badges & CTA) -->
        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-6" id="productsGrid">
          
          <!-- Card 1: Olaplex No.3 -->
          <article class="product-card bg-white rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-lg transition-all duration-300 p-4 flex flex-col justify-between relative group overflow-hidden" data-id="1" data-brand="olaplex" data-category="keratin" data-price="1790000" data-rating="4.9" data-sales="980">
            <!-- Top Badges -->
            <div class="absolute top-3 right-3 z-20 flex flex-col gap-1 items-start">
              <span class="bg-[#d23284] text-white text-[11px] font-bold px-2.5 py-0.5 rounded-lg shadow-xs whitespace-nowrap">پیشنهاد مستر ✨</span>
              <span class="bg-teal-50 text-teal-800 border border-teal-200 text-[10px] font-semibold px-2 py-0.5 rounded-md whitespace-nowrap">اصالت تضمینی</span>
            </div>
            
            <button type="button" aria-label="افزودن به علاقه‌مندی‌ها" class="absolute top-3 left-3 z-20 w-8 h-8 rounded-full bg-white/90 backdrop-blur-md text-slate-400 hover:text-[#d23284] hover:bg-white flex items-center justify-center transition-colors shadow-xs cursor-pointer">
              <span class="material-symbols-outlined text-[18px]">favorite</span>
            </button>

            <!-- Image Holder -->
            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-50 mb-3 flex items-center justify-center group-hover:scale-[1.02] transition-transform duration-300">
              <img class="w-full h-full object-cover" data-alt="Olaplex No.3 Hair Perfector" src="https://lh3.googleusercontent.com/aida-public/AB6AXuA43Y1rTOTRXrEM0OpXQeSA96gDp3hWEVuLFvhb62u_o4j-M9IRGTJHs2244cQljUcvyYStezQfYBAlD3wOQJKfOx1K3YcQig2viwpeZhsGO6xJ4pKpSRNK02JswwRpORoyAhtvLi2fjYe9CLEyPR-MHtySzdnFC0WHye1n8LUNeF_vrdL481bs1AFZlSxBiaeVq3UvZtpUUsAf9qOQ-nPjmz2RdTtyVrhcUEtUvUnBzjQI8g7H7JHd5w" />
            </div>

            <!-- Product Info -->
            <div class="flex flex-col text-right gap-1.5 flex-1 justify-between">
              <div>
                <span class="text-[11px] text-[#d23284] font-bold tracking-wider block">OLAPLEX CALIFORNIA</span>
                <h3 class="font-bold text-sm text-slate-800 line-clamp-1 group-hover:text-[#d23284] transition-colors mt-0.5">
                  کرم پرفکتور ترمیم پیوندهای مو No.3 Hair Perfector
                </h3>
                <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed mt-1">
                  بازسازی ساختار گوگردی موهای آسیب‌دیده ناشی از دکلره با ماده فعال انحصاری بیس-آمینوپروپیل.
                </p>
              </div>

              <!-- Rating & Volume -->
              <div class="flex items-center justify-between text-right my-2 pt-2 border-t border-slate-100 text-xs">
                <div class="flex items-center gap-1">
                  <span class="text-amber-500 text-xs font-bold">★</span>
                  <span class="font-bold text-slate-800">۴.۹</span>
                  <span class="text-slate-400 text-[11px]">(۱۲۴ نظر)</span>
                </div>
                <span class="bg-slate-100 text-slate-600 px-2 py-0.5 rounded-md text-[11px]">حجم: ۱۰۰ میلی‌لیتر</span>
              </div>

              <!-- Price Area & Loyalty Reward Badge -->
              <div class="flex items-baseline justify-between mt-1">
                <div class="flex flex-col text-right">
                  <span class="text-xs text-slate-400 line-through">۱,۹۸۰,۰۰۰ تومان</span>
                  <div class="flex items-center gap-1">
                    <span class="text-base font-extrabold text-[#d23284]">۱,۷۹۰,۰۰۰</span>
                    <span class="text-xs text-slate-500 font-medium">تومان</span>
                  </div>
                </div>
                <span class="bg-[#fff0f6] text-[#a81c64] font-bold text-xs px-2.5 py-1 rounded-lg flex items-center gap-1">
                  <span>+۸۵ امتیاز شکوفه</span>
                  <span>🌸</span>
                </span>
              </div>

              <!-- Add to Cart CTA -->
              <button type="button" onclick="addToCart('کرم پرفکتور اولاپلکس No.3')" class="mt-3 w-full bg-[#d23284] text-white hover:bg-[#b0246b] py-2.5 rounded-xl text-xs sm:text-sm font-semibold transition-all shadow-xs flex items-center justify-center gap-2 cursor-pointer active:scale-98">
                <span class="material-symbols-outlined text-[18px]">shopping_bag</span>
                <span>افزودن به سبد خرید</span>
              </button>
            </div>
          </article>

          <!-- Card 2: Honma Tokyo Sulfate Free Shampoo -->
          <article class="product-card bg-white rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-lg transition-all duration-300 p-4 flex flex-col justify-between relative group overflow-hidden" data-id="2" data-brand="honma" data-category="keratin" data-price="1080000" data-rating="5.0" data-sales="1420">
            <div class="absolute top-3 right-3 z-20 flex flex-col gap-1 items-start">
              <span class="bg-[#d23284] text-white text-[11px] font-bold px-2.5 py-0.5 rounded-lg shadow-xs whitespace-nowrap">پرفروش‌ترین سالن 👑</span>
              <span class="bg-amber-50 text-amber-800 border border-amber-200 text-[10px] font-semibold px-2 py-0.5 rounded-md whitespace-nowrap">بدون سولفات و نمک</span>
            </div>
            
            <button type="button" aria-label="افزودن به علاقه‌مندی‌ها" class="absolute top-3 left-3 z-20 w-8 h-8 rounded-full bg-white/90 backdrop-blur-md text-slate-400 hover:text-[#d23284] hover:bg-white flex items-center justify-center transition-colors shadow-xs cursor-pointer">
              <span class="material-symbols-outlined text-[18px]">favorite</span>
            </button>

            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-50 mb-3 flex items-center justify-center group-hover:scale-[1.02] transition-transform duration-300">
              <img class="w-full h-full object-cover" data-alt="Honma Tokyo Post-Keratin Shampoo" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBPtLe_i_d_kkhtM6QRv4_gM8fDhUHPJIQ7IIIywrYlCOOTtidvVZugOEK3MP18oRC4pOW8ci6oTDEOsjV8LjAXaKtogo7ZLQ9zj_onOf6v0Ikp5L8QI0k3sDngTRXfG9ydgrsZHyMCyuuMt74sT9B_h-qPgbo_008v36fFaEstJiM2bE57mBk04rxHzGFQL8Q10GH85greQbkZDEkxl_I1xkGYPHhZiUHDq5xWu0pF1CxX1E-ES-AiBA" />
            </div>

            <div class="flex flex-col text-right gap-1.5 flex-1 justify-between">
              <div>
                <span class="text-[11px] text-[#d23284] font-bold tracking-wider block">HONMA TOKYO BRASIL</span>
                <h3 class="font-bold text-sm text-slate-800 line-clamp-1 group-hover:text-[#d23284] transition-colors mt-0.5">
                  شامپو هوم‌کر بدون سولفات تثبیت کراتین توکیو
                </h3>
                <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed mt-1">
                  فرمول ملایم با پی‌اچ خنثی جهت جلوگیری از باز شدن کوتیکول مو و تداوم صافی تا ۶ ماه.
                </p>
              </div>

              <div class="flex items-center justify-between text-right my-2 pt-2 border-t border-slate-100 text-xs">
                <div class="flex items-center gap-1">
                  <span class="text-amber-500 text-xs font-bold">★</span>
                  <span class="font-bold text-slate-800">۵.۰</span>
                  <span class="text-slate-400 text-[11px]">(۳۴۰ نظر)</span>
                </div>
                <span class="bg-slate-100 text-slate-600 px-2 py-0.5 rounded-md text-[11px]">حجم: ۳۰۰ میلی‌لیتر</span>
              </div>

              <div class="flex items-baseline justify-between mt-1">
                <div class="flex flex-col text-right">
                  <span class="text-xs text-slate-400 line-through">۱,۲۵۰,۰۰۰ تومان</span>
                  <div class="flex items-center gap-1">
                    <span class="text-base font-extrabold text-[#d23284]">۱,۰۸۰,۰۰۰</span>
                    <span class="text-xs text-slate-500 font-medium">تومان</span>
                  </div>
                </div>
                <span class="bg-[#fff0f6] text-[#a81c64] font-bold text-xs px-2.5 py-1 rounded-lg flex items-center gap-1">
                  <span>+۵۰ امتیاز شکوفه</span>
                  <span>🌸</span>
                </span>
              </div>

              <button type="button" onclick="addToCart('شامپو بدون سولفات هونما توکیو')" class="mt-3 w-full bg-[#d23284] text-white hover:bg-[#b0246b] py-2.5 rounded-xl text-xs sm:text-sm font-semibold transition-all shadow-xs flex items-center justify-center gap-2 cursor-pointer active:scale-98">
                <span class="material-symbols-outlined text-[18px]">shopping_bag</span>
                <span>افزودن به سبد خرید</span>
              </button>
            </div>
          </article>

          <!-- Card 3: Moroccanoil Glass Hair Oil -->
          <article class="product-card bg-white rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-lg transition-all duration-300 p-4 flex flex-col justify-between relative group overflow-hidden" data-id="3" data-brand="moroccanoil" data-category="oil" data-price="1950000" data-rating="4.9" data-sales="1150">
            <div class="absolute top-3 right-3 z-20 flex flex-col gap-1 items-start">
              <span class="bg-[#d23284] text-white text-[11px] font-bold px-2.5 py-0.5 rounded-lg shadow-xs whitespace-nowrap">درخشش آینه‌ای ✨</span>
              <span class="bg-purple-50 text-purple-800 border border-purple-200 text-[10px] font-semibold px-2 py-0.5 rounded-md whitespace-nowrap">روغن آرگان خالص</span>
            </div>
            
            <button type="button" aria-label="افزودن به علاقه‌مندی‌ها" class="absolute top-3 left-3 z-20 w-8 h-8 rounded-full bg-white/90 backdrop-blur-md text-slate-400 hover:text-[#d23284] hover:bg-white flex items-center justify-center transition-colors shadow-xs cursor-pointer">
              <span class="material-symbols-outlined text-[18px]">favorite</span>
            </button>

            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-50 mb-3 flex items-center justify-center group-hover:scale-[1.02] transition-transform duration-300">
              <img class="w-full h-full object-cover" data-alt="Moroccanoil Pure Argan Hair Oil" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCwO5oe6qDs_R9eLdh7sNjqEcASX_YLApozjkt1RAvjfmG1E8aPYfyizn-ZpB8UYiBYMTowRU-QXnx6w4MmQlzEBNk49knJ0sSd66iPVD3R3Fa4xuexll8OwMBgNNSW9Dn4ctFRw8GDL5UYW4Aeo_QqlGZysqj1wf9Ype6lZFdg2klpjQDCTHKl4tqvq-s3dYsHuSWjgFqq5jev54Rj0GzQBkm2dUB1eqZfnKnb2rlOEi7lPO8VR7j-kA" />
            </div>

            <div class="flex flex-col text-right gap-1.5 flex-1 justify-between">
              <div>
                <span class="text-[11px] text-[#d23284] font-bold tracking-wider block">MOROCCANOIL TREATMENT</span>
                <h3 class="font-bold text-sm text-slate-800 line-clamp-1 group-hover:text-[#d23284] transition-colors mt-0.5">
                  روغن آرگان خالص مراکشی با فینیش گلس (Glass Mirror)
                </h3>
                <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed mt-1">
                  جذب فوق‌سریع بدون چرب کردن ساقه، رفع ۱۰۰٪ وز و موخوره با بوی عنبر و وانیل بهشتی.
                </p>
              </div>

              <div class="flex items-center justify-between text-right my-2 pt-2 border-t border-slate-100 text-xs">
                <div class="flex items-center gap-1">
                  <span class="text-amber-500 text-xs font-bold">★</span>
                  <span class="font-bold text-slate-800">۴.۹</span>
                  <span class="text-slate-400 text-[11px]">(۲۱۵ نظر)</span>
                </div>
                <span class="bg-slate-100 text-slate-600 px-2 py-0.5 rounded-md text-[11px]">حجم: ۱۰۰ میلی‌لیتر</span>
              </div>

              <div class="flex items-baseline justify-between mt-1">
                <div class="flex flex-col text-right">
                  <span class="text-xs text-slate-400 line-through">۲,۱۵۰,۰۰۰ تومان</span>
                  <div class="flex items-center gap-1">
                    <span class="text-base font-extrabold text-[#d23284]">۱,۹۵۰,۰۰۰</span>
                    <span class="text-xs text-slate-500 font-medium">تومان</span>
                  </div>
                </div>
                <span class="bg-[#fff0f6] text-[#a81c64] font-bold text-xs px-2.5 py-1 rounded-lg flex items-center gap-1">
                  <span>+۹۰ امتیاز شکوفه</span>
                  <span>🌸</span>
                </span>
              </div>

              <button type="button" onclick="addToCart('روغن آرگان موروکان‌اویل')" class="mt-3 w-full bg-[#d23284] text-white hover:bg-[#b0246b] py-2.5 rounded-xl text-xs sm:text-sm font-semibold transition-all shadow-xs flex items-center justify-center gap-2 cursor-pointer active:scale-98">
                <span class="material-symbols-outlined text-[18px]">shopping_bag</span>
                <span>افزودن به سبد خرید</span>
              </button>
            </div>
          </article>

          <!-- Card 4: K-Pro Deep Collagen Hair Mask -->
          <article class="product-card bg-white rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-lg transition-all duration-300 p-4 flex flex-col justify-between relative group overflow-hidden" data-id="4" data-brand="k-pro" data-category="keratin" data-price="1480000" data-rating="4.8" data-sales="730">
            <div class="absolute top-3 right-3 z-20 flex flex-col gap-1 items-start">
              <span class="bg-[#d23284] text-white text-[11px] font-bold px-2.5 py-0.5 rounded-lg shadow-xs whitespace-nowrap">تغذیه عمیق ساقه</span>
              <span class="bg-rose-50 text-rose-800 border border-rose-200 text-[10px] font-semibold px-2 py-0.5 rounded-md whitespace-nowrap">کلاژن برزیلی</span>
            </div>
            
            <button type="button" aria-label="افزودن به علاقه‌مندی‌ها" class="absolute top-3 left-3 z-20 w-8 h-8 rounded-full bg-white/90 backdrop-blur-md text-slate-400 hover:text-[#d23284] hover:bg-white flex items-center justify-center transition-colors shadow-xs cursor-pointer">
              <span class="material-symbols-outlined text-[18px]">favorite</span>
            </button>

            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-50 mb-3 flex items-center justify-center group-hover:scale-[1.02] transition-transform duration-300">
              <img class="w-full h-full object-cover" data-alt="K-Pro Intense Hair Mask" src="https://lh3.googleusercontent.com/aida-public/AB6AXuB3NcsRlDL6qLvMdlUVt1Eq5YxE2PdJYrtWJ6uSMJ47L8pgOCsyII3X8vCwIh9E4euKI8HWDC1Bt3mUe6irQUUFYKFUwff-CqCcaEpAygXwRHlx_703Qwhi2HGYCQTEe_JHhTZaKQpbT-5AoIgkSljkw66KLr1v8d3v6tyZS2JUA-GHUZO1mteE4x-Ey0oeyWCMLqrHB-YyJs6AgL6cMv_1txL8rDpwzk5vhFMNOmu3SHTCRGZzzBNL_w" />
            </div>

            <div class="flex flex-col text-right gap-1.5 flex-1 justify-between">
              <div>
                <span class="text-[11px] text-[#d23284] font-bold tracking-wider block">K-PRO INTENSE MASK</span>
                <h3 class="font-bold text-sm text-slate-800 line-clamp-1 group-hover:text-[#d23284] transition-colors mt-0.5">
                  ماسک کلاژن و پروتئین‌ساز ابریشمی عمیق
                </h3>
                <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed mt-1">
                  آبرسانی ۹۸ درصدی تارهای کشسانی شده و دکلره با نفوذ کاتیونی و بازسازی کراتین از دست رفته.
                </p>
              </div>

              <div class="flex items-center justify-between text-right my-2 pt-2 border-t border-slate-100 text-xs">
                <div class="flex items-center gap-1">
                  <span class="text-amber-500 text-xs font-bold">★</span>
                  <span class="font-bold text-slate-800">۴.۸</span>
                  <span class="text-slate-400 text-[11px]">(۱۶۰ نظر)</span>
                </div>
                <span class="bg-slate-100 text-slate-600 px-2 py-0.5 rounded-md text-[11px]">حجم: ۵۰۰ گرم</span>
              </div>

              <div class="flex items-baseline justify-between mt-1">
                <div class="flex flex-col text-right">
                  <span class="text-xs text-slate-400 line-through">۱,۶۸۰,۰۰۰ تومان</span>
                  <div class="flex items-center gap-1">
                    <span class="text-base font-extrabold text-[#d23284]">۱,۴۸۰,۰۰۰</span>
                    <span class="text-xs text-slate-500 font-medium">تومان</span>
                  </div>
                </div>
                <span class="bg-[#fff0f6] text-[#a81c64] font-bold text-xs px-2.5 py-1 rounded-lg flex items-center gap-1">
                  <span>+۷۰ امتیاز شکوفه</span>
                  <span>🌸</span>
                </span>
              </div>

              <button type="button" onclick="addToCart('ماسک کلاژن کی‌پرو')" class="mt-3 w-full bg-[#d23284] text-white hover:bg-[#b0246b] py-2.5 rounded-xl text-xs sm:text-sm font-semibold transition-all shadow-xs flex items-center justify-center gap-2 cursor-pointer active:scale-98">
                <span class="material-symbols-outlined text-[18px]">shopping_bag</span>
                <span>افزودن به سبد خرید</span>
              </button>
            </div>
          </article>

          <!-- Card 5: Floractive Heat Protectant Spray -->
          <article class="product-card bg-white rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-lg transition-all duration-300 p-4 flex flex-col justify-between relative group overflow-hidden" data-id="5" data-brand="floractive" data-category="keratin" data-price="820000" data-rating="4.7" data-sales="540">
            <div class="absolute top-3 right-3 z-20 flex flex-col gap-1 items-start">
              <span class="bg-[#d23284] text-white text-[11px] font-bold px-2.5 py-0.5 rounded-lg shadow-xs whitespace-nowrap">محافظت ۲۳۰ درجه</span>
              <span class="bg-blue-50 text-blue-800 border border-blue-200 text-[10px] font-semibold px-2 py-0.5 rounded-md whitespace-nowrap">ضد موخوره نانو</span>
            </div>
            
            <button type="button" aria-label="افزودن به علاقه‌مندی‌ها" class="absolute top-3 left-3 z-20 w-8 h-8 rounded-full bg-white/90 backdrop-blur-md text-slate-400 hover:text-[#d23284] hover:bg-white flex items-center justify-center transition-colors shadow-xs cursor-pointer">
              <span class="material-symbols-outlined text-[18px]">favorite</span>
            </button>

            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-50 mb-3 flex items-center justify-center group-hover:scale-[1.02] transition-transform duration-300">
              <img class="w-full h-full object-cover" data-alt="Floractive Heat Protectant Mist" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCF0G8rJJLS_DsSOcRI5MiLMR0_bpm8KHyuum7VAg9wjFuwTgm65Nqi9ezh5wvw4f1vLolsyXOGtQlybCQQFvOC5eDgs4hvlhVPwmUNJjMcuyxyZXWn9zFO1PiLC3H3zuanm-Etctq38UIxm7frDzX1GtY3d-XiPZfuqavxkJLhwyc70K_OGdvPl-gvhH7gMXpV71TDxiI0Fv8MfVd9U7hvjpthcz4-zJXPM1biVr3Q6uUef2cEI701Rg" />
            </div>

            <div class="flex flex-col text-right gap-1.5 flex-1 justify-between">
              <div>
                <span class="text-[11px] text-[#d23284] font-bold tracking-wider block">FLORACTIVE BRAZIL</span>
                <h3 class="font-bold text-sm text-slate-800 line-clamp-1 group-hover:text-[#d23284] transition-colors mt-0.5">
                  اسپری دوفاز نانومحافظ ضد حرارت و ضد موخوره
                </h3>
                <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed mt-1">
                  غلاف محافظتی در برابر گرمای سشوار و اتو مو، بدون چسبندگی با خاصیت شاینینگ سه بعدی.
                </p>
              </div>

              <div class="flex items-center justify-between text-right my-2 pt-2 border-t border-slate-100 text-xs">
                <div class="flex items-center gap-1">
                  <span class="text-amber-500 text-xs font-bold">★</span>
                  <span class="font-bold text-slate-800">۴.۷</span>
                  <span class="text-slate-400 text-[11px]">(۹۲ نظر)</span>
                </div>
                <span class="bg-slate-100 text-slate-600 px-2 py-0.5 rounded-md text-[11px]">حجم: ۲۵۰ میلی‌لیتر</span>
              </div>

              <div class="flex items-baseline justify-between mt-1">
                <div class="flex flex-col text-right">
                  <span class="text-xs text-slate-400 line-through">۹۵۰,۰۰۰ تومان</span>
                  <div class="flex items-center gap-1">
                    <span class="text-base font-extrabold text-[#d23284]">۸۲۰,۰۰۰</span>
                    <span class="text-xs text-slate-500 font-medium">تومان</span>
                  </div>
                </div>
                <span class="bg-[#fff0f6] text-[#a81c64] font-bold text-xs px-2.5 py-1 rounded-lg flex items-center gap-1">
                  <span>+۴۰ امتیاز شکوفه</span>
                  <span>🌸</span>
                </span>
              </div>

              <button type="button" onclick="addToCart('اسپری دوفاز فلوراکتیو')" class="mt-3 w-full bg-[#d23284] text-white hover:bg-[#b0246b] py-2.5 rounded-xl text-xs sm:text-sm font-semibold transition-all shadow-xs flex items-center justify-center gap-2 cursor-pointer active:scale-98">
                <span class="material-symbols-outlined text-[18px]">shopping_bag</span>
                <span>افزودن به سبد خرید</span>
              </button>
            </div>
          </article>

          <!-- Card 6: Pure Mulberry Silk Pillowcase -->
          <article class="product-card bg-white rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-lg transition-all duration-300 p-4 flex flex-col justify-between relative group overflow-hidden" data-id="6" data-brand="gloss-dream" data-category="curly" data-price="1550000" data-rating="5.0" data-sales="890">
            <div class="absolute top-3 right-3 z-20 flex flex-col gap-1 items-start">
              <span class="bg-[#d23284] text-white text-[11px] font-bold px-2.5 py-0.5 rounded-lg shadow-xs whitespace-nowrap">ابریشم ۱۰۰٪ مولبری</span>
              <span class="bg-emerald-50 text-emerald-800 border border-emerald-200 text-[10px] font-semibold px-2 py-0.5 rounded-md whitespace-nowrap">ضد موخوره و چروک</span>
            </div>
            
            <button type="button" aria-label="افزودن به علاقه‌مندی‌ها" class="absolute top-3 left-3 z-20 w-8 h-8 rounded-full bg-white/90 backdrop-blur-md text-slate-400 hover:text-[#d23284] hover:bg-white flex items-center justify-center transition-colors shadow-xs cursor-pointer">
              <span class="material-symbols-outlined text-[18px]">favorite</span>
            </button>

            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-50 mb-3 flex items-center justify-center group-hover:scale-[1.02] transition-transform duration-300">
              <img class="w-full h-full object-cover" data-alt="Pure Mulberry Silk Pillowcase" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAZ88K7X5Vnw-Fvgo5_SV-TRw4NfF5wB_bE4bEd3OV8zaBVkBuZf6mVxDG2NPVFqNPLA66sryBGLqVi9UDTG9K1NtUMoFI5DTaPWdeLx_H20bjNJgM0SJXWG0E3j-UtDzic_U9VU7jnfkuCYI2RkRurNaR8DmDN-dFOrfWV95WHx-YG6qOct-YbfZZITIogXu5sfjk81CFtibUnUnzLyTg4XMCw6m3b7BEpgo2AOXYBf-sqFzaMjJ6a1g" />
            </div>

            <div class="flex flex-col text-right gap-1.5 flex-1 justify-between">
              <div>
                <span class="text-[11px] text-[#d23284] font-bold tracking-wider block">GLOSS DREAM SILK COUTURE</span>
                <h3 class="font-bold text-sm text-slate-800 line-clamp-1 group-hover:text-[#d23284] transition-colors mt-0.5">
                  روبالشتی ابریشم طبیعی ۲۲ موم ضد اصطکاک و وزی
                </h3>
                <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed mt-1">
                  جلوگیری کامل از خرد شدن مو هنگام خواب، حفظ رطوبت ساقه کراتین شده و ضد چروک پوست صورت.
                </p>
              </div>

              <div class="flex items-center justify-between text-right my-2 pt-2 border-t border-slate-100 text-xs">
                <div class="flex items-center gap-1">
                  <span class="text-amber-500 text-xs font-bold">★</span>
                  <span class="font-bold text-slate-800">۵.۰</span>
                  <span class="text-slate-400 text-[11px]">(۱۸۸ نظر)</span>
                </div>
                <span class="bg-slate-100 text-slate-600 px-2 py-0.5 rounded-md text-[11px]">رنگ: صورتی گلبهی</span>
              </div>

              <div class="flex items-baseline justify-between mt-1">
                <div class="flex flex-col text-right">
                  <span class="text-xs text-slate-400 line-through">۱,۸۵۰,۰۰۰ تومان</span>
                  <div class="flex items-center gap-1">
                    <span class="text-base font-extrabold text-[#d23284]">۱,۵۵۰,۰۰۰</span>
                    <span class="text-xs text-slate-500 font-medium">تومان</span>
                  </div>
                </div>
                <span class="bg-[#fff0f6] text-[#a81c64] font-bold text-xs px-2.5 py-1 rounded-lg flex items-center gap-1">
                  <span>+۸۰ امتیاز شکوفه</span>
                  <span>🌸</span>
                </span>
              </div>

              <button type="button" onclick="addToCart('روبالشتی ابریشم گلس دریم')" class="mt-3 w-full bg-[#d23284] text-white hover:bg-[#b0246b] py-2.5 rounded-xl text-xs sm:text-sm font-semibold transition-all shadow-xs flex items-center justify-center gap-2 cursor-pointer active:scale-98">
                <span class="material-symbols-outlined text-[18px]">shopping_bag</span>
                <span>افزودن به سبد خرید</span>
              </button>
            </div>
          </article>

          <!-- Card 7: Kerastase Blond Absolu Mask -->
          <article class="product-card bg-white rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-lg transition-all duration-300 p-4 flex flex-col justify-between relative group overflow-hidden" data-id="7" data-brand="kerastase" data-category="color" data-price="2850000" data-rating="4.9" data-sales="620">
            <div class="absolute top-3 right-3 z-20 flex flex-col gap-1 items-start">
              <span class="bg-[#d23284] text-white text-[11px] font-bold px-2.5 py-0.5 rounded-lg shadow-xs whitespace-nowrap">تثبیت رنگ و لایت</span>
              <span class="bg-indigo-50 text-indigo-800 border border-indigo-200 text-[10px] font-semibold px-2 py-0.5 rounded-md whitespace-nowrap">ضد زردی بنفش</span>
            </div>
            
            <button type="button" aria-label="افزودن به علاقه‌مندی‌ها" class="absolute top-3 left-3 z-20 w-8 h-8 rounded-full bg-white/90 backdrop-blur-md text-slate-400 hover:text-[#d23284] hover:bg-white flex items-center justify-center transition-colors shadow-xs cursor-pointer">
              <span class="material-symbols-outlined text-[18px]">favorite</span>
            </button>

            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-50 mb-3 flex items-center justify-center group-hover:scale-[1.02] transition-transform duration-300">
              <img class="w-full h-full object-cover" data-alt="Kerastase Blond Absolu Purple Mask" src="https://lh3.googleusercontent.com/aida-public/AB6AXuA43Y1rTOTRXrEM0OpXQeSA96gDp3hWEVuLFvhb62u_o4j-M9IRGTJHs2244cQljUcvyYStezQfYBAlD3wOQJKfOx1K3YcQig2viwpeZhsGO6xJ4pKpSRNK02JswwRpORoyAhtvLi2fjYe9CLEyPR-MHtySzdnFC0WHye1n8LUNeF_vrdL481bs1AFZlSxBiaeVq3UvZtpUUsAf9qOQ-nPjmz2RdTtyVrhcUEtUvUnBzjQI8g7H7JHd5w" />
            </div>

            <div class="flex flex-col text-right gap-1.5 flex-1 justify-between">
              <div>
                <span class="text-[11px] text-[#d23284] font-bold tracking-wider block">KÉRASTASE PARIS</span>
                <h3 class="font-bold text-sm text-slate-800 line-clamp-1 group-hover:text-[#d23284] transition-colors mt-0.5">
                  ماسک بنفش ضد زردی و احیای بلوند بلوند ابسولو
                </h3>
                <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed mt-1">
                  خنثی‌کننده پیگمنت‌های زرد و نارنجی ناخواسته، غنی‌شده با هیالورونیک اسید و گل ادلوایس آلپ.
                </p>
              </div>

              <div class="flex items-center justify-between text-right my-2 pt-2 border-t border-slate-100 text-xs">
                <div class="flex items-center gap-1">
                  <span class="text-amber-500 text-xs font-bold">★</span>
                  <span class="font-bold text-slate-800">۴.۹</span>
                  <span class="text-slate-400 text-[11px]">(۱۴۲ نظر)</span>
                </div>
                <span class="bg-slate-100 text-slate-600 px-2 py-0.5 rounded-md text-[11px]">حجم: ۲۰۰ میلی‌لیتر</span>
              </div>

              <div class="flex items-baseline justify-between mt-1">
                <div class="flex flex-col text-right">
                  <span class="text-xs text-slate-400 line-through">۳,۲۰۰,۰۰۰ تومان</span>
                  <div class="flex items-center gap-1">
                    <span class="text-base font-extrabold text-[#d23284]">۲,۸۵۰,۰۰۰</span>
                    <span class="text-xs text-slate-500 font-medium">تومان</span>
                  </div>
                </div>
                <span class="bg-[#fff0f6] text-[#a81c64] font-bold text-xs px-2.5 py-1 rounded-lg flex items-center gap-1">
                  <span>+۱۲۰ امتیاز شکوفه</span>
                  <span>🌸</span>
                </span>
              </div>

              <button type="button" onclick="addToCart('ماسک بلوند ابسولو کراستاس')" class="mt-3 w-full bg-[#d23284] text-white hover:bg-[#b0246b] py-2.5 rounded-xl text-xs sm:text-sm font-semibold transition-all shadow-xs flex items-center justify-center gap-2 cursor-pointer active:scale-98">
                <span class="material-symbols-outlined text-[18px]">shopping_bag</span>
                <span>افزودن به سبد خرید</span>
              </button>
            </div>
          </article>

          <!-- Card 8: Kerastase Scalp Scrub -->
          <article class="product-card bg-white rounded-2xl border border-slate-200/80 shadow-xs hover:shadow-lg transition-all duration-300 p-4 flex flex-col justify-between relative group overflow-hidden" data-id="8" data-brand="kerastase" data-category="scalp" data-price="2100000" data-rating="4.8" data-sales="410">
            <div class="absolute top-3 right-3 z-20 flex flex-col gap-1 items-start">
              <span class="bg-[#d23284] text-white text-[11px] font-bold px-2.5 py-0.5 rounded-lg shadow-xs whitespace-nowrap">پاکسازی عمیق اسکالپ</span>
              <span class="bg-teal-50 text-teal-800 border border-teal-200 text-[10px] font-semibold px-2 py-0.5 rounded-md whitespace-nowrap">سم‌زدایی کف سر</span>
            </div>
            
            <button type="button" aria-label="افزودن به علاقه‌مندی‌ها" class="absolute top-3 left-3 z-20 w-8 h-8 rounded-full bg-white/90 backdrop-blur-md text-slate-400 hover:text-[#d23284] hover:bg-white flex items-center justify-center transition-colors shadow-xs cursor-pointer">
              <span class="material-symbols-outlined text-[18px]">favorite</span>
            </button>

            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-50 mb-3 flex items-center justify-center group-hover:scale-[1.02] transition-transform duration-300">
              <img class="w-full h-full object-cover" data-alt="Kerastase Fusio-Scrub Scalp Exfoliant" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCwO5oe6qDs_R9eLdh7sNjqEcASX_YLApozjkt1RAvjfmG1E8aPYfyizn-ZpB8UYiBYMTowRU-QXnx6w4MmQlzEBNk49knJ0sSd66iPVD3R3Fa4xuexll8OwMBgNNSW9Dn4ctFRw8GDL5UYW4Aeo_QqlGZysqj1wf9Ype6lZFdg2klpjQDCTHKl4tqvq-s3dYsHuSWjgFqq5jev54Rj0GzQBkm2dUB1eqZfnKnb2rlOEi7lPO8VR7j-kA" />
            </div>

            <div class="flex flex-col text-right gap-1.5 flex-1 justify-between">
              <div>
                <span class="text-[11px] text-[#d23284] font-bold tracking-wider block">KÉRASTASE SCALP SPA</span>
                <h3 class="font-bold text-sm text-slate-800 line-clamp-1 group-hover:text-[#d23284] transition-colors mt-0.5">
                  اسکراب دریایی تصفیه‌کننده و اکسیژن‌رسان کف سر
                </h3>
                <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed mt-1">
                  حذف چربی اضافه و لایه‌های مرده اسکالپ با نمک دریایی و روغن پرتقال تلخ فرانسه.
                </p>
              </div>

              <div class="flex items-center justify-between text-right my-2 pt-2 border-t border-slate-100 text-xs">
                <div class="flex items-center gap-1">
                  <span class="text-amber-500 text-xs font-bold">★</span>
                  <span class="font-bold text-slate-800">۴.۸</span>
                  <span class="text-slate-400 text-[11px]">(۹۸ نظر)</span>
                </div>
                <span class="bg-slate-100 text-slate-600 px-2 py-0.5 rounded-md text-[11px]">حجم: ۲۵۰ میلی‌لیتر</span>
              </div>

              <div class="flex items-baseline justify-between mt-1">
                <div class="flex flex-col text-right">
                  <span class="text-xs text-slate-400 line-through">۲,۴۰۰,۰۰۰ تومان</span>
                  <div class="flex items-center gap-1">
                    <span class="text-base font-extrabold text-[#d23284]">۲,۱۰۰,۰۰۰</span>
                    <span class="text-xs text-slate-500 font-medium">تومان</span>
                  </div>
                </div>
                <span class="bg-[#fff0f6] text-[#a81c64] font-bold text-xs px-2.5 py-1 rounded-lg flex items-center gap-1">
                  <span>+۹۵ امتیاز شکوفه</span>
                  <span>🌸</span>
                </span>
              </div>

              <button type="button" onclick="addToCart('اسکراب کف سر کراستاس')" class="mt-3 w-full bg-[#d23284] text-white hover:bg-[#b0246b] py-2.5 rounded-xl text-xs sm:text-sm font-semibold transition-all shadow-xs flex items-center justify-center gap-2 cursor-pointer active:scale-98">
                <span class="material-symbols-outlined text-[18px]">shopping_bag</span>
                <span>افزودن به سبد خرید</span>
              </button>
            </div>
          </article>

        </div>

        <!-- No Results Found State -->
        <div id="noProductsFound" class="hidden bg-white p-12 rounded-2xl border border-slate-200/80 text-center space-y-4">
          <div class="w-16 h-16 rounded-2xl bg-pink-50 text-[#d23284] flex items-center justify-center mx-auto">
            <span class="material-symbols-outlined text-[32px]">inventory_2</span>
          </div>
          <h3 class="text-base font-bold text-slate-800">محصولی با فیلترهای انتخابی یافت نشد!</h3>
          <p class="text-xs text-slate-500">لطفاً عبارت دیگری را جستجو کنید یا فیلترهای برند و قیمت را بازنشانی فرمایید.</p>
          <button type="button" onclick="resetAllShopFilters()" class="btn btn-outline h-9 px-4 rounded-xl text-xs font-semibold text-[#d23284] border-[#d23284]/30 hover:bg-[#fff0f6] cursor-pointer">
            نمایش همه محصولات
          </button>
        </div>

      </div>

    </div>

  </main>

  __FOOTER__

  <!-- Floating Toast Notification for Add to Cart Action -->
  <div id="shopToast" class="fixed bottom-6 left-6 z-50 transform transition-all duration-300 translate-y-20 opacity-0 pointer-events-none flex items-center gap-2 px-4 py-3 bg-slate-900 text-white rounded-2xl shadow-xl text-xs font-semibold backdrop-blur-md border border-slate-800">
    <span class="material-symbols-outlined text-emerald-400 text-[20px]" id="shopToastIcon">check_circle</span>
    <span id="shopToastMsg">محصول با موفقیت به سبد خرید اضافه شد!</span>
  </div>

  <!-- JavaScript: Live Search, Category/Brand/Price Filter & Add to Cart -->
  <script>
    // Persian digits mapping helper
    function toPersianDigits(n) {
      const p = ['۰','۱','۲','۳','۴','۵','۶','۷','۸','۹'];
      return String(n).replace(/\d/g, d => p[d]);
    }

    // Toast Notification System
    let toastTimer = null;
    function showToast(message, isSuccess = true) {
      const toast = document.getElementById('shopToast');
      const msgEl = document.getElementById('shopToastMsg');
      const icon = document.getElementById('shopToastIcon');
      if (!toast || !msgEl) return;
      if (toastTimer) clearTimeout(toastTimer);
      msgEl.textContent = message;
      if (icon) icon.textContent = isSuccess ? 'check_circle' : 'info';
      toast.classList.remove('translate-y-20', 'opacity-0', 'pointer-events-none');
      toast.classList.add('translate-y-0', 'opacity-100');
      toastTimer = setTimeout(() => {
        toast.classList.remove('translate-y-0', 'opacity-100');
        toast.classList.add('translate-y-20', 'opacity-0', 'pointer-events-none');
      }, 3500);
    }

    // Add to Cart handler
    function addToCart(title) {
      const badges = document.querySelectorAll('.header-cart-badge');
      badges.forEach(b => {
        let current = parseInt(b.textContent.trim()) || 0;
        b.textContent = current + 1;
        b.classList.add('scale-125');
        setTimeout(() => b.classList.remove('scale-125'), 200);
      });
      showToast(`«${title}» با موفقیت به سبد خرید اضافه شد!`);
    }

    document.addEventListener('DOMContentLoaded', () => {
      const searchInput = document.getElementById('shopSearchInput');
      const quickSearchBtns = document.querySelectorAll('.quick-search-btn');
      const categoryPills = document.querySelectorAll('.category-pill');
      const brandCheckboxes = document.querySelectorAll('.brand-checkbox');
      const priceRange = document.getElementById('priceRangeInput');
      const priceValText = document.getElementById('priceSliderValue');
      const sortButtons = document.querySelectorAll('.shop-sort-btn');
      const productsGrid = document.getElementById('productsGrid');
      const noResultsBox = document.getElementById('noProductsFound');
      const countBadge = document.getElementById('productCountBadge');
      const clearFiltersBtn = document.getElementById('clearFiltersBtn');

      let currentCategory = 'all';
      let currentSort = 'bestselling';
      let searchQuery = '';
      let maxPrice = 3500000;

      function updatePriceDisplay(val) {
        if (!priceValText) return;
        priceValText.textContent = `تا ${toPersianDigits(Number(val).toLocaleString())} تومان`;
      }

      function filterAndSortProducts() {
        if (!productsGrid) return;
        const cards = Array.from(productsGrid.querySelectorAll('.product-card'));
        const query = searchQuery.trim().toLowerCase();
        const activeBrands = Array.from(brandCheckboxes).filter(cb => cb.checked).map(cb => cb.value);

        let visibleCards = [];

        cards.forEach(card => {
          const cat = card.dataset.category || '';
          const brand = card.dataset.brand || '';
          const price = parseInt(card.dataset.price || '0');
          const title = (card.querySelector('h3')?.textContent || '').toLowerCase();
          const desc = (card.querySelector('p')?.textContent || '').toLowerCase();

          // 1. Category match
          const catMatch = (currentCategory === 'all' || cat === currentCategory);

          // 2. Brand match
          const brandMatch = (activeBrands.length === 0 || activeBrands.includes(brand));

          // 3. Price match
          const priceMatch = (price <= maxPrice);

          // 4. Search query match
          const searchMatch = !query || title.includes(query) || desc.includes(query) || brand.includes(query);

          if (catMatch && brandMatch && priceMatch && searchMatch) {
            card.classList.remove('hidden');
            visibleCards.push(card);
          } else {
            card.classList.add('hidden');
          }
        });

        // Sorting
        visibleCards.sort((a, b) => {
          const priceA = parseInt(a.dataset.price || '0');
          const priceB = parseInt(b.dataset.price || '0');
          const ratingA = parseFloat(a.dataset.rating || '0');
          const ratingB = parseFloat(b.dataset.rating || '0');
          const salesA = parseInt(a.dataset.sales || '0');
          const salesB = parseInt(b.dataset.sales || '0');
          const idA = parseInt(a.dataset.id || '0');
          const idB = parseInt(b.dataset.id || '0');

          if (currentSort === 'bestselling') {
            return salesB - salesA;
          } else if (currentSort === 'newest') {
            return idB - idA;
          } else if (currentSort === 'price-asc') {
            return priceA - priceB;
          } else if (currentSort === 'price-desc') {
            return priceB - priceA;
          }
          return 0;
        });

        // Re-append in sorted order
        visibleCards.forEach(c => productsGrid.appendChild(c));

        // Update badge
        if (countBadge) {
          countBadge.textContent = `نمایش ${toPersianDigits(visibleCards.length)} از ${toPersianDigits(cards.length)} محصول هوم‌کر`;
        }

        // Toggle empty state
        if (visibleCards.length === 0) {
          productsGrid.classList.add('hidden');
          if (noResultsBox) noResultsBox.classList.remove('hidden');
        } else {
          productsGrid.classList.remove('hidden');
          if (noResultsBox) noResultsBox.classList.add('hidden');
        }
      }

      // Category Pill click
      categoryPills.forEach(pill => {
        pill.addEventListener('click', () => {
          currentCategory = pill.dataset.category || 'all';
          categoryPills.forEach(p => {
            p.className = 'category-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-all whitespace-nowrap cursor-pointer';
          });
          pill.className = 'category-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-bold bg-[#d23284] text-white shadow-xs transition-all whitespace-nowrap cursor-pointer';
          filterAndSortProducts();
        });
      });

      // Sort button click
      sortButtons.forEach(btn => {
        btn.addEventListener('click', () => {
          currentSort = btn.dataset.sort || 'bestselling';
          sortButtons.forEach(b => {
            b.className = 'shop-sort-btn px-3 py-1.5 rounded-lg text-xs font-medium text-slate-600 hover:text-slate-900 transition-all cursor-pointer whitespace-nowrap';
          });
          btn.className = 'shop-sort-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-[#d23284] text-white shadow-xs transition-all cursor-pointer whitespace-nowrap';
          filterAndSortProducts();
        });
      });

      // Brand checkboxes change
      brandCheckboxes.forEach(cb => {
        cb.addEventListener('change', () => {
          filterAndSortProducts();
        });
      });

      // Price slider input
      if (priceRange) {
        priceRange.addEventListener('input', (e) => {
          maxPrice = parseInt(e.target.value);
          updatePriceDisplay(maxPrice);
          filterAndSortProducts();
        });
      }

      // Search input
      if (searchInput) {
        searchInput.addEventListener('input', (e) => {
          searchQuery = e.target.value;
          filterAndSortProducts();
        });
      }

      // Quick search tags
      quickSearchBtns.forEach(btn => {
        btn.addEventListener('click', () => {
          const term = btn.dataset.term || '';
          if (searchInput) searchInput.value = term;
          searchQuery = term;
          filterAndSortProducts();
        });
      });

      // Reset all filters
      window.resetAllShopFilters = function() {
        currentCategory = 'all';
        currentSort = 'bestselling';
        searchQuery = '';
        maxPrice = 3500000;

        if (searchInput) searchInput.value = '';
        if (priceRange) priceRange.value = 3500000;
        updatePriceDisplay(3500000);

        categoryPills.forEach(p => {
          if (p.dataset.category === 'all') {
            p.className = 'category-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-bold bg-[#d23284] text-white shadow-xs transition-all whitespace-nowrap cursor-pointer';
          } else {
            p.className = 'category-pill px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-all whitespace-nowrap cursor-pointer';
          }
        });

        sortButtons.forEach(b => {
          if (b.dataset.sort === 'bestselling') {
            b.className = 'shop-sort-btn px-3 py-1.5 rounded-lg text-xs font-bold bg-[#d23284] text-white shadow-xs transition-all cursor-pointer whitespace-nowrap';
          } else {
            b.className = 'shop-sort-btn px-3 py-1.5 rounded-lg text-xs font-medium text-slate-600 hover:text-slate-900 transition-all cursor-pointer whitespace-nowrap';
          }
        });

        brandCheckboxes.forEach(cb => { cb.checked = true; });

        filterAndSortProducts();
        showToast('تمامی فیلترها بازنشانی شدند.');
      };

      if (clearFiltersBtn) {
        clearFiltersBtn.addEventListener('click', window.resetAllShopFilters);
      }

      // Initial execution
      filterAndSortProducts();
    });
  </script>
</body>
</html>'''

new_shop_body = new_shop_body_tmpl.replace('__HEADER__', header_clean).replace('__FOOTER__', footer_html)

full_html = head + '\n<body class="app-shell antialiased min-h-screen flex flex-col bg-background text-on-surface">\n' + new_shop_body

with open('frontend/shop.html', 'w', encoding='utf-8') as f:
    f.write(full_html)

print("shop.html successfully redesigned!")
