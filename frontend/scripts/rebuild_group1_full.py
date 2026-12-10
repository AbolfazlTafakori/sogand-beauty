import sys, os, re

sys.stdout.reconfigure(encoding='utf-8')
FRONTEND_DIR = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"

def get_header(html_text):
    m = re.search(r'(<!DOCTYPE html>.*?<main[^>]*>)', html_text, re.DOTALL)
    if not m:
        raise ValueError("Could not find opening main tag")
    return m.group(1)

def get_footer(html_text):
    idx = html_text.rfind('</main>')
    if idx == -1:
        raise ValueError("Could not find closing main tag")
    return html_text[idx:]

def rebuild_shop_homecare():
    path = os.path.join(FRONTEND_DIR, 'shop-homecare.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)
    
    # Extract inline script
    script_m = re.search(r'(<script>.*?</script>)\s*</body>', content, re.DOTALL)
    faq_script = script_m.group(1) if script_m else ""
    if faq_script and faq_script not in footer:
        footer = footer.replace('</body>', f'{faq_script}\n</body>')

    body = '''
    <!-- Top Hero Luxury Banner -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        <div class="lg:col-span-7 flex flex-col items-start gap-4 text-right">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284]">
            <span class="material-symbols-outlined text-[18px]">auto_awesome</span>
            <span class="text-xs font-semibold whitespace-nowrap">راز ماندگاری ۲ برابری کراتین، بوتاکس و پروتئین مو</span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-800 leading-snug">
            محصولات اورجینال مراقبت خانگی؛ <br class="hidden sm:inline"/>
            <span class="text-[#d23284]">حفظ شاین آینه‌ای و نرمی ابریشمی موها</span>
          </h1>

          <p class="text-sm text-slate-600 leading-relaxed max-w-2xl">
            تجویز اختصاصی هوم‌کر توسط متخصصان تریکولوژی سالن تخصصی گلَس دریم. فرمولاسیون‌های کاملاً بدون سولفات و غنی‌شده با اسید آمینه‌های بازسازنده برای مراقبت حرفه‌ای در خانه.
          </p>

          <!-- 4 Value Props Badges -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5 w-full pt-2">
            <div class="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 border border-slate-100">
              <span class="material-symbols-outlined text-[#d23284] text-[18px]">verified</span>
              <span class="text-xs font-semibold text-slate-700 whitespace-nowrap">ضمانت اصالت ۱۰۰٪</span>
            </div>
            <div class="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 border border-slate-100">
              <span class="material-symbols-outlined text-emerald-600 text-[18px]">eco</span>
              <span class="text-xs font-semibold text-slate-700 whitespace-nowrap">فاقد سولفات و وگان</span>
            </div>
            <div class="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 border border-slate-100">
              <span class="material-symbols-outlined text-blue-600 text-[18px]">local_shipping</span>
              <span class="text-xs font-semibold text-slate-700 whitespace-nowrap">ارسال رایگان بالای ۷۰۰ ت</span>
            </div>
            <div class="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 border border-slate-100">
              <span class="material-symbols-outlined text-purple-600 text-[18px]">support_agent</span>
              <span class="text-xs font-semibold text-slate-700 whitespace-nowrap">مشاوره تریکولوژی</span>
            </div>
          </div>

          <div class="flex flex-wrap items-center gap-3 pt-2">
            <a href="#featured-bundle" class="btn btn-primary h-10 px-5 rounded-xl text-xs font-semibold shadow-md flex items-center gap-2 whitespace-nowrap">
              <span>مشاهده پکیج طلایی هوم‌کر</span>
              <span class="material-symbols-outlined text-[16px]">arrow_downward</span>
            </a>
            <a href="#products-section" class="btn btn-outline h-10 px-5 rounded-xl text-xs font-semibold text-slate-700 border-slate-200 hover:bg-slate-50 flex items-center gap-2 whitespace-nowrap">
              <span>جستجو در محصولات تکی</span>
              <span class="material-symbols-outlined text-[16px]">search</span>
            </a>
          </div>
        </div>

        <div class="lg:col-span-5 relative flex items-center justify-center">
          <div class="relative w-full max-w-sm aspect-[4/3] sm:aspect-[4/5] rounded-2xl overflow-hidden shadow-md bg-slate-100">
            <img class="w-full h-full object-cover" data-alt="Editorial close-up of luxury hair serum bottle" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCtWQ63UbUF5s7Mei9KfVoDlkP-7udOUqa-6oqLyOtI2UOCVGFaLbqiYFu_AQ8IoS7d8UMSGEd_u2t_AAQtmEyg9QY4tobb5kh_ifPrw5Q9NdwdOdBpb-Fa1_QIz22tmoGzqc6sI7XCZvqebcx7AC_cDBjoKjQOlWy8uehaJOofQTLNRCECyspiRo6P2C9ldauDalkCEBmyyTun_piq8yzREht04CjbvbPBLzViBNRy"/>
            <div class="absolute bottom-3 right-3 left-3 p-3 rounded-xl bg-white/95 backdrop-blur-md shadow-sm flex items-center justify-between">
              <div class="flex items-center gap-2.5">
                <div class="w-8 h-8 rounded-lg bg-pink-50 text-[#d23284] flex items-center justify-center">
                  <span class="material-symbols-outlined text-[18px]">health_and_safety</span>
                </div>
                <div>
                  <div class="text-xs font-bold text-slate-800">تست اصالت با بارکد QR</div>
                  <div class="text-[11px] text-slate-500">پلمپ و هولوگرام رسمی برزیلی</div>
                </div>
              </div>
              <span class="material-symbols-outlined text-emerald-500 text-[20px]">verified</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Smart Routine Filter Pills -->
    <div class="mb-8 flex items-center gap-2.5 overflow-x-auto pb-2 scrollbar-none">
      <button class="shrink-0 flex items-center gap-1.5 px-4 py-2 rounded-xl bg-[#d23284] text-white text-xs font-semibold shadow-xs whitespace-nowrap" type="button">
        <span class="material-symbols-outlined text-[16px]">select_all</span>
        <span>همه محصولات (۲۴)</span>
      </button>
      <button class="shrink-0 flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] text-xs font-medium transition-all whitespace-nowrap" type="button">
        <span class="material-symbols-outlined text-[16px] text-slate-400">straighten</span>
        <span>مخصوص موهای کراتین و بوتاکس (فری‌سولفات)</span>
      </button>
      <button class="shrink-0 flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] text-xs font-medium transition-all whitespace-nowrap" type="button">
        <span class="material-symbols-outlined text-[16px] text-slate-400">palette</span>
        <span>مخصوص موهای رنگ و دکلره (ضدزردی)</span>
      </button>
      <button class="shrink-0 flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] text-xs font-medium transition-all whitespace-nowrap" type="button">
        <span class="material-symbols-outlined text-[16px] text-slate-400">mode_fan</span>
        <span>سرم کریستال و دوفاز محافظ حرارتی</span>
      </button>
      <button class="shrink-0 flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] text-xs font-medium transition-all whitespace-nowrap" type="button">
        <span class="material-symbols-outlined text-[16px] text-slate-400">brush</span>
        <span>روغن کوتیکول و تقویت ناخن</span>
      </button>
      <button class="shrink-0 flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] text-xs font-medium transition-all whitespace-nowrap" type="button">
        <span class="material-symbols-outlined text-[16px] text-slate-400">visibility</span>
        <span>سرم‌های رشد مژه و ابرو</span>
      </button>
    </div>

    <!-- Featured Interactive Bundle Box -->
    <div class="mb-8 bg-gradient-to-br from-pink-50/50 to-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/60 shadow-sm overflow-hidden" id="featured-bundle">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        <div class="lg:col-span-5 relative">
          <div class="relative aspect-square w-full rounded-2xl overflow-hidden bg-slate-100 shadow-md">
            <img class="w-full h-full object-cover" data-alt="Luxurious golden haircare bundle set" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAP18oyxlaMJtsRx1i6b6tPfxzpnvAU2tUhNQR0yoU5Zy27YiHq0TPz9RBhgd9MkdqCEPBh93OvVd4-ZOWcZQ3_IAivmHNqJsG34tKXMkTpuBn99UAaQ2gKKjOfDfbUnI-B1LqVuxUOiAzuHThxjdEE7_hk9a2tXLL4gaE33u7Qaup78p9BIMrLEQYiTlnW-muZgQrTJMP1Vr7Pi4nRWbU3cxEqn4MT8nOh8OdzZZYB"/>
            <div class="absolute top-3 right-3 flex flex-col gap-1.5">
              <span class="px-3 py-1 rounded-lg bg-[#d23284] text-white text-xs font-bold shadow-xs whitespace-nowrap">
                ۱۵٪ تخفیف ویژه مراجعین سالن ✨
              </span>
              <span class="px-2.5 py-1 rounded-lg bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-medium whitespace-nowrap">
                تضمین شاین تا ۶ ماه 💎
              </span>
            </div>
          </div>
        </div>

        <div class="lg:col-span-7 flex flex-col items-start gap-4 text-right">
          <div class="flex items-center gap-2">
            <span class="w-2 h-2 rounded-full bg-[#d23284] animate-pulse"></span>
            <span class="text-xs text-[#d23284] font-bold tracking-wide">پک نجات‌بخش و اقتصادی هوم‌کر</span>
          </div>

          <h2 class="text-xl sm:text-2xl font-bold text-slate-800">
            پک کامل مراقبت طلایی بعد از کراتین (Gold Keratin After-Care Bundle)
          </h2>

          <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">
            این پکیج ۳ کاره توسط مدرسین ارشد آکادمی گلَس دریم گردهم آمده تا پیوندهای مو بعد از اتوکشی سنگین بازسازی شوند و نیاز به ترمیم زودهنگام به نصف کاهش یابد.
          </p>

          <div class="w-full grid grid-cols-1 sm:grid-cols-3 gap-2.5">
            <div class="flex items-center gap-2.5 p-3 rounded-xl bg-white border border-slate-100 shadow-xs">
              <div class="w-7 h-7 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center shrink-0">
                <span class="material-symbols-outlined text-[16px]">check</span>
              </div>
              <div>
                <div class="text-xs font-bold text-slate-800">شامپو فری سولفات</div>
                <div class="text-[11px] text-slate-500">حجم ۵۰۰ میل پروتئینه</div>
              </div>
            </div>
            <div class="flex items-center gap-2.5 p-3 rounded-xl bg-white border border-slate-100 shadow-xs">
              <div class="w-7 h-7 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center shrink-0">
                <span class="material-symbols-outlined text-[16px]">check</span>
              </div>
              <div>
                <div class="text-xs font-bold text-slate-800">ماسک مغذی کلاژن</div>
                <div class="text-[11px] text-slate-500">حجم ۵۰۰ میل آبرسان</div>
              </div>
            </div>
            <div class="flex items-center gap-2.5 p-3 rounded-xl bg-white border border-slate-100 shadow-xs">
              <div class="w-7 h-7 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center shrink-0">
                <span class="material-symbols-outlined text-[16px]">check</span>
              </div>
              <div>
                <div class="text-xs font-bold text-slate-800">اسپری دوفاز شاین</div>
                <div class="text-[11px] text-slate-500">ضد وز و محافظ حرارت</div>
              </div>
            </div>
          </div>

          <div class="flex items-center gap-2 p-3 w-full rounded-xl bg-amber-50/80 border border-amber-100">
            <span class="material-symbols-outlined text-amber-600 text-[20px]">featured_seasonal_and_gifts</span>
            <span class="text-xs font-semibold text-amber-900">
              هدیه همراه پکیج: شانه چوبی دندانه درشت آنتی‌استاتیک ضد گره مو 🎁
            </span>
          </div>

          <div class="flex flex-wrap items-center justify-between gap-4 w-full pt-4 border-t border-slate-200">
            <div class="flex items-baseline gap-2">
              <span class="text-xs text-slate-400 line-through">۲,۲۰۰,۰۰۰</span>
              <div class="flex items-baseline gap-1">
                <span class="text-xl sm:text-2xl font-bold text-[#d23284] price-val">۱,۸۷۰,۰۰۰</span>
                <span class="text-xs text-slate-500 font-semibold">تومان</span>
              </div>
              <span class="px-2 py-0.5 rounded-md bg-pink-100 text-[#d23284] text-[11px] font-bold whitespace-nowrap">سود: ۳۳۰,۰۰۰ ت</span>
            </div>
            <button class="btn btn-primary h-11 px-6 rounded-xl text-xs font-semibold shadow-md flex items-center gap-2 whitespace-nowrap" type="button">
              <span class="material-symbols-outlined text-[18px]">shopping_bag</span>
              <span>افزودن پک به سبد خرید ✨</span>
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Main Products 12-Column Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start" id="products-section">
      <!-- Right Sidebar (3 Cols): Filter Panel -->
      <aside class="lg:col-span-3 sticky top-24 space-y-6">
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 text-right">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800 flex items-center gap-1.5">
              <span class="material-symbols-outlined text-[18px] text-[#d23284]">tune</span>
              <span>فیلترهای پیشرفته</span>
            </h2>
            <button class="text-xs text-[#d23284] hover:underline" type="button">پاک کردن</button>
          </div>

          <!-- Search -->
          <div class="space-y-1.5">
            <label class="text-xs font-medium text-slate-600">جستجوی کالا:</label>
            <div class="relative">
              <input class="input-field w-full h-10 pr-3 pl-8 text-xs text-slate-800 bg-slate-50 border border-slate-200 rounded-xl" placeholder="نام محصول یا برند..." type="text"/>
              <span class="material-symbols-outlined absolute left-2.5 top-2.5 text-slate-400 text-[18px]">search</span>
            </div>
          </div>

          <!-- Categories -->
          <div class="space-y-2">
            <span class="text-xs font-bold text-slate-800 block">دسته‌بندی‌ها:</span>
            <div class="space-y-1.5 text-xs text-slate-600">
              <label class="flex items-center justify-between hover:text-slate-900 cursor-pointer">
                <span class="flex items-center gap-2">
                  <input type="checkbox" checked class="rounded border-slate-300 text-[#d23284] focus:ring-0"/>
                  <span>شامپو و ماسک مو</span>
                </span>
                <span class="text-[11px] text-slate-400">(۱۲)</span>
              </label>
              <label class="flex items-center justify-between hover:text-slate-900 cursor-pointer">
                <span class="flex items-center gap-2">
                  <input type="checkbox" class="rounded border-slate-300 text-[#d23284] focus:ring-0"/>
                  <span>سرم، روغن و دوفاز</span>
                </span>
                <span class="text-[11px] text-slate-400">(۸)</span>
              </label>
              <label class="flex items-center justify-between hover:text-slate-900 cursor-pointer">
                <span class="flex items-center gap-2">
                  <input type="checkbox" class="rounded border-slate-300 text-[#d23284] focus:ring-0"/>
                  <span>کیت‌های بازسازی پلکس</span>
                </span>
                <span class="text-[11px] text-slate-400">(۴)</span>
              </label>
            </div>
          </div>

          <!-- Brands -->
          <div class="space-y-2 pt-3 border-t border-slate-100">
            <span class="text-xs font-bold text-slate-800 block">برندهای بین‌المللی:</span>
            <div class="space-y-1.5 text-xs text-slate-600">
              <label class="flex items-center justify-between hover:text-slate-900 cursor-pointer">
                <span class="flex items-center gap-2">
                  <input type="checkbox" checked class="rounded border-slate-300 text-[#d23284] focus:ring-0"/>
                  <span>Olaplex (آمریکا)</span>
                </span>
                <span class="text-[11px] text-slate-400">(۶)</span>
              </label>
              <label class="flex items-center justify-between hover:text-slate-900 cursor-pointer">
                <span class="flex items-center gap-2">
                  <input type="checkbox" class="rounded border-slate-300 text-[#d23284] focus:ring-0"/>
                  <span>K-Pro (برزیل)</span>
                </span>
                <span class="text-[11px] text-slate-400">(۵)</span>
              </label>
              <label class="flex items-center justify-between hover:text-slate-900 cursor-pointer">
                <span class="flex items-center gap-2">
                  <input type="checkbox" class="rounded border-slate-300 text-[#d23284] focus:ring-0"/>
                  <span>Braé Professional</span>
                </span>
                <span class="text-[11px] text-slate-400">(۴)</span>
              </label>
              <label class="flex items-center justify-between hover:text-slate-900 cursor-pointer">
                <span class="flex items-center gap-2">
                  <input type="checkbox" class="rounded border-slate-300 text-[#d23284] focus:ring-0"/>
                  <span>Moroccanoil</span>
                </span>
                <span class="text-[11px] text-slate-400">(۳)</span>
              </label>
            </div>
          </div>
        </div>
      </aside>

      <!-- Left Main (9 Cols): Products Grid -->
      <main class="lg:col-span-9 space-y-6">
        <!-- Sort & Count Toolbar -->
        <div class="bg-white p-4 rounded-2xl border border-slate-200/80 shadow-xs flex flex-wrap items-center justify-between gap-4">
          <div class="flex items-center gap-2">
            <span class="text-xs font-bold text-slate-800">محصولات منتخب هوم‌کر</span>
            <span class="bg-pink-50 text-[#d23284] text-xs font-semibold px-2 py-0.5 rounded-lg whitespace-nowrap">۶ کالا</span>
          </div>

          <div class="flex items-center gap-2 text-xs">
            <span class="text-slate-500 whitespace-nowrap">مرتب‌سازی:</span>
            <select class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs text-slate-700 focus:outline-none">
              <option>محبوب‌ترین و پرفروش‌ترین</option>
              <option>جدیدترین‌ها</option>
              <option>ارزان‌ترین به گران‌ترین</option>
              <option>گران‌ترین به ارزان‌ترین</option>
            </select>
          </div>
        </div>

        <!-- 6 Equal-Height Product Cards -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 items-stretch">
          <!-- Card 1 -->
          <div class="h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Minimalist bottle of Olaplex No. 4" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBzTVjCz6Bg74H2umU9H_cHWP0MA6yxuX_cKjoWljq3cOHtowwvnBAzOjDjwL1gvbjSrle3-yJJ8114-hab3aiyZ67lQYOCKYo1xbDFpK6yy2BeLhD_o0M-egbYbYY2qrbeLUJdEtZz3uI72w8CgI6J3H8nroIjtSn7MzqMNv6uUnfg9scifA5zzmXiUL-8HAdb_0TMH4qMc71DI3zMHKYhrqAoCkDKbOce9c4QxlqF"/>
                <span class="absolute top-2.5 right-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">۲۵۰ میل</span>
                <span class="absolute top-2.5 left-2.5 bg-pink-50 text-[#d23284] text-[11px] font-bold px-2 py-0.5 rounded-lg border border-pink-100 whitespace-nowrap">باند بیلدینگ</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">OLAPLEX • آمریکا</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۵.۰</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">شامپو فری سولفات اولاپلکس No.4</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                تثبیت‌کننده دائمی پیوندهای دی‌سولفیدی مو، بدون سولفات، گلوتن و کاملاً وگان.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۹۸۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <button class="btn btn-primary w-9 h-9 rounded-xl flex items-center justify-center p-0 shadow-xs" title="افزودن به سبد">
                <span class="material-symbols-outlined text-[18px]">add_shopping_cart</span>
              </button>
            </div>
          </div>

          <!-- Card 2 -->
          <div class="h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Luxury cosmetic jar with rich creamy collagen" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBguwWEenEseB2pQenEo-_Qg3EPitYgAK13kcYUOMX4GLOxBF8b61NRZjaq_JRTz8jAI-ZXr35llCRyrtDgdCnHiBe7A0tvYJ_yNeFqWMTDQ9nqUbLOjVOBNHuKwjQPALDtKCrY54h1-9rDSZXJTs8RmYHA0FJKPWO9rZFvIR5IRd86jNUr_l4a8WrW4dZHs56BajL-OHscsAH1fEnkeNRaiEp7Wj6_c23N5oyvkxRf"/>
                <span class="absolute top-2.5 right-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">۵۰۰ گرم</span>
                <span class="absolute top-2.5 left-2.5 bg-amber-50 text-amber-800 text-[11px] font-bold px-2 py-0.5 rounded-lg border border-amber-100 whitespace-nowrap">کلاژن پلاس</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">K-PRO • برزیل</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۴.۹</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">ماسک موی احیاکننده کلاژن K-Pro</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                تغذیه عمیق فیبر مو و بازگرداندن خاصیت ارتجاعی بعد از دکلره و کراتین سنگین.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۱,۱۵۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <button class="btn btn-primary w-9 h-9 rounded-xl flex items-center justify-center p-0 shadow-xs" title="افزودن به سبد">
                <span class="material-symbols-outlined text-[18px]">add_shopping_cart</span>
              </button>
            </div>
          </div>

          <!-- Card 3 -->
          <div class="h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Two-phase spray" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCtWQ63UbUF5s7Mei9KfVoDlkP-7udOUqa-6oqLyOtI2UOCVGFaLbqiYFu_AQ8IoS7d8UMSGEd_u2t_AAQtmEyg9QY4tobb5kh_ifPrw5Q9NdwdOdBpb-Fa1_QIz22tmoGzqc6sI7XCZvqebcx7AC_cDBjoKjQOlWy8uehaJOofQTLNRCECyspiRo6P2C9ldauDalkCEBmyyTun_piq8yzREht04CjbvbPBLzViBNRy"/>
                <span class="absolute top-2.5 right-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">۲۶۰ میل</span>
                <span class="absolute top-2.5 left-2.5 bg-emerald-50 text-emerald-700 text-[11px] font-bold px-2 py-0.5 rounded-lg border border-emerald-100 whitespace-nowrap">محافظ حرارت</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">BRAÉ • برزیل</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۴.۸</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">سرم دوفاز و اسپری شاین Braé</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                محافظت تا ۲۳۰ درجه حرارت سشوار و اتو، رفع وز مو و ایجاد شاین آینه‌ای.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۸۹۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <button class="btn btn-primary w-9 h-9 rounded-xl flex items-center justify-center p-0 shadow-xs" title="افزودن به سبد">
                <span class="material-symbols-outlined text-[18px]">add_shopping_cart</span>
              </button>
            </div>
          </div>

          <!-- Card 4 -->
          <div class="h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Moroccanoil bottle" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAP18oyxlaMJtsRx1i6b6tPfxzpnvAU2tUhNQR0yoU5Zy27YiHq0TPz9RBhgd9MkdqCEPBh93OvVd4-ZOWcZQ3_IAivmHNqJsG34tKXMkTpuBn99UAaQ2gKKjOfDfbUnI-B1LqVuxUOiAzuHThxjdEE7_hk9a2tXLL4gaE33u7Qaup78p9BIMrLEQYiTlnW-muZgQrTJMP1Vr7Pi4nRWbU3cxEqn4MT8nOh8OdzZZYB"/>
                <span class="absolute top-2.5 right-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">۱۰۰ میل</span>
                <span class="absolute top-2.5 left-2.5 bg-pink-50 text-[#d23284] text-[11px] font-bold px-2 py-0.5 rounded-lg border border-pink-100 whitespace-nowrap">روغن آرگان</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">MOROCCANOIL</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۵.۰</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">روغن آرگان درمانی موروکان اویل</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                اکسیر لطافت بخش مو، غنی از آنتی‌اکسیدان‌ها بدون احساس سنگینی یا چربی.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۱,۴۵۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <button class="btn btn-primary w-9 h-9 rounded-xl flex items-center justify-center p-0 shadow-xs" title="افزودن به سبد">
                <span class="material-symbols-outlined text-[18px]">add_shopping_cart</span>
              </button>
            </div>
          </div>

          <!-- Card 5 -->
          <div class="h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Silver Shampoo bottle" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBzTVjCz6Bg74H2umU9H_cHWP0MA6yxuX_cKjoWljq3cOHtowwvnBAzOjDjwL1gvbjSrle3-yJJ8114-hab3aiyZ67lQYOCKYo1xbDFpK6yy2BeLhD_o0M-egbYbYY2qrbeLUJdEtZz3uI72w8CgI6J3H8nroIjtSn7MzqMNv6uUnfg9scifA5zzmXiUL-8HAdb_0TMH4qMc71DI3zMHKYhrqAoCkDKbOce9c4QxlqF"/>
                <span class="absolute top-2.5 right-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">۳۰۰ میل</span>
                <span class="absolute top-2.5 left-2.5 bg-purple-50 text-purple-700 text-[11px] font-bold px-2 py-0.5 rounded-lg border border-purple-100 whitespace-nowrap">ضد زردی</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">L'ORÉAL • فرانسه</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۴.۷</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">شامپو سیلور لورآل پروفشنال</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                خنثی‌کننده پیگمنت‌های زرد و نارنجی موی دکلره شده و بالیاژ پلاتینه.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۷۶۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <button class="btn btn-primary w-9 h-9 rounded-xl flex items-center justify-center p-0 shadow-xs" title="افزودن به سبد">
                <span class="material-symbols-outlined text-[18px]">add_shopping_cart</span>
              </button>
            </div>
          </div>

          <!-- Card 6 -->
          <div class="h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Kérastase bottle" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBguwWEenEseB2pQenEo-_Qg3EPitYgAK13kcYUOMX4GLOxBF8b61NRZjaq_JRTz8jAI-ZXr35llCRyrtDgdCnHiBe7A0tvYJ_yNeFqWMTDQ9nqUbLOjVOBNHuKwjQPALDtKCrY54h1-9rDSZXJTs8RmYHA0FJKPWO9rZFvIR5IRd86jNUr_l4a8WrW4dZHs56BajL-OHscsAH1fEnkeNRaiEp7Wj6_c23N5oyvkxRf"/>
                <span class="absolute top-2.5 right-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">۱۰۰ میل</span>
                <span class="absolute top-2.5 left-2.5 bg-pink-50 text-[#d23284] text-[11px] font-bold px-2 py-0.5 rounded-lg border border-pink-100 whitespace-nowrap">لوکس رز</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">KÉRASTASE • فرانسه</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۵.۰</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">روغن اکسیر التیم کراستاس رز</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                فرمولاسیون شاهکار با عصاره چای امپریال و روغن‌های کمیاب درخشان‌کننده.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۱,۸۵۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <button class="btn btn-primary w-9 h-9 rounded-xl flex items-center justify-center p-0 shadow-xs" title="افزودن به سبد">
                <span class="material-symbols-outlined text-[18px]">add_shopping_cart</span>
              </button>
            </div>
          </div>
        </div>
      </main>
    </div>

    <!-- FAQ Accordion Card -->
    <div class="mt-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-4" id="faq-accordion">
      <h3 class="text-base font-bold text-slate-800 flex items-center gap-2">
        <span class="material-symbols-outlined text-[#d23284] text-[20px]">help</span>
        <span>پرسش‌های متداول در مورد محصولات هوم‌کر</span>
      </h3>
      <div class="space-y-3 text-xs text-slate-600">
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-100">
          <h4 class="font-bold text-slate-800 mb-1">آیا بعد از کراتین حتماً باید از شامپوی فری‌سولفات استفاده کرد؟</h4>
          <p class="text-slate-500 leading-relaxed">بله؛ سولفات‌ها پاک‌کننده‌های قوی شیمیایی هستند که پوشش کراتین را حل کرده و دوام درمان را از ۱۲ ماه به کمتر از ۲ ماه کاهش می‌دهند.</p>
        </div>
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-100">
          <h4 class="font-bold text-slate-800 mb-1">چگونه می‌توانم از اصالت محصولات اولاپلکس و برزیلی مطمئن شوم؟</h4>
          <p class="text-slate-500 leading-relaxed">کلیه محصولات با پلمپ کمپانی و کد QR قابل اسکن بین‌المللی ارسال می‌شوند که مستقیماً به پایگاه داده اصالت سازنده متصل است.</p>
        </div>
      </div>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ shop-homecare.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_shop_homecare()
def rebuild_services():
    path = os.path.join(FRONTEND_DIR, 'services.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    body = '''
    <!-- Top Hero Section -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-center">
      <div class="max-w-3xl mx-auto flex flex-col items-center gap-4">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284]">
          <span class="w-2 h-2 rounded-full bg-[#d23284] animate-pulse"></span>
          <span class="text-xs font-semibold whitespace-nowrap">منوی VIP و لوکس ترین متدهای روز دنیا ۲۰۲۵ | تضمین ۱۰۰٪ اصالت مواد</span>
        </div>

        <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-800 leading-snug">
          منوی تخصصی خدمات زیبایی و احیای مو <span class="text-[#d23284]">گلَس دریم</span>
        </h1>

        <p class="text-xs sm:text-sm text-slate-500 leading-relaxed max-w-2xl">
          ترکیبی لطیف از فرمولاسیون‌های گیاهی ابریشم‌سازی، تکنیک‌های هارمونیک استایلینگ و متریال لوکس ارگانیک برای درخشش بی‌پایان گیسوان، ناخن‌ها و پوست شما.
        </p>

        <!-- Live Instant Search Bar -->
        <div class="w-full max-w-xl relative mt-2">
          <div class="relative flex items-center bg-slate-50 border border-slate-200 rounded-2xl p-1.5 focus-within:bg-white focus-within:border-[#d23284] transition-all shadow-xs">
            <span class="material-symbols-outlined text-[#d23284] text-[22px] pr-3 pl-2 shrink-0">search_spark</span>
            <input autocomplete="off" class="w-full bg-transparent border-0 text-xs text-slate-800 placeholder:text-slate-400 focus:outline-none pr-1 pl-4" id="serviceSearchInput" placeholder="جستجوی هوشمند خدمت، لاین تخصصی یا تکنیک مورد نظر..." type="text"/>
            <button aria-label="پاک کردن جستجو" class="hidden w-7 h-7 rounded-lg bg-slate-200 hover:bg-slate-300 text-slate-600 flex items-center justify-center transition-colors shrink-0 ml-1" id="clearSearchBtn">
              <span class="material-symbols-outlined text-[14px]">close</span>
            </button>
            <div class="shrink-0 flex items-center gap-1 bg-white border border-slate-200 px-3 py-1 rounded-xl text-[#d23284] text-xs font-medium">
              <span class="material-symbols-outlined text-[14px]">tune</span>
              <span class="hidden sm:inline">فیلتر هوشمند</span>
            </div>
          </div>

          <!-- Micro suggestion tags -->
          <div class="flex items-center justify-center flex-wrap gap-2 mt-3 text-right">
            <span class="text-[11px] text-slate-400">جستجوهای پرطرفدار:</span>
            <button class="text-[11px] text-[#d23284] hover:underline quick-filter-btn" data-search="کراتین">کراتین برزیلی</button>
            <span class="text-slate-300 text-[10px]">•</span>
            <button class="text-[11px] text-[#d23284] hover:underline quick-filter-btn" data-search="بالیاژ">بالیاژ روسی</button>
            <span class="text-slate-300 text-[10px]">•</span>
            <button class="text-[11px] text-[#d23284] hover:underline quick-filter-btn" data-search="اسپا">پدیکور نمک دریایی</button>
            <span class="text-slate-300 text-[10px]">•</span>
            <button class="text-[11px] text-[#d23284] hover:underline quick-filter-btn" data-search="بوتاکس">بوتاکس سرد</button>
          </div>
        </div>
      </div>
    </div>

    <!-- Category Pill Navigation -->
    <div class="mb-8 flex items-center gap-2 overflow-x-auto pb-2 scrollbar-none" id="categoryTabsContainer">
      <button class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-semibold bg-[#d23284] text-white shadow-xs flex items-center gap-1.5 shrink-0" data-category="all">
        <span class="material-symbols-outlined text-[16px]">auto_awesome</span>
        <span>همه لاین‌ها (۱۸)</span>
      </button>
      <button class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] flex items-center gap-1.5 shrink-0" data-category="keratin">
        <span class="material-symbols-outlined text-[16px] text-slate-400">water_drop</span>
        <span>کراتین و احیا</span>
      </button>
      <button class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] flex items-center gap-1.5 shrink-0" data-category="botox">
        <span class="material-symbols-outlined text-[16px] text-slate-400">spa</span>
        <span>بوتاکس و پروتئین</span>
      </button>
      <button class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] flex items-center gap-1.5 shrink-0" data-category="color">
        <span class="material-symbols-outlined text-[16px] text-slate-400">palette</span>
        <span>رنگ و لایت ژورنالی</span>
      </button>
      <button class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] flex items-center gap-1.5 shrink-0" data-category="haircut">
        <span class="material-symbols-outlined text-[16px] text-slate-400">content_cut</span>
        <span>کوتاهی و موخوره‌گیری</span>
      </button>
      <button class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] flex items-center gap-1.5 shrink-0" data-category="styling">
        <span class="material-symbols-outlined text-[16px] text-slate-400">face_retouching_natural</span>
        <span>شینیون و براشینگ</span>
      </button>
      <button class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] flex items-center gap-1.5 shrink-0" data-category="nail">
        <span class="material-symbols-outlined text-[16px] text-slate-400">dry</span>
        <span>کاشت و دیزاین ناخن</span>
      </button>
      <button class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] flex items-center gap-1.5 shrink-0" data-category="lash">
        <span class="material-symbols-outlined text-[16px] text-slate-400">visibility</span>
        <span>مژه و ابرو</span>
      </button>
      <button class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:border-[#d23284] flex items-center gap-1.5 shrink-0" data-category="skincare">
        <span class="material-symbols-outlined text-[16px] text-slate-400">soap</span>
        <span>فیشیال و اسکین‌کر</span>
      </button>
    </div>

    <!-- 12-Column Services Layout -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Right Sidebar (3 Cols) -->
      <aside class="lg:col-span-3 sticky top-24 space-y-6">
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 text-right">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800 flex items-center gap-1.5">
              <span class="material-symbols-outlined text-[18px] text-[#d23284]">spa</span>
              <span>لاین‌های تخصصی</span>
            </h2>
            <span class="text-xs text-slate-400">۱۸ سرویس</span>
          </div>

          <div class="space-y-1.5 text-xs text-slate-600">
            <div class="flex items-center justify-between p-2 rounded-xl bg-pink-50 text-[#d23284] font-semibold cursor-pointer">
              <span>کراتین و نانوریباندینگ</span>
              <span class="text-[11px]">۴ مدل</span>
            </div>
            <div class="flex items-center justify-between p-2 rounded-xl hover:bg-slate-50 cursor-pointer">
              <span>بوتاکس سرد و کلاژن</span>
              <span class="text-[11px] text-slate-400">۳ مدل</span>
            </div>
            <div class="flex items-center justify-between p-2 rounded-xl hover:bg-slate-50 cursor-pointer">
              <span>رنگ، لایت و آمبره</span>
              <span class="text-[11px] text-slate-400">۵ مدل</span>
            </div>
            <div class="flex items-center justify-between p-2 rounded-xl hover:bg-slate-50 cursor-pointer">
              <span>اسپا، پدیکور و فیشیال</span>
              <span class="text-[11px] text-slate-400">۶ مدل</span>
            </div>
          </div>

          <!-- Salon Amenities -->
          <div class="pt-4 border-t border-slate-100 space-y-2">
            <span class="text-xs font-bold text-slate-800 block">امکانات رایگان سالن:</span>
            <div class="space-y-1.5 text-xs text-slate-600">
              <div class="flex items-center gap-2">
                <span class="material-symbols-outlined text-pink-500 text-[16px]">local_cafe</span>
                <span>پذیرایی اختصاصی بار صورتی</span>
              </div>
              <div class="flex items-center gap-2">
                <span class="material-symbols-outlined text-pink-500 text-[16px]">wifi</span>
                <span>اینترنت پرسرعت کلاینت‌ها</span>
              </div>
              <div class="flex items-center gap-2">
                <span class="material-symbols-outlined text-pink-500 text-[16px]">health_and_safety</span>
                <span>تست مو با تریکوسکوپ دیجیتال</span>
              </div>
            </div>
          </div>
        </div>
      </aside>

      <!-- Left Main (9 Cols): Grid & Toolbar -->
      <main class="lg:col-span-9 space-y-6">
        <!-- Section Counter & Sorting Bar -->
        <div class="bg-white p-4 rounded-2xl border border-slate-200/80 shadow-xs flex flex-wrap items-center justify-between gap-4">
          <div class="flex items-center gap-2">
            <span class="text-xs font-bold text-slate-800">لیست لاین‌های تخصصی</span>
            <span class="bg-pink-50 text-[#d23284] text-xs font-semibold px-2 py-0.5 rounded-lg whitespace-nowrap" id="resultsCountBadge">۶ سرویس منتخب</span>
          </div>

          <div class="flex items-center gap-2 text-xs">
            <span class="text-slate-500 whitespace-nowrap">مرتب‌سازی:</span>
            <select class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs text-slate-700 focus:outline-none">
              <option>محبوب‌ترین خدمات</option>
              <option>جدیدترین متدها</option>
              <option>کمترین زمان اجرا</option>
            </select>
          </div>
        </div>

        <!-- 6 Equal-Height Service Cards -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 items-stretch" id="servicesGrid">
          <!-- CARD 1 -->
          <article class="service-card h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all" data-category="keratin" data-keywords="کراتین مو ابریشم نانو احیا صافی فرمالدهید">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Keratin Hair Treatment" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAuflClawS7gIq_nD5QaIcL0Yvm1awK9VL1eJyzNGux5DyCdlJynipskByp9FxaTxJgQs4kXPHZ2NdvnoRZ8UAXbAIJZLkjcpsZJ_-rv0kmAzcmT0WXbdWdEnA8b4mbwxDs1IIKsPtWDe-a5C8j4NwFuWA1L0cSZsFDfB5LhS1HjyPhwNJEAqGb4b_0dElZXJujcusHNRKgEXFrYUTfVUfbLE5-_wV2KBVYVPVRzGe70T799SfDjwxLGA"/>
                <span class="absolute top-2.5 right-2.5 bg-[#d23284] text-white text-[11px] font-bold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">پرطرفدارترین</span>
                <span class="absolute top-2.5 left-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">نانو کریستال</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">مدت: ۳ الی ۴ ساعت</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۴.۹</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">کراتین ابریشمی نانو (نانوریباندینگ)</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                صافی ۱۰۰٪ شیشه‌ای همراه با احیای کورتکس مو، کاملاً بدون گاز و فرمالدئید با ماندگاری یکساله.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۲,۴۰۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <a href="booking.html" class="btn btn-primary h-9 px-3.5 rounded-xl text-xs font-semibold flex items-center gap-1 shadow-xs whitespace-nowrap">
                <span>رزرو نوبت</span>
                <span class="material-symbols-outlined text-[16px]">calendar_today</span>
              </a>
            </div>
          </article>

          <!-- CARD 2 -->
          <article class="service-card h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all" data-category="botox" data-keywords="بوتاکس مو پروتئین تراپی کلاژن سرد ابریشم">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Botox hair therapy" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCtWQ63UbUF5s7Mei9KfVoDlkP-7udOUqa-6oqLyOtI2UOCVGFaLbqiYFu_AQ8IoS7d8UMSGEd_u2t_AAQtmEyg9QY4tobb5kh_ifPrw5Q9NdwdOdBpb-Fa1_QIz22tmoGzqc6sI7XCZvqebcx7AC_cDBjoKjQOlWy8uehaJOofQTLNRCECyspiRo6P2C9ldauDalkCEBmyyTun_piq8yzREht04CjbvbPBLzViBNRy"/>
                <span class="absolute top-2.5 right-2.5 bg-amber-50 text-amber-800 text-[11px] font-bold px-2 py-0.5 rounded-lg border border-amber-100 shadow-xs whitespace-nowrap">احیای فوق‌سریع</span>
                <span class="absolute top-2.5 left-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">سرد و بدون اتو</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">مدت: ۲ ساعت</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۴.۸</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">بوتاکس درمانی سرد و پروتئین‌تراپی</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                آبرسانی عمیق برای موهای سوخته، کشسان و دکلره شده با کمپلکس کلاژن و هیالورونیک اسید.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۱,۸۵۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <a href="booking.html" class="btn btn-primary h-9 px-3.5 rounded-xl text-xs font-semibold flex items-center gap-1 shadow-xs whitespace-nowrap">
                <span>رزرو نوبت</span>
                <span class="material-symbols-outlined text-[16px]">calendar_today</span>
              </a>
            </div>
          </article>

          <!-- CARD 3 -->
          <article class="service-card h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all" data-category="color" data-keywords="رنگ مو لایت بالیاژ آمبره دکلره پلاتینه">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Balayage hair color" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBguwWEenEseB2pQenEo-_Qg3EPitYgAK13kcYUOMX4GLOxBF8b61NRZjaq_JRTz8jAI-ZXr35llCRyrtDgdCnHiBe7A0tvYJ_yNeFqWMTDQ9nqUbLOjVOBNHuKwjQPALDtKCrY54h1-9rDSZXJTs8RmYHA0FJKPWO9rZFvIR5IRd86jNUr_l4a8WrW4dZHs56BajL-OHscsAH1fEnkeNRaiEp7Wj6_c23N5oyvkxRf"/>
                <span class="absolute top-2.5 right-2.5 bg-purple-50 text-purple-700 text-[11px] font-bold px-2 py-0.5 rounded-lg border border-purple-100 shadow-xs whitespace-nowrap">متد روسی ۲۰۲۵</span>
                <span class="absolute top-2.5 left-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">بدون آسیب پلکس</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">مدت: ۴ الی ۶ ساعت</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۵.۰</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">بالیاژ روسی و کالرمِلتینگ ژورنالی</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                دکلره ایمن با پودرهای حاوی باند بیلدینگ و فیدینگ نامحسوس ریشه برای رشد بدون مرز مو.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۳,۲۰۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <a href="booking.html" class="btn btn-primary h-9 px-3.5 rounded-xl text-xs font-semibold flex items-center gap-1 shadow-xs whitespace-nowrap">
                <span>رزرو نوبت</span>
                <span class="material-symbols-outlined text-[16px]">calendar_today</span>
              </a>
            </div>
          </article>

          <!-- CARD 4 -->
          <article class="service-card h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all" data-category="skincare" data-keywords="فیشیال پوست هیدروپیلینگ اسپا پاکسازی جوانسازی">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Facial skincare treatment" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAP18oyxlaMJtsRx1i6b6tPfxzpnvAU2tUhNQR0yoU5Zy27YiHq0TPz9RBhgd9MkdqCEPBh93OvVd4-ZOWcZQ3_IAivmHNqJsG34tKXMkTpuBn99UAaQ2gKKjOfDfbUnI-B1LqVuxUOiAzuHThxjdEE7_hk9a2tXLL4gaE33u7Qaup78p9BIMrLEQYiTlnW-muZgQrTJMP1Vr7Pi4nRWbU3cxEqn4MT8nOh8OdzZZYB"/>
                <span class="absolute top-2.5 right-2.5 bg-blue-50 text-blue-700 text-[11px] font-bold px-2 py-0.5 rounded-lg border border-blue-100 shadow-xs whitespace-nowrap">کابین تخصصی اسکین</span>
                <span class="absolute top-2.5 left-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">دستگاه ۷ کاره</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">مدت: ۹۰ دقیقه</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۴.۹</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">فیشیال تخصصی هیدروپیلینگ و اسپا</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                تخلیه کومدون، لایه‌برداری ملایم، اکسیژن‌تراپی و ماساژ لیفتینگ صورت با سرم‌های طلا.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۱,۴۰۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <a href="booking.html" class="btn btn-primary h-9 px-3.5 rounded-xl text-xs font-semibold flex items-center gap-1 shadow-xs whitespace-nowrap">
                <span>رزرو نوبت</span>
                <span class="material-symbols-outlined text-[16px]">calendar_today</span>
              </a>
            </div>
          </article>

          <!-- CARD 5 -->
          <article class="service-card h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all" data-category="nail" data-keywords="کاشت ناخن مانیکور پدیکور ژلیش روسی">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Nail art treatment" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBDBIQqVUBCEyppMWjUSzrP3Du1fTlv9gOle3OHgzQYKNdZ4L08ScM8ONOK84Ir5Gd_1EVdKWFRaWmFbrp7JJWU3ejBgnMLcoZE0gYhJmLivECCYUg2kB799rpavU_la93LmZ9pZ4LA7RBEXjfCLUMkYcY2vVVnV5lH5FX_0tzZVNoFlLceOQ73BZ5E_UKQTl_EqrCQbDIUEJd47kdX52H3t5pKw4JXE8mheuyu2IS0VYYSVyXsfw3qqA"/>
                <span class="absolute top-2.5 right-2.5 bg-emerald-50 text-emerald-700 text-[11px] font-bold px-2 py-0.5 rounded-lg border border-emerald-100 shadow-xs whitespace-nowrap">استریل مدیکال</span>
                <span class="absolute top-2.5 left-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">لاکژل کهکشانی</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">مدت: ۲ ساعت</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۴.۸</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">کاشت ناخن بیبی‌بومر و ژلیش روسی</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                مانیکور آپارات بدون بریدگی کوتیکول، فرم‌دهی ژورنالی و تاپ‌کوت شاین الماسه ضدخش.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۷۵۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <a href="booking.html" class="btn btn-primary h-9 px-3.5 rounded-xl text-xs font-semibold flex items-center gap-1 shadow-xs whitespace-nowrap">
                <span>رزرو نوبت</span>
                <span class="material-symbols-outlined text-[16px]">calendar_today</span>
              </a>
            </div>
          </article>

          <!-- CARD 6 -->
          <article class="service-card h-full flex flex-col justify-between bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all" data-category="lash" data-keywords="اکستنشن مژه مگا والیوم اسپایک لیفت لمینت">
            <div class="space-y-3">
              <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
                <img class="w-full h-full object-cover" data-alt="Lash extension" src="https://lh3.googleusercontent.com/aida-public/AB6AXuA4s7TwY3olBJV4X7KUrWyjOkbXEMBHwXg0eKWMMSfIUf9ssKk4O-2tgDwDtwTFm5pN1zfHl0x7hvhGc8uqN8F5z2apQUa5ubghrRJhqfT4Mmie1wDvGrz6P_gnsmpmA0LMbd6R76u6uSgYdw8JhJ3VZN5jhyKtst5ZRC7-bpXMQD_J3t7FDbsS5NddHG1e05kFnuhg0lUZkHOALb2ojK_YcXn4LK_R3mpfFVHGb0Zwgh5JZfiFAHEwYg"/>
                <span class="absolute top-2.5 right-2.5 bg-pink-50 text-[#d23284] text-[11px] font-bold px-2 py-0.5 rounded-lg border border-pink-100 shadow-xs whitespace-nowrap">تار ابریشمی کره</span>
                <span class="absolute top-2.5 left-2.5 bg-white/90 backdrop-blur-md text-slate-700 text-[11px] font-semibold px-2 py-0.5 rounded-lg shadow-xs whitespace-nowrap">چسب ضدحساسیت</span>
              </div>
              <div class="flex items-center justify-between text-[11px] text-slate-500">
                <span class="font-medium">مدت: ۲.۵ ساعت</span>
                <div class="flex items-center gap-0.5 text-amber-500 font-bold">
                  <span class="material-symbols-outlined text-[14px]" style="font-variation-settings: 'FILL' 1;">star</span>
                  <span>۴.۹</span>
                </div>
              </div>
              <h3 class="text-sm font-bold text-slate-800 line-clamp-1">اکستنشن مژه تار به تار مگاوالیوم</h3>
              <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                افکت خط چشمی با تارهای سبک ابریشمی بدون ریزش مژه طبیعی با ماندگاری ۴۵ روزه.
              </p>
            </div>
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
              <div>
                <span class="text-base font-bold text-slate-900 price-val">۹۲۰,۰۰۰</span>
                <span class="text-[11px] text-slate-500">تومان</span>
              </div>
              <a href="booking.html" class="btn btn-primary h-9 px-3.5 rounded-xl text-xs font-semibold flex items-center gap-1 shadow-xs whitespace-nowrap">
                <span>رزرو نوبت</span>
                <span class="material-symbols-outlined text-[16px]">calendar_today</span>
              </a>
            </div>
          </article>
        </div>

        <!-- No Results State -->
        <div class="hidden bg-white p-12 rounded-2xl border border-slate-200/80 text-center space-y-4" id="noResultsState">
          <div class="w-16 h-16 rounded-2xl bg-pink-50 text-[#d23284] flex items-center justify-center mx-auto">
            <span class="material-symbols-outlined text-[32px]">search_off</span>
          </div>
          <h3 class="text-base font-bold text-slate-800">خدمتی با این مشخصات یافت نشد!</h3>
          <p class="text-xs text-slate-500">لطفاً عبارت دیگری را جستجو کنید یا فیلترهای اعمال‌شده را ریست نمایید.</p>
          <button class="btn btn-outline h-9 px-4 rounded-xl text-xs font-semibold text-[#d23284] border-[#d23284]/30" id="resetFiltersBtn">
            نمایش همه خدمات
          </button>
        </div>
      </main>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ services.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_shop_homecare()
    rebuild_services()
def rebuild_product_detail():
    path = os.path.join(FRONTEND_DIR, 'product-detail.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*\(function initGlossProductPage\(\).*?</script>)', content, re.DOTALL)
    product_script = script_m.group(1) if script_m else ""
    if product_script and product_script not in footer:
        footer = footer.replace('</body>', f'{product_script}\n</body>')

    body = '''
    <!-- Top Breadcrumb & Quick Actions Bar -->
    <div class="mb-6 bg-white px-6 py-4 rounded-2xl border border-slate-200/80 shadow-sm flex flex-wrap items-center justify-between gap-4">
      <nav aria-label="مسیر راهنما" class="flex items-center flex-wrap gap-2 text-slate-500 text-xs">
        <a class="hover:text-[#d23284] transition-colors flex items-center gap-1" href="index.html">
          <span class="material-symbols-outlined text-[16px]">home</span>
          <span>خانه</span>
        </a>
        <span class="text-slate-300">/</span>
        <a class="hover:text-[#d23284] transition-colors" href="shop.html">فروشگاه هوم‌کر</a>
        <span class="text-slate-300">/</span>
        <span class="text-slate-800 font-semibold">اولاپلکس No.3 پرفکتور ترمیم پیوندها</span>
      </nav>
      <div class="flex items-center gap-2">
        <button class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-slate-50 hover:bg-pink-50 hover:text-[#d23284] text-slate-600 border border-slate-200 text-xs font-medium transition-all" id="wishlist-btn">
          <span class="material-symbols-outlined text-[16px]">favorite</span>
          <span>افزودن به علاقه‌مندی‌ها</span>
        </button>
        <button class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-slate-50 hover:bg-slate-100 text-slate-600 border border-slate-200 text-xs font-medium transition-all">
          <span class="material-symbols-outlined text-[16px]">share</span>
          <span>اشتراک‌گذاری</span>
        </button>
      </div>
    </div>

    <!-- Main Product Stage (12-Col Showcase) -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Right Column: Specs & Purchase Engine (7 Cols in RTL) -->
      <div class="lg:col-span-7 flex flex-col gap-5 text-right">
        <!-- Badges & Verification Row -->
        <div class="flex flex-wrap items-center gap-2">
          <div class="inline-flex items-center gap-1.5 px-3 py-1 rounded-lg bg-pink-50 border border-pink-100 text-[#d23284] text-xs font-semibold">
            <span>✨</span>
            <span>پیشنهاد مستر احیا و تریکولوژیست گلَس دریم</span>
          </div>
          <div class="inline-flex items-center gap-1.5 px-3 py-1 rounded-lg bg-amber-50 text-amber-800 border border-amber-100 text-xs font-medium">
            <span class="material-symbols-outlined text-[15px]" style="font-variation-settings: 'FILL' 1;">verified</span>
            <span>بچ کد اورجینال کالیفرنیا (USA)</span>
          </div>
          <div class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-slate-50 border border-slate-200 text-slate-600 text-xs font-mono">
            <span>شناسه: OLX-89304-US</span>
          </div>
        </div>

        <!-- Title Block -->
        <div class="space-y-1">
          <h1 class="text-xl sm:text-2xl font-extrabold text-slate-800 leading-snug">
            کرم پلکس‌تراپی و پرفکتور ترمیم پیوندهای ساقه مو No.3
          </h1>
          <p class="text-xs text-slate-400 font-mono">
            Olaplex Hair Perfector No.3 Bond Rebuilder — Intensive Treatment
          </p>
        </div>

        <!-- Rating & Client Social Proof -->
        <div class="flex flex-wrap items-center gap-4 py-2 px-3 rounded-xl bg-slate-50 border border-slate-100 text-xs">
          <div class="flex items-center gap-1 text-amber-500 font-bold">
            <span class="material-symbols-outlined text-[16px]" style="font-variation-settings: 'FILL' 1;">star</span>
            <span>۵.۰</span>
            <span class="text-slate-400 font-normal">(۱۲۴ نظر تأیید شده کلاینت‌ها)</span>
          </div>
          <span class="text-slate-300">|</span>
          <div class="flex items-center gap-1 text-emerald-600">
            <span class="material-symbols-outlined text-[16px]">thumb_up</span>
            <span class="font-medium">۹۸٪ خریداران رضایت کامل داشته‌اند</span>
          </div>
        </div>

        <!-- Description -->
        <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">
          فرمولاسیون اختراعی دارای پتنت بین‌المللی با مولکول بیس-آمینوپروپیل دی‌گلیکول دیمالات که پیوندهای دی‌سولفیدی شکسته شده مو ناشی از دکلره، رنگ، اتوکشی شدید و حرارت را از درون کورتکس بازسازی و جوانسازی می‌کند.
        </p>

        <!-- Volume Picker -->
        <div class="space-y-2 pt-2 border-t border-slate-100" id="volume-picker">
          <label class="text-xs font-bold text-slate-800 block">انتخاب حجم محصول:</label>
          <div class="flex flex-wrap gap-2.5">
            <button class="px-4 py-2 rounded-xl text-xs font-semibold bg-[#d23284] text-white shadow-xs whitespace-nowrap" type="button">
              ۱۰۰ میلی‌لیتر (سایز مصرف استاندارد خانگی)
            </button>
            <button class="px-4 py-2 rounded-xl text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700 hover:border-[#d23284] whitespace-nowrap" type="button">
              ۲۵۰ میلی‌لیتر (سایز سالنی - اقتصادی)
            </button>
          </div>
        </div>

        <!-- Quantity & Price & Add to Cart -->
        <div class="pt-4 border-t border-slate-100 flex flex-wrap items-center justify-between gap-4">
          <!-- Quantity Stepper -->
          <div class="flex items-center gap-2">
            <span class="text-xs text-slate-500">تعداد:</span>
            <div class="flex items-center bg-slate-50 border border-slate-200 rounded-xl p-1">
              <button class="w-7 h-7 rounded-lg bg-white hover:bg-slate-100 text-slate-700 flex items-center justify-center shadow-xs" id="qty-minus" type="button">
                <span class="material-symbols-outlined text-[14px]">remove</span>
              </button>
              <span class="w-8 text-center text-xs font-bold text-slate-800" id="qty-display">۱</span>
              <button class="w-7 h-7 rounded-lg bg-white hover:bg-slate-100 text-slate-700 flex items-center justify-center shadow-xs" id="qty-plus" type="button">
                <span class="material-symbols-outlined text-[14px]">add</span>
              </button>
            </div>
          </div>

          <!-- Price -->
          <div class="flex items-baseline gap-2">
            <span class="text-xs text-slate-400 line-through">۱,۶۵۰,۰۰۰</span>
            <div class="flex items-baseline gap-1">
              <span class="text-xl sm:text-2xl font-bold text-[#d23284] price-val">۱,۳۸۰,۰۰۰</span>
              <span class="text-xs text-slate-500 font-semibold">تومان</span>
            </div>
            <span class="px-2 py-0.5 rounded-md bg-pink-100 text-[#d23284] text-[11px] font-bold">۱۵٪ تخفیف</span>
          </div>

          <!-- CTA Button -->
          <button class="btn btn-primary h-11 px-6 rounded-xl text-xs font-semibold shadow-md flex items-center gap-2 whitespace-nowrap" id="add-to-cart-btn" type="button">
            <span class="material-symbols-outlined text-[18px]">add_shopping_cart</span>
            <span>افزودن به سبد خرید</span>
          </button>
        </div>
      </div>

      <!-- Left Column: Gallery & Visuals (5 Cols in RTL) -->
      <div class="lg:col-span-5 space-y-4">
        <div class="relative w-full aspect-[4/3] sm:aspect-square rounded-2xl overflow-hidden bg-slate-100 shadow-md">
          <img class="w-full h-full object-cover" id="main-product-img" data-alt="Olaplex No. 3 Hair Perfector" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBzTVjCz6Bg74H2umU9H_cHWP0MA6yxuX_cKjoWljq3cOHtowwvnBAzOjDjwL1gvbjSrle3-yJJ8114-hab3aiyZ67lQYOCKYo1xbDFpK6yy2BeLhD_o0M-egbYbYY2qrbeLUJdEtZz3uI72w8CgI6J3H8nroIjtSn7MzqMNv6uUnfg9scifA5zzmXiUL-8HAdb_0TMH4qMc71DI3zMHKYhrqAoCkDKbOce9c4QxlqF"/>
          <span class="absolute top-3 right-3 bg-white/90 backdrop-blur-md text-[#d23284] text-xs font-bold px-3 py-1 rounded-lg shadow-xs whitespace-nowrap">
            پرفروش‌ترین هوم‌کر
          </span>
        </div>

        <div class="grid grid-cols-3 gap-2.5">
          <div class="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 border border-slate-100 text-center justify-center">
            <span class="material-symbols-outlined text-[#d23284] text-[18px]">verified</span>
            <span class="text-[11px] font-semibold text-slate-700 whitespace-nowrap">ضمانت اصالت</span>
          </div>
          <div class="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 border border-slate-100 text-center justify-center">
            <span class="material-symbols-outlined text-emerald-600 text-[18px]">qr_code_scanner</span>
            <span class="text-[11px] font-semibold text-slate-700 whitespace-nowrap">کد رجیستری</span>
          </div>
          <div class="flex items-center gap-2 p-2.5 rounded-xl bg-slate-50 border border-slate-100 text-center justify-center">
            <span class="material-symbols-outlined text-blue-600 text-[18px]">lock_reset</span>
            <span class="text-[11px] font-semibold text-slate-700 whitespace-nowrap">پلمپ اورجینال</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Standalone Tabs & Specifications Card -->
    <div class="bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-6">
      <div class="flex items-center gap-2 border-b border-slate-200 pb-3 overflow-x-auto scrollbar-none">
        <button class="px-4 py-2 rounded-xl text-xs font-semibold bg-[#d23284] text-white shadow-xs whitespace-nowrap" id="tab-usage">
          راهنمای مصرف و پروتکل
        </button>
        <button class="px-4 py-2 rounded-xl text-xs font-medium bg-slate-50 text-slate-600 hover:bg-slate-100 whitespace-nowrap" id="tab-ingredients">
          ترکیبات شیمیایی و فرمولاسیون
        </button>
        <button class="px-4 py-2 rounded-xl text-xs font-medium bg-slate-50 text-slate-600 hover:bg-slate-100 whitespace-nowrap" id="tab-reviews">
          نظرات خریداران (۱۲۴)
        </button>
        <button class="px-4 py-2 rounded-xl text-xs font-medium bg-slate-50 text-slate-600 hover:bg-slate-100 whitespace-nowrap" id="tab-faq">
          سوالات متداول
        </button>
      </div>

      <div class="space-y-4 text-xs sm:text-sm text-slate-600 leading-relaxed">
        <h3 class="text-sm font-bold text-slate-800">طرز استفاده تخصصی در خانه:</h3>
        <p>۱. موها را قبل از شستشو با حوله نمدار کنید (روی موی خشک اعمال نشود).</p>
        <p>۲. مقدار مناسبی از کرم No.3 را از ریشه تا ساقه پخش کرده و با شانه دندانه درشت ماساژ دهید.</p>
        <p>۳. حداقل به مدت ۱۰ الی ۳۰ دقیقه روی مو مکث داده و سپس با آب ولرم آبکشی و با شامپو No.4 بشویید.</p>
        <p>۴. این محصول حالت‌دهنده یا نرم‌کننده نیست، بلکه پیونددهنده زنجیره کراتین است و باید حتماً آبکشی شود.</p>
      </div>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ product-detail.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_shop_homecare()
    rebuild_services()
    rebuild_product_detail()
def rebuild_service_detail():
    path = os.path.join(FRONTEND_DIR, 'service-detail.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline calculation script
    script_m = re.search(r'(<script>\s*// Simple interactive price calculation.*?</script>)', content, re.DOTALL)
    calc_script = script_m.group(1) if script_m else ""
    if calc_script and calc_script not in footer:
        footer = footer.replace('</body>', f'{calc_script}\n</body>')

    body = '''
    <!-- Top Service Header & Badges Card -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-4">
      <nav aria-label="Breadcrumb" class="flex items-center gap-2 text-xs text-slate-400">
        <a class="hover:text-[#d23284] transition-colors" data-path="home" href="index.html">خانه</a>
        <span class="text-slate-300">/</span>
        <a class="hover:text-[#d23284] transition-colors" data-path="services" href="services.html">خدمات تخصصی مو</a>
        <span class="text-slate-300">/</span>
        <span class="text-slate-800 font-semibold">کراتین و صافی ابریشمی نانوریباندینگ</span>
      </nav>

      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div class="max-w-3xl space-y-2">
          <div class="inline-flex items-center gap-1.5 bg-pink-50 border border-pink-100 px-3.5 py-1.5 rounded-full text-[#d23284] text-xs font-semibold">
            <span>👑</span>
            <span>برترین پروتکل درمانی و احیای فوق‌تخصصی مو در خاورمیانه</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-800 leading-snug">
            کراتین نانوپروتئینه و صافی شیشه‌ای ۱۰۰٪ با ماندگاری یک‌ساله
          </h1>
          <p class="text-xs sm:text-sm text-slate-500 leading-relaxed">
            تکنولوژی ابریشم‌سازی ارگانیک تار مو بدون گاز و فرمالدئید، با نفوذ عمیق نانوذرات کراتین و هیدروژن‌پروتئین برای احیای موهای آسیب‌دیده، وز و کشسان.
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2.5 shrink-0">
          <div class="flex items-center gap-2 bg-slate-50 border border-slate-200 px-3.5 py-2 rounded-xl text-xs text-slate-700">
            <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
            <span class="font-medium whitespace-nowrap">متریال ارگانیک بدون فرمالدئید</span>
          </div>
          <div class="flex items-center gap-1.5 bg-slate-50 border border-slate-200 px-3.5 py-2 rounded-xl text-xs text-slate-700">
            <span class="material-symbols-outlined text-[16px] text-amber-500" style="font-variation-settings: 'FILL' 1;">star</span>
            <span class="font-medium whitespace-nowrap">رضایت ۹۹.۴٪ کلاینت‌ها</span>
          </div>
          <div class="flex items-center gap-1.5 bg-slate-50 border border-slate-200 px-3.5 py-2 rounded-xl text-xs text-slate-700">
            <span class="material-symbols-outlined text-[16px] text-[#d23284]">schedule</span>
            <span class="font-medium whitespace-nowrap">مدت: ۳ الی ۴ ساعت</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Main Two-Column Bento Layout -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Right Column: Rich Content & Storyline (8 cols in RTL) -->
      <div class="lg:col-span-8 space-y-8 text-right">
        <!-- Transformation Before/After Bento -->
        <div class="bg-white rounded-2xl p-6 sm:p-8 border border-slate-200/80 shadow-sm space-y-6">
          <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
            <div>
              <span class="text-xs text-[#d23284] font-bold uppercase tracking-wider">تغییر شگفت‌انگیز و لطافت ابریشمین</span>
              <h2 class="text-lg font-bold text-slate-800 mt-0.5">معجزه درخشش شیشه‌ای (Glass Hair Mirror Effect)</h2>
            </div>
            <span class="bg-pink-50 text-[#d23284] text-xs font-semibold px-3 py-1 rounded-lg border border-pink-100 whitespace-nowrap">تکنیک اختصاصی گلَس دریم</span>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div class="relative rounded-xl overflow-hidden aspect-[4/3] bg-slate-100">
              <img class="w-full h-full object-cover" data-alt="Before Keratin" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAP18oyxlaMJtsRx1i6b6tPfxzpnvAU2tUhNQR0yoU5Zy27YiHq0TPz9RBhgd9MkdqCEPBh93OvVd4-ZOWcZQ3_IAivmHNqJsG34tKXMkTpuBn99UAaQ2gKKjOfDfbUnI-B1LqVuxUOiAzuHThxjdEE7_hk9a2tXLL4gaE33u7Qaup78p9BIMrLEQYiTlnW-muZgQrTJMP1Vr7Pi4nRWbU3cxEqn4MT8nOh8OdzZZYB"/>
              <span class="absolute top-2.5 right-2.5 bg-slate-900/80 text-white text-[11px] font-bold px-2.5 py-1 rounded-lg">قبل از تراپی (وز و آسیب‌دیده)</span>
            </div>
            <div class="relative rounded-xl overflow-hidden aspect-[4/3] bg-slate-100">
              <img class="w-full h-full object-cover" data-alt="After Keratin" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAuflClawS7gIq_nD5QaIcL0Yvm1awK9VL1eJyzNGux5DyCdlJynipskByp9FxaTxJgQs4kXPHZ2NdvnoRZ8UAXbAIJZLkjcpsZJ_-rv0kmAzcmT0WXbdWdEnA8b4mbwxDs1IIKsPtWDe-a5C8j4NwFuWA1L0cSZsFDfB5LhS1HjyPhwNJEAqGb4b_0dElZXJujcusHNRKgEXFrYUTfVUfbLE5-_wV2KBVYVPVRzGe70T799SfDjwxLGA"/>
              <span class="absolute top-2.5 right-2.5 bg-[#d23284] text-white text-[11px] font-bold px-2.5 py-1 rounded-lg">بعد از نانوریباندینگ (شاین ۱۰۰٪)</span>
            </div>
          </div>
        </div>

        <!-- 4-Step Protocol Workflow Card -->
        <div class="bg-white rounded-2xl p-6 sm:p-8 border border-slate-200/80 shadow-sm space-y-6">
          <h2 class="text-base font-bold text-slate-800">مراحل اجرای پروتکل در سالن سوگند:</h2>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-1.5">
              <span class="w-6 h-6 rounded-lg bg-[#d23284] text-white text-xs font-bold flex items-center justify-center">۱</span>
              <h3 class="text-xs font-bold text-slate-800">اسکن میکروسکوپی و تریکولوژی</h3>
              <p class="text-[11px] text-slate-500 leading-relaxed">بررسی درصد تخلخل، آسیب کوتیکول و میزان کشسانی با دستگاه آنالیزور دیجیتال.</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-1.5">
              <span class="w-6 h-6 rounded-lg bg-[#d23284] text-white text-xs font-bold flex items-center justify-center">۲</span>
              <h3 class="text-xs font-bold text-slate-800">سم‌زدایی و باز کردن کوتیکول</h3>
              <p class="text-[11px] text-slate-500 leading-relaxed">شستشو با کلاریفایینگ شامپوی ارگانیک برای پاکسازی رسوبات فلزات سنگین آب لوله‌کشی.</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-1.5">
              <span class="w-6 h-6 rounded-lg bg-[#d23284] text-white text-xs font-bold flex items-center justify-center">۳</span>
              <h3 class="text-xs font-bold text-slate-800">تزریق نانوذرات کلاژن و کراتین</h3>
              <p class="text-[11px] text-slate-500 leading-relaxed">موادگذاری لایه به لایه با برس سیلیکونی و جذب حداکثری با دستگاه پیکو استیم نانوگان.</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-1.5">
              <span class="w-6 h-6 rounded-lg bg-[#d23284] text-white text-xs font-bold flex items-center justify-center">۴</span>
              <h3 class="text-xs font-bold text-slate-800">تثبیت لیزری و سیلدینگ حرارتی</h3>
              <p class="text-[11px] text-slate-500 leading-relaxed">اتوکشی میلی‌متری با اتوی تیتانیوم کالیبره شده با سنسور مادون قرمز بدون ایجاد بو یا دود.</p>
            </div>
          </div>
        </div>

        <!-- FAQ Container -->
        <div class="bg-white rounded-2xl p-6 sm:p-8 border border-slate-200/80 shadow-sm space-y-4" id="faq-container">
          <h2 class="text-base font-bold text-slate-800">سوالات پرتکرار مراجعین:</h2>
          <div class="space-y-3 text-xs text-slate-600">
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-100">
              <h3 class="font-bold text-slate-800 mb-1">ماندگاری کراتین نانوریباندینگ چقدر است؟</h3>
              <p class="text-slate-500 leading-relaxed">با رعایت روتین هوم‌کر و استفاده از شامپو و ماسک بدون سولفات، ماندگاری بین ۱۰ الی ۱۴ ماه تضمین می‌گردد.</p>
            </div>
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-100">
              <h3 class="font-bold text-slate-800 mb-1">آیا بعد از انجام کراتین قرنطینه وجود دارد؟</h3>
              <p class="text-slate-500 leading-relaxed">خیر، این متد بدون قرنطینه است و موها در همان جلسه در سالن شسته و خشک شده و نتیجه نهایی تحویل داده می‌شود.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Left Column: Interactive Calculator & Booking Box (4 cols in RTL) -->
      <div class="lg:col-span-4 sticky top-24 space-y-6 text-right">
        <div class="bg-white rounded-2xl p-6 border border-slate-200/80 shadow-sm space-y-5" id="calculator-form">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-base font-bold text-slate-800">محاسبه آنلاین هزینه خدمت</h2>
            <span class="bg-pink-50 text-[#d23284] text-xs font-semibold px-2 py-0.5 rounded-lg whitespace-nowrap">برآورد دقیق</span>
          </div>

          <!-- Length Option -->
          <div class="space-y-2" id="length-options">
            <label class="text-xs font-bold text-slate-800 block">قد موهای شما:</label>
            <div class="grid grid-cols-2 gap-2 text-xs">
              <label class="flex items-center gap-2 p-2.5 rounded-xl border border-[#d23284] bg-pink-50/40 text-[#d23284] font-medium cursor-pointer">
                <input type="radio" name="length" value="0" checked class="text-[#d23284] focus:ring-0"/>
                <span>کوتاه تا سرشانه</span>
              </label>
              <label class="flex items-center gap-2 p-2.5 rounded-xl border border-slate-200 hover:border-slate-300 text-slate-700 cursor-pointer">
                <input type="radio" name="length" value="400000" class="text-[#d23284] focus:ring-0"/>
                <span>متوسط تا بند سوتین</span>
              </label>
              <label class="flex items-center gap-2 p-2.5 rounded-xl border border-slate-200 hover:border-slate-300 text-slate-700 cursor-pointer">
                <input type="radio" name="length" value="800000" class="text-[#d23284] focus:ring-0"/>
                <span>بلند تا گودی کمر</span>
              </label>
              <label class="flex items-center gap-2 p-2.5 rounded-xl border border-slate-200 hover:border-slate-300 text-slate-700 cursor-pointer">
                <input type="radio" name="length" value="1200000" class="text-[#d23284] focus:ring-0"/>
                <span>خیلی بلند تا باسن</span>
              </label>
            </div>
          </div>

          <!-- Density Option -->
          <div class="space-y-2 pt-2 border-t border-slate-100" id="density-options">
            <label class="text-xs font-bold text-slate-800 block">حجم و تراکم مو:</label>
            <div class="grid grid-cols-3 gap-2 text-xs">
              <label class="flex items-center gap-1.5 p-2 rounded-xl border border-[#d23284] bg-pink-50/40 text-[#d23284] font-medium cursor-pointer">
                <input type="radio" name="density" value="0" checked class="text-[#d23284] focus:ring-0"/>
                <span>کم‌پشت</span>
              </label>
              <label class="flex items-center gap-1.5 p-2 rounded-xl border border-slate-200 hover:border-slate-300 text-slate-700 cursor-pointer">
                <input type="radio" name="density" value="300000" class="text-[#d23284] focus:ring-0"/>
                <span>متوسط</span>
              </label>
              <label class="flex items-center gap-1.5 p-2 rounded-xl border border-slate-200 hover:border-slate-300 text-slate-700 cursor-pointer">
                <input type="radio" name="density" value="600000" class="text-[#d23284] focus:ring-0"/>
                <span>پرپشت</span>
              </label>
            </div>
          </div>

          <!-- Condition Option -->
          <div class="space-y-2 pt-2 border-t border-slate-100" id="condition-options">
            <label class="text-xs font-bold text-slate-800 block">وضعیت آسیب مو:</label>
            <div class="space-y-1.5 text-xs text-slate-700">
              <label class="flex items-center gap-2 p-2 rounded-xl border border-slate-200 hover:border-slate-300 cursor-pointer">
                <input type="radio" name="condition" value="0" checked class="text-[#d23284] focus:ring-0"/>
                <span>طبیعی و نچرال</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-xl border border-slate-200 hover:border-slate-300 cursor-pointer">
                <input type="radio" name="condition" value="250000" class="text-[#d23284] focus:ring-0"/>
                <span>رنگ‌شده یا آسیب متوسط</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded-xl border border-slate-200 hover:border-slate-300 cursor-pointer">
                <input type="radio" name="condition" value="500000" class="text-[#d23284] focus:ring-0"/>
                <span>دکلره سوخته یا کشسان (نیاز به پلکس پلاس)</span>
              </label>
            </div>
          </div>

          <!-- Final Calculation Display -->
          <div class="pt-4 border-t border-dashed border-slate-200 flex items-center justify-between">
            <div>
              <span class="text-xs text-slate-500 block">هزینه نهایی تخمینی:</span>
              <span class="text-[11px] text-emerald-600 font-medium">بیعانه ۳۰٪ در درگاه</span>
            </div>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-[#d23284] price-val" id="final-price-display">۲,۴۰۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان</span>
            </div>
          </div>

          <!-- CTA Button -->
          <a href="booking.html" class="btn btn-primary w-full h-12 rounded-xl text-sm font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap">
            <span>رزرو آنلاین نوبت این خدمت</span>
            <span class="material-symbols-outlined text-[18px]">calendar_today</span>
          </a>

          <div class="flex items-center justify-center gap-1.5 text-[11px] text-slate-400">
            <span class="material-symbols-outlined text-[15px] text-emerald-500">check_circle</span>
            <span>مشاوره و تست رایگان تار مو در ابتدای جلسه</span>
          </div>
        </div>
      </div>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ service-detail.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_shop_homecare()
    rebuild_services()
    rebuild_product_detail()
    rebuild_service_detail()
def rebuild_therapy_compare():
    path = os.path.join(FRONTEND_DIR, 'therapy-compare.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    body = '''
    <!-- Top Hero Card -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-center">
      <div class="max-w-3xl mx-auto flex flex-col items-center gap-4">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284]">
          <span class="material-symbols-outlined text-[18px]">biotech</span>
          <span class="text-xs font-semibold whitespace-nowrap">هوشمندترین سامانه تریکولوژی و انتخاب تراپی در ایران 🔬✨</span>
        </div>

        <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-800 leading-snug">
          ابزار مقایسه زنده <span class="text-[#d23284]">خدمات احیا و صافی</span> مو
        </h1>

        <p class="text-xs sm:text-sm text-slate-500 leading-relaxed max-w-2xl">
          نمی‌دانید بین کراتین، بوتاکس، پروتئین یا نانوریباندینگ کدام مناسب تار مو و ساختار کورتکس شماست؟ با ابزار هوشمند گلَس دریم مشخصات، شاین، درصد صافی و ماندگاری را در یک نگاه بسنجید.
        </p>

        <!-- Selected Tags Strip -->
        <div class="flex flex-wrap items-center justify-center gap-2 pt-2">
          <span class="text-xs text-slate-500">متدهای انتخاب‌شده:</span>
          <span class="px-3 py-1 rounded-xl bg-pink-50 text-[#d23284] border border-pink-100 text-xs font-semibold whitespace-nowrap">نانو کراتین برزیلی</span>
          <span class="px-3 py-1 rounded-xl bg-blue-50 text-blue-700 border border-blue-100 text-xs font-semibold whitespace-nowrap">بوتاکس سرد ابریشمی</span>
          <span class="px-3 py-1 rounded-xl bg-emerald-50 text-emerald-700 border border-emerald-100 text-xs font-semibold whitespace-nowrap">پروتئین‌تراپی کلاژن پلاس</span>
        </div>
      </div>
    </div>

    <!-- Side-by-Side Comparison Matrix Card -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden text-right">
      <div class="flex items-center justify-between pb-4 border-b border-slate-100 mb-6">
        <div>
          <h2 class="text-base font-bold text-slate-800">ماتریس مقایسه مشخصات بالینی و نتایج</h2>
          <p class="text-xs text-slate-500 mt-0.5">تست‌شده روی بیش از ۵,۰۰۰ تار مو در آزمایشگاه تریکولوژی سالن</p>
        </div>
        <a href="hair-quiz.html" class="btn btn-outline h-9 px-4 rounded-xl text-xs font-semibold text-[#d23284] border-[#d23284]/30 hover:bg-[#d23284] hover:text-white flex items-center gap-1.5 whitespace-nowrap">
          <span class="material-symbols-outlined text-[16px]">psychology</span>
          <span>کوئیز هوشمند مو</span>
        </a>
      </div>

      <!-- Comparison Table Wrapper -->
      <div class="overflow-x-auto">
        <table class="w-full text-right border-collapse min-w-[700px]">
          <thead>
            <tr class="border-b border-slate-200 text-xs font-bold text-slate-700">
              <th class="py-3 px-4 w-1/4">شاخص ارزیابی</th>
              <th class="py-3 px-4 w-1/4 text-[#d23284]">نانو کراتین برزیلی</th>
              <th class="py-3 px-4 w-1/4 text-blue-600">بوتاکس سرد کلاژن</th>
              <th class="py-3 px-4 w-1/4 text-emerald-600">پروتئین‌تراپی پلاس</th>
            </tr>
          </thead>
          <tbody class="text-xs text-slate-600 divide-y divide-slate-100">
            <tr>
              <td class="py-3 px-4 font-bold text-slate-800">میزان صافی (شلاقی)</td>
              <td class="py-3 px-4 font-semibold text-[#d23284]">۱۰۰٪ صافی لخت شیشه‌ای</td>
              <td class="py-3 px-4">۵۰٪ الی ۶۰٪ (طبیعی و خوش‌حالت)</td>
              <td class="py-3 px-4">۷۰٪ الی ۸۰٪ (صافی مخملی)</td>
            </tr>
            <tr>
              <td class="py-3 px-4 font-bold text-slate-800">میزان احیا و بازسازی</td>
              <td class="py-3 px-4">۸۵٪ احیای کوتیکول</td>
              <td class="py-3 px-4 font-semibold text-blue-600">۱۰۰٪ رفع کشسانی و سوختگی</td>
              <td class="py-3 px-4">۹۰٪ ضخیم‌سازی تار نازک</td>
            </tr>
            <tr>
              <td class="py-3 px-4 font-bold text-slate-800">ماندگاری بالینی</td>
              <td class="py-3 px-4 font-semibold text-slate-800">۱۰ تا ۱۴ ماه</td>
              <td class="py-3 px-4">۴ تا ۶ ماه</td>
              <td class="py-3 px-4">۶ تا ۸ ماه</td>
            </tr>
            <tr>
              <td class="py-3 px-4 font-bold text-slate-800">میزان شاین و درخشش</td>
              <td class="py-3 px-4 text-amber-500 font-bold">بسیار بالا (آینه‌ای Mirror)</td>
              <td class="py-3 px-4">طبیعی و ابریشمی</td>
              <td class="py-3 px-4">درخشان و براق</td>
            </tr>
            <tr>
              <td class="py-3 px-4 font-bold text-slate-800">تغییر پایه رنگ مو</td>
              <td class="py-3 px-4">۱ الی ۲ درجه روشن‌تر می‌شود</td>
              <td class="py-3 px-4 font-semibold text-emerald-600">بدون هیچ‌گونه تغییر رنگ</td>
              <td class="py-3 px-4">نیم الی ۱ درجه روشن‌تر</td>
            </tr>
            <tr>
              <td class="py-3 px-4 font-bold text-slate-800">مناسب برای موی دکلره</td>
              <td class="py-3 px-4">نیاز به تست تریکولوژی قبلی</td>
              <td class="py-3 px-4 font-semibold text-blue-600">بسیار عالی (پیشنهاد شماره ۱)</td>
              <td class="py-3 px-4">عالی برای موی دکلره پایه ۷-۸</td>
            </tr>
            <tr>
              <td class="py-3 px-4 font-bold text-slate-800">زمان اجرای کار در سالن</td>
              <td class="py-3 px-4">۳ تا ۴ ساعت</td>
              <td class="py-3 px-4">۱.۵ تا ۲ ساعت</td>
              <td class="py-3 px-4">۲ تا ۳ ساعت</td>
            </tr>
            <tr>
              <td class="py-3 px-4 font-bold text-slate-800">نوع اتوکشی</td>
              <td class="py-3 px-4">اتوکشی میلی‌متری حرارت بالا</td>
              <td class="py-3 px-4 font-semibold text-blue-600">بدون اتوکشی یا باد سشوار</td>
              <td class="py-3 px-4">اتوکشی سبک با درجه متوسط</td>
            </tr>
            <tr>
              <td class="py-3 px-4 font-bold text-slate-800">هزینه پایه میانگین</td>
              <td class="py-3 px-4 font-bold text-slate-900">۲,۴۰۰,۰۰۰ تومان</td>
              <td class="py-3 px-4 font-bold text-slate-900">۱,۸۵۰,۰۰۰ تومان</td>
              <td class="py-3 px-4 font-bold text-slate-900">۲,۱۰۰,۰۰۰ تومان</td>
            </tr>
            <tr>
              <td class="py-3 px-4 font-bold text-slate-800">رزرو آنلاین نوبت</td>
              <td class="py-3 px-4">
                <a href="booking.html" class="btn btn-primary h-8 px-3 rounded-lg text-xs font-semibold inline-flex items-center gap-1 shadow-xs whitespace-nowrap">
                  <span>رزرو کراتین</span>
                  <span class="material-symbols-outlined text-[14px]">arrow_back</span>
                </a>
              </td>
              <td class="py-3 px-4">
                <a href="booking.html" class="btn btn-primary h-8 px-3 rounded-lg text-xs font-semibold inline-flex items-center gap-1 shadow-xs whitespace-nowrap">
                  <span>رزرو بوتاکس</span>
                  <span class="material-symbols-outlined text-[14px]">arrow_back</span>
                </a>
              </td>
              <td class="py-3 px-4">
                <a href="booking.html" class="btn btn-primary h-8 px-3 rounded-lg text-xs font-semibold inline-flex items-center gap-1 shadow-xs whitespace-nowrap">
                  <span>رزرو پروتئین</span>
                  <span class="material-symbols-outlined text-[14px]">arrow_back</span>
                </a>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- AI Recommendation Banner -->
    <div class="bg-gradient-to-l from-pink-50 to-white p-6 sm:p-8 rounded-2xl border border-pink-100 shadow-sm flex flex-col md:flex-row items-center justify-between gap-6 text-right">
      <div class="flex items-center gap-4">
        <div class="w-12 h-12 rounded-2xl bg-[#d23284] text-white flex items-center justify-center shrink-0 shadow-md">
          <span class="material-symbols-outlined text-[24px]">psychology</span>
        </div>
        <div>
          <h3 class="text-base font-bold text-slate-800">هنوز مردد هستید کدام متد مناسب شماست؟</h3>
          <p class="text-xs text-slate-500 mt-1">کوئیز ۲ دقیقه‌ای آنالیز هوشمند تار مو را انجام دهید تا الگوریتم اختصاصی سالن بهترین ترکیب را به شما پیشنهاد دهد.</p>
        </div>
      </div>
      <a href="hair-quiz.html" class="btn btn-primary h-11 px-6 rounded-xl text-xs font-semibold shadow-md flex items-center gap-2 whitespace-nowrap shrink-0">
        <span>شروع تست هوشمند مو</span>
        <span class="material-symbols-outlined text-[18px]">arrow_back</span>
      </a>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ therapy-compare.html rebuilt successfully!")

def rebuild_bridal_packages():
    path = os.path.join(FRONTEND_DIR, 'bridal-packages.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    body = '''
    <!-- Top Hero Section -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div class="max-w-3xl space-y-3">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284]">
            <span class="w-2 h-2 rounded-full bg-[#d23284] animate-pulse"></span>
            <span class="text-xs font-semibold whitespace-nowrap">استودیو رویال عروس گلَس دریم • کالکشن ۲۰۲۵</span>
            <span class="material-symbols-outlined text-[16px]">verified</span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-800 leading-snug">
            درخشش رویایی در به‌یادماندنی‌ترین شب زندگی‌تان 👑✨
          </h1>

          <p class="text-xs sm:text-sm text-slate-500 leading-relaxed max-w-2xl">
            تلفیق شکوه هنر آرایش نچرال اروپایی، ماندگاری متریال ضدآب ۴۸ ساعته و احساس آرامش مطلق در سوئیت اختصاصی VIP؛ جایی که ظرافت چهره شما در کانون نگاه‌ها جاودانه می‌شود.
          </p>

          <div class="flex flex-wrap items-center gap-3 pt-1">
            <a href="#bridal-packages" class="btn btn-primary h-10 px-5 rounded-xl text-xs font-semibold shadow-md flex items-center gap-2 whitespace-nowrap">
              <span>مشاهده و انتخاب پکیج‌ها</span>
              <span class="material-symbols-outlined text-[16px]">arrow_downward</span>
            </a>
            <a href="#consultation-suite" class="btn btn-outline h-10 px-5 rounded-xl text-xs font-semibold text-slate-700 border-slate-200 hover:bg-slate-50 flex items-center gap-2 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px] text-[#d23284]">local_cafe</span>
              <span>رزرو مشاوره حضوری VIP با ولکام درینک</span>
            </a>
          </div>
        </div>

        <!-- Metric Badges Mosaic -->
        <div class="grid grid-cols-1 sm:grid-cols-3 lg:grid-cols-1 gap-3 shrink-0 lg:w-72">
          <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-100 flex items-center gap-3">
            <div class="w-10 h-10 rounded-xl bg-pink-50 text-[#d23284] flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-[20px]">workspace_premium</span>
            </div>
            <div>
              <span class="text-base font-bold text-slate-800 block">+۱,۲۰۰</span>
              <span class="text-[11px] text-slate-500">عروس درخشان در ۵ سال گذشته</span>
            </div>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-100 flex items-center gap-3">
            <div class="w-10 h-10 rounded-xl bg-pink-50 text-[#d23284] flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-[20px]">room_service</span>
            </div>
            <div>
              <span class="text-base font-bold text-slate-800 block">۱۰۰٪ VIP</span>
              <span class="text-[11px] text-slate-500">سوئیت مستر اختصاصی همراه با آتلیه</span>
            </div>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-100 flex items-center gap-3">
            <div class="w-10 h-10 rounded-xl bg-pink-50 text-[#d23284] flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-[20px]">brush</span>
            </div>
            <div>
              <span class="text-base font-bold text-slate-800 block">آسودگی کامل</span>
              <span class="text-[11px] text-slate-500">تست کامل میکاپ قبل از روز مراسم</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 3 Symmetrical Bridal Package Cards -->
    <div class="mb-8" id="bridal-packages">
      <div class="text-center max-w-xl mx-auto mb-6">
        <h2 class="text-xl font-bold text-slate-800">پکیج‌های انحصاری عروس سال ۲۰۲۵</h2>
        <p class="text-xs text-slate-500 mt-1">امکان شخصی‌سازی خدمات هر پکیج متناسب با بودجه و سبک مورد نظر شما</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-6 items-stretch">
        <!-- Package 1: Silver -->
        <div class="h-full flex flex-col justify-between bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md transition-all text-right space-y-6">
          <div class="space-y-4">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100">
              <span class="text-xs font-semibold text-slate-500">سطح کلاسیک</span>
              <span class="px-2.5 py-0.5 rounded-lg bg-slate-100 text-slate-700 text-xs font-bold whitespace-nowrap">سیلور رویال</span>
            </div>
            <h3 class="text-lg font-bold text-slate-800">پکیج سیلور رویال عروس</h3>
            <p class="text-xs text-slate-500 leading-relaxed">مناسب برای مراسم‌های عقد، نامزدی مجلل یا جشن‌های خودمانی‌تر.</p>

            <ul class="space-y-2 text-xs text-slate-600 pt-2">
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>میکاپ حرفه‌ای نچرال اروپایی (متریال Estée Lauder)</span>
              </li>
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>شینیون یا براشینگ هالیوودی ماندگار</span>
              </li>
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>نصب تور، تاج و اکسسوری‌های سر</span>
              </li>
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>کاشت موقت مژه تکی و فرم‌دهی ابرو</span>
              </li>
            </ul>
          </div>

          <div class="pt-4 border-t border-slate-100 space-y-3">
            <div class="flex items-baseline justify-between">
              <span class="text-xs text-slate-500">سرمایه‌گذاری پکیج:</span>
              <div class="flex items-baseline gap-1">
                <span class="text-xl font-bold text-slate-900 price-val">۸,۵۰۰,۰۰۰</span>
                <span class="text-xs text-slate-500">تومان</span>
              </div>
            </div>
            <a href="booking.html" class="btn btn-outline w-full h-11 rounded-xl text-xs font-semibold text-slate-700 border-slate-200 hover:bg-slate-50 flex items-center justify-center gap-1.5 whitespace-nowrap">
              <span>انتخاب پکیج سیلور</span>
              <span class="material-symbols-outlined text-[16px]">arrow_back</span>
            </a>
          </div>
        </div>

        <!-- Package 2: Gold (Featured) -->
        <div class="h-full flex flex-col justify-between bg-white p-6 rounded-2xl border-2 border-[#d23284] shadow-md hover:shadow-lg transition-all text-right space-y-6 relative">
          <div class="absolute -top-3 right-6 bg-[#d23284] text-white text-[11px] font-bold px-3 py-0.5 rounded-full shadow-xs whitespace-nowrap">
            پرطرفدارترین انتخاب عروس‌ها ✨
          </div>

          <div class="space-y-4">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100">
              <span class="text-xs font-semibold text-[#d23284]">سطح پریمیوم</span>
              <span class="px-2.5 py-0.5 rounded-lg bg-pink-50 text-[#d23284] text-xs font-bold whitespace-nowrap">گلدن پرنسس</span>
            </div>
            <h3 class="text-lg font-bold text-slate-800">پکیج گلدن پرنسس VIP</h3>
            <p class="text-xs text-slate-500 leading-relaxed">محبوب‌ترین انتخاب برای مراسم عروسی با خدمات کامل اسکین‌کر و مانیکور.</p>

            <ul class="space-y-2 text-xs text-slate-600 pt-2">
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>کلیه خدمات پکیج سیلور رویال</span>
              </li>
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>فیشیال تخصصی و آبرسانی پوست یک روز قبل مراسم</span>
              </li>
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>کاشت یا ژلیش مانیکور و پدیکور روسی عروس</span>
              </li>
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>جلسه تست کامل میکاپ و هیر استایل</span>
              </li>
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>سوئیت اختصاصی آماده‌سازی با پذیرایی بار صورتی</span>
              </li>
            </ul>
          </div>

          <div class="pt-4 border-t border-slate-100 space-y-3">
            <div class="flex items-baseline justify-between">
              <span class="text-xs text-slate-500">سرمایه‌گذاری پکیج:</span>
              <div class="flex items-baseline gap-1">
                <span class="text-2xl font-bold text-[#d23284] price-val">۱۲,۸۰۰,۰۰۰</span>
                <span class="text-xs text-slate-500 font-semibold">تومان</span>
              </div>
            </div>
            <a href="booking.html" class="btn btn-primary w-full h-11 rounded-xl text-xs font-semibold shadow-md flex items-center justify-center gap-1.5 whitespace-nowrap">
              <span>رزرو پکیج گلدن پرنسس</span>
              <span class="material-symbols-outlined text-[16px]">arrow_back</span>
            </a>
          </div>
        </div>

        <!-- Package 3: Platinum -->
        <div class="h-full flex flex-col justify-between bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md transition-all text-right space-y-6">
          <div class="space-y-4">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100">
              <span class="text-xs font-semibold text-slate-500">سطح امپریال</span>
              <span class="px-2.5 py-0.5 rounded-lg bg-amber-50 text-amber-800 text-xs font-bold whitespace-nowrap">دایموند VIP</span>
            </div>
            <h3 class="text-lg font-bold text-slate-800">پکیج دایموند امپریال سوپر VIP</h3>
            <p class="text-xs text-slate-500 leading-relaxed">لوکس‌ترین تجربه با مستر آرتیست ارشد، ماساژ اسپا و همراهی میکاپ‌آرتیست.</p>

            <ul class="space-y-2 text-xs text-slate-600 pt-2">
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>کلیه خدمات پکیج گلدن پرنسس</span>
              </li>
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>اجرای مستقیم توسط مستر آرتیست بین‌المللی سالن</span>
              </li>
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>پروتکل کامل اسپا، ماساژ ریلکسی و حمام شیر و عسل</span>
              </li>
              <li class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
                <span>اعزام دستیار تا تالار برای فیکس و تاچ‌آپ نهایی</span>
              </li>
            </ul>
          </div>

          <div class="pt-4 border-t border-slate-100 space-y-3">
            <div class="flex items-baseline justify-between">
              <span class="text-xs text-slate-500">سرمایه‌گذاری پکیج:</span>
              <div class="flex items-baseline gap-1">
                <span class="text-xl font-bold text-slate-900 price-val">۱۸,۵۰۰,۰۰۰</span>
                <span class="text-xs text-slate-500">تومان</span>
              </div>
            </div>
            <a href="booking.html" class="btn btn-outline w-full h-11 rounded-xl text-xs font-semibold text-slate-700 border-slate-200 hover:bg-slate-50 flex items-center justify-center gap-1.5 whitespace-nowrap">
              <span>انتخاب پکیج دایموند</span>
              <span class="material-symbols-outlined text-[16px]">arrow_back</span>
            </a>
          </div>
        </div>
      </div>
    </div>

    <!-- VIP Consultation Suite Form Card -->
    <div class="bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-6" id="consultation-suite">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-slate-100">
        <div>
          <h2 class="text-base font-bold text-slate-800">درخواست جلسه مشاوره حضوری VIP با ولکام درینک</h2>
          <p class="text-xs text-slate-500 mt-0.5">در محیطی آرام و بدون عجله با مشاور ارشد عروس چای و شیرینی میل کنید و سبک آرایشتان را نهایی سازید.</p>
        </div>
        <span class="bg-pink-50 text-[#d23284] text-xs font-semibold px-3 py-1 rounded-lg border border-pink-100 whitespace-nowrap shrink-0">
          مشاوره رایگان و بدون تعهد
        </span>
      </div>

      <form class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 text-xs">
        <div class="space-y-1.5">
          <label class="font-bold text-slate-700">نام و نام خانوادگی عروس خانم:</label>
          <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs" placeholder="مثلاً: نیلوفر کمالی" type="text" required/>
        </div>
        <div class="space-y-1.5">
          <label class="font-bold text-slate-700">شماره موبایل جهت هماهنگی:</label>
          <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-left font-mono" placeholder="0912..." type="tel" required/>
        </div>
        <div class="space-y-1.5">
          <label class="font-bold text-slate-700">تاریخ تقریبی مراسم عقد یا عروسی:</label>
          <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs" placeholder="مثلاً: شهریور ۱۴۰۴" type="text"/>
        </div>
        <div class="space-y-1.5" id="welcome-drink">
          <label class="font-bold text-slate-700">نوشیدنی خوش‌آمدگویی مورد علاقه:</label>
          <select class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs">
            <option>آیس لاته وانیلی صورتی</option>
            <option>دمنوش آرام‌بخش بهارنارنج و گل‌سرخ</option>
            <option>اسموتی توت‌فرنگی ارگانیک</option>
            <option>چای ماسالا با هل</option>
          </select>
        </div>
        <div class="sm:col-span-2 lg:col-span-4 pt-2">
          <button class="btn btn-primary h-11 px-8 rounded-xl text-xs font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap" type="submit">
            <span class="material-symbols-outlined text-[18px]">calendar_month</span>
            <span>ثبت درخواست وقت مشاوره VIP</span>
          </button>
        </div>
      </form>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ bridal-packages.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_shop_homecare()
    rebuild_services()
    rebuild_product_detail()
    rebuild_service_detail()
    rebuild_therapy_compare()
    rebuild_bridal_packages()
