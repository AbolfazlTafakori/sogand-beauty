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

def rebuild_academy_player():
    path = os.path.join(FRONTEND_DIR, 'academy-player.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*function switchCourseTab.*?)(?:\s*</body>|\Z)', content, re.DOTALL)
    player_script = script_m.group(1) if script_m else ""
    if player_script and player_script not in footer:
        footer = footer.replace('</body>', f'{player_script}\n</body>')

    body = '''
    <!-- Top Course Header & Progress Bar Card -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-4">
      <nav aria-label="Breadcrumb" class="flex items-center gap-2 text-xs text-slate-400">
        <a class="hover:text-[#d23284] transition-colors" href="index.html">خانه</a>
        <span class="text-slate-300">/</span>
        <a class="hover:text-[#d23284] transition-colors" href="workshop-booking.html">آکادمی گلس دریم</a>
        <span class="text-slate-300">/</span>
        <span class="text-slate-800 font-semibold">پخش آنلاین مسترکلاس تخصصی</span>
      </nav>

      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div class="space-y-1.5">
          <div class="inline-flex items-center gap-1.5 bg-pink-50 border border-pink-100 px-3 py-1 rounded-full text-[#d23284] text-xs font-semibold">
            <span>🎓</span>
            <span>مسترکلاس جامع و بین‌المللی نانوریباندینگ و فیلرتراپی مو ۲۰۲۴</span>
          </div>
          <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
            جلسه ۴: تکنیک تزریق نانوذرات پروتئین و کالیبراسیون حرارتی اتوکشی
          </h1>
        </div>

        <div class="flex flex-wrap items-center gap-4 shrink-0">
          <div class="flex items-center gap-2 text-xs text-slate-600 bg-slate-50 border border-slate-200 px-3.5 py-2 rounded-xl">
            <span class="font-bold text-[#d23284]">۶۸٪</span>
            <span>پیشرفت در دوره</span>
            <div class="w-16 h-2 rounded-full bg-slate-200 overflow-hidden">
              <div class="h-full w-2/3 bg-[#d23284] rounded-full"></div>
            </div>
          </div>

          <div class="flex items-center gap-2">
            <button class="btn btn-outline h-9 px-3 rounded-xl text-xs font-semibold text-slate-600 border-slate-200 hover:bg-slate-50 flex items-center gap-1 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">arrow_forward</span>
              <span>جلسه قبلی</span>
            </button>
            <button class="btn btn-primary h-9 px-3.5 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1 whitespace-nowrap">
              <span>جلسه بعدی</span>
              <span class="material-symbols-outlined text-[16px]">arrow_back</span>
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Main 12-Column LMS Layout -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Right Main (8 Cols in RTL): Video Player & Tabs -->
      <div class="lg:col-span-8 space-y-6 text-right">
        <!-- Video Player Box -->
        <div class="relative w-full aspect-video rounded-2xl overflow-hidden bg-slate-900 shadow-lg border border-slate-200 flex items-center justify-center group">
          <img class="w-full h-full object-cover opacity-80" data-alt="Video player lesson" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAP18oyxlaMJtsRx1i6b6tPfxzpnvAU2tUhNQR0yoU5Zy27YiHq0TPz9RBhgd9MkdqCEPBh93OvVd4-ZOWcZQ3_IAivmHNqJsG34tKXMkTpuBn99UAaQ2gKKjOfDfbUnI-B1LqVuxUOiAzuHThxjdEE7_hk9a2tXLL4gaE33u7Qaup78p9BIMrLEQYiTlnW-muZgQrTJMP1Vr7Pi4nRWbU3cxEqn4MT8nOh8OdzZZYB"/>
          
          <!-- Watermark / Security overlay -->
          <div class="absolute top-3 left-3 bg-black/40 backdrop-blur-md text-white/70 text-[10px] font-mono px-2 py-0.5 rounded pointer-events-none">
            USER: SARA-9842 | SPOTPLAYER
          </div>

          <!-- Play button -->
          <button class="w-16 h-16 rounded-full bg-[#d23284] text-white flex items-center justify-center shadow-xl hover:scale-110 active:scale-95 transition-all">
            <span class="material-symbols-outlined text-[32px] translate-x-0.5">play_arrow</span>
          </button>

          <!-- Bottom Control Bar -->
          <div class="absolute bottom-0 inset-x-0 bg-gradient-to-t from-black/90 to-transparent p-4 flex items-center justify-between text-white text-xs">
            <div class="flex items-center gap-3">
              <span class="material-symbols-outlined text-[20px] cursor-pointer">play_arrow</span>
              <span class="material-symbols-outlined text-[20px] cursor-pointer">volume_up</span>
              <span class="font-mono text-[11px]">۱۴:۲۵ / ۴۸:۱۰</span>
            </div>
            <div class="flex items-center gap-3">
              <span class="bg-white/20 px-2 py-0.5 rounded text-[10px] font-bold">1080p Full HD</span>
              <span class="material-symbols-outlined text-[20px] cursor-pointer">settings</span>
              <span class="material-symbols-outlined text-[20px] cursor-pointer">fullscreen</span>
            </div>
          </div>
        </div>

        <!-- Tab Controls -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-6">
          <div class="flex items-center gap-2 border-b border-slate-100 pb-3 overflow-x-auto scrollbar-none">
            <button type="button" class="px-4 py-2 rounded-xl text-xs font-semibold bg-[#d23284] text-white shadow-xs whitespace-nowrap" id="tab-btn-notes" onclick="switchCourseTab('notes')">
              جزوه و یادداشت‌های جلسه
            </button>
            <button type="button" class="px-4 py-2 rounded-xl text-xs font-medium text-slate-600 hover:bg-slate-100 whitespace-nowrap" id="tab-btn-qa" onclick="switchCourseTab('qa')">
              پرسش و پاسخ با استاد (۱۴)
            </button>
            <button type="button" class="px-4 py-2 rounded-xl text-xs font-medium text-slate-600 hover:bg-slate-100 whitespace-nowrap" id="tab-btn-assignment" onclick="switchCourseTab('assignment')">
              ارسال تمرین عملی روی مدل
            </button>
          </div>

          <!-- Tab Content 1: Notes -->
          <div class="space-y-3 text-xs text-slate-600 leading-relaxed flex flex-col" id="tab-content-notes">
            <h3 class="text-sm font-bold text-slate-800">نکات کلیدی این مبحث:</h3>
            <p>۱. دمای اتوکشی برای موهای دکلره شده آسیب‌دیده هرگز نباید از ۱۹۰ درجه سانتی‌گراد تجاوز کند.</p>
            <p>۲. قبل از اتوکشی حتماً اطمینان حاصل کنید موها تا ۸۵٪ با باد سشوار خشک شده باشند (رطوبت اضافی باعث پخته شدن تار مو می‌شود).</p>
            <p>۳. ضخامت لایه‌های جدا شده برای اتوکشی نباید بیشتر از ۰.۵ سانتی‌متر باشد تا حرارت به صورت یکدست به تمام تارها برسد.</p>
          </div>

          <!-- Tab Content 2: QA (Hidden by default) -->
          <div class="hidden space-y-3 text-xs text-slate-600 flex flex-col" id="tab-content-qa">
            <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-100 space-y-1">
              <div class="flex justify-between items-center font-bold text-slate-800">
                <span>پرسش مهسا کریمی:</span>
                <span class="text-[10px] text-slate-400">دیروز</span>
              </div>
              <p>«اگر مو دکلره پایه ۱۰ و بسیار نازک باشه، اتوکشی رو چند بار تکرار کنیم؟»</p>
              <div class="pt-2 mt-2 border-t border-slate-200 text-[#d23284] font-medium">
                پاسخ استاد: حداکثر ۶ الی ۸ بار با کشش ملایم و مکث نکردن در یک نقطه.
              </div>
            </div>
          </div>

          <!-- Tab Content 3: Assignment (Hidden by default) -->
          <div class="hidden space-y-3 text-xs text-slate-600 flex flex-col" id="tab-content-assignment">
            <h3 class="text-sm font-bold text-slate-800">تکلیف عملی جلسه ۴:</h3>
            <p>عکس و فیلم کوتاه از نحوه تقسیم‌بندی و اتوکشی یک دسته از موی مدل زنده خود را آپلود کنید تا توسط منتور بررسی شود.</p>
            <div class="p-6 rounded-xl border-2 border-dashed border-slate-200 text-center space-y-2 cursor-pointer hover:border-[#d23284]">
              <span class="material-symbols-outlined text-slate-400 text-[28px]">cloud_upload</span>
              <span class="block text-slate-700 font-bold">برای آپلود فایل ویدیویی اینجا کلیک کنید</span>
              <span class="text-[11px] text-slate-400">حداکثر حجم: ۵۰ مگابایت (MP4)</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Left Sidebar (4 Cols in RTL): Curriculum & Chapters -->
      <aside class="lg:col-span-4 sticky top-24 space-y-4 text-right">
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm max-h-[80vh] overflow-y-auto space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800">سرفصل‌های دوره (۱۲ جلسه)</h2>
            <span class="text-xs text-slate-400">۶ ساعت ویدیو</span>
          </div>

          <!-- Chapter 1 -->
          <div class="space-y-2">
            <button type="button" class="w-full flex items-center justify-between p-2.5 rounded-xl bg-slate-50 border border-slate-100 text-xs font-bold text-slate-800" onclick="toggleAccordion('ch1')">
              <span>فصل ۱: تریکولوژی و شناخت کورتکس</span>
              <span class="material-symbols-outlined text-[16px] transition-transform" id="ch1-icon">expand_more</span>
            </button>
            <div class="flex flex-col gap-1.5 pr-2 text-xs text-slate-600" id="ch1-content">
              <div class="flex items-center justify-between p-2 rounded-lg bg-pink-50 text-[#d23284] font-semibold cursor-pointer">
                <span>جلسه ۱: آناتومی کوتیکول مو</span>
                <span class="material-symbols-outlined text-[16px]">check_circle</span>
              </div>
              <div class="flex items-center justify-between p-2 rounded-lg hover:bg-slate-50 cursor-pointer">
                <span>جلسه ۲: شناخت درجات آسیب دکلره</span>
                <span class="material-symbols-outlined text-[16px] text-emerald-500">check_circle</span>
              </div>
            </div>
          </div>

          <!-- Chapter 2 -->
          <div class="space-y-2">
            <button type="button" class="w-full flex items-center justify-between p-2.5 rounded-xl bg-slate-50 border border-slate-100 text-xs font-bold text-slate-800" onclick="toggleAccordion('ch2')">
              <span>فصل ۲: کار با متریال و اتوکشی</span>
              <span class="material-symbols-outlined text-[16px] transition-transform" id="ch2-icon">expand_more</span>
            </button>
            <div class="flex flex-col gap-1.5 pr-2 text-xs text-slate-600" id="ch2-content">
              <div class="flex items-center justify-between p-2 rounded-lg bg-pink-100 text-[#d23284] font-bold cursor-pointer">
                <span>جلسه ۴: تزریق نانوذرات (جلسه جاری)</span>
                <span class="material-symbols-outlined text-[16px]">play_circle</span>
              </div>
              <div class="flex items-center justify-between p-2 rounded-lg hover:bg-slate-50 cursor-pointer">
                <span>جلسه ۵: سیلدینگ نهایی و شستشو</span>
                <span class="text-slate-400 text-[11px]">۲۵ دقیقه</span>
              </div>
            </div>
          </div>

          <!-- Exam Card Link -->
          <div class="pt-4 border-t border-slate-100">
            <a href="academy-exam.html" class="btn btn-primary h-11 w-full rounded-xl text-xs font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap">
              <span class="material-symbols-outlined text-[18px]">workspace_premium</span>
              <span>شرکت در آزمون صدور مدرک</span>
            </a>
          </div>
        </div>
      </aside>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ academy-player.html rebuilt successfully!")

def rebuild_academy_exam():
    path = os.path.join(FRONTEND_DIR, 'academy-exam.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*\(function\(\)\s*\{.*?)(?:\s*</body>|\Z)', content, re.DOTALL)
    exam_script = script_m.group(1) if script_m else ""
    if exam_script and exam_script not in footer:
        footer = footer.replace('</body>', f'{exam_script}\n</body>')

    body = '''
    <!-- Top Exam Progress / Timer Bar Card -->
    <div class="mb-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm text-right space-y-4">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-pink-50 border border-pink-100 text-[#d23284] text-xs font-semibold mb-2">
            <span>🏅</span>
            <span>سامانه آزمون تئوری و تکنیکال صدور مدرک بین‌المللی CPD انگلستان</span>
          </div>
          <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
            آزمون جامع ارزیابی صلاحیت مستری نانوریباندینگ و پلکس‌تراپی
          </h1>
        </div>

        <div class="flex items-center gap-4 shrink-0">
          <!-- Countdown Timer -->
          <div class="flex items-center gap-2 bg-slate-900 text-white px-4 py-2 rounded-xl text-xs font-mono shadow-xs">
            <span class="material-symbols-outlined text-amber-400 text-[18px]">timer</span>
            <span class="text-base font-bold" id="quizTimer">۱۸:۴۵</span>
          </div>

          <div class="flex items-center gap-2 text-xs text-slate-600 bg-slate-50 border border-slate-200 px-3.5 py-2 rounded-xl">
            <span class="font-bold text-[#d23284]">سوال ۱۲ از ۲۰</span>
            <span>(۶۰٪ تکمیل)</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Main 12-Column Exam Layout -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Right Main (8 Cols in RTL): Active Question & 4 Options -->
      <div class="lg:col-span-8 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 text-right">
        <div class="flex items-center justify-between pb-3 border-b border-slate-100">
          <div class="flex items-center gap-2">
            <span class="w-7 h-7 rounded-lg bg-pink-50 text-[#d23284] text-xs font-bold flex items-center justify-center">۱۲</span>
            <h2 class="text-sm font-bold text-slate-800">تریکولوژی کاربردی و فرمولاسیون پلکس</h2>
          </div>
          <button type="button" class="btn btn-outline h-8 px-3 rounded-lg text-xs font-medium text-slate-600 border-slate-200 flex items-center gap-1" id="playAudioBtn">
            <span class="material-symbols-outlined text-[16px] text-[#d23284]">volume_up</span>
            <span>شنیدن فایل صوتی سوال</span>
          </button>
        </div>

        <!-- Question Text -->
        <p class="text-sm font-semibold text-slate-800 leading-relaxed">
          در موهای با درصد تخلخل بالا (High Porosity) و آسیب ناشی از دکلره پایه ۹، دمای اتوکشی و نسبت ترکیب بوتاکس کلاژن با پلکس چگونه باید تنظیم شود؟
        </p>

        <!-- 4 Symmetrical Options Grid -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
          <label class="flex items-start gap-3 p-4 rounded-xl border border-slate-200 hover:border-[#d23284] hover:bg-pink-50/30 cursor-pointer transition-all">
            <input type="radio" name="exam_q12" class="mt-0.5 text-[#d23284] focus:ring-0"/>
            <span class="text-slate-700 leading-relaxed">دمای ۲۳۰ درجه با ۳۰ بار اتوکشی سریع بدون مکث و بدون استفاده از پلکس.</span>
          </label>

          <label class="flex items-start gap-3 p-4 rounded-xl border-2 border-[#d23284] bg-pink-50/50 text-[#d23284] font-semibold cursor-pointer transition-all">
            <input type="radio" name="exam_q12" checked class="mt-0.5 text-[#d23284] focus:ring-0"/>
            <span class="leading-relaxed">دمای ۱۸۰ الی ۱۹۰ درجه، اتوکشی میلی‌متری و ترکیب نسبت ۱ به ۱ با پلکس پلاس جهت جلوگیری از سوختن.</span>
          </label>

          <label class="flex items-start gap-3 p-4 rounded-xl border border-slate-200 hover:border-[#d23284] hover:bg-pink-50/30 cursor-pointer transition-all">
            <input type="radio" name="exam_q12" class="mt-0.5 text-[#d23284] focus:ring-0"/>
            <span class="text-slate-700 leading-relaxed">دمای ۲۱۰ درجه با مکث طولانی ۵ ثانیه‌ای روی ساقه جهت فیکس کامل مواد.</span>
          </label>

          <label class="flex items-start gap-3 p-4 rounded-xl border border-slate-200 hover:border-[#d23284] hover:bg-pink-50/30 cursor-pointer transition-all">
            <input type="radio" name="exam_q12" class="mt-0.5 text-[#d23284] focus:ring-0"/>
            <span class="text-slate-700 leading-relaxed">فقط باد گرم سشوار بدون استفاده از اتوی مو و شستشوی سریع بعد از ۱۰ دقیقه.</span>
          </label>
        </div>

        <!-- Student Technical Notes -->
        <div class="space-y-1.5 pt-3 border-t border-slate-100">
          <label class="text-xs font-bold text-slate-700">یادداشت فنی یا تحلیل تشریحی شما (اختیاری برای نمره مازاد):</label>
          <textarea class="input-field w-full h-20 p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs resize-none" id="studentTechnicalNotes" placeholder="دلایل علمی انتخاب خود را بنویسید..."></textarea>
        </div>

        <!-- Navigation Buttons -->
        <div class="pt-4 border-t border-slate-100 flex items-center justify-between">
          <button type="button" class="btn btn-outline h-10 px-5 rounded-xl text-xs font-semibold text-slate-600 border-slate-200 flex items-center gap-1">
            <span class="material-symbols-outlined text-[16px]">arrow_forward</span>
            <span>سوال قبلی (۱۱)</span>
          </button>
          <button type="button" class="btn btn-primary h-10 px-6 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1">
            <span>ثبت و سوال بعدی (۱۳)</span>
            <span class="material-symbols-outlined text-[16px]">arrow_back</span>
          </button>
        </div>
      </div>

      <!-- Left Sidebar (4 Cols in RTL): Navigator & Certificate Box -->
      <aside class="lg:col-span-4 sticky top-24 space-y-6 text-right">
        <!-- Question Navigator Grid -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm space-y-4">
          <div class="flex items-center justify-between pb-2 border-b border-slate-100">
            <h3 class="text-xs font-bold text-slate-800">نقشه سوالات آزمون:</h3>
            <span class="text-[11px] text-emerald-600 font-semibold">۱۱ پاسخ داده شده</span>
          </div>

          <div class="grid grid-cols-5 gap-1.5 text-center text-xs">
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۱ ✓</div>
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۲ ✓</div>
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۳ ✓</div>
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۴ ✓</div>
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۵ ✓</div>
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۶ ✓</div>
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۷ ✓</div>
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۸ ✓</div>
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۹ ✓</div>
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۱۰ ✓</div>
            <div class="p-2 rounded-lg bg-emerald-50 text-emerald-700 font-bold">۱۱ ✓</div>
            <div class="p-2 rounded-lg bg-[#d23284] text-white font-bold shadow-xs">۱۲</div>
            <div class="p-2 rounded-lg bg-slate-100 text-slate-600">۱۳</div>
            <div class="p-2 rounded-lg bg-slate-100 text-slate-600">۱۴</div>
            <div class="p-2 rounded-lg bg-slate-100 text-slate-600">۱۵</div>
            <div class="p-2 rounded-lg bg-slate-100 text-slate-600">۱۶</div>
            <div class="p-2 rounded-lg bg-slate-100 text-slate-600">۱۷</div>
            <div class="p-2 rounded-lg bg-slate-100 text-slate-600">۱۸</div>
            <div class="p-2 rounded-lg bg-slate-100 text-slate-600">۱۹</div>
            <div class="p-2 rounded-lg bg-slate-100 text-slate-600">۲۰</div>
          </div>
        </div>

        <!-- Certificate Preview -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm space-y-4">
          <h3 class="text-xs font-bold text-slate-800">پیش‌نمایش مدرک CPD صادر شونده:</h3>
          
          <div class="space-y-1">
            <label class="text-[11px] text-slate-500">نام انگلیسی روی مدرک:</label>
            <input class="input-field w-full h-9 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs font-mono text-left" id="latinNameInput" placeholder="SARA AFSHAR" type="text" value="SARA AFSHAR"/>
          </div>

          <div class="p-4 rounded-xl bg-gradient-to-br from-amber-50 to-white border border-amber-200 text-center space-y-1.5 shadow-xs">
            <span class="text-xs text-amber-800 font-bold block">CERTIFICATE OF COMPLETION</span>
            <span class="text-sm font-extrabold text-slate-900 block font-mono" id="certStudentName">SARA AFSHAR</span>
            <span class="text-[10px] text-slate-500 block">HAS SUCCESSFULLY COMPLETED MASTERCLASS 2024</span>
          </div>

          <button type="button" class="btn btn-primary h-11 w-full rounded-xl text-xs font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap" id="finalSubmitBtn">
            <span class="material-symbols-outlined text-[18px]">verified</span>
            <span>ارسال نهایی و پایان آزمون</span>
          </button>
        </div>
      </aside>
    </div>
'''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ academy-exam.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_academy_player()
    rebuild_academy_exam()
