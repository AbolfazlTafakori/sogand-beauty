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

print("Rebuild script loaded")
def build_cart_html(header, footer):
    body = '''
    <!-- Top Gamification & Stepper Card -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col lg:flex-row items-center justify-between gap-6">
      <div class="flex items-center gap-4 text-right w-full lg:w-auto">
        <div class="w-12 h-12 rounded-2xl bg-pink-50 border border-pink-100 flex items-center justify-center shrink-0 text-[#d23284]">
          <span class="material-symbols-outlined text-[24px]">card_giftcard</span>
        </div>
        <div>
          <div class="flex items-center gap-2">
            <h1 class="text-lg font-bold text-slate-800">باشگاه مشتریان دختران صورتی</h1>
            <span class="bg-[#d23284]/10 text-[#d23284] text-xs font-semibold px-2.5 py-0.5 rounded-full whitespace-nowrap">+۳۵۰ امتیاز شکوفه هدیه</span>
          </div>
          <p class="text-xs text-slate-500 mt-1">تنها ۴۲۰,۰۰۰ تومان تا دریافت بن رایگان «براشینگ سلطنتی و هیدراتاسیون مو» فاصله دارید! ✨</p>
        </div>
      </div>

      <!-- Linear Gamification Meter & Steps -->
      <div class="flex flex-col sm:flex-row items-center gap-6 w-full lg:w-auto">
        <div class="flex items-center gap-3 w-full sm:w-64">
          <span class="text-xs font-bold text-slate-600">۷۵٪</span>
          <div class="relative w-full h-2.5 rounded-full bg-slate-100 overflow-hidden">
            <div class="absolute top-0 right-0 h-full w-3/4 rounded-full bg-gradient-to-l from-[#d23284] to-pink-400"></div>
          </div>
          <span class="text-sm">🌸</span>
        </div>

        <!-- Visual Step Indicators -->
        <div class="flex items-center gap-2 bg-slate-50 border border-slate-200/80 p-1.5 rounded-xl">
          <div class="flex items-center gap-1.5 bg-[#d23284]/10 text-[#d23284] px-3 py-1 rounded-lg text-xs font-semibold whitespace-nowrap">
            <span class="w-4 h-4 rounded-full bg-[#d23284] text-white flex items-center justify-center text-[10px]">۱</span>
            <span>سبد خرید</span>
          </div>
          <span class="text-slate-300">/</span>
          <div class="flex items-center gap-1.5 text-slate-500 px-2 py-1 text-xs font-medium whitespace-nowrap">
            <span class="w-4 h-4 rounded-full bg-slate-200 text-slate-600 flex items-center justify-center text-[10px]">۲</span>
            <span>اطلاعات رزرو</span>
          </div>
          <span class="text-slate-300">/</span>
          <div class="flex items-center gap-1.5 text-slate-500 px-2 py-1 text-xs font-medium whitespace-nowrap">
            <span class="w-4 h-4 rounded-full bg-slate-200 text-slate-600 flex items-center justify-center text-[10px]">۳</span>
            <span>تأیید نهایی</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Main 12-Column Cart Layout -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Right Stream (8 Cols in RTL): Cart Items -->
      <div class="lg:col-span-8 space-y-6">
        <!-- Notice Pill -->
        <div class="bg-pink-50/60 border border-pink-100 rounded-2xl p-4 flex items-center gap-3 text-right shadow-xs">
          <div class="w-8 h-8 rounded-xl bg-pink-100 text-[#d23284] flex items-center justify-center shrink-0">
            <span class="material-symbols-outlined text-[18px]">alarm</span>
          </div>
          <p class="text-xs sm:text-sm text-slate-700">
            به دلیل تقاضای بالا، سانس‌های رزرو شده در سالن تا <span class="font-bold text-[#d23284]">۱۴:۴۲</span> دقیقه دیگر به صورت اختصاصی برای شما حفظ می‌شوند.
          </p>
        </div>

        <!-- Item 1: Salon Appointment -->
        <div class="bg-white rounded-2xl p-6 border border-slate-200/80 shadow-sm hover:shadow-md transition-all flex flex-col sm:flex-row gap-6">
          <div class="relative w-full sm:w-44 h-44 rounded-xl overflow-hidden shrink-0 bg-slate-100">
            <img class="w-full h-full object-cover" data-alt="Close up photo of glossy flowing silk brunette hair" src="https://lh3.googleusercontent.com/aida-public/AB6AXuA4s7TwY3olBJV4X7KUrWyjOkbXEMBHwXg0eKWMMSfIUf9ssKk4O-2tgDwDtwTFm5pN1zfHl0x7hvhGc8uqN8F5z2apQUa5ubghrRJhqfT4Mmie1wDvGrz6P_gnsmpmA0LMbd6R76u6uSgYdw8JhJ3VZN5jhyKtst5ZRC7-bpXMQD_J3t7FDbsS5NddHG1e05kFnuhg0lUZkHOALb2ojK_YcXn4LK_R3mpfFVHGb0Zwgh5JZfiFAHEwYg"/>
            <span class="absolute top-2.5 right-2.5 bg-white/90 backdrop-blur-md text-[#d23284] text-[11px] font-bold px-2.5 py-1 rounded-lg shadow-xs whitespace-nowrap">
              خدمت سالن VIP
            </span>
          </div>

          <div class="flex flex-col justify-between flex-grow text-right space-y-4">
            <div>
              <div class="flex items-start justify-between gap-2">
                <div class="flex flex-wrap items-center gap-2 mb-1.5">
                  <span class="bg-emerald-50 text-emerald-700 text-xs font-semibold px-2.5 py-0.5 rounded-lg border border-emerald-100 whitespace-nowrap">نوبت تأیید شده</span>
                  <span class="bg-slate-100 text-slate-600 text-xs px-2.5 py-0.5 rounded-lg whitespace-nowrap">شعبه الهیه</span>
                </div>
                <button class="text-slate-400 hover:text-red-500 hover:bg-red-50 w-8 h-8 rounded-lg flex items-center justify-center transition-colors" title="حذف از سبد">
                  <span class="material-symbols-outlined text-[18px]">close</span>
                </button>
              </div>

              <h2 class="text-base font-bold text-slate-800 mb-2">
                بیعانه نوبت کراتین ابریشمی و بوتاکس درمانی مو
              </h2>

              <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 bg-slate-50 p-3 rounded-xl border border-slate-100 text-xs text-slate-600">
                <div class="flex items-center gap-1.5">
                  <span class="material-symbols-outlined text-[16px] text-[#d23284]">calendar_month</span>
                  <span>پنج‌شنبه، ۲۰ اردیبهشت ۱۴۰۳</span>
                </div>
                <div class="flex items-center gap-1.5">
                  <span class="material-symbols-outlined text-[16px] text-[#d23284]">schedule</span>
                  <span>ساعت ۱۵:۰۰ (مدت: ۱۸۰ دقیقه)</span>
                </div>
                <div class="flex items-center gap-1.5">
                  <span class="material-symbols-outlined text-[16px] text-[#d23284]">person</span>
                  <span>مستر آرتیست: نگار رادفر</span>
                </div>
                <div class="flex items-center gap-1.5">
                  <span class="material-symbols-outlined text-[16px] text-[#d23284]">room_service</span>
                  <span>پکیج پذیرایی بار صورتی رایگان</span>
                </div>
              </div>
            </div>

            <div class="flex items-end justify-between pt-3 border-t border-slate-100">
              <div class="flex items-center gap-2">
                <span class="text-xs bg-pink-50 text-[#d23284] px-2.5 py-1 rounded-lg font-medium whitespace-nowrap">بیعانه رزرو قطعی</span>
                <span class="text-xs text-slate-400 line-through">۱,۲۰۰,۰۰۰</span>
              </div>
              <div class="flex items-baseline gap-1">
                <span class="text-xl font-bold text-slate-900 price-val">۸۵۰,۰۰۰</span>
                <span class="text-xs text-slate-500">تومان</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Item 2: Masterclass Academy Course -->
        <div class="bg-white rounded-2xl p-6 border border-slate-200/80 shadow-sm hover:shadow-md transition-all flex flex-col sm:flex-row gap-6">
          <div class="relative w-full sm:w-44 h-44 rounded-xl overflow-hidden shrink-0 bg-slate-100">
            <img class="w-full h-full object-cover" data-alt="High quality editorial flatlay of luxury hairdressing tools" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBDBIQqVUBCEyppMWjUSzrP3Du1fTlv9gOle3OHgzQYKNdZ4L08ScM8ONOK84Ir5Gd_1EVdKWFRaWmFbrp7JJWU3ejBgnMLcoZE0gYhJmLivECCYUg2kB799rpavU_la93LmZ9pZ4LA7RBEXjfCLUMkYcY2vVVnV5lH5FX_0tzZVNoFlLceOQ73BZ5E_UKQTl_EqrCQbDIUEJd47kdX52H3t5pKw4JXE8mheuyu2IS0VYYSVyXsfw3qqA"/>
            <span class="absolute top-2.5 right-2.5 bg-slate-900/80 backdrop-blur-md text-white text-[11px] font-bold px-2.5 py-1 rounded-lg shadow-xs whitespace-nowrap">
              آکادمی بین‌المللی
            </span>
          </div>

          <div class="flex flex-col justify-between flex-grow text-right space-y-4">
            <div>
              <div class="flex items-start justify-between gap-2">
                <div class="flex flex-wrap items-center gap-2 mb-1.5">
                  <span class="bg-pink-50 text-[#d23284] text-xs font-semibold px-2.5 py-0.5 rounded-lg border border-pink-100 whitespace-nowrap">دوره آنلاین + کارگاه حضوری</span>
                  <span class="bg-amber-50 text-amber-800 text-xs px-2.5 py-0.5 rounded-lg border border-amber-100 whitespace-nowrap">ظرفیت ۴ نفر باقی‌مانده</span>
                </div>
                <button class="text-slate-400 hover:text-red-500 hover:bg-red-50 w-8 h-8 rounded-lg flex items-center justify-center transition-colors" title="حذف از سبد">
                  <span class="material-symbols-outlined text-[18px]">close</span>
                </button>
              </div>

              <h2 class="text-base font-bold text-slate-800 mb-2">
                مسترکلاس جامع و بین‌المللی نانوریباندینگ و فیلرتراپی مو ۲۰۲۴
              </h2>

              <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 bg-slate-50 p-3 rounded-xl border border-slate-100 text-xs text-slate-600">
                <div class="flex items-center gap-1.5">
                  <span class="material-symbols-outlined text-[16px] text-amber-600">workspace_premium</span>
                  <span>مدرک بین‌المللی انگلستان (CPD)</span>
                </div>
                <div class="flex items-center gap-1.5">
                  <span class="material-symbols-outlined text-[16px] text-blue-600">videocam</span>
                  <span>دسترسی مادام‌العمر در اسپات‌پلیر</span>
                </div>
                <div class="flex items-center gap-1.5">
                  <span class="material-symbols-outlined text-[16px] text-emerald-600">inventory_2</span>
                  <span>ارسال کیت متریال پریمیوم به درب منزل</span>
                </div>
                <div class="flex items-center gap-1.5">
                  <span class="material-symbols-outlined text-[16px] text-purple-600">support_agent</span>
                  <span>۶ ماه منتورینگ و رفع اشکال آنلاین</span>
                </div>
              </div>
            </div>

            <div class="flex items-end justify-between pt-3 border-t border-slate-100">
              <div class="flex items-center gap-2">
                <span class="text-xs bg-amber-50 text-amber-700 px-2.5 py-1 rounded-lg font-medium whitespace-nowrap">تخفیف پیش‌ثبت‌نام</span>
                <span class="text-xs text-slate-400 line-through">۴,۸۰۰,۰۰۰</span>
              </div>
              <div class="flex items-baseline gap-1">
                <span class="text-xl font-bold text-[#d23284] price-val">۳,۶۵۰,۰۰۰</span>
                <span class="text-xs text-slate-500">تومان</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Add-on Upsell Bar -->
        <div class="bg-gradient-to-l from-pink-50/70 to-white rounded-2xl p-5 border border-pink-100 shadow-sm flex flex-col sm:flex-row items-center justify-between gap-4">
          <div class="flex items-center gap-3.5 text-right w-full sm:w-auto">
            <div class="w-11 h-11 rounded-xl bg-pink-100 flex items-center justify-center text-[#d23284] text-xl shrink-0">
              ✨
            </div>
            <div>
              <h3 class="text-sm font-bold text-slate-800">پک مسافرتی سرم ترمیم‌کننده آرگان مراکشی</h3>
              <p class="text-xs text-slate-500 mt-0.5">همراه همیشگی موهای احیا شده | قیمت استثنایی ویژه سبد جاری</p>
            </div>
          </div>
          <div class="flex items-center justify-between sm:justify-end gap-4 w-full sm:w-auto shrink-0 pt-2 sm:pt-0 border-t sm:border-t-0 border-pink-100">
            <span class="text-sm font-bold text-slate-800">۲۹۰,۰۰۰ <span class="text-xs text-slate-500 font-normal">تومان</span></span>
            <button class="btn btn-outline h-9 px-3.5 rounded-xl text-xs font-semibold flex items-center gap-1 text-[#d23284] border-[#d23284]/30 hover:bg-[#d23284] hover:text-white transition-all whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">add</span>
              <span>افزودن به سبد</span>
            </button>
          </div>
        </div>
      </div>

      <!-- Left Stream (4 Cols in RTL): Sticky Order Summary & Invoice Box -->
      <div class="lg:col-span-4 sticky top-24 space-y-6">
        <div class="bg-white rounded-2xl p-6 border border-slate-200/80 shadow-sm space-y-5">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-base font-bold text-slate-800">خلاصه پیش‌فاکتور</h2>
            <span class="bg-slate-100 text-slate-600 text-xs font-medium px-2.5 py-1 rounded-lg whitespace-nowrap">۲ قلم انتخابی</span>
          </div>

          <!-- Pricing calculations with clean dashed dividers -->
          <div class="space-y-3 text-sm text-slate-600">
            <div class="flex justify-between items-center">
              <span>جمع بهای خدمات و دوره‌ها:</span>
              <span class="font-semibold text-slate-800">۶,۰۰۰,۰۰۰ تومان</span>
            </div>
            <div class="flex justify-between items-center text-[#d23284]">
              <span>تخفیف کمپین تابستانه:</span>
              <span class="font-bold">- ۱,۵۰۰,۰۰۰ تومان</span>
            </div>
            <div class="flex justify-between items-center text-emerald-600 text-xs">
              <span>مالیات بر ارزش افزوده و بیمه:</span>
              <span class="font-semibold">رایگان (مهمان آکادمی)</span>
            </div>
          </div>

          <!-- Blossom Points VIP Switch -->
          <div class="bg-slate-50 p-3.5 rounded-xl border border-slate-100 space-y-2">
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-2">
                <span>🌸</span>
                <span class="text-xs font-bold text-slate-800">خرج ۶۵۰ امتیاز شکوفه</span>
              </div>
              <label class="relative inline-flex items-center cursor-pointer">
                <input checked="" class="sr-only peer" id="points-switch" type="checkbox"/>
                <div class="w-10 h-5 bg-slate-300 peer-focus:outline-none rounded-full peer peer-checked:after:-translate-x-5 peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:right-[2px] after:bg-white after:rounded-full after:h-4 after:w-4 after:transition-all peer-checked:bg-[#d23284]"></div>
              </label>
            </div>
            <div class="flex justify-between items-center text-[11px] text-slate-500">
              <span>کسر ۶۵,۰۰۰ تومان از مبلغ کل</span>
              <span class="text-[#d23284] font-semibold">فعال شد</span>
            </div>
          </div>

          <!-- Coupon Input -->
          <div class="space-y-1.5 text-right">
            <label class="text-xs text-slate-500">کد تخفیف اختصاصی یا بن هدیه:</label>
            <div class="relative flex items-center">
              <input class="input-field w-full h-10 pr-3 pl-20 text-xs text-slate-800 bg-slate-50 border border-slate-200 rounded-xl focus:bg-white" placeholder="کد تخفیف..." type="text" value="GLOSS-GIRL"/>
              <button class="absolute left-1 h-8 px-3 rounded-lg bg-slate-800 text-white text-xs font-medium hover:bg-slate-700 transition-colors whitespace-nowrap">
                اعمال
              </button>
            </div>
            <p class="text-[11px] text-emerald-600 flex items-center gap-1 mt-1">
              <span class="material-symbols-outlined text-[14px]">check_circle</span>
              <span>کد هدیه دختران گلس دریم اعمال شد (۱۰٪ کسر شد)</span>
            </p>
          </div>

          <!-- Final Price Line -->
          <div class="pt-4 border-t border-dashed border-slate-200 flex items-center justify-between">
            <div>
              <span class="text-xs text-slate-500 block">مبلغ نهایی قابل پرداخت:</span>
              <span class="text-[11px] text-emerald-600 font-medium">با احتساب کلیه تخفیف‌ها</span>
            </div>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-[#d23284] price-val" id="final-price">۴,۰۵۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان</span>
            </div>
          </div>

          <!-- Checkout CTA Button -->
          <a href="booking.html" class="btn btn-primary w-full h-12 rounded-xl text-sm font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap">
            <span>ادامه جهت تسویه‌حساب امن</span>
            <span class="material-symbols-outlined text-[18px]">arrow_back</span>
          </a>

          <!-- Security Badge -->
          <div class="flex items-center justify-center gap-1.5 text-xs text-slate-400 pt-1">
            <span class="material-symbols-outlined text-[16px] text-emerald-500">lock</span>
            <span>اتصال رمزنگاری شده ۲۵۶ بیتی شاپرک</span>
          </div>
        </div>

        <!-- Concierge Help Card -->
        <div class="bg-white rounded-2xl p-4 border border-slate-200/80 shadow-xs flex items-center justify-between gap-3">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 rounded-xl bg-pink-50 text-[#d23284] flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-[20px]">support_agent</span>
            </div>
            <div>
              <div class="text-xs font-bold text-slate-800">نیاز به هماهنگی خاص دارید؟</div>
              <div class="text-[11px] text-slate-500">مشاوره تخصصی با مدیر پذیرش سالن</div>
            </div>
          </div>
          <a href="https://wa.me/989120000000" target="_blank" class="text-[#d23284] hover:bg-pink-50 border border-pink-200 px-3 py-1.5 rounded-lg text-xs font-medium transition-colors whitespace-nowrap">
            گفتگو
          </a>
        </div>
      </div>
    </div>

    <!-- Trust, Guarantee & Security Badges Section -->
    <div class="mt-12 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs flex items-center gap-3.5">
        <div class="w-11 h-11 rounded-xl bg-pink-50 text-[#d23284] flex items-center justify-center shrink-0">
          <span class="material-symbols-outlined text-[22px]">verified_user</span>
        </div>
        <div>
          <h3 class="text-xs font-bold text-slate-800">تضمین ۱۰۰٪ اصالت و کیفیت</h3>
          <p class="text-[11px] text-slate-500 mt-0.5">متریال ارگانیک، بدون بو و با ضمانت کتبی</p>
        </div>
      </div>
      <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs flex items-center gap-3.5">
        <div class="w-11 h-11 rounded-xl bg-pink-50 text-[#d23284] flex items-center justify-center shrink-0">
          <span class="material-symbols-outlined text-[22px]">event_repeat</span>
        </div>
        <div>
          <h3 class="text-xs font-bold text-slate-800">امکان تغییر نوبت تا ۴۸ ساعت</h3>
          <p class="text-[11px] text-slate-500 mt-0.5">انعطاف در زمان‌بندی بدون جریمه کنسلی</p>
        </div>
      </div>
      <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs flex items-center gap-3.5">
        <div class="w-11 h-11 rounded-xl bg-pink-50 text-[#d23284] flex items-center justify-center shrink-0">
          <span class="material-symbols-outlined text-[22px]">security</span>
        </div>
        <div>
          <h3 class="text-xs font-bold text-slate-800">درگاه پرداخت امن بانکی</h3>
          <p class="text-[11px] text-slate-500 mt-0.5">تسویه از طریق شبکه ملی شاپرک</p>
        </div>
      </div>
      <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-xs flex items-center gap-3.5">
        <div class="w-11 h-11 rounded-xl bg-pink-50 text-[#d23284] flex items-center justify-center shrink-0">
          <span class="material-symbols-outlined text-[22px]">workspace_premium</span>
        </div>
        <div>
          <h3 class="text-xs font-bold text-slate-800">صدور آنی سرتیفیکیت معتبر</h3>
          <p class="text-[11px] text-slate-500 mt-0.5">مدرک قابل استعلام با کد رهگیری QAL</p>
        </div>
      </div>
    </div>
'''
    return header + body + footer

def rebuild_cart():
    path = os.path.join(FRONTEND_DIR, 'cart.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)
    new_html = build_cart_html(header, footer)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ cart.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_cart()
