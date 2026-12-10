import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

frontend_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"

# ==============================================================================
# 1. REBUILD hair-quiz.html
# ==============================================================================
def rebuild_hair_quiz():
    file_path = os.path.join(frontend_dir, "hair-quiz.html")
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    head_and_header_match = re.search(r'(<!DOCTYPE html>.*?</header>)', html, re.DOTALL)
    footer_match = re.search(r'(<footer\b.*?</footer>\s*</body>\s*</html>)', html, re.DOTALL)

    if not head_and_header_match or not footer_match:
        print("Error: Could not extract header/footer from hair-quiz.html")
        return

    head_and_header = head_and_header_match.group(1)
    footer = footer_match.group(1)

    new_main = """  <!-- UNIFIED PUBLIC MAIN CONTAINER (Apple / Linear Standard) -->
  <main class="app-main flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 relative z-10">
    
    <!-- 1. TOP HERO & STEPPER BOX (Standalone Clean Card) -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/40 shadow-sm text-center">
      <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-xs font-semibold mb-3">
        <span>🌸</span>
        <span>سامانه هوشمند تریکولوژی و آنالیز دیجیتال تار مو</span>
      </div>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-[#28161d] leading-tight mb-2">
        تست تشخیصی مو: کشف روتین و تراپی اختصاصی شما در ۲ دقیقه
      </h1>
      <p class="text-sm sm:text-base text-[#574048] max-w-2xl mx-auto leading-relaxed mb-6">
        بر اساس الگوریتم هوشمند سالن سوگند، تراپی، درصد احیا و صافی و فرمولاسیون بی‌نقص موهای خود را مشخص کنید.
      </p>

      <!-- Stepper & Progress Bar -->
      <div class="max-w-2xl mx-auto space-y-3">
        <div class="flex items-center justify-between text-xs sm:text-sm">
          <span class="font-bold text-[#b10e6b] flex items-center gap-1.5">
            <span class="material-symbols-outlined text-[18px]">auto_awesome</span>
            <span>مرحله ۲ از ۴: آنالیز عمق آسیب و مواد شیمیایی</span>
          </span>
          <span class="font-semibold px-2.5 py-0.5 rounded-full bg-[#ffd0bf]/60 text-[#795649]">
            ۵۰٪ تکمیل شده
          </span>
        </div>
        
        <!-- Segmented Progress Bar -->
        <div class="h-2.5 w-full bg-[#fff0f3] rounded-full overflow-hidden p-0.5">
          <div class="h-full bg-gradient-to-l from-[#d23284] to-[#b10e6b] rounded-full transition-all duration-500 shadow-sm" style="width: 50%;"></div>
        </div>

        <div class="grid grid-cols-4 gap-2 pt-1 text-[11px] sm:text-xs text-[#574048]">
          <span class="text-[#b10e6b] font-bold">۱. نوع و بافت مو ✓</span>
          <span class="text-[#b10e6b] font-bold">۲. میزان آسیب</span>
          <span class="text-slate-400">۳. هدف و خروجی</span>
          <span class="text-slate-400">۴. نسخه و نوبت</span>
        </div>
      </div>
    </div>

    <!-- 2. TWO-COLUMN SPLIT BELOW STEPPER (12-Column CSS Grid) -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start w-full">
      
      <!-- RIGHT COLUMN (Quiz Questions - lg:col-span-7) -->
      <div class="lg:col-span-7 space-y-6">
        
        <!-- Question 1: Active Focus Card -->
        <div class="bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/40 shadow-sm space-y-6">
          <div class="flex items-start justify-between gap-4">
            <div class="flex items-start gap-3">
              <span class="w-8 h-8 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-sm flex items-center justify-center font-bold shrink-0 mt-0.5">۱</span>
              <div>
                <h2 class="text-lg sm:text-xl font-bold text-[#28161d] leading-snug">
                  وضعیت فعلی و میزان آسیب تارهای موهات چطوره؟
                </h2>
                <p class="text-xs sm:text-sm text-[#574048] mt-1">
                  نزدیک‌ترین حالت موهایتان در حالت شسته شده و طبیعی را انتخاب کنید:
                </p>
              </div>
            </div>
            <span class="px-2.5 py-1 rounded-full bg-[#fff0f3] text-[#b10e6b] text-xs font-semibold shrink-0">الزامی</span>
          </div>

          <!-- 4 Symmetrical Option Cards (Grid 2x2) -->
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4" id="damage-level-group">
            
            <!-- Option 1: Selected State -->
            <label class="cursor-pointer rounded-xl p-5 border-2 border-[#d23284] bg-[#ffe8ee]/20 shadow-sm hover:shadow-md transition-all flex flex-col justify-between gap-4 relative group">
              <input checked="" class="sr-only" name="damage_status" type="radio" value="bleached_damaged"/>
              <div class="flex items-center justify-between">
                <span class="w-10 h-10 rounded-full bg-[#ffe8ee] text-[#b10e6b] flex items-center justify-center">
                  <span class="material-symbols-outlined text-[22px]">electric_bolt</span>
                </span>
                <span class="w-5 h-5 rounded-full bg-[#d23284] text-white flex items-center justify-center text-xs">
                  <span class="material-symbols-outlined text-[14px]">check</span>
                </span>
              </div>
              <div class="text-right space-y-1">
                <span class="font-bold text-sm sm:text-base text-[#28161d] group-hover:text-[#b10e6b] transition-colors block">
                  کشسان، سوخته و آسیب‌دیده با دکلره ⚡
                </span>
                <p class="text-xs text-[#574048] leading-relaxed">
                  هنگام خیسی پاره می‌شود، ساختار داخلی پوک است و نیازمند پیوند دی‌سولفیدی و باندبیلدر فوری می‌باشد.
                </p>
              </div>
              <div class="inline-flex items-center gap-1.5 self-start px-2.5 py-0.5 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-[11px] font-semibold">
                <span>سطح آسیب: بحرانی (درجه ۴)</span>
              </div>
            </label>

            <!-- Option 2 -->
            <label class="cursor-pointer rounded-xl p-5 border border-slate-200 bg-white hover:border-[#d23284] hover:bg-[#ffe8ee]/10 shadow-sm hover:shadow-md transition-all flex flex-col justify-between gap-4 relative group">
              <input class="sr-only" name="damage_status" type="radio" value="dry_frizzy"/>
              <div class="flex items-center justify-between">
                <span class="w-10 h-10 rounded-full bg-emerald-50 text-emerald-800 flex items-center justify-center">
                  <span class="material-symbols-outlined text-[22px]">eco</span>
                </span>
                <span class="w-5 h-5 rounded-full border-2 border-slate-300 flex items-center justify-center text-transparent">
                  <span class="material-symbols-outlined text-[14px]">check</span>
                </span>
              </div>
              <div class="text-right space-y-1">
                <span class="font-bold text-sm sm:text-base text-[#28161d] group-hover:text-[#b10e6b] transition-colors block">
                  خشک، کدر، پف‌دار و دارای وز زیاد 🌿
                </span>
                <p class="text-xs text-[#574048] leading-relaxed">
                  کوتیکول باز است و با کمترین رطوبت هوا وز می‌شود؛ نیازمند هیدروتراپی و آبرسانی عمیق روغن‌های طبیعی.
                </p>
              </div>
              <div class="inline-flex items-center gap-1.5 self-start px-2.5 py-0.5 rounded-full bg-slate-100 text-[#574048] text-[11px] font-medium">
                <span>سطح آسیب: متوسط (درجه ۳)</span>
              </div>
            </label>

            <!-- Option 3 -->
            <label class="cursor-pointer rounded-xl p-5 border border-slate-200 bg-white hover:border-[#d23284] hover:bg-[#ffe8ee]/10 shadow-sm hover:shadow-md transition-all flex flex-col justify-between gap-4 relative group">
              <input class="sr-only" name="damage_status" type="radio" value="frequent_heat"/>
              <div class="flex items-center justify-between">
                <span class="w-10 h-10 rounded-full bg-amber-50 text-amber-800 flex items-center justify-center">
                  <span class="material-symbols-outlined text-[22px]">local_fire_department</span>
                </span>
                <span class="w-5 h-5 rounded-full border-2 border-slate-300 flex items-center justify-center text-transparent">
                  <span class="material-symbols-outlined text-[14px]">check</span>
                </span>
              </div>
              <div class="text-right space-y-1">
                <span class="font-bold text-sm sm:text-base text-[#28161d] group-hover:text-[#b10e6b] transition-colors block">
                  موخوره و شکنندگی بر اثر اتو و براشینگ 🔥
                </span>
                <p class="text-xs text-[#574048] leading-relaxed">
                  ساقه به شدت بر اثر حرارت بالا دی‌هیدراته شده، نوک‌مو دو شاخه است و نیازمند کلاژن‌تراپی و پروتئین‌رسانی است.
                </p>
              </div>
              <div class="inline-flex items-center gap-1.5 self-start px-2.5 py-0.5 rounded-full bg-slate-100 text-[#574048] text-[11px] font-medium">
                <span>سطح آسیب: خفیف (درجه ۲)</span>
              </div>
            </label>

            <!-- Option 4 -->
            <label class="cursor-pointer rounded-xl p-5 border border-slate-200 bg-white hover:border-[#d23284] hover:bg-[#ffe8ee]/10 shadow-sm hover:shadow-md transition-all flex flex-col justify-between gap-4 relative group">
              <input class="sr-only" name="damage_status" type="radio" value="healthy_gloss"/>
              <div class="flex items-center justify-between">
                <span class="w-10 h-10 rounded-full bg-purple-50 text-purple-800 flex items-center justify-center">
                  <span class="material-symbols-outlined text-[22px]">diamond</span>
                </span>
                <span class="w-5 h-5 rounded-full border-2 border-slate-300 flex items-center justify-center text-transparent">
                  <span class="material-symbols-outlined text-[14px]">check</span>
                </span>
              </div>
              <div class="text-right space-y-1">
                <span class="font-bold text-sm sm:text-base text-[#28161d] group-hover:text-[#b10e6b] transition-colors block">
                  سالم ولی نیازمند درخشش آینه‌ای ✨
                </span>
                <p class="text-xs text-[#574048] leading-relaxed">
                  تار مو بدون آسیب عمده است، اما خواهان فیلرتراپی، درخشش گلس هیر و ابریشم‌سازی بدون تغییر ساختار هستم.
                </p>
              </div>
              <div class="inline-flex items-center gap-1.5 self-start px-2.5 py-0.5 rounded-full bg-slate-100 text-[#574048] text-[11px] font-medium">
                <span>سطح آسیب: مینیمال (درجه ۱)</span>
              </div>
            </label>

          </div>
        </div>

        <!-- Question 2: Chemical History Card -->
        <div class="bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/40 shadow-sm space-y-4">
          <div class="flex items-center gap-3">
            <span class="w-8 h-8 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-sm flex items-center justify-center font-bold shrink-0">۲</span>
            <div>
              <h2 class="text-base sm:text-lg font-bold text-[#28161d]">سابقه اعمال مواد شیمیایی روی موها در ۱ سال اخیر؟</h2>
              <p class="text-xs text-[#574048]">فرمول متریال سالن بر اساس سابقه اکسیداسیون مو ترکیب خواهد شد:</p>
            </div>
          </div>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-2">
            <label class="cursor-pointer rounded-xl p-3 text-center border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-[#ffe8ee]/20 transition-all flex flex-col items-center gap-2">
              <input class="sr-only" name="chemical_history" type="radio" value="bleach_full"/>
              <span class="material-symbols-outlined text-[#b10e6b] text-[24px]">format_color_reset</span>
              <span class="text-xs font-bold text-[#28161d]">دکلره مداوم</span>
              <span class="text-[11px] text-[#574048]">بیش از ۲ بار</span>
            </label>
            <label class="cursor-pointer rounded-xl p-3 text-center border-2 border-[#d23284] bg-[#ffe8ee]/30 transition-all flex flex-col items-center gap-2 shadow-sm">
              <input checked="" class="sr-only" name="chemical_history" type="radio" value="balayage"/>
              <span class="material-symbols-outlined text-[#b10e6b] text-[24px]">palette</span>
              <span class="text-xs font-bold text-[#d23284]">بالیاژ و آمبره</span>
              <span class="text-[11px] text-[#574048]">ساقه و نوک</span>
            </label>
            <label class="cursor-pointer rounded-xl p-3 text-center border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-[#ffe8ee]/20 transition-all flex flex-col items-center gap-2">
              <input class="sr-only" name="chemical_history" type="radio" value="dark_henna"/>
              <span class="material-symbols-outlined text-[#795649] text-[24px]">spa</span>
              <span class="text-xs font-bold text-[#28161d]">مشکی یا حنا</span>
              <span class="text-[11px] text-[#574048]">پیگمنت سنگین</span>
            </label>
            <label class="cursor-pointer rounded-xl p-3 text-center border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-[#ffe8ee]/20 transition-all flex flex-col items-center gap-2">
              <input class="sr-only" name="chemical_history" type="radio" value="natural"/>
              <span class="material-symbols-outlined text-emerald-700 text-[24px]">nature_people</span>
              <span class="text-xs font-bold text-[#28161d]">طبیعی (نچرال)</span>
              <span class="text-[11px] text-[#574048]">بدون رنگ</span>
            </label>
          </div>
        </div>

        <!-- Question 3: Priority Outcome Card -->
        <div class="bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/40 shadow-sm space-y-4">
          <div class="flex items-center gap-3">
            <span class="w-8 h-8 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-sm flex items-center justify-center font-bold shrink-0">۳</span>
            <div>
              <h2 class="text-base sm:text-lg font-bold text-[#28161d]">اولویت اصلی شما در خروجی سالن چیست؟</h2>
              <p class="text-xs text-[#574048]">کدام نتیجه بعد از اتمام کار در آینه لبخند رضایت به شما هدیه می‌دهد؟</p>
            </div>
          </div>
          <div class="space-y-3 pt-2">
            <label class="cursor-pointer rounded-xl p-3.5 border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-[#ffe8ee]/20 flex items-center justify-between gap-4 transition-all">
              <div class="flex items-center gap-3">
                <span class="w-6 h-6 rounded-full bg-slate-200 text-slate-700 flex items-center justify-center text-xs font-bold">۱</span>
                <div class="text-right">
                  <span class="text-sm font-bold text-[#28161d] block">صافی ۱۰۰٪ شلاقی ژاپنی و شیشه‌ای</span>
                  <span class="text-xs text-[#574048]">بدون حتی یک موج، ماندگاری حداکثری و بدون نیاز به اتوکشی</span>
                </div>
              </div>
              <input class="w-4 h-4 accent-[#d23284]" name="priority_outcome" type="radio" value="max_straight"/>
            </label>
            <label class="cursor-pointer rounded-xl p-3.5 border-2 border-[#d23284] bg-[#ffe8ee]/30 flex items-center justify-between gap-4 transition-all shadow-sm">
              <div class="flex items-center gap-3">
                <span class="w-6 h-6 rounded-full bg-[#d23284] text-white flex items-center justify-center text-xs font-bold">۲</span>
                <div class="text-right">
                  <span class="text-sm font-bold text-[#28161d] block">ترکیب طلایی: ۸۰٪ احیا + ۵۰٪ صافی نرم مخملی</span>
                  <span class="text-xs text-[#574048]">مواد بدون قرنطینه، حفظ حجم طبیعی مو همراه با رفع خشکی و کشسانی</span>
                </div>
              </div>
              <input checked="" class="w-4 h-4 accent-[#d23284]" name="priority_outcome" type="radio" value="balanced_repair"/>
            </label>
            <label class="cursor-pointer rounded-xl p-3.5 border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-[#ffe8ee]/20 flex items-center justify-between gap-4 transition-all">
              <div class="flex items-center gap-3">
                <span class="w-6 h-6 rounded-full bg-slate-200 text-slate-700 flex items-center justify-center text-xs font-bold">۳</span>
                <div class="text-right">
                  <span class="text-sm font-bold text-[#28161d] block">احیای فوق عمیق و ضخیم‌سازی بدون تغییر حالت فر</span>
                  <span class="text-xs text-[#574048]">مخصوص عاشقان موهای فر جهت تعریف فرها، آبرسانی عمیق و نجات از خرد شدن</span>
                </div>
              </div>
              <input class="w-4 h-4 accent-[#d23284]" name="priority_outcome" type="radio" value="curl_revival"/>
            </label>
          </div>
        </div>

        <!-- Navigation Buttons -->
        <div class="flex items-center justify-between pt-4">
          <button class="btn btn-secondary h-11 px-5 rounded-xl text-sm font-semibold" type="button">
            <span class="material-symbols-outlined text-[18px]">arrow_forward</span>
            <span>مرحله قبلی</span>
          </button>
          <a href="booking.html" class="btn btn-primary h-11 px-6 rounded-xl text-sm font-semibold shadow-md">
            <span>ثبت پاسخ‌ها و مرحله نهایی</span>
            <span class="material-symbols-outlined text-[18px]">arrow_back</span>
          </a>
        </div>

      </div>

      <!-- LEFT COLUMN (Live AI Analysis Card - lg:col-span-5 sticky top-24) -->
      <div class="lg:col-span-5 sticky top-24">
        <div class="bg-[#fff8fa] p-6 rounded-2xl border border-[#debec8] shadow-sm space-y-5">
          
          <!-- Header & Score -->
          <div class="flex items-center justify-between gap-3 pb-3 border-b border-[#debec8]/40">
            <div class="flex items-center gap-2 text-[#b10e6b] text-sm font-bold">
              <span class="material-symbols-outlined text-[20px] animate-pulse">psychology</span>
              <span>آنالیز زنده هوش مصنوعی سوگند</span>
            </div>
            <span class="px-2.5 py-1 rounded-full bg-emerald-100 text-emerald-800 text-xs font-bold flex items-center gap-1">
              <span>۹۶٪ تطابق قطعی</span>
              <span class="material-symbols-outlined text-[14px]">verified</span>
            </span>
          </div>

          <!-- Porosity Gauge Box -->
          <div class="bg-white rounded-xl p-4 border border-[#debec8]/40 space-y-2.5">
            <div class="flex items-center justify-between text-xs">
              <span class="text-[#574048] font-medium">وضعیت تخلخل کورتکس مو:</span>
              <span class="text-rose-600 font-bold">تخلخل بالا (High Porosity)</span>
            </div>
            <div class="w-full bg-slate-100 rounded-full h-2 overflow-hidden">
              <div class="bg-[#d23284] h-full rounded-full transition-all duration-500" style="width: 82%;"></div>
            </div>
            <div class="grid grid-cols-2 gap-2 pt-1 text-[11px] text-[#574048]">
              <div class="flex items-center gap-1.5">
                <span class="w-2 h-2 rounded-full bg-[#d23284]"></span>
                <span>کمبود کراتین: ۸۴٪</span>
              </div>
              <div class="flex items-center gap-1.5">
                <span class="w-2 h-2 rounded-full bg-teal-600"></span>
                <span>دهیدراتگی کوتیکول: ۷۸٪</span>
              </div>
            </div>
          </div>

          <!-- Prescription Proposal Sub-box -->
          <div class="space-y-3">
            <span class="text-xs font-bold text-[#28161d] block">فرمولاسیون و تراپی پیشنهادی سالن:</span>
            
            <div class="bg-white rounded-xl p-4 border-2 border-[#d23284]/30 shadow-sm space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-sm font-extrabold text-[#b10e6b]">نانوبوتاکس + اولاپلکس تراپی ترکیبی</span>
                <span class="text-[11px] font-bold px-2 py-0.5 rounded-full bg-[#ffe8ee] text-[#b10e6b]">فرمول VIP</span>
              </div>
              <p class="text-xs text-[#574048] leading-relaxed">
                ترمیم پیوندهای دی‌سولفیدی با اولاپلکس No.1 و No.2 همراه با نانوبوتاکس غنی از آمینواسیدهای خاویار جهت بستن فلس‌های مو و رفع خشکی.
              </p>
              
              <!-- Metrics in 2 clean sub-boxes -->
              <div class="grid grid-cols-2 gap-3 pt-2">
                <div class="bg-[#fff8fa] p-2.5 rounded-lg border border-[#debec8]/40 text-center">
                  <span class="text-[11px] text-[#574048] block">احیا و تغذیه عمقی:</span>
                  <span class="text-sm font-extrabold text-[#b10e6b]">۹۵٪ تضمینی</span>
                </div>
                <div class="bg-[#fff8fa] p-2.5 rounded-lg border border-[#debec8]/40 text-center">
                  <span class="text-[11px] text-[#574048] block">صافی و لختی مو:</span>
                  <span class="text-sm font-extrabold text-[#28161d]">۶۰٪ نرم ابریشمی</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Action CTA inside card -->
          <div class="pt-2">
            <a href="booking.html" class="btn btn-primary w-full h-11 rounded-xl text-sm font-semibold shadow-md">
              <span>رزرو این فرمولاسیون اختصاصی</span>
              <span class="material-symbols-outlined text-[18px]">calendar_month</span>
            </a>
            <p class="text-[11px] text-[#574048] text-center mt-2">
              مشاوره حضوری و تست تار مو در سالن رایگان می‌باشد.
            </p>
          </div>

        </div>
      </div>

    </div>

  </main>"""

    new_full = f"{head_and_header}\n{new_main}\n{footer}"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(new_full)
    print("✓ hair-quiz.html successfully rebuilt with Apple/Linear 12-column layout!")

# ==============================================================================
# 2. REBUILD shop.html
# ==============================================================================
def rebuild_shop():
    file_path = os.path.join(frontend_dir, "shop.html")
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    head_and_header_match = re.search(r'(<!DOCTYPE html>.*?</header>)', html, re.DOTALL)
    footer_match = re.search(r'(<footer\b.*?</footer>\s*</body>\s*</html>)', html, re.DOTALL)

    if not head_and_header_match or not footer_match:
        print("Error: Could not extract header/footer from shop.html")
        return

    head_and_header = head_and_header_match.group(1)
    footer = footer_match.group(1)

    # Extract Product Grid Cards from raw design
    raw_shop_path = os.path.join(frontend_dir, "raw_designs", "07_8579546bc57f44e2b21b29f65979100e.html")
    with open(raw_shop_path, "r", encoding="utf-8") as rf:
        raw_shop = rf.read()

    # Extract products grid (Card 1 through Card 9)
    cards_match = re.search(r'(<!-- Card 1: Olaplex No\.3.*?)(?=<!-- Pagination Bar)', raw_shop, re.DOTALL)
    if cards_match:
        cards_html = cards_match.group(1)
        # Clean bad classes
        cards_html = re.sub(r'card/85\s+backdrop-blur-md', 'card hover:shadow-xl transition-all duration-300', cards_html)
        cards_html = re.sub(r'\bbtn btn-primary btn-md-container\b', 'bg-[#d23284] text-white font-semibold', cards_html)
    else:
        cards_html = "<p>در حال بارگذاری محصولات...</p>"

    new_main = f"""  <!-- UNIFIED PUBLIC MAIN CONTAINER (Apple / Linear Standard) -->
  <main class="app-main flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 relative z-10">
    
    <!-- 1. FULL-WIDTH HERO BANNER (Top of page, spans full max-w-7xl) -->
    <div class="w-full mb-8 bg-gradient-to-r from-pink-50/80 via-white to-pink-50/60 p-6 sm:p-10 rounded-2xl border border-[#debec8]/40 shadow-sm text-right space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-xs font-semibold mb-2">
            <span>✨</span>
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

      <!-- Search Input & Quick Search Tags -->
      <div class="w-full max-w-3xl space-y-3">
        <div class="relative flex items-center">
          <input type="text" placeholder="جستجوی نام محصول، برند (اولاپلکس، کراستاس...)، یا نوع نیاز مو..." class="w-full h-12 pr-12 pl-4 rounded-xl bg-white border border-[#debec8] text-sm text-[#28161d] focus:outline-none focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 shadow-sm" />
          <span class="material-symbols-outlined absolute right-4 text-slate-400 text-[22px]">search</span>
        </div>
        
        <div class="flex items-center gap-2 flex-wrap text-xs text-[#574048]">
          <span class="font-bold text-[#28161d]">بیشترین جستجوها:</span>
          <a href="#" class="px-2.5 py-1 rounded-full bg-white border border-slate-200 hover:border-[#d23284] hover:text-[#b10e6b] transition-colors">شامپو بدون سولفات</a>
          <a href="#" class="px-2.5 py-1 rounded-full bg-white border border-slate-200 hover:border-[#d23284] hover:text-[#b10e6b] transition-colors">روغن آرگان خالص</a>
          <a href="#" class="px-2.5 py-1 rounded-full bg-white border border-slate-200 hover:border-[#d23284] hover:text-[#b10e6b] transition-colors">ماسک خاویار برزیلی</a>
          <a href="#" class="px-2.5 py-1 rounded-full bg-white border border-slate-200 hover:border-[#d23284] hover:text-[#b10e6b] transition-colors">اولاپلکس No.3</a>
        </div>
      </div>

      <!-- 3 Trust Feature Cards -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 pt-4 border-t border-[#debec8]/40">
        <div class="flex items-center gap-3 bg-white/80 p-3.5 rounded-xl border border-slate-100">
          <span class="w-10 h-10 rounded-full bg-emerald-50 text-emerald-700 flex items-center justify-center shrink-0">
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

    <!-- 2. CATEGORY ROUTINE PILLS (Full Width, whitespace-nowrap, No Clipping) -->
    <div class="mb-8 w-full space-y-3">
      <div class="flex items-center justify-between">
        <h2 class="text-base sm:text-lg font-bold text-[#28161d] flex items-center gap-2">
          <span class="material-symbols-outlined text-[#b10e6b] text-[20px]">category</span>
          <span>روتین‌های تخصصی بر اساس نیاز موی شما</span>
        </h2>
        <span class="text-xs text-[#574048]">۸ دسته‌بندی تخصصی</span>
      </div>

      <div class="flex flex-wrap items-center gap-2.5">
        <button class="px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold bg-[#d23284] text-white shadow-sm whitespace-nowrap">همه محصولات (۴۸)</button>
        <button class="px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-colors whitespace-nowrap">مراقبت بعد از کراتین و پروتئین (۱۶)</button>
        <button class="px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-colors whitespace-nowrap">تثبیت رنگ و لایت ضدزردی (۱۲)</button>
        <button class="px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-colors whitespace-nowrap">روغن‌های ارگانیک و سرم درخشش (۸)</button>
        <button class="px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-colors whitespace-nowrap">روتین موهای فر و مجعد Curly Method (۹)</button>
        <button class="px-4 py-2 rounded-xl text-xs sm:text-sm font-medium bg-white hover:bg-pink-50 text-slate-700 border border-slate-200 hover:border-[#d23284] transition-colors whitespace-nowrap">اسکراب و لایه‌بردار اسکالپ کف سر (۶)</button>
      </div>
    </div>

    <!-- 3. SIDEBAR + PRODUCT GRID BELOW HERO (12-Column CSS Grid) -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start w-full">
      
      <!-- RIGHT FILTER SIDEBAR (lg:col-span-3 sticky top-24) -->
      <aside class="lg:col-span-3 sticky top-24">
        <div class="bg-white p-5 rounded-2xl border border-[#debec8]/40 shadow-sm space-y-6 text-right">
          
          <!-- Filter Header -->
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-[20px] text-[#b10e6b]">tune</span>
              <span class="font-bold text-sm text-[#28161d]">فیلترهای هوشمند</span>
            </div>
            <button class="text-xs text-[#b10e6b] hover:underline font-medium">پاک کردن همه</button>
          </div>

          <!-- Brand Checkboxes (Cleanly Aligned) -->
          <div class="space-y-3">
            <span class="text-xs font-bold text-[#28161d] block">برندهای سالنی معتبر</span>
            <div class="space-y-2">
              <label class="flex items-center justify-between gap-2 py-1 text-xs cursor-pointer hover:text-[#b10e6b] transition-colors">
                <div class="flex items-center gap-2">
                  <input checked="" type="checkbox" class="w-4 h-4 rounded border-slate-300 accent-[#d23284]" />
                  <span>Olaplex (اولاپلکس آمریکا)</span>
                </div>
                <span class="text-slate-400 font-medium">۹</span>
              </label>
              <label class="flex items-center justify-between gap-2 py-1 text-xs cursor-pointer hover:text-[#b10e6b] transition-colors">
                <div class="flex items-center gap-2">
                  <input checked="" type="checkbox" class="w-4 h-4 rounded border-slate-300 accent-[#d23284]" />
                  <span>Honma Tokyo (هونما توکیو)</span>
                </div>
                <span class="text-slate-400 font-medium">۱۴</span>
              </label>
              <label class="flex items-center justify-between gap-2 py-1 text-xs cursor-pointer hover:text-[#b10e6b] transition-colors">
                <div class="flex items-center gap-2">
                  <input type="checkbox" class="w-4 h-4 rounded border-slate-300 accent-[#d23284]" />
                  <span>K-Pro Brasil (کی‌پرو برزیل)</span>
                </div>
                <span class="text-slate-400 font-medium">۷</span>
              </label>
              <label class="flex items-center justify-between gap-2 py-1 text-xs cursor-pointer hover:text-[#b10e6b] transition-colors">
                <div class="flex items-center gap-2">
                  <input type="checkbox" class="w-4 h-4 rounded border-slate-300 accent-[#d23284]" />
                  <span>Floractive (فلوراکتیو نانو)</span>
                </div>
                <span class="text-slate-400 font-medium">۱۱</span>
              </label>
              <label class="flex items-center justify-between gap-2 py-1 text-xs cursor-pointer hover:text-[#b10e6b] transition-colors">
                <div class="flex items-center gap-2">
                  <input type="checkbox" class="w-4 h-4 rounded border-slate-300 accent-[#d23284]" />
                  <span>Kérastase (کراتاس فرانسه)</span>
                </div>
                <span class="text-slate-400 font-medium">۱۲</span>
              </label>
            </div>
          </div>

          <!-- Price Range Slider -->
          <div class="space-y-3 pt-3 border-t border-slate-100">
            <div class="flex items-center justify-between text-xs">
              <span class="font-bold text-[#28161d]">محدوده قیمت</span>
              <span class="text-[#b10e6b] font-bold">تا ۴,۵۰۰,۰۰۰ تومان</span>
            </div>
            <input type="range" min="300000" max="6000000" value="4500000" class="w-full accent-[#d23284] cursor-pointer" />
            <div class="flex justify-between text-[11px] text-slate-400">
              <span>۳۵۰ هزار</span>
              <span>۶ میلیون تومان</span>
            </div>
          </div>

          <!-- Consultation Help Box -->
          <div class="rounded-xl p-4 bg-gradient-to-tr from-pink-50 to-[#ffe8ee] border border-[#debec8]/60 space-y-2 text-right">
            <span class="text-xs font-bold text-[#b10e6b] block">مشاوره رایگان انتخاب محصول</span>
            <p class="text-[11px] text-[#574048] leading-relaxed">
              نمی‌دانید کدام هوم‌کر مناسب ساقه موهای شماست؟ با کارشناس تریکولوژی ما مشورت کنید.
            </p>
            <a href="hair-quiz.html" class="inline-flex items-center justify-center gap-1 w-full h-8 rounded-lg bg-white text-[#b10e6b] hover:bg-[#b10e6b] hover:text-white text-xs font-bold transition-colors shadow-sm">
              <span>تست هوشمند مو</span>
              <span class="material-symbols-outlined text-[16px]">arrow_back</span>
            </a>
          </div>

        </div>
      </aside>

      <!-- LEFT PRODUCT LISTING (lg:col-span-9 space-y-6) -->
      <div class="lg:col-span-9 space-y-6">
        
        <!-- Sort & Filter Toolbar -->
        <div class="bg-white p-4 rounded-xl border border-[#debec8]/40 shadow-sm flex flex-col sm:flex-row items-center justify-between gap-4 text-right">
          <div class="flex items-center gap-2 flex-wrap text-xs sm:text-sm">
            <span class="text-[#574048] font-medium">مرتب‌سازی:</span>
            <button class="px-3 py-1.5 rounded-lg bg-[#d23284] text-white font-semibold">پرفروش‌ترین‌ها</button>
            <button class="px-3 py-1.5 rounded-lg bg-slate-50 text-slate-700 hover:bg-slate-100 font-medium">جدیدترین</button>
            <button class="px-3 py-1.5 rounded-lg bg-slate-50 text-slate-700 hover:bg-slate-100 font-medium">ارزان‌ترین</button>
            <button class="px-3 py-1.5 rounded-lg bg-slate-50 text-slate-700 hover:bg-slate-100 font-medium">گران‌ترین</button>
          </div>
          <span class="text-xs text-slate-400">نمایش ۱ تا ۹ از ۴۸ محصول</span>
        </div>

        <!-- Product Cards Grid (3 Columns on Desktop) -->
        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-6">
          {cards_html}
        </div>
      </div>

    </div>

  </main>"""

    new_full = f"{head_and_header}\n{new_main}\n{footer}"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(new_full)
    print("✓ shop.html successfully rebuilt with Full-Width Hero + Clean 12-Column Grid!")

# ==============================================================================
# 3. REBUILD booking.html
# ==============================================================================
def rebuild_booking():
    file_path = os.path.join(frontend_dir, "booking.html")
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    head_and_header_match = re.search(r'(<!DOCTYPE html>.*?</header>)', html, re.DOTALL)
    footer_match = re.search(r'(<footer\b.*?</footer>\s*</body>\s*</html>)', html, re.DOTALL)

    if not head_and_header_match or not footer_match:
        print("Error: Could not extract header/footer from booking.html")
        return

    head_and_header = head_and_header_match.group(1)
    footer = footer_match.group(1)

    new_main = """  <!-- UNIFIED PUBLIC MAIN CONTAINER (Apple / Linear Standard) -->
  <main class="app-main flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 relative z-10">
    
    <!-- 1. TOP HEADER & 4-STEP WIZARD (Standalone Clean Card) -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/40 shadow-sm space-y-6">
      <div class="flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
        <div class="flex items-center gap-3">
          <div class="w-11 h-11 rounded-full bg-[#ffe8ee] flex items-center justify-center text-[#b10e6b] shadow-sm shrink-0">
            <span class="material-symbols-outlined text-[24px]">calendar_month</span>
          </div>
          <div>
            <h1 class="text-xl sm:text-2xl font-bold text-[#28161d]">رزرو آنلاین و هوشمند نوبت سالن سوگند</h1>
            <p class="text-xs sm:text-sm text-[#574048]">انتخاب سریع روز، سانس زمانی، مستر متخصص، و تایید نهایی نوبت VIP شما</p>
          </div>
        </div>
        <div class="inline-flex items-center gap-2 bg-[#fff0f3] px-3.5 py-1.5 rounded-full text-xs font-semibold text-[#b10e6b]">
          <span class="w-2 h-2 rounded-full bg-[#b10e6b] animate-ping"></span>
          <span>ظرفیت محدود هفته جاری</span>
        </div>
      </div>

      <!-- 4-Step Progress Cards (Equal Height, whitespace-nowrap) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 pt-2">
        <!-- Step 1: Completed -->
        <div class="flex items-center gap-3 bg-emerald-50 border border-emerald-200 text-emerald-900 rounded-xl p-3 shadow-xs">
          <div class="w-8 h-8 rounded-full bg-emerald-600 text-white flex items-center justify-center shrink-0">
            <span class="material-symbols-outlined text-[18px]">check</span>
          </div>
          <div class="flex flex-col text-right">
            <span class="text-xs font-bold whitespace-nowrap">مرحله ۱: خدمت و متخصص</span>
            <span class="text-[11px] text-emerald-700">تکمیل شده</span>
          </div>
        </div>

        <!-- Step 2: Active -->
        <div class="flex items-center gap-3 bg-[#ffe8ee] border-2 border-[#d23284] text-[#b10e6b] rounded-xl p-3 shadow-sm">
          <div class="w-8 h-8 rounded-full bg-[#d23284] text-white flex items-center justify-center shrink-0 shadow-sm animate-pulse">
            <span class="material-symbols-outlined text-[18px]">calendar_today</span>
          </div>
          <div class="flex flex-col text-right">
            <span class="text-xs font-bold whitespace-nowrap">مرحله ۲: روز و سانس زمانی</span>
            <span class="text-[11px] font-semibold text-[#d23284]">در حال انتخاب</span>
          </div>
        </div>

        <!-- Step 3: Pending -->
        <div class="flex items-center gap-3 bg-slate-50 border border-slate-200 text-slate-500 rounded-xl p-3 opacity-75">
          <div class="w-8 h-8 rounded-full bg-slate-200 text-slate-600 flex items-center justify-center shrink-0 font-bold text-xs">
            ۳
          </div>
          <div class="flex flex-col text-right">
            <span class="text-xs font-medium whitespace-nowrap">مرحله ۳: مشخصات و مشاوره</span>
            <span class="text-[11px] text-slate-400">در انتظار</span>
          </div>
        </div>

        <!-- Step 4: Final -->
        <div class="flex items-center gap-3 bg-slate-50 border border-slate-200 text-slate-500 rounded-xl p-3 opacity-75">
          <div class="w-8 h-8 rounded-full bg-slate-200 text-slate-600 flex items-center justify-center shrink-0 font-bold text-xs">
            ۴
          </div>
          <div class="flex flex-col text-right">
            <span class="text-xs font-medium whitespace-nowrap">مرحله ۴: فاکتور و بیعانه</span>
            <span class="text-[11px] text-slate-400">در انتظار</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Active Selection Summary Pill -->
    <div class="w-full bg-gradient-to-r from-pink-50 via-white to-pink-50 p-4 rounded-xl border border-[#debec8]/50 shadow-sm flex flex-col md:flex-row items-center justify-between gap-3 mb-8">
      <div class="flex items-center gap-3 flex-wrap text-right text-xs sm:text-sm">
        <span class="material-symbols-outlined text-[#b10e6b] text-[20px]">auto_awesome</span>
        <span class="font-bold text-[#28161d]">خدمت برگزیده:</span>
        <span class="font-bold text-[#d23284]">کراتین و صافی شیشه‌ای ابریشمی (گلس هیر لوکس)</span>
        <span class="text-slate-300">|</span>
        <span class="text-[#574048]">مستر متخصص: نگار رحیمی (شعبه VIP فرشته)</span>
      </div>
      <a href="services.html" class="btn btn-outline btn-sm h-8 px-3 rounded-lg text-xs font-medium shrink-0">
        <span>تغییر خدمت یا مستر</span>
      </a>
    </div>

    <!-- 2. TWO-COLUMN SPLIT (12-Column CSS Grid) -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start w-full">
      
      <!-- RIGHT COLUMN: Calendar & Time Slots (lg:col-span-8) -->
      <div class="lg:col-span-8 space-y-6">
        
        <!-- Calendar Card -->
        <div class="bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/40 shadow-sm space-y-5">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-[#b10e6b] text-[22px]">event_note</span>
              <h2 class="font-bold text-base sm:text-lg text-[#28161d]">تقویم نوبت‌های اردیبهشت ۱۴۰۳</h2>
            </div>
            <div class="flex items-center gap-2">
              <button aria-label="ماه قبل" class="w-8 h-8 rounded-lg bg-slate-100 hover:bg-slate-200 flex items-center justify-center text-slate-700 transition-colors">
                <span class="material-symbols-outlined text-[18px]">chevron_right</span>
              </button>
              <span class="font-bold text-xs sm:text-sm text-[#28161d] px-3 py-1 bg-pink-50 rounded-lg">اردیبهشت ۱۴۰۳</span>
              <button aria-label="ماه بعد" class="w-8 h-8 rounded-lg bg-slate-100 hover:bg-slate-200 flex items-center justify-center text-slate-700 transition-colors">
                <span class="material-symbols-outlined text-[18px]">chevron_left</span>
              </button>
            </div>
          </div>

          <!-- Calendar Days of Week Header -->
          <div class="grid grid-cols-7 gap-2 text-center text-xs font-bold text-[#574048]">
            <span>شنبه</span>
            <span>۱شنبه</span>
            <span>۲شنبه</span>
            <span>۳شنبه</span>
            <span>۴شنبه</span>
            <span>۵شنبه</span>
            <span class="text-rose-600">جمعه</span>
          </div>

          <!-- Calendar 7-Column Grid (Uniform h-14 rounded-xl Cells, Clean Square Day 17) -->
          <div class="grid grid-cols-7 gap-2 text-center text-xs sm:text-sm">
            <!-- Empty offset days -->
            <div class="h-14 rounded-xl opacity-30 flex items-center justify-center text-slate-400">۳۰</div>
            <div class="h-14 rounded-xl opacity-30 flex items-center justify-center text-slate-400">۳۱</div>
            
            <!-- Week 1 -->
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۱</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۲</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۳</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۴</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <div class="h-14 rounded-xl bg-slate-100/60 text-slate-400 flex flex-col items-center justify-center cursor-not-allowed text-xs">
              <span>۵</span>
              <span class="text-[9px] text-rose-500">تعطیل</span>
            </div>

            <!-- Week 2 -->
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۶</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۷</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۸</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۹</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۱۰</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۱۱</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <div class="h-14 rounded-xl bg-slate-100/60 text-slate-400 flex flex-col items-center justify-center cursor-not-allowed text-xs">
              <span>۱۲</span>
              <span class="text-[9px] text-rose-500">تعطیل</span>
            </div>

            <!-- Week 3 (Selected Day Included) -->
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۱۳</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۱۴</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۱۵</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۱۶</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            
            <!-- SELECTED ACTIVE DAY: Clean Rounded Square (NO Giant Oval) -->
            <button class="h-14 rounded-xl bg-[#d23284] text-white font-bold shadow-md flex flex-col items-center justify-center ring-2 ring-[#d23284]/30">
              <span class="text-sm font-bold">۱۷</span>
              <span class="text-[10px] opacity-90">انتخابی</span>
            </button>

            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۱۸</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <div class="h-14 rounded-xl bg-slate-100/60 text-slate-400 flex flex-col items-center justify-center cursor-not-allowed text-xs">
              <span>۱۹</span>
              <span class="text-[9px] text-rose-500">تعطیل</span>
            </div>

            <!-- Week 4 -->
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۲۰</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۲۱</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۲۲</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۲۳</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۲۴</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button class="h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-colors">
              <span class="font-semibold">۲۵</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <div class="h-14 rounded-xl bg-slate-100/60 text-slate-400 flex flex-col items-center justify-center cursor-not-allowed text-xs">
              <span>۲۶</span>
              <span class="text-[9px] text-rose-500">تعطیل</span>
            </div>
          </div>
        </div>

        <!-- Time Slots Card (Cleanly Separated Below Calendar) -->
        <div class="bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/40 shadow-sm space-y-6">
          <div class="flex items-center gap-2 pb-3 border-b border-slate-100">
            <span class="material-symbols-outlined text-[#b10e6b] text-[22px]">schedule</span>
            <h2 class="font-bold text-base sm:text-lg text-[#28161d]">انتخاب سانس زمانی برای چهارشنبه ۱۷ اردیبهشت</h2>
          </div>

          <!-- Morning Shift -->
          <div class="space-y-3">
            <span class="text-xs font-bold text-[#574048] block">سانس صبح (۱۰:۰۰ الی ۱۳:۳۰)</span>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
              <button class="h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors">
                <span>۱۰:۰۰ صبح</span>
                <span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded">آزاد</span>
              </button>
              <button class="h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors">
                <span>۱۱:۰۰ صبح</span>
                <span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded">آزاد</span>
              </button>
              <div class="h-11 px-3 rounded-xl border border-slate-100 bg-slate-100/60 flex items-center justify-between text-xs text-slate-400 cursor-not-allowed">
                <span class="line-through">۱۱:۳۰ صبح</span>
                <span class="text-[10px] text-rose-500">رزرو شد</span>
              </div>
              <button class="h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors">
                <span>۱۲:۳۰ ظهر</span>
                <span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded">آزاد</span>
              </button>
            </div>
          </div>

          <!-- Evening Shift -->
          <div class="space-y-3 pt-3 border-t border-slate-100">
            <span class="text-xs font-bold text-[#574048] block">سانس عصر (۱۴:۳۰ الی ۱۹:۰۰)</span>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
              <!-- Selected Slot -->
              <button class="h-11 px-3 rounded-xl border-2 border-[#d23284] bg-[#d23284] text-white flex items-center justify-between text-xs font-bold shadow-sm">
                <span>۱۴:۳۰ عصر</span>
                <span class="material-symbols-outlined text-[16px]">check_circle</span>
              </button>
              <button class="h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors">
                <span>۱۶:۰۰ عصر</span>
                <span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded">آزاد</span>
              </button>
              <div class="h-11 px-3 rounded-xl border border-slate-100 bg-slate-100/60 flex items-center justify-between text-xs text-slate-400 cursor-not-allowed">
                <span class="line-through">۱۷:۳۰ عصر</span>
                <span class="text-[10px] text-rose-500">رزرو شد</span>
              </div>
              <button class="h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors">
                <span>۱۹:۰۰ عصر</span>
                <span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded">آزاد</span>
              </button>
            </div>
          </div>
        </div>

        <!-- Consultation & Upload Box -->
        <div class="bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/40 shadow-sm space-y-4">
          <div class="flex items-center gap-2 pb-2 border-b border-slate-100">
            <span class="material-symbols-outlined text-[#b10e6b] text-[22px]">photo_camera</span>
            <h2 class="font-bold text-base sm:text-lg text-[#28161d]">مشخصات مو و آپلود تصویر (مشاوره هوشمند اختیاری)</h2>
          </div>
          <p class="text-xs text-[#574048]">
            برای برآورد دقیق‌تر حجم مواد و تست الاستیسیته مو، می‌توانید عکسی بدون اتو از پشت موهایتان ارسال کنید (اختیاری).
          </p>
          <div class="w-full bg-slate-50 hover:bg-pink-50/50 border-2 border-dashed border-[#debec8] rounded-xl p-6 flex flex-col items-center justify-center text-center cursor-pointer transition-colors group">
            <span class="material-symbols-outlined text-3xl text-[#b10e6b] mb-2 group-hover:scale-110 transition-transform">cloud_upload</span>
            <span class="text-xs sm:text-sm font-bold text-[#28161d] mb-1">بارگذاری تصویر مو یا مدل ژورنالی دلخواه 📸</span>
            <span class="text-[11px] text-slate-400">فرمت‌های مجاز: JPG, PNG (حداکثر ۵ مگابایت)</span>
          </div>
          <div class="space-y-1.5 text-right">
            <label class="form-label">یادداشت برای متخصص (سابقه دکلره، رنگ مشکی، حساسیت یا شرایط خاص):</label>
            <textarea class="textarea-field" rows="3" placeholder="مثال: حدود ۶ ماه پیش رنگ قهوه‌ای تیره گذاشتم، انتهای ساقه کمی کشسانی دارد..."></textarea>
          </div>
        </div>

      </div>

      <!-- LEFT COLUMN: Transparent Invoice Card (lg:col-span-4 sticky top-24) -->
      <div class="lg:col-span-4 sticky top-24">
        <div class="bg-white p-6 rounded-2xl border-2 border-[#debec8]/60 shadow-md space-y-4 text-right">
          
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-[#b10e6b] text-[20px]">receipt_long</span>
              <h3 class="font-bold text-base text-[#28161d]">فاکتور شفاف رزرو</h3>
            </div>
            <span class="px-2.5 py-0.5 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-xs font-bold">نوبت VIP</span>
          </div>

          <!-- Appointment Summary List -->
          <div class="space-y-2 text-xs sm:text-sm">
            <div class="flex items-center justify-between py-2 border-b border-dashed border-slate-200">
              <span class="text-[#574048]">تاریخ مراجعه:</span>
              <span class="font-bold text-[#28161d]">چهارشنبه ۱۷ اردیبهشت</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-dashed border-slate-200">
              <span class="text-[#574048]">ساعت حضور:</span>
              <span class="font-bold text-[#28161d]">۱۴:۳۰ عصر</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-dashed border-slate-200">
              <span class="text-[#574048]">مستر مسئول:</span>
              <span class="font-bold text-[#28161d]">نگار رحیمی</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-dashed border-slate-200">
              <span class="text-[#574048]">شعبه سالن:</span>
              <span class="font-bold text-[#28161d]">فرشته (رز گلد)</span>
            </div>
          </div>

          <!-- Pricing Breakdown -->
          <div class="space-y-2 pt-2 border-t border-slate-100 text-xs sm:text-sm">
            <div class="flex items-center justify-between text-[#574048]">
              <span>هزینه پایه تخمینی خدمت:</span>
              <span class="font-semibold text-[#28161d]">۲,۸۵۰,۰۰۰ تومان</span>
            </div>
            <div class="flex items-center justify-between text-[#b10e6b] font-bold">
              <span>مبلغ بیعانه تضمین صندلی:</span>
              <span>۴۰۰,۰۰۰ تومان</span>
            </div>
            <div class="flex items-center justify-between text-[#574048] text-xs">
              <span>مانده تسویه در سالن:</span>
              <span>۲,۴۵۰,۰۰۰ تومان</span>
            </div>
          </div>

          <!-- Trust & Guarantee -->
          <div class="bg-[#fff8fa] p-3 rounded-xl border border-[#debec8]/40 flex items-center gap-2.5 text-xs text-[#b10e6b] font-semibold">
            <span class="material-symbols-outlined text-[18px]">verified_user</span>
            <span>تضمین ۱۰۰٪ سلامت مو با گارانتی ترمیم رایگان</span>
          </div>

          <!-- Final Confirm Action -->
          <div class="pt-2">
            <button class="btn btn-primary w-full h-12 rounded-xl text-sm font-bold shadow-md flex items-center justify-center gap-2">
              <span class="material-symbols-outlined text-[18px]">lock</span>
              <span>تایید نهایی و پرداخت بیعانه (۴۰۰,۰۰۰ تومان)</span>
            </button>
            <p class="text-[11px] text-[#574048] text-center mt-2">
              قابلیت کنسلی و استرداد کامل تا ۲۴ ساعت قبل از نوبت
            </p>
          </div>

        </div>
      </div>

    </div>

  </main>"""

    new_full = f"{head_and_header}\n{new_main}\n{footer}"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(new_full)
    print("✓ booking.html successfully rebuilt with Clean Calendar & Aligned Invoice!")

rebuild_hair_quiz()
rebuild_shop()
rebuild_booking()
