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

def rebuild_index():
    path = os.path.join(FRONTEND_DIR, 'index.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    body = '''
    <!-- Section 1: Hero & Interactive Transformation Showcase -->
    <section class="mb-12 bg-white p-6 sm:p-10 rounded-3xl border border-slate-200/80 shadow-sm overflow-hidden">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-10 items-center">
        <!-- Hero Text & CTAs (7 Cols in RTL) -->
        <div class="lg:col-span-7 flex flex-col items-start gap-5 text-right">
          <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284]">
            <span class="w-2 h-2 rounded-full bg-[#d23284] animate-pulse"></span>
            <span class="text-xs font-semibold whitespace-nowrap">سالن زیبایی و آکادمی تخصصی سوگند (گَلَس دریم)</span>
          </div>

          <h1 class="text-2xl sm:text-4xl font-extrabold text-slate-800 leading-tight">
            درخشش ابریشمی و شاین شیشه‌ای؛ <br class="hidden sm:inline"/>
            <span class="text-[#d23284]">معجزه احیای سلامت تارهای موی شما</span>
          </h1>

          <p class="text-sm text-slate-600 leading-relaxed max-w-xl">
            نخستین مرکز تخصصی تریکولوژی، نانوریباندینگ و فیلرتراپی ارگانیک در شمال تهران. با تکنولوژی انحصاری گلس هیر، موهای آسیب‌دیده، وز و دکلره شده را به لطافت حریر بازمی‌گردانیم.
          </p>

          <div class="flex flex-wrap items-center gap-3 pt-2">
            <a href="booking.html" class="btn btn-primary h-12 px-7 rounded-xl text-sm font-semibold shadow-md flex items-center gap-2 whitespace-nowrap">
              <span>رزرو آنلاین وقت مشاوره و نوبت</span>
              <span class="material-symbols-outlined text-[18px]">calendar_month</span>
            </a>
            <a href="hair-quiz.html" class="btn btn-outline h-12 px-6 rounded-xl text-sm font-semibold text-slate-700 border-slate-200 hover:bg-slate-50 flex items-center gap-2 whitespace-nowrap">
              <span class="material-symbols-outlined text-[18px] text-[#d23284]">psychology</span>
              <span>کوئیز هوشمند آنالیز مو</span>
            </a>
          </div>

          <!-- Trust KPIs -->
          <div class="grid grid-cols-3 gap-4 pt-4 border-t border-slate-100 w-full">
            <div>
              <span class="text-xl sm:text-2xl font-bold text-slate-900 block price-val">+۵,۲۰۰</span>
              <span class="text-[11px] text-slate-500">کلاینت راضی در سال جاری</span>
            </div>
            <div>
              <span class="text-xl sm:text-2xl font-bold text-[#d23284] block">۱۰۰٪</span>
              <span class="text-[11px] text-slate-500">تضمین سلامت بدون فرمالدئید</span>
            </div>
            <div>
              <span class="text-xl sm:text-2xl font-bold text-slate-900 block">۱۲ ماه</span>
              <span class="text-[11px] text-slate-500">ماندگاری با گارانتی کتبی</span>
            </div>
          </div>
        </div>

        <!-- Before/After Interactive Comparison Showcase (5 Cols in RTL) -->
        <div class="lg:col-span-5 relative flex flex-col items-center">
          <div class="relative w-full aspect-[4/5] rounded-2xl overflow-hidden shadow-lg border border-slate-200 select-none" id="comparison-container">
            <!-- After Image (Background) -->
            <img class="absolute inset-0 w-full h-full object-cover" data-alt="After Treatment" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAuflClawS7gIq_nD5QaIcL0Yvm1awK9VL1eJyzNGux5DyCdlJynipskByp9FxaTxJgQs4kXPHZ2NdvnoRZ8UAXbAIJZLkjcpsZJ_-rv0kmAzcmT0WXbdWdEnA8b4mbwxDs1IIKsPtWDe-a5C8j4NwFuWA1L0cSZsFDfB5LhS1HjyPhwNJEAqGb4b_0dElZXJujcusHNRKgEXFrYUTfVUfbLE5-_wV2KBVYVPVRzGe70T799SfDjwxLGA"/>
            
            <!-- Before Image (Overlay clipped) -->
            <div class="absolute inset-0 w-1/2 overflow-hidden border-l-2 border-white shadow-xl" id="before-layer">
              <img class="absolute inset-0 w-[200%] max-w-none h-full object-cover" id="before-img" data-alt="Before Treatment" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAP18oyxlaMJtsRx1i6b6tPfxzpnvAU2tUhNQR0yoU5Zy27YiHq0TPz9RBhgd9MkdqCEPBh93OvVd4-ZOWcZQ3_IAivmHNqJsG34tKXMkTpuBn99UAaQ2gKKjOfDfbUnI-B1LqVuxUOiAzuHThxjdEE7_hk9a2tXLL4gaE33u7Qaup78p9BIMrLEQYiTlnW-muZgQrTJMP1Vr7Pi4nRWbU3cxEqn4MT8nOh8OdzZZYB"/>
            </div>

            <!-- Draggable divider line & handle -->
            <div class="absolute top-0 bottom-0 left-1/2 w-0.5 bg-white pointer-events-none -translate-x-1/2 flex items-center justify-center" id="slider-handle">
              <div class="w-8 h-8 rounded-full bg-white shadow-lg flex items-center justify-center text-[#d23284]">
                <span class="material-symbols-outlined text-[18px]">drag_indicator</span>
              </div>
            </div>

            <input class="absolute inset-0 w-full h-full opacity-0 cursor-ew-resize z-20" id="slider-input" max="100" min="0" type="range" value="50"/>

            <span class="absolute top-3 right-3 bg-black/60 backdrop-blur-md text-white text-[11px] font-bold px-2.5 py-1 rounded-lg pointer-events-none">بعد از کراتین (شاین)</span>
            <span class="absolute top-3 left-3 bg-black/60 backdrop-blur-md text-white text-[11px] font-bold px-2.5 py-1 rounded-lg pointer-events-none">قبل از درمان (وز)</span>
          </div>
          <span class="text-[11px] text-slate-400 mt-2">اسلایدر را بکشید تا نتیجه قبل و بعد را مقایسه کنید</span>
        </div>
      </div>
    </section>

    <!-- Section 2: Signature Services Catalog -->
    <section class="mb-12 space-y-6 text-right">
      <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        <div>
          <span class="text-xs text-[#d23284] font-bold uppercase tracking-wider">لاین‌های تخصصی سالن</span>
          <h2 class="text-xl sm:text-2xl font-bold text-slate-800 mt-1">خدمات منتخب و پرطرفدار گلس دریم</h2>
        </div>
        <a href="services.html" class="text-xs font-semibold text-[#d23284] hover:underline flex items-center gap-1 whitespace-nowrap">
          <span>مشاهده همه ۱۸ خدمت تخصصی</span>
          <span class="material-symbols-outlined text-[16px]">arrow_back</span>
        </a>
      </div>

      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <!-- Service 1 -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all flex flex-col justify-between">
          <div class="space-y-3">
            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
              <img class="w-full h-full object-cover" data-alt="Keratin" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAuflClawS7gIq_nD5QaIcL0Yvm1awK9VL1eJyzNGux5DyCdlJynipskByp9FxaTxJgQs4kXPHZ2NdvnoRZ8UAXbAIJZLkjcpsZJ_-rv0kmAzcmT0WXbdWdEnA8b4mbwxDs1IIKsPtWDe-a5C8j4NwFuWA1L0cSZsFDfB5LhS1HjyPhwNJEAqGb4b_0dElZXJujcusHNRKgEXFrYUTfVUfbLE5-_wV2KBVYVPVRzGe70T799SfDjwxLGA"/>
              <span class="absolute top-2.5 right-2.5 bg-[#d23284] text-white text-[11px] font-bold px-2 py-0.5 rounded-lg whitespace-nowrap">نانوریباندینگ</span>
            </div>
            <h3 class="text-sm font-bold text-slate-800">کراتین ابریشمی و بوتاکس درمانی</h3>
            <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">احیا و بازسازی صد درصدی ساختار کورتکس مو با مواد ارگانیک برزیلی بدون گاز.</p>
          </div>
          <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
            <span class="text-xs text-slate-500">از ۲,۴۰۰,۰۰۰ ت</span>
            <a href="booking.html" class="text-xs text-[#d23284] font-semibold hover:underline">رزرو نوبت</a>
          </div>
        </div>

        <!-- Service 2 -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all flex flex-col justify-between">
          <div class="space-y-3">
            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
              <img class="w-full h-full object-cover" data-alt="Color" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBguwWEenEseB2pQenEo-_Qg3EPitYgAK13kcYUOMX4GLOxBF8b61NRZjaq_JRTz8jAI-ZXr35llCRyrtDgdCnHiBe7A0tvYJ_yNeFqWMTDQ9nqUbLOjVOBNHuKwjQPALDtKCrY54h1-9rDSZXJTs8RmYHA0FJKPWO9rZFvIR5IRd86jNUr_l4a8WrW4dZHs56BajL-OHscsAH1fEnkeNRaiEp7Wj6_c23N5oyvkxRf"/>
              <span class="absolute top-2.5 right-2.5 bg-purple-100 text-purple-800 text-[11px] font-bold px-2 py-0.5 rounded-lg whitespace-nowrap">رنگ و لایت</span>
            </div>
            <h3 class="text-sm font-bold text-slate-800">بالیاژ روسی و آمبره ژورنالی</h3>
            <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">تکنیک فید نامحسوس با پودرهای محافظ پلکس برای روشن‌سازی بدون سوختگی.</p>
          </div>
          <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
            <span class="text-xs text-slate-500">از ۳,۲۰۰,۰۰۰ ت</span>
            <a href="booking.html" class="text-xs text-[#d23284] font-semibold hover:underline">رزرو نوبت</a>
          </div>
        </div>

        <!-- Service 3 -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all flex flex-col justify-between">
          <div class="space-y-3">
            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
              <img class="w-full h-full object-cover" data-alt="Bridal" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBDBIQqVUBCEyppMWjUSzrP3Du1fTlv9gOle3OHgzQYKNdZ4L08ScM8ONOK84Ir5Gd_1EVdKWFRaWmFbrp7JJWU3ejBgnMLcoZE0gYhJmLivECCYUg2kB799rpavU_la93LmZ9pZ4LA7RBEXjfCLUMkYcY2vVVnV5lH5FX_0tzZVNoFlLceOQ73BZ5E_UKQTl_EqrCQbDIUEJd47kdX52H3t5pKw4JXE8mheuyu2IS0VYYSVyXsfw3qqA"/>
              <span class="absolute top-2.5 right-2.5 bg-amber-100 text-amber-800 text-[11px] font-bold px-2 py-0.5 rounded-lg whitespace-nowrap">پکیج عروس</span>
            </div>
            <h3 class="text-sm font-bold text-slate-800">استودیو رویال و میکاپ عروس VIP</h3>
            <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">سوئیت مستر اختصاصی، ماندگاری ۴۸ ساعته ضدآب و آرایش سبک نچرال اروپایی.</p>
          </div>
          <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
            <span class="text-xs text-slate-500">از ۸,۵۰۰,۰۰۰ ت</span>
            <a href="bridal-packages.html" class="text-xs text-[#d23284] font-semibold hover:underline">مشاهده پکیج‌ها</a>
          </div>
        </div>

        <!-- Service 4 -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all flex flex-col justify-between">
          <div class="space-y-3">
            <div class="relative w-full aspect-[4/3] rounded-xl overflow-hidden bg-slate-100">
              <img class="w-full h-full object-cover" data-alt="Nail & Spa" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCtWQ63UbUF5s7Mei9KfVoDlkP-7udOUqa-6oqLyOtI2UOCVGFaLbqiYFu_AQ8IoS7d8UMSGEd_u2t_AAQtmEyg9QY4tobb5kh_ifPrw5Q9NdwdOdBpb-Fa1_QIz22tmoGzqc6sI7XCZvqebcx7AC_cDBjoKjQOlWy8uehaJOofQTLNRCECyspiRo6P2C9ldauDalkCEBmyyTun_piq8yzREht04CjbvbPBLzViBNRy"/>
              <span class="absolute top-2.5 right-2.5 bg-emerald-100 text-emerald-800 text-[11px] font-bold px-2 py-0.5 rounded-lg whitespace-nowrap">اسپا و ناخن</span>
            </div>
            <h3 class="text-sm font-bold text-slate-800">کاشت ناخن روسی و پدیکور اسپا</h3>
            <p class="text-xs text-slate-500 line-clamp-2 leading-relaxed">مانیکور مدیکال بدون آسیب کوتیکول، فرم‌دهی دقیق و طراحی با متریال باکیفیت.</p>
          </div>
          <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between">
            <span class="text-xs text-slate-500">از ۷۵۰,۰۰۰ ت</span>
            <a href="booking.html" class="text-xs text-[#d23284] font-semibold hover:underline">رزرو نوبت</a>
          </div>
        </div>
      </div>
    </section>

    <!-- Section 3: Academy & LMS Workshop Banner -->
    <section class="mb-12 bg-gradient-to-l from-slate-900 to-slate-800 p-8 sm:p-12 rounded-3xl text-white shadow-xl text-right overflow-hidden relative" id="academy-section">
      <div class="relative z-10 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        <div class="lg:col-span-8 space-y-4">
          <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/10 text-pink-300 text-xs font-semibold backdrop-blur-md">
            <span>🎓</span>
            <span>آکادمی بین‌المللی گلس دریم • مدرک معتبر CPD انگلستان</span>
          </div>
          <h2 class="text-xl sm:text-3xl font-extrabold leading-snug">
            ورکشاپ‌های جامع تخصصی احیا، صافی و رنگ مو
          </h2>
          <p class="text-xs sm:text-sm text-slate-300 max-w-2xl leading-relaxed">
            از صفر تا تبدیل شدن به یک متخصص حرفه‌ای مو در کنار برترین مدرسین خاورمیانه. آموزش آنلاین در اسپات‌پلیر همراه با کارگاه عملی روی مدل زنده در سالن الهیه.
          </p>
          <div class="flex flex-wrap items-center gap-3 pt-2">
            <a href="workshop-booking.html" class="btn btn-primary h-11 px-6 rounded-xl text-xs font-semibold shadow-md flex items-center gap-2 whitespace-nowrap">
              <span>رزرو صندلی در ورکشاپ بعدی</span>
              <span class="material-symbols-outlined text-[16px]">chair</span>
            </a>
            <a href="academy-player.html" class="bg-white/10 hover:bg-white/20 border border-white/20 text-white h-11 px-6 rounded-xl text-xs font-semibold flex items-center gap-2 whitespace-nowrap transition-all">
              <span>ورود به سامانه آموزش مجازی</span>
              <span class="material-symbols-outlined text-[16px]">play_circle</span>
            </a>
          </div>
        </div>
        <div class="lg:col-span-4 flex items-center justify-center">
          <div class="p-6 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-md text-center space-y-3 w-full max-w-xs">
            <span class="text-3xl">🏅</span>
            <div class="text-base font-bold">سرتیفیکیت بین‌المللی</div>
            <p class="text-xs text-slate-400">امکان استعلام آنلاین کد مدرک در سامانه QAL و ورود تضمینی به بازار کار سالنی.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Section 4: Client Testimonials & Pink Club Loyalty -->
    <section class="mb-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-stretch text-right">
      <!-- Testimonials (7 Cols in RTL) -->
      <div class="lg:col-span-7 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 flex flex-col justify-between">
        <div class="space-y-4">
          <div class="flex items-center justify-between">
            <h2 class="text-base font-bold text-slate-800">تجربه مراجعین و نظرات کلاینت‌ها</h2>
            <div class="flex items-center gap-1 text-amber-500 font-bold text-xs">
              <span class="material-symbols-outlined text-[16px]" style="font-variation-settings: 'FILL' 1;">star</span>
              <span>۴.۹۵ از ۵.۰</span>
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs text-slate-600">
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
              <div class="flex items-center justify-between">
                <span class="font-bold text-slate-800">مینا شمس‌آبادی</span>
                <span class="text-[10px] text-slate-400">۲ روز پیش</span>
              </div>
              <p class="text-slate-500 leading-relaxed">«موهای من بعد از ۲ بار دکلره کاملاً سوخته و آدامسی شده بود. بعد از بوتاکس سرد سوگند جون، معجزه شد و دوباره شانه کشیده میشه.»</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 space-y-2">
              <div class="flex items-center justify-between">
                <span class="font-bold text-slate-800">دکتر آناهیتا فرهمند</span>
                <span class="text-[10px] text-slate-400">۱ هفته پیش</span>
              </div>
              <p class="text-slate-500 leading-relaxed">«محیط سالن بی‌نهایت آرامش‌بخش، پذیرایی عالی و مهم‌تر از همه مواد بدون بو و اشک! به شدت توصیه می‌کنم.»</p>
            </div>
          </div>
        </div>

        <a href="review-rewards.html" class="btn btn-outline h-10 rounded-xl text-xs font-semibold text-[#d23284] border-[#d23284]/30 hover:bg-[#d23284] hover:text-white flex items-center justify-center gap-1.5 whitespace-nowrap">
          <span>ثبت نظر و دریافت امتیاز وفاداری</span>
          <span class="material-symbols-outlined text-[16px]">redeem</span>
        </a>
      </div>

      <!-- Pink Club Banner (5 Cols in RTL) -->
      <div class="lg:col-span-5 bg-gradient-to-br from-pink-50 to-white p-6 sm:p-8 rounded-2xl border border-pink-100 shadow-sm space-y-5 flex flex-col justify-between">
        <div class="space-y-3">
          <div class="flex items-center gap-2">
            <span class="text-2xl">🌸</span>
            <h2 class="text-base font-bold text-slate-800">باشگاه وفاداری دختران صورتی</h2>
          </div>
          <p class="text-xs text-slate-600 leading-relaxed">
            با هر بار مراجعه به سالن، معرفی دوستان یا خرید محصولات هوم‌کر، امتیاز شکوفه کسب کنید و خدمات رایگان مانند براشینگ سلطنتی دریافت نمایید.
          </p>
          <div class="p-3.5 rounded-xl bg-white border border-pink-100 shadow-xs space-y-1">
            <div class="flex justify-between items-center text-xs font-bold text-slate-800">
              <span>سطح عضویت فعلی:</span>
              <span class="text-[#d23284]">دختر شکوفه‌ای (Blossom Girl)</span>
            </div>
            <div class="text-[11px] text-slate-500">پاداش ورود اولیه: ۵۰۰ امتیاز خوش‌آمدگویی</div>
          </div>
        </div>

        <a href="vip-club.html" class="btn btn-primary h-11 rounded-xl text-xs font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap">
          <span>مشاهده پنل باشگاه مشتریان VIP</span>
          <span class="material-symbols-outlined text-[18px]">loyalty</span>
        </a>
      </div>
    </section>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ index.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_index()
def rebuild_vip_club():
    path = os.path.join(FRONTEND_DIR, 'vip-club.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    body = '''
    <!-- Top Loyalty Tier Overview Card -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div class="space-y-3">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284]">
            <span>🌸</span>
            <span class="text-xs font-semibold whitespace-nowrap">باشگاه وفاداری اختصاصی دختران صورتی (Pink Blossom Club)</span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-800 leading-snug">
            امتیاز شکوفه جمع کنید، خدمات لوکس رایگان هدیه بگیرید ✨
          </h1>

          <p class="text-xs sm:text-sm text-slate-500 leading-relaxed max-w-2xl">
            به پاس همراهی گرم شما، با هر تراکنش سالن، خرید محصولات هوم‌کر، ثبت نظر یا معرفی دوستان به سالن سوگند، امتیاز شکوفه به کیف پول شما اضافه می‌شود.
          </p>
        </div>

        <!-- Points Pill Card -->
        <div class="bg-gradient-to-br from-pink-50 to-white p-5 rounded-2xl border border-pink-100 shadow-xs flex flex-col justify-between shrink-0 lg:w-72 space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs text-slate-500">موجودی امتیاز شکوفه:</span>
            <span class="text-xl font-bold text-[#d23284] price-val">۱,۴۵۰</span>
          </div>
          <div class="w-full h-2 rounded-full bg-slate-100 overflow-hidden">
            <div class="h-full w-2/3 bg-gradient-to-l from-[#d23284] to-pink-400 rounded-full"></div>
          </div>
          <div class="flex justify-between items-center text-[11px] text-slate-500">
            <span>سطح: رز طلایی (Gold Rose)</span>
            <span class="text-[#d23284] font-semibold">۵۵۰ تا سطح الماس</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Main 12-Column Layout -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Right Main (7 Cols in RTL): Rewards & Catalog -->
      <div class="lg:col-span-7 space-y-6 text-right">
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-6">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-base font-bold text-slate-800">کاتالوگ هدایای قابل دریافت با امتیاز</h2>
            <span class="bg-pink-50 text-[#d23284] text-xs font-semibold px-2.5 py-1 rounded-lg whitespace-nowrap">۴ پاداش آماده دریافت</span>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <!-- Reward 1 -->
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 hover:border-[#d23284] transition-all space-y-3 flex flex-col justify-between">
              <div class="space-y-2">
                <div class="flex items-center justify-between">
                  <span class="material-symbols-outlined text-[#d23284] text-[24px]">face_retouching_natural</span>
                  <span class="px-2 py-0.5 rounded-lg bg-pink-100 text-[#d23284] text-[11px] font-bold">۵۰۰ امتیاز</span>
                </div>
                <h3 class="text-sm font-bold text-slate-800">براشینگ سلطنتی و هیدراتاسیون مو</h3>
                <p class="text-xs text-slate-500 leading-relaxed">براشینگ ژورنالی همراه با اسپری دوفاز آبرسان قبل از مهمانی.</p>
              </div>
              <button class="btn btn-primary h-9 w-full rounded-xl text-xs font-semibold shadow-xs">
                دریافت کوپن هدیه
              </button>
            </div>

            <!-- Reward 2 -->
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 hover:border-[#d23284] transition-all space-y-3 flex flex-col justify-between">
              <div class="space-y-2">
                <div class="flex items-center justify-between">
                  <span class="material-symbols-outlined text-[#d23284] text-[24px]">dry</span>
                  <span class="px-2 py-0.5 rounded-lg bg-pink-100 text-[#d23284] text-[11px] font-bold">۸۰۰ امتیاز</span>
                </div>
                <h3 class="text-sm font-bold text-slate-800">مانیکور روسی و اسکراب دستان</h3>
                <p class="text-xs text-slate-500 leading-relaxed">ماساژ دست با لوسیون آلوئه‌ورا و فرم‌دهی ناخن‌ها بدون ژلیش.</p>
              </div>
              <button class="btn btn-primary h-9 w-full rounded-xl text-xs font-semibold shadow-xs">
                دریافت کوپن هدیه
              </button>
            </div>

            <!-- Reward 3 -->
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 hover:border-[#d23284] transition-all space-y-3 flex flex-col justify-between">
              <div class="space-y-2">
                <div class="flex items-center justify-between">
                  <span class="material-symbols-outlined text-[#d23284] text-[24px]">shopping_bag</span>
                  <span class="px-2 py-0.5 rounded-lg bg-pink-100 text-[#d23284] text-[11px] font-bold">۱,۲۰۰ امتیاز</span>
                </div>
                <h3 class="text-sm font-bold text-slate-800">کارت تخفیف ۵۰۰ هزار تومانی هوم‌کر</h3>
                <p class="text-xs text-slate-500 leading-relaxed">قابل استفاده برای خرید کلیه شامپوها و سرم‌های اولاپلکس و برزیلی.</p>
              </div>
              <button class="btn btn-primary h-9 w-full rounded-xl text-xs font-semibold shadow-xs">
                دریافت کوپن هدیه
              </button>
            </div>

            <!-- Reward 4 -->
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-100 hover:border-[#d23284] transition-all space-y-3 flex flex-col justify-between">
              <div class="space-y-2">
                <div class="flex items-center justify-between">
                  <span class="material-symbols-outlined text-[#d23284] text-[24px]">soap</span>
                  <span class="px-2 py-0.5 rounded-lg bg-pink-100 text-[#d23284] text-[11px] font-bold">۲,۰۰۰ امتیاز</span>
                </div>
                <h3 class="text-sm font-bold text-slate-800">جلسه کامل فیشیال و اسکین‌کر طلا</h3>
                <p class="text-xs text-slate-500 leading-relaxed">پاکسازی عمقی هیدروپیلینگ همراه با ماسک ژله‌ای طلا و لیفتینگ.</p>
              </div>
              <button class="btn btn-outline h-9 w-full rounded-xl text-xs font-semibold text-slate-400 border-slate-200 cursor-not-allowed" disabled>
                ۵۵۰ امتیاز دیگر نیاز دارید
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- Left Sidebar (5 Cols in RTL): Referral & Rules -->
      <div class="lg:col-span-5 space-y-6 text-right">
        <!-- Referral Box -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-4">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[#d23284] text-[22px]">group_add</span>
            <h2 class="text-base font-bold text-slate-800">معرفی دوستان و کسب امتیاز</h2>
          </div>
          <p class="text-xs text-slate-500 leading-relaxed">
            کد اختصاصی زیر را برای دوستانتان بفرستید. با اولین نوبت رزرو هر دوست، <span class="text-[#d23284] font-bold">+۳۰۰ امتیاز شکوفه</span> به شما و ۱۰٪ تخفیف به دوستتان تعلق می‌گیرد!
          </p>

          <div class="p-3 bg-slate-50 rounded-xl border border-slate-200 flex items-center justify-between">
            <span class="font-mono text-sm font-bold text-slate-800 tracking-wider">GLOSS-SARA-98</span>
            <button class="btn btn-outline h-8 px-3 rounded-lg text-xs font-semibold text-[#d23284] border-[#d23284]/30" id="copyRefBtn">
              کپی کد
            </button>
          </div>
        </div>

        <!-- Rules & Levels -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-4">
          <h2 class="text-base font-bold text-slate-800">راهنمای سطوح وفاداری:</h2>
          <div class="space-y-3 text-xs text-slate-600">
            <div class="p-3 rounded-xl bg-pink-50/50 border border-pink-100 flex items-center justify-between">
              <div>
                <span class="font-bold text-slate-800 block">سطح ۱: دختر شکوفه‌ای (Blossom)</span>
                <span class="text-[11px] text-slate-500">از ۰ تا ۹۹۹ امتیاز • ۵٪ تخفیف خدمات</span>
              </div>
              <span class="text-xs text-emerald-600 font-bold">پاس شد ✓</span>
            </div>
            <div class="p-3 rounded-xl bg-pink-100/60 border border-pink-200 flex items-center justify-between">
              <div>
                <span class="font-bold text-[#d23284] block">سطح ۲: رز طلایی (Gold Rose)</span>
                <span class="text-[11px] text-slate-600">۱,۰۰۰ تا ۱,۹۹۹ امتیاز • ۱۰٪ تخفیف + ولکام درینک</span>
              </div>
              <span class="text-xs text-[#d23284] font-bold">سطح فعلی شما</span>
            </div>
            <div class="p-3 rounded-xl bg-slate-50 border border-slate-100 flex items-center justify-between">
              <div>
                <span class="font-bold text-slate-700 block">سطح ۳: دایموند کویین (Diamond Queen)</span>
                <span class="text-[11px] text-slate-500">۲,۰۰۰+ امتیاز • ۱۵٪ تخفیف دائمی + سوئیت VIP رایگان</span>
              </div>
              <span class="text-xs text-slate-400">قفل</span>
            </div>
          </div>
        </div>
      </div>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ vip-club.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_index()
    rebuild_vip_club()
def rebuild_review_rewards():
    path = os.path.join(FRONTEND_DIR, 'review-rewards.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*// Simple interactive logic for tags.*?</script>)', content, re.DOTALL)
    review_script = script_m.group(1) if script_m else ""
    if review_script and review_script not in footer:
        footer = footer.replace('</body>', f'{review_script}\n</body>')

    body = '''
    <!-- Top Loyalty & Header Reward Counter Card -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-4">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-pink-50 border border-pink-100 text-[#d23284] text-xs font-semibold mb-2">
            <span>✨</span>
            <span>صدای شما، راهنمای ماست</span>
          </div>
          <h1 class="text-xl sm:text-2xl font-bold text-slate-800">ثبت تجربه و دریافت جایزه ۲۰۰ امتیاز شکوفه</h1>
          <p class="text-xs text-slate-500 mt-1">با ثبت نظر واقعی درباره آخرین نوبت خود، امتیاز باشگاه مشتریان و کوپن تخفیف هوم‌کر دریافت کنید.</p>
        </div>
        <div class="p-3 bg-pink-50 rounded-xl border border-pink-100 text-center shrink-0" id="headerRewardCounter">
          <span class="text-lg font-bold text-[#d23284] block price-val">+۲۰۰ امتیاز</span>
          <span class="text-[11px] text-slate-500">پاداش ثبت بازخورد</span>
        </div>
      </div>
    </div>

    <!-- Main 12-Column Layout -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Right Main (7 Cols in RTL): Review Submission Form -->
      <div class="lg:col-span-7 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 text-right">
        <h2 class="text-base font-bold text-slate-800">فرم ثبت نظر و رضایت‌سنجی:</h2>

        <!-- Rating Cards Container -->
        <div class="space-y-2" id="ratingCardsContainer">
          <label class="text-xs font-bold text-slate-700 block">امتیاز کلی شما به خدمات سالن:</label>
          <div class="grid grid-cols-5 gap-2 text-center text-xs">
            <button type="button" class="p-3 rounded-xl border border-slate-200 hover:border-[#d23284] hover:bg-pink-50/50 transition-all flex flex-col items-center gap-1">
              <span class="text-xl">😍</span>
              <span class="font-bold text-slate-800">عالی</span>
            </button>
            <button type="button" class="p-3 rounded-xl border border-[#d23284] bg-pink-50 text-[#d23284] transition-all flex flex-col items-center gap-1">
              <span class="text-xl">😊</span>
              <span class="font-bold">بسیار خوب</span>
            </button>
            <button type="button" class="p-3 rounded-xl border border-slate-200 hover:border-[#d23284] hover:bg-pink-50/50 transition-all flex flex-col items-center gap-1">
              <span class="text-xl">😐</span>
              <span class="font-bold text-slate-800">متوسط</span>
            </button>
            <button type="button" class="p-3 rounded-xl border border-slate-200 hover:border-[#d23284] hover:bg-pink-50/50 transition-all flex flex-col items-center gap-1">
              <span class="text-xl">🙁</span>
              <span class="font-bold text-slate-800">ضعیف</span>
            </button>
            <button type="button" class="p-3 rounded-xl border border-slate-200 hover:border-[#d23284] hover:bg-pink-50/50 transition-all flex flex-col items-center gap-1">
              <span class="text-xl">😡</span>
              <span class="font-bold text-slate-800">ناراضی</span>
            </button>
          </div>
        </div>

        <!-- Compliment Tags -->
        <div class="space-y-2 pt-2 border-t border-slate-100" id="complimentTagGroup">
          <label class="text-xs font-bold text-slate-700 block">چه مواردی را بیشتر پسندیدید؟ (انتخاب کنید):</label>
          <div class="flex flex-wrap gap-2 text-xs">
            <button type="button" class="compliment-pill px-3 py-1.5 rounded-xl border border-slate-200 bg-slate-50 text-slate-700 hover:border-[#d23284] flex items-center gap-1 transition-all whitespace-nowrap" data-selected="false">
              <span class="material-symbols-outlined text-[16px] text-emerald-500 hidden">check</span>
              <span>شاین و براقی فوق‌العاده مو</span>
            </button>
            <button type="button" class="compliment-pill px-3 py-1.5 rounded-xl border border-slate-200 bg-slate-50 text-slate-700 hover:border-[#d23284] flex items-center gap-1 transition-all whitespace-nowrap" data-selected="false">
              <span class="material-symbols-outlined text-[16px] text-emerald-500 hidden">check</span>
              <span>مواد بدون بو و سوزش چشم</span>
            </button>
            <button type="button" class="compliment-pill px-3 py-1.5 rounded-xl border border-slate-200 bg-slate-50 text-slate-700 hover:border-[#d23284] flex items-center gap-1 transition-all whitespace-nowrap" data-selected="false">
              <span class="material-symbols-outlined text-[16px] text-emerald-500 hidden">check</span>
              <span>برخورد گرم و پذیرایی بار صورتی</span>
            </button>
            <button type="button" class="compliment-pill px-3 py-1.5 rounded-xl border border-slate-200 bg-slate-50 text-slate-700 hover:border-[#d23284] flex items-center gap-1 transition-all whitespace-nowrap" data-selected="false">
              <span class="material-symbols-outlined text-[16px] text-emerald-500 hidden">check</span>
              <span>وقت‌شناسی و سرعت اجرای کار</span>
            </button>
          </div>
        </div>

        <!-- Textarea -->
        <div class="space-y-1.5 pt-2 border-t border-slate-100">
          <div class="flex justify-between items-center text-xs">
            <label class="font-bold text-slate-700">متن بازخورد شما:</label>
            <span class="text-slate-400" id="charCounter">۰ / ۵۰۰ کاراکتر</span>
          </div>
          <textarea class="input-field w-full h-28 p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-800 focus:bg-white resize-none" id="reviewTextInput" placeholder="توضیحات و تجربه خود از خدمات سالن یا دوره آموزشی را بنویسید..."></textarea>
        </div>

        <!-- Consent Toggle -->
        <div class="flex items-center gap-2 pt-2">
          <input type="checkbox" id="consentToggle" checked class="rounded border-slate-300 text-[#d23284] focus:ring-0"/>
          <label for="consentToggle" class="text-xs text-slate-600 cursor-pointer">
            موافقم که این بازخورد به صورت عمومی در صفحه خدمات سالن نمایش داده شود.
          </label>
        </div>

        <!-- Submit Button -->
        <button type="button" class="btn btn-primary h-12 w-full rounded-xl text-xs font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap" id="submitReviewBtn">
          <span class="material-symbols-outlined text-[18px]">send</span>
          <span>ارسال بازخورد و ثبت ۲۰۰ امتیاز شکوفه</span>
        </button>

        <!-- Success Toast -->
        <div class="hidden p-4 rounded-xl bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs flex items-center gap-2 transition-all" id="successToast">
          <span class="material-symbols-outlined text-emerald-600 text-[20px]">check_circle</span>
          <span>بازخورد شما با موفقیت ثبت شد و ۲۰۰ امتیاز به حساب باشگاه مشتریان شما افزوده شد! ✨</span>
        </div>
      </div>

      <!-- Left Sidebar (5 Cols in RTL): Rewards Info & Recent Feedback -->
      <div class="lg:col-span-5 space-y-6 text-right">
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-4">
          <h2 class="text-base font-bold text-slate-800">نحوه خرج امتیازات شکوفه:</h2>
          <div class="space-y-2.5 text-xs text-slate-600">
            <div class="flex items-center gap-2">
              <span class="text-[#d23284]">🌸</span>
              <span>هر ۱۰۰ امتیاز = ۱۰,۰۰۰ تومان تخفیف نقدی نوبت</span>
            </div>
            <div class="flex items-center gap-2">
              <span class="text-[#d23284]">🌸</span>
              <span>قابل استفاده در صفحه پرداخت سبد خرید</span>
            </div>
            <div class="flex items-center gap-2">
              <span class="text-[#d23284]">🌸</span>
              <span>امکان تبدیل به بن خرید محصولات هوم‌کر</span>
            </div>
          </div>
        </div>

        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-4">
          <h2 class="text-base font-bold text-slate-800">آخرین نظرات تایید شده:</h2>
          <div class="space-y-3 text-xs text-slate-600">
            <div class="p-3 rounded-xl bg-slate-50 border border-slate-100 space-y-1">
              <div class="flex justify-between items-center font-bold text-slate-800">
                <span>سحر امینی</span>
                <span class="text-amber-500">★★★★★</span>
              </div>
              <p class="text-slate-500">«کراتین ابریشمی ماندگاری فوق‌العاده‌ای داشت. موهام بعد از ۶ ماه هنوز شاین داره.»</p>
            </div>
            <div class="p-3 rounded-xl bg-slate-50 border border-slate-100 space-y-1">
              <div class="flex justify-between items-center font-bold text-slate-800">
                <span>هستی تهرانی</span>
                <span class="text-amber-500">★★★★★</span>
              </div>
              <p class="text-slate-500">«محیط سالن و رفتار پرسنل عالی بود. به خصوص پذیرایی بار صورتی.»</p>
            </div>
          </div>
        </div>
      </div>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ review-rewards.html rebuilt successfully!")

def rebuild_workshop_booking():
    path = os.path.join(FRONTEND_DIR, 'workshop-booking.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline countdown script
    script_m = re.search(r'(<script>\s*// Countdown Timer Simulation.*?</script>)', content, re.DOTALL)
    ws_script = script_m.group(1) if script_m else ""
    if ws_script and ws_script not in footer:
        footer = footer.replace('</body>', f'{ws_script}\n</body>')

    body = '''
    <!-- Top Hero Section & Countdown Card -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div class="space-y-3">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284]">
            <span class="w-2 h-2 rounded-full bg-[#d23284] animate-pulse"></span>
            <span class="text-xs font-semibold whitespace-nowrap">ثبت‌نام دوره جامع خرداد ۱۴۰۴ • ظرفیت محدود صندلی‌های VIP</span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-800 leading-snug">
            ورکشاپ تخصصی نانوریباندینگ و فیلرتراپی مو ۲۰۲۵ 🎓
          </h1>

          <p class="text-xs sm:text-sm text-slate-500 leading-relaxed max-w-2xl">
            آموزش تئوری و تکنیکال به همراه کارگاه عملی صفر تا صد روی مدل زنده در سالن الهیه با اعطای مدرک بین‌المللی انگلستان (CPD) و پشتیبانی نامحدود.
          </p>
        </div>

        <!-- Countdown Timer -->
        <div class="bg-gradient-to-br from-pink-50 to-white p-5 rounded-2xl border border-pink-100 shadow-xs flex flex-col items-center justify-center shrink-0 lg:w-72 space-y-2">
          <span class="text-xs font-bold text-slate-700">زمان باقی‌مانده تا شروع ورکشاپ:</span>
          <div class="flex items-center gap-2 dir-ltr">
            <div class="flex flex-col items-center">
              <span class="w-11 h-11 rounded-xl bg-slate-900 text-white font-mono text-base font-bold flex items-center justify-center shadow-xs" id="countdown-days">۰۲</span>
              <span class="text-[10px] text-slate-400 mt-1">روز</span>
            </div>
            <span class="text-slate-400 font-bold">:</span>
            <div class="flex flex-col items-center">
              <span class="w-11 h-11 rounded-xl bg-slate-900 text-white font-mono text-base font-bold flex items-center justify-center shadow-xs" id="countdown-hours">۱۴</span>
              <span class="text-[10px] text-slate-400 mt-1">ساعت</span>
            </div>
            <span class="text-slate-400 font-bold">:</span>
            <div class="flex flex-col items-center">
              <span class="w-11 h-11 rounded-xl bg-slate-900 text-white font-mono text-base font-bold flex items-center justify-center shadow-xs" id="countdown-mins">۳۵</span>
              <span class="text-[10px] text-slate-400 mt-1">دقیقه</span>
            </div>
            <span class="text-slate-400 font-bold">:</span>
            <div class="flex flex-col items-center">
              <span class="w-11 h-11 rounded-xl bg-[#d23284] text-white font-mono text-base font-bold flex items-center justify-center shadow-xs" id="countdown-secs">۴۸</span>
              <span class="text-[10px] text-[#d23284] font-semibold mt-1">ثانیه</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Main 12-Column Layout -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Right Sidebar (5 Cols in RTL): Workshop Details & Seat Picker -->
      <div class="lg:col-span-5 space-y-6 text-right">
        <!-- Interactive Seat Picker -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-4" id="seat-picker-section">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-base font-bold text-slate-800">نقشه صندلی‌های ورکشاپ</h2>
            <span class="bg-pink-50 text-[#d23284] text-xs font-semibold px-2.5 py-0.5 rounded-lg whitespace-nowrap">فقط ۴ صندلی خالی</span>
          </div>

          <div class="space-y-3">
            <div class="flex items-center justify-between text-xs font-bold text-slate-700">
              <span>ردیف اول (صندلی‌های VIP نزدیک به استیج):</span>
            </div>
            <div class="grid grid-cols-4 gap-2" id="row-1-seats">
              <button type="button" class="seat-btn p-3 rounded-xl border border-slate-200 hover:border-[#d23284] text-center space-y-1 transition-all">
                <span class="material-symbols-outlined text-[#d23284] text-[20px] block">chair</span>
                <span class="text-xs font-bold block">A1</span>
                <span class="seat-badge text-[9px] bg-emerald-50 text-emerald-700 px-1 py-0.2 rounded block whitespace-nowrap">آزاد</span>
              </button>
              <button type="button" class="seat-btn p-3 rounded-xl border border-[#d23284] bg-pink-50 text-[#d23284] text-center space-y-1 transition-all">
                <span class="material-symbols-outlined text-[#d23284] text-[20px] block">chair</span>
                <span class="text-xs font-bold block">A2</span>
                <span class="seat-badge text-[9px] bg-[#d23284] text-white px-1 py-0.2 rounded block whitespace-nowrap">انتخاب شما</span>
              </button>
              <button type="button" disabled class="p-3 rounded-xl border border-slate-100 bg-slate-100 text-slate-400 text-center space-y-1 cursor-not-allowed">
                <span class="material-symbols-outlined text-[20px] block">chair</span>
                <span class="text-xs font-bold block">A3</span>
                <span class="text-[9px] text-slate-400 block whitespace-nowrap">رزرو شده</span>
              </button>
              <button type="button" disabled class="p-3 rounded-xl border border-slate-100 bg-slate-100 text-slate-400 text-center space-y-1 cursor-not-allowed">
                <span class="material-symbols-outlined text-[20px] block">chair</span>
                <span class="text-xs font-bold block">A4</span>
                <span class="text-[9px] text-slate-400 block whitespace-nowrap">رزرو شده</span>
              </button>
            </div>

            <div class="flex items-center justify-between text-xs font-bold text-slate-700 pt-2">
              <span>ردیف دوم (صندلی‌های عمومی):</span>
            </div>
            <div class="grid grid-cols-4 gap-2" id="row-2-seats">
              <button type="button" class="seat-btn p-3 rounded-xl border border-slate-200 hover:border-[#d23284] text-center space-y-1 transition-all">
                <span class="material-symbols-outlined text-slate-600 text-[20px] block">chair</span>
                <span class="text-xs font-bold block">B1</span>
                <span class="seat-badge text-[9px] bg-emerald-50 text-emerald-700 px-1 py-0.2 rounded block whitespace-nowrap">آزاد</span>
              </button>
              <button type="button" class="seat-btn p-3 rounded-xl border border-slate-200 hover:border-[#d23284] text-center space-y-1 transition-all">
                <span class="material-symbols-outlined text-slate-600 text-[20px] block">chair</span>
                <span class="text-xs font-bold block">B2</span>
                <span class="seat-badge text-[9px] bg-emerald-50 text-emerald-700 px-1 py-0.2 rounded block whitespace-nowrap">آزاد</span>
              </button>
              <button type="button" disabled class="p-3 rounded-xl border border-slate-100 bg-slate-100 text-slate-400 text-center space-y-1 cursor-not-allowed">
                <span class="material-symbols-outlined text-[20px] block">chair</span>
                <span class="text-xs font-bold block">B3</span>
                <span class="text-[9px] text-slate-400 block whitespace-nowrap">رزرو شده</span>
              </button>
              <button type="button" class="seat-btn p-3 rounded-xl border border-slate-200 hover:border-[#d23284] text-center space-y-1 transition-all">
                <span class="material-symbols-outlined text-slate-600 text-[20px] block">chair</span>
                <span class="text-xs font-bold block">B4</span>
                <span class="seat-badge text-[9px] bg-emerald-50 text-emerald-700 px-1 py-0.2 rounded block whitespace-nowrap">آزاد</span>
              </button>
            </div>
          </div>

          <!-- Selected Seat Summary -->
          <div class="p-3 rounded-xl bg-pink-50 border border-pink-100 space-y-1" id="selected-seat-card">
            <div class="flex justify-between items-center text-xs font-bold text-slate-800">
              <span id="selected-seat-name">صندلی انتخابی: ردیف اول A2 (VIP)</span>
              <span class="text-[#d23284]">۳,۶۵۰,۰۰۰ تومان</span>
            </div>
            <p class="text-[11px] text-slate-500" id="selected-seat-perks">شامل کیت ابزار رایگان و اولویت پرسش و پاسخ عملی روی مدل زنده.</p>
          </div>
        </div>

        <!-- Syllabus Breakdown -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-3">
          <h2 class="text-base font-bold text-slate-800">سرفصل‌های آموزشی دوره:</h2>
          <ul class="space-y-2 text-xs text-slate-600">
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
              <span>تریکولوژی پیشرفته و شناخت کورتکس و کوتیکول مو</span>
            </li>
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
              <span>تکنیک نانوریباندینگ و فیلرتراپی بدون بو و دود</span>
            </li>
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
              <span>فرمولاسیون ترکیبی پلکس با مواد کراتین</span>
            </li>
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
              <span>نحوه کالیبراسیون و درجه حرارت اتوکشی میلی‌متری</span>
            </li>
          </ul>
        </div>
      </div>

      <!-- Left Main (7 Cols in RTL): Registration Form & Checkout -->
      <div class="lg:col-span-7 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 text-right" id="registration-form">
        <div class="flex items-center justify-between pb-3 border-b border-slate-100">
          <h2 class="text-base font-bold text-slate-800">فرم ثبت‌نام و رزرو قطعی صندلی</h2>
          <span class="text-xs text-slate-500">مرحله نهایی پیش از درگاه</span>
        </div>

        <form class="space-y-4 text-xs">
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div class="space-y-1.5">
              <label class="font-bold text-slate-700">نام و نام خانوادگی هنرجو:</label>
              <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs" id="student-name" placeholder="مثلاً: مریم احمدی" type="text" required/>
            </div>
            <div class="space-y-1.5">
              <label class="font-bold text-slate-700">شماره موبایل جهت فعال‌سازی لایسنس:</label>
              <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-left font-mono" placeholder="0912..." type="tel" required/>
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div class="space-y-1.5">
              <label class="font-bold text-slate-700">کد ملی (جهت صدور سرتیفیکیت رسمی):</label>
              <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-left font-mono" placeholder="001..." type="text" required/>
            </div>
            <div class="space-y-1.5">
              <label class="font-bold text-slate-700">نام لاتین (مطابق پاسپورت برای مدرک CPD):</label>
              <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-left font-mono" placeholder="Maryam Ahmadi" type="text" required/>
            </div>
          </div>

          <!-- Payment Options -->
          <div class="space-y-2 pt-2 border-t border-slate-100" id="payment-options">
            <label class="font-bold text-slate-700 block">نحوه تسویه شهریه دوره:</label>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
              <label class="flex items-center gap-2 p-3 rounded-xl border border-[#d23284] bg-pink-50/40 text-[#d23284] font-medium cursor-pointer">
                <input type="radio" name="payment_type" value="full" checked class="text-[#d23284] focus:ring-0"/>
                <div>
                  <span class="block font-bold">پرداخت نقدی با تخفیف کامل</span>
                  <span class="text-[11px] text-slate-500">۳,۶۵۰,۰۰۰ تومان (سود: ۴۰۰,۰۰۰ ت)</span>
                </div>
              </label>
              <label class="flex items-center gap-2 p-3 rounded-xl border border-slate-200 hover:border-slate-300 text-slate-700 cursor-pointer">
                <input type="radio" name="payment_type" value="deposit" class="text-[#d23284] focus:ring-0"/>
                <div>
                  <span class="block font-bold">پرداخت بیعانه ثبت صندلی</span>
                  <span class="text-[11px] text-slate-500">۱,۵۰۰,۰۰۰ تومان (تسویه در سالن)</span>
                </div>
              </label>
            </div>
          </div>

          <!-- Price & CTA -->
          <div class="pt-4 border-t border-dashed border-slate-200 flex flex-wrap items-center justify-between gap-4">
            <div>
              <span class="text-xs text-slate-500 block">مبلغ قابل پرداخت فعلی:</span>
              <div class="flex items-baseline gap-1">
                <span class="text-2xl font-bold text-[#d23284] price-val">۳,۶۵۰,۰۰۰</span>
                <span class="text-xs text-slate-500">تومان</span>
              </div>
            </div>
            <button class="btn btn-primary h-12 px-8 rounded-xl text-xs font-semibold shadow-md flex items-center gap-2 whitespace-nowrap" type="submit">
              <span>ورود به درگاه امن بانکی و رزرو صندلی</span>
              <span class="material-symbols-outlined text-[18px]">lock</span>
            </button>
          </div>
        </form>
      </div>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ workshop-booking.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_index()
    rebuild_vip_club()
    rebuild_review_rewards()
    rebuild_workshop_booking()
def rebuild_careers_models():
    path = os.path.join(FRONTEND_DIR, 'careers-models.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*function switchMainTab.*?)(?:\s*</body>|\Z)', content, re.DOTALL)
    career_script = script_m.group(1) if script_m else ""
    if career_script and career_script not in footer:
        footer = footer.replace('</body>', f'{career_script}\n</body>')

    body = '''
    <!-- Top Hero Section & Tab Switcher Card -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div class="space-y-3">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284]">
            <span class="w-2 h-2 rounded-full bg-[#d23284] animate-pulse"></span>
            <span class="text-xs font-semibold whitespace-nowrap">جذب مدل ورکشاپ و استخدام مستر آرتیست در شعبه الهیه</span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-800 leading-snug">
            همکاری با سالن و آکادمی تخصصی سوگند ✨
          </h1>

          <p class="text-xs sm:text-sm text-slate-500 leading-relaxed max-w-2xl">
            اگر تمایل دارید به عنوان مدل زنده ورکشاپ‌های تخصصی احیا و کراتین موهای خود را با بهترین مواد بین‌المللی احیا کنید، یا به عنوان مستر آرتیست و دستیار به تیم ما بپیوندید، فرم زیر را تکمیل نمایید.
          </p>
        </div>

        <!-- Tab Toggle Buttons -->
        <div class="flex items-center gap-2 p-1.5 bg-slate-100 rounded-2xl border border-slate-200 shrink-0">
          <button type="button" class="px-5 py-2.5 rounded-xl text-xs font-semibold bg-[#d23284] text-white shadow-xs transition-all whitespace-nowrap" id="tab-model-btn" onclick="switchMainTab('model')">
            ثبت‌نام مدل موی ورکشاپ
          </button>
          <button type="button" class="px-5 py-2.5 rounded-xl text-xs font-medium text-slate-600 hover:text-slate-900 transition-all whitespace-nowrap" id="tab-career-btn" onclick="switchMainTab('career')">
            استخدام و ارسال رزومه
          </button>
        </div>
      </div>
    </div>

    <!-- Main 12-Column Layout -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Right Sidebar (5 Cols in RTL): Guidelines & Perks -->
      <div class="lg:col-span-5 space-y-6 text-right">
        <!-- Model Perks -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-4">
          <h2 class="text-base font-bold text-slate-800">مزایای مدل شدن در ورکشاپ:</h2>
          <ul class="space-y-2.5 text-xs text-slate-600">
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-emerald-500 text-[18px]">check_circle</span>
              <span>احیای کامل و صافی ۱۰۰٪ مو کاملاً رایگان یا با هزینه ناچیز متریال</span>
            </li>
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-emerald-500 text-[18px]">check_circle</span>
              <span>استفاده از برترین برندهای اورجینال برزیلی و اولاپلکس آمریکا</span>
            </li>
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-emerald-500 text-[18px]">check_circle</span>
              <span>نظارت مستقیم و اجرای مستر آرتیست ارشد بین‌المللی</span>
            </li>
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-emerald-500 text-[18px]">check_circle</span>
              <span>پک هدیه شامپو و ماسک هوم‌کر برای مراقبت در منزل</span>
            </li>
          </ul>
        </div>

        <!-- Career Perks -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-4">
          <h2 class="text-base font-bold text-slate-800">شرایط شغلی و مزایای همکاری:</h2>
          <ul class="space-y-2.5 text-xs text-slate-600">
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-blue-500 text-[18px]">verified</span>
              <span>محیط کاری لوکس، دوستانه و بدون حاشیه در منطقه الهیه</span>
            </li>
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-blue-500 text-[18px]">verified</span>
              <span>پورسانت بالا و پرداخت تسویه‌حساب هفتگی منظم</span>
            </li>
            <li class="flex items-center gap-2">
              <span class="material-symbols-outlined text-blue-500 text-[18px]">verified</span>
              <span>آموزش آپدیت تکنیک‌ها و متدهای سالنی رایگان</span>
            </li>
          </ul>
        </div>
      </div>

      <!-- Left Main (7 Cols in RTL): Application Forms -->
      <div class="lg:col-span-7 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 text-right">
        <!-- Model Form Section -->
        <div id="model-section" class="space-y-6">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-base font-bold text-slate-800">فرم ثبت‌نام مدل ورکشاپ احیا و صافی مو</h2>
            <span class="bg-pink-50 text-[#d23284] text-xs font-semibold px-2.5 py-0.5 rounded-lg whitespace-nowrap">ظرفیت محدود</span>
          </div>

          <form class="space-y-4 text-xs" onsubmit="event.preventDefault(); showConfirmationModal();">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div class="space-y-1.5">
                <label class="font-bold text-slate-700">نام و نام خانوادگی:</label>
                <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs" placeholder="مثلاً: سارا نوری" type="text" required/>
              </div>
              <div class="space-y-1.5">
                <label class="font-bold text-slate-700">شماره موبایل جهت هماهنگی واتس‌اپ:</label>
                <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-left font-mono" placeholder="0912..." type="tel" required/>
              </div>
            </div>

            <!-- Image Upload Dropzones -->
            <div class="space-y-2 pt-2 border-t border-slate-100">
              <label class="font-bold text-slate-700 block">تصویر وضعیت فعلی موها (پشت سر در نور طبیعی):</label>
              <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
                <div class="p-4 rounded-xl border-2 border-dashed border-slate-200 hover:border-[#d23284] text-center space-y-2 cursor-pointer transition-all" id="upload-box-1" onclick="triggerFakeUpload(1)">
                  <span class="material-symbols-outlined text-slate-400 text-[24px]">add_a_photo</span>
                  <span class="text-[11px] text-slate-500 block">عکس از پشت سر</span>
                  <input type="file" class="hidden" id="upload-input-1" onchange="previewUploaded(this, 1)"/>
                  <span class="hidden text-xs text-emerald-600 font-bold" id="preview-box-1">آپلود شد ✓</span>
                </div>
                <div class="p-4 rounded-xl border-2 border-dashed border-slate-200 hover:border-[#d23284] text-center space-y-2 cursor-pointer transition-all" id="upload-box-2" onclick="triggerFakeUpload(2)">
                  <span class="material-symbols-outlined text-slate-400 text-[24px]">add_a_photo</span>
                  <span class="text-[11px] text-slate-500 block">عکس از نوک ساقه</span>
                  <input type="file" class="hidden" id="upload-input-2" onchange="previewUploaded(this, 2)"/>
                  <span class="hidden text-xs text-emerald-600 font-bold" id="preview-box-2">آپلود شد ✓</span>
                </div>
                <div class="p-4 rounded-xl border-2 border-dashed border-slate-200 hover:border-[#d23284] text-center space-y-2 cursor-pointer transition-all" id="upload-box-3" onclick="triggerFakeUpload(3)">
                  <span class="material-symbols-outlined text-slate-400 text-[24px]">add_a_photo</span>
                  <span class="text-[11px] text-slate-500 block">عکس روبرو مو</span>
                  <input type="file" class="hidden" id="upload-input-3" onchange="previewUploaded(this, 3)"/>
                  <span class="hidden text-xs text-emerald-600 font-bold" id="preview-box-3">آپلود شد ✓</span>
                </div>
              </div>
            </div>

            <button class="btn btn-primary h-12 w-full rounded-xl text-xs font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap" type="submit">
              <span>ارسال مشخصات و عکس مو جهت بررسی استاد</span>
              <span class="material-symbols-outlined text-[18px]">send</span>
            </button>
          </form>
        </div>

        <!-- Career Form Section (Hidden by default) -->
        <div id="career-section" class="hidden space-y-6">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-base font-bold text-slate-800">فرم ارسال رزومه و درخواست همکاری سالن</h2>
            <span class="bg-blue-50 text-blue-700 text-xs font-semibold px-2.5 py-0.5 rounded-lg whitespace-nowrap">جذب نیرو</span>
          </div>

          <form class="space-y-4 text-xs" onsubmit="event.preventDefault(); showCareerModal();">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div class="space-y-1.5">
                <label class="font-bold text-slate-700">نام و نام خانوادگی:</label>
                <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs" placeholder="مثلاً: نگار عباسی" type="text" required/>
              </div>
              <div class="space-y-1.5">
                <label class="font-bold text-slate-700">لاین تخصصی فعالیت:</label>
                <select class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs">
                  <option>مستر آرتیست کراتین و احیا</option>
                  <option>رنگ و لایت و بالیاژ کار</option>
                  <option>میکاپ و هیر استایلیست عروس</option>
                  <option>ناخن‌کار و اسپا تراپیست</option>
                  <option>دستیار و تکنسین شستشو</option>
                  <option>پذیرش و ادمین سالن</option>
                </select>
              </div>
            </div>

            <div class="space-y-1.5">
              <label class="font-bold text-slate-700">آیدی اینستاگرام یا لینک پورتفولیو نمونه‌کارها:</label>
              <input class="input-field w-full h-10 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-left font-mono" placeholder="@your_page" type="text"/>
            </div>

            <div class="space-y-1.5">
              <label class="font-bold text-slate-700">سوابق کاری و سالن‌های قبلی:</label>
              <textarea class="input-field w-full h-24 p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs resize-none" placeholder="خلاصه‌ای از تجربه و مدارک آموزشی خود را بنویسید..."></textarea>
            </div>

            <button class="btn btn-primary h-12 w-full rounded-xl text-xs font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap" type="submit">
              <span>ارسال فرم استخدام و رزومه کاری</span>
              <span class="material-symbols-outlined text-[18px]">assignment_turned_in</span>
            </button>
          </form>
        </div>
      </div>
    </div>

    <!-- Success Modal -->
    <div id="success-modal" class="hidden fixed inset-0 z-50 bg-black/50 backdrop-blur-sm flex items-center justify-center p-4">
      <div class="bg-white rounded-2xl p-6 sm:p-8 max-w-md w-full text-right space-y-4 shadow-xl">
        <div class="w-12 h-12 rounded-xl bg-emerald-50 text-emerald-600 flex items-center justify-center">
          <span class="material-symbols-outlined text-[28px]">verified</span>
        </div>
        <h3 class="text-base font-bold text-slate-800">درخواست شما با موفقیت ثبت شد!</h3>
        <p class="text-xs text-slate-500 leading-relaxed" id="modal-desc"></p>
        <button class="btn btn-primary h-10 w-full rounded-xl text-xs font-semibold" onclick="closeModal()">متوجه شدم</button>
      </div>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ careers-models.html rebuilt successfully!")

def rebuild_pwa_install():
    path = os.path.join(FRONTEND_DIR, 'pwa-install.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*function switchOSTab.*?)(?:\s*</body>|\Z)', content, re.DOTALL)
    pwa_script = script_m.group(1) if script_m else ""
    if pwa_script and pwa_script not in footer:
        footer = footer.replace('</body>', f'{pwa_script}\n</body>')

    body = '''
    <!-- Top Hero Section & OS Tab Switcher -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-center space-y-6">
      <div class="max-w-2xl mx-auto space-y-3">
        <div class="w-16 h-16 rounded-2xl bg-gradient-to-br from-[#d23284] to-pink-500 text-white flex items-center justify-center mx-auto shadow-md">
          <span class="material-symbols-outlined text-[32px]">install_mobile</span>
        </div>

        <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-800">
          نصب وب‌اپلیکیشن اختصاصی سالن سوگند (PWA)
        </h1>

        <p class="text-xs sm:text-sm text-slate-500 leading-relaxed">
          بدون نیاز به دانلود از اپ‌استور یا بازار، با چند لمس ساده اپلیکیشن را روی صفحه اصلی گوشی خود نصب کنید و نوبت‌هایتان را با نوتیفیکیشن اختصاصی مدیریت فرمایید.
        </p>

        <!-- OS Tab Switcher -->
        <div class="inline-flex items-center gap-2 p-1.5 bg-slate-100 rounded-2xl border border-slate-200 mt-2">
          <button type="button" class="flex items-center gap-2 px-6 py-2.5 rounded-xl text-xs font-semibold bg-[#d23284] text-white shadow-xs transition-all cursor-pointer whitespace-nowrap" id="tab-ios" onclick="switchOSTab('ios')">
            <span class="material-symbols-outlined text-[18px]">phone_iphone</span>
            <span>راهنمای آیفون (iOS / Safari)</span>
          </button>
          <button type="button" class="flex items-center gap-2 px-6 py-2.5 rounded-xl text-xs font-medium text-slate-600 hover:text-slate-900 transition-all cursor-pointer whitespace-nowrap" id="tab-android" onclick="switchOSTab('android')">
            <span class="material-symbols-outlined text-[18px]">android</span>
            <span>راهنمای اندروید (Android / Chrome)</span>
          </button>
        </div>
      </div>
    </div>

    <!-- Step-by-Step Installation Cards (2 Symmetrical Columns) -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-8 items-start mb-8 text-right">
      <!-- iOS Guide Card -->
      <div class="bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 flex flex-col" id="ios-guide">
        <div class="flex items-center justify-between pb-3 border-b border-slate-100">
          <h2 class="text-base font-bold text-slate-800 flex items-center gap-2">
            <span class="material-symbols-outlined text-blue-600 text-[20px]">apple</span>
            <span>مراحل ۳ گانه نصب در مرورگر Safari آیفون:</span>
          </h2>
          <span class="bg-blue-50 text-blue-700 text-xs font-semibold px-2.5 py-0.5 rounded-lg whitespace-nowrap">iOS</span>
        </div>

        <div class="space-y-4 text-xs text-slate-600">
          <div class="flex items-start gap-3 p-3.5 rounded-xl bg-slate-50 border border-slate-100">
            <span class="w-6 h-6 rounded-lg bg-blue-600 text-white font-bold flex items-center justify-center shrink-0 text-xs">۱</span>
            <div>
              <span class="font-bold text-slate-800 block">دکمه اشتراک‌گذاری (Share) را لمس کنید:</span>
              <span class="text-slate-500">در نوار پایین مرورگر سافاری، روی آیکون مربع با فلش رو به بالا (Share) بزنید.</span>
            </div>
          </div>

          <div class="flex items-start gap-3 p-3.5 rounded-xl bg-slate-50 border border-slate-100">
            <span class="w-6 h-6 rounded-lg bg-blue-600 text-white font-bold flex items-center justify-center shrink-0 text-xs">۲</span>
            <div>
              <span class="font-bold text-slate-800 block">گزینه Add to Home Screen را انتخاب کنید:</span>
              <span class="text-slate-500">منو را کمی به پایین اسکرول کرده و روی گزینه «افزودن به صفحه اصلی» ضربه بزنید.</span>
            </div>
          </div>

          <div class="flex items-start gap-3 p-3.5 rounded-xl bg-slate-50 border border-slate-100">
            <span class="w-6 h-6 rounded-lg bg-blue-600 text-white font-bold flex items-center justify-center shrink-0 text-xs">۳</span>
            <div>
              <span class="font-bold text-slate-800 block">لمس دکمه Add در گوشه بالا:</span>
              <span class="text-slate-500">در پنجره باز شده، روی Add بزنید. آیکون برنامه در کنار بقیه اپ‌ها قرار خواهد گرفت.</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Android Guide Card -->
      <div class="bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 flex flex-col" id="android-guide">
        <div class="flex items-center justify-between pb-3 border-b border-slate-100">
          <h2 class="text-base font-bold text-slate-800 flex items-center gap-2">
            <span class="material-symbols-outlined text-emerald-600 text-[20px]">android</span>
            <span>مراحل ۳ گانه نصب در مرورگر Chrome اندروید:</span>
          </h2>
          <span class="bg-emerald-50 text-emerald-700 text-xs font-semibold px-2.5 py-0.5 rounded-lg whitespace-nowrap">Android</span>
        </div>

        <div class="space-y-4 text-xs text-slate-600">
          <div class="flex items-start gap-3 p-3.5 rounded-xl bg-slate-50 border border-slate-100">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white font-bold flex items-center justify-center shrink-0 text-xs">۱</span>
            <div>
              <span class="font-bold text-slate-800 block">منوی سه نقطه کروم را باز کنید:</span>
              <span class="text-slate-500">در گوشه بالای سمت راست یا چپ مرورگر کروم، آیکون سه نقطه را لمس فرمایید.</span>
            </div>
          </div>

          <div class="flex items-start gap-3 p-3.5 rounded-xl bg-slate-50 border border-slate-100">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white font-bold flex items-center justify-center shrink-0 text-xs">۲</span>
            <div>
              <span class="font-bold text-slate-800 block">گزینه Install App یا افزودن به صفحه اصلی:</span>
              <span class="text-slate-500">از بین گزینه‌ها، روی «نصب برنامه» یا «Add to Home screen» بزنید.</span>
            </div>
          </div>

          <div class="flex items-start gap-3 p-3.5 rounded-xl bg-slate-50 border border-slate-100">
            <span class="w-6 h-6 rounded-lg bg-emerald-600 text-white font-bold flex items-center justify-center shrink-0 text-xs">۳</span>
            <div>
              <span class="font-bold text-slate-800 block">تأیید نصب اپلیکیشن:</span>
              <span class="text-slate-500">روی دکمه Install کلیک کنید تا برنامه فوراً و بدون نیاز به دانلود نصب گردد.</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Quick Micro-interactions Bar -->
    <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col sm:flex-row items-center justify-between gap-4 text-right">
      <div class="flex items-center gap-3">
        <div class="w-10 h-10 rounded-xl bg-pink-50 text-[#d23284] flex items-center justify-center shrink-0">
          <span class="material-symbols-outlined text-[20px]">notifications_active</span>
        </div>
        <div>
          <div class="text-xs font-bold text-slate-800 flex items-center gap-2">
            <span>فعال‌سازی نوتیفیکیشن یادآوری نوبت و تخفیف‌ها</span>
            <span class="text-[10px] bg-slate-100 text-slate-600 px-2 py-0.5 rounded-full" id="notif-badge">غیرفعال</span>
          </div>
          <div class="text-[11px] text-slate-500">ارسال یادآور ۲۴ ساعت قبل از سانس رزرو در سالن الهیه</div>
        </div>
      </div>

      <div class="flex items-center gap-2">
        <button class="btn btn-outline h-9 px-4 rounded-xl text-xs font-semibold text-slate-700 border-slate-200" onclick="copyPwaUrl()">
          <span id="copy-btn-label">کپی لینک وب‌اپ</span>
        </button>
        <button class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs" id="notif-cta" onclick="requestNotificationAccess()">
          <span>فعال‌سازی نوتیفیکیشن</span>
        </button>
      </div>
    </div>

    <div class="hidden mt-4 p-4 rounded-xl bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs text-center" id="reward-unlocked">
      🎉 تبریک! نوتیفیکیشن‌های سالن با موفقیت متصل شدند و ۱۰۰ امتیاز شکوفه هدیه به کیف پول شما اضافه شد!
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ pwa-install.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_index()
    rebuild_vip_club()
    rebuild_review_rewards()
    rebuild_workshop_booking()
    rebuild_careers_models()
    rebuild_pwa_install()
