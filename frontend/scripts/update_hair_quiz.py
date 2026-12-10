import re

with open('frontend/hair-quiz.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Question 1 cards with data-damage-level and clean identifiers
q1_old_regex = r'<div class="grid grid-cols-1 sm:grid-cols-2 gap-4" id="damage-level-group">.*?</div>\s*</div>\s*<!-- Question 2'

q1_new = '''<div class="grid grid-cols-1 sm:grid-cols-2 gap-4" id="damage-level-group">
            
            <!-- Option 1: Level 4 (Default Active) -->
            <label data-damage-level="level-4" class="damage-card cursor-pointer rounded-xl p-5 border-2 border-[#d23284] bg-[#fff5f8] shadow-sm hover:shadow-md transition-all flex flex-col justify-between gap-4 relative group">
              <input checked="" class="sr-only" name="damage_status" type="radio" value="level-4"/>
              <div class="flex items-center justify-between">
                <span class="w-10 h-10 rounded-full bg-[#ffe8ee] text-[#b10e6b] flex items-center justify-center">
                  <span class="material-symbols-outlined text-[22px]">electric_bolt</span>
                </span>
                <span class="radio-indicator w-5 h-5 rounded-full bg-[#d23284] text-white ring-4 ring-[#ffd6e8] flex items-center justify-center text-xs transition-all">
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

            <!-- Option 2: Level 3 -->
            <label data-damage-level="level-3" class="damage-card cursor-pointer rounded-xl p-5 border border-slate-200 bg-white hover:border-[#debec8] hover:bg-[#fff5f8]/30 transition-all flex flex-col justify-between gap-4 relative group">
              <input class="sr-only" name="damage_status" type="radio" value="level-3"/>
              <div class="flex items-center justify-between">
                <span class="w-10 h-10 rounded-full bg-emerald-50 text-emerald-800 flex items-center justify-center">
                  <span class="material-symbols-outlined text-[22px]">eco</span>
                </span>
                <span class="radio-indicator w-5 h-5 rounded-full border-2 border-slate-300 flex items-center justify-center text-transparent transition-all">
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

            <!-- Option 3: Level 2 -->
            <label data-damage-level="level-2" class="damage-card cursor-pointer rounded-xl p-5 border border-slate-200 bg-white hover:border-[#debec8] hover:bg-[#fff5f8]/30 transition-all flex flex-col justify-between gap-4 relative group">
              <input class="sr-only" name="damage_status" type="radio" value="level-2"/>
              <div class="flex items-center justify-between">
                <span class="w-10 h-10 rounded-full bg-amber-50 text-amber-800 flex items-center justify-center">
                  <span class="material-symbols-outlined text-[22px]">local_fire_department</span>
                </span>
                <span class="radio-indicator w-5 h-5 rounded-full border-2 border-slate-300 flex items-center justify-center text-transparent transition-all">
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

            <!-- Option 4: Level 1 -->
            <label data-damage-level="level-1" class="damage-card cursor-pointer rounded-xl p-5 border border-slate-200 bg-white hover:border-[#debec8] hover:bg-[#fff5f8]/30 transition-all flex flex-col justify-between gap-4 relative group">
              <input class="sr-only" name="damage_status" type="radio" value="level-1"/>
              <div class="flex items-center justify-between">
                <span class="w-10 h-10 rounded-full bg-purple-50 text-purple-800 flex items-center justify-center">
                  <span class="material-symbols-outlined text-[22px]">diamond</span>
                </span>
                <span class="radio-indicator w-5 h-5 rounded-full border-2 border-slate-300 flex items-center justify-center text-transparent transition-all">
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

        <!-- Question 2'''

content, c1 = re.subn(q1_old_regex, lambda m: q1_new, content, flags=re.DOTALL)
print(f"Updated Question 1: {c1} matches")

# 2. Update Question 2 cards with data-chemical-history
q2_old_regex = r'<div class="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-2">.*?</div>\s*</div>\s*<!-- Question 3'

q2_new = '''<div class="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-2" id="chemical-history-group">
            <label data-chemical-history="bleached" class="chemical-card cursor-pointer rounded-xl p-3 text-center border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-[#ffe8ee]/20 transition-all flex flex-col items-center gap-2">
              <input class="sr-only" name="chemical_history" type="radio" value="bleached"/>
              <span class="material-symbols-outlined text-[#b10e6b] text-[24px]">format_color_reset</span>
              <span class="text-xs font-bold text-slate-700 card-title">دکلره مداوم</span>
              <span class="text-[11px] text-[#574048]">بیش از ۲ بار</span>
            </label>
            <label data-chemical-history="balayage" class="chemical-card cursor-pointer rounded-xl p-3 text-center border-2 border-[#d23284] bg-[#fff5f8] text-[#d23284] font-bold shadow-xs transition-all flex flex-col items-center gap-2">
              <input checked="" class="sr-only" name="chemical_history" type="radio" value="balayage"/>
              <span class="material-symbols-outlined text-[#d23284] text-[24px]">palette</span>
              <span class="text-xs font-bold text-[#d23284] card-title">بالیاژ و آمبره</span>
              <span class="text-[11px] text-[#574048]">ساقه و نوک</span>
            </label>
            <label data-chemical-history="henna-dark" class="chemical-card cursor-pointer rounded-xl p-3 text-center border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-[#ffe8ee]/20 transition-all flex flex-col items-center gap-2">
              <input class="sr-only" name="chemical_history" type="radio" value="henna-dark"/>
              <span class="material-symbols-outlined text-[#795649] text-[24px]">spa</span>
              <span class="text-xs font-bold text-slate-700 card-title">مشکی یا حنا</span>
              <span class="text-[11px] text-[#574048]">پیگمنت سنگین</span>
            </label>
            <label data-chemical-history="natural" class="chemical-card cursor-pointer rounded-xl p-3 text-center border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-[#ffe8ee]/20 transition-all flex flex-col items-center gap-2">
              <input class="sr-only" name="chemical_history" type="radio" value="natural"/>
              <span class="material-symbols-outlined text-emerald-700 text-[24px]">nature_people</span>
              <span class="text-xs font-bold text-slate-700 card-title">طبیعی (نچرال)</span>
              <span class="text-[11px] text-[#574048]">بدون رنگ</span>
            </label>
          </div>
        </div>

        <!-- Question 3'''

content, c2 = re.subn(q2_old_regex, lambda m: q2_new, content, flags=re.DOTALL)
print(f"Updated Question 2: {c2} matches")

# 3. Update Left AI Analysis Panel
ai_old_regex = r'<!-- LEFT COLUMN \(Live AI Analysis Card - lg:col-span-5 sticky top-24\) -->.*?<!-- Action CTA inside card -->'

ai_new = '''<!-- LEFT COLUMN (Live AI Analysis Card - lg:col-span-5 sticky top-24) -->
      <div class="lg:col-span-5 sticky top-24">
        <div class="bg-[#fff8fa] p-6 rounded-2xl border border-[#debec8] shadow-sm space-y-5">
          
          <!-- Header & Score -->
          <div class="flex items-center justify-between gap-3 pb-3 border-b border-[#debec8]/40">
            <div class="flex items-center gap-2 text-[#b10e6b] text-sm font-bold">
              <span class="material-symbols-outlined text-[20px] animate-pulse">psychology</span>
              <span>آنالیز زنده هوش مصنوعی سوگند</span>
            </div>
            <span class="px-2.5 py-1 rounded-full bg-emerald-100 text-emerald-800 text-xs font-bold flex items-center gap-1">
              <span id="ai-match-rate">۹۶٪ تطابق قطعی</span>
              <span class="material-symbols-outlined text-[14px]">verified</span>
            </span>
          </div>

          <!-- Porosity Gauge Box -->
          <div class="bg-white rounded-xl p-4 border border-[#debec8]/40 space-y-2.5">
            <div class="flex items-center justify-between text-xs">
              <span class="text-[#574048] font-medium">وضعیت تخلخل کورتکس مو:</span>
              <span id="ai-porosity-label" class="text-rose-600 font-bold transition-all">تخلخل بسیار بالا (Extreme Porosity)</span>
            </div>
            <div class="w-full bg-slate-100 rounded-full h-2 overflow-hidden">
              <div id="ai-porosity-bar" class="bg-[#d23284] h-full rounded-full transition-all duration-500 ease-out" style="width: 92%;"></div>
            </div>
            <div class="grid grid-cols-2 gap-2 pt-1 text-[11px] text-[#574048]">
              <div class="flex items-center gap-1.5">
                <span class="w-2 h-2 rounded-full bg-[#d23284]"></span>
                <span id="ai-keratin-deficiency">کمبود کراتین: ۸۴٪</span>
              </div>
              <div class="flex items-center gap-1.5">
                <span class="w-2 h-2 rounded-full bg-teal-600"></span>
                <span id="ai-dehydration">دهیدراتگی کوتیکول: ۷۸٪</span>
              </div>
            </div>
          </div>

          <!-- Prescription Proposal Sub-box -->
          <div class="space-y-3">
            <span class="text-xs font-bold text-[#28161d] block">فرمولاسیون و تراپی پیشنهادی سالن:</span>
            
            <div class="bg-white rounded-xl p-4 border-2 border-[#d23284]/30 shadow-sm space-y-2 transition-all">
              <div class="flex items-center justify-between gap-2">
                <span id="ai-formula-title" class="text-sm font-extrabold text-[#b10e6b] leading-snug">نانوبوتاکس + اولاپلکس تراپی ترکیبی (فرمول VIP)</span>
                <span id="ai-formula-badge" class="text-[11px] font-bold px-2 py-0.5 rounded-full bg-[#ffe8ee] text-[#b10e6b] shrink-0">فرمول VIP</span>
              </div>
              <p id="ai-formula-desc" class="text-xs text-[#574048] leading-relaxed transition-all">
                ترمیم پیوندهای دیسولفیدی با اولاپلکس No.1 و No.2 همراه با نانوبوتاکس غنی از آمینواسیدهای خاویار جهت بستن فلسهای مو و رفع کشسانی.
              </p>
              
              <!-- Chemical note if applicable -->
              <div id="ai-chemical-note" class="text-[11px] text-[#b10e6b] font-medium bg-[#fff0f6] p-2 rounded-lg border border-[#f5c2da]">
                🎨 محافظت ویژه از تارهای دکلره‌شده در بالیاژ با سرم محافظ حرارتی
              </div>

              <!-- Metrics in 2 clean sub-boxes -->
              <div class="grid grid-cols-2 gap-3 pt-2">
                <div class="bg-[#fff8fa] p-2.5 rounded-lg border border-[#debec8]/40 text-center">
                  <span class="text-[11px] text-[#574048] block">احیا و تغذیه عمقی:</span>
                  <span id="ai-repair-rate" class="text-sm font-extrabold text-[#b10e6b]">۹۵٪ تضمینی</span>
                </div>
                <div class="bg-[#fff8fa] p-2.5 rounded-lg border border-[#debec8]/40 text-center">
                  <span class="text-[11px] text-[#574048] block">صافی و لختی مو:</span>
                  <span id="ai-straight-rate" class="text-sm font-extrabold text-[#28161d]">۶۰٪ نرم ابریشمی</span>
                </div>
              </div>

              <!-- Estimated Price Row -->
              <div class="flex items-center justify-between text-xs pt-2.5 border-t border-slate-100">
                <span class="text-[#574048] font-medium">تعرفه تخمینی سالن:</span>
                <span id="ai-estimated-price" class="text-sm font-extrabold text-[#d23284]">۲,۸۰۰,۰۰۰ تومان</span>
              </div>
            </div>
          </div>

          <!-- Action CTA inside card -->'''

content, c3 = re.subn(ai_old_regex, lambda m: ai_new, content, flags=re.DOTALL)
print(f"Updated Left AI panel: {c3} matches")

# 4. Update the CTA Button inside the card
cta_old_regex = r'<a href="booking\.html" class="btn btn-primary w-full h-11 rounded-xl text-sm font-semibold shadow-md">\s*<span>رزرو این فرمولاسیون اختصاصی</span>.*?</a>'

cta_new = '''<button type="button" id="btn-book-quiz-formula" class="btn btn-primary w-full h-11 rounded-xl text-sm font-semibold shadow-md flex items-center justify-center gap-2 cursor-pointer active:scale-98 transition-all">
              <span>رزرو این فرمولاسیون اختصاصی</span>
              <span class="material-symbols-outlined text-[18px]">calendar_month</span>
            </button>'''

content, c4 = re.subn(cta_old_regex, lambda m: cta_new, content, flags=re.DOTALL)
print(f"Updated CTA button: {c4} matches")

# 5. Add Toast & JavaScript engine before </body>
script_block = '''  <!-- Floating Toast Notification for Quiz Action -->
  <div id="quizToast" class="fixed bottom-6 left-6 z-50 transform transition-all duration-300 translate-y-20 opacity-0 pointer-events-none flex items-center gap-2 px-4 py-3 bg-slate-900 text-white rounded-2xl shadow-xl text-xs font-semibold backdrop-blur-md border border-slate-800">
    <span class="material-symbols-outlined text-emerald-400 text-[20px]" id="quizToastIcon">check_circle</span>
    <span id="quizToastMsg">فرمول اختصاصی شما ثبت شد؛ در حال انتقال به تقویم رزرو نوبت...</span>
  </div>

  <script>
    // Live Hair Quiz & AI Analyzer Engine
    document.addEventListener('DOMContentLoaded', () => {
      // Data sets for 4 damage levels
      const damageData = {
        'level-4': {
          porosityLabel: 'تخلخل بسیار بالا (Extreme Porosity)',
          porosityColor: 'text-rose-600',
          porosityBarWidth: '92%',
          keratin: 'کمبود کراتین: ۸۴٪',
          dehydration: 'دهیدراتگی کوتیکول: ۷۸٪',
          formulaTitle: 'نانوبوتاکس + اولاپلکس تراپی ترکیبی (فرمول VIP)',
          formulaBadge: 'فرمول VIP',
          formulaDesc: 'ترمیم پیوندهای دیسولفیدی با اولاپلکس No.1 و No.2 همراه با نانوبوتاکس غنی از آمینواسیدهای خاویار جهت بستن فلسهای مو و رفع کشسانی.',
          repairRate: '۹۵٪ تضمینی',
          straightRate: '۶۰٪ نرم ابریشمی',
          priceFormatted: '۲,۸۰۰,۰۰۰ تومان',
          priceRaw: 2800000,
          matchRate: '۹۶٪ تطابق قطعی'
        },
        'level-3': {
          porosityLabel: 'تخلخل بالا (High Porosity)',
          porosityColor: 'text-amber-600',
          porosityBarWidth: '74%',
          keratin: 'کمبود کراتین: ۶۸٪',
          dehydration: 'دهیدراتگی کوتیکول: ۷۲٪',
          formulaTitle: 'نانوکراتین ابریشمی برزیلی + هیدروتراپی عمیق',
          formulaBadge: 'پرفروش‌ترین',
          formulaDesc: 'تزریق کراتین هیدرولیزشده گیاهی بدون قرنطینه همراه با آبرسانی التراسونیک جهت حذف کامل وز و پف مو با ماندگاری ۱ ساله.',
          repairRate: '۹۰٪ تضمینی',
          straightRate: '۹۵٪ شیشهای',
          priceFormatted: '۳,۴۰۰,۰۰۰ تومان',
          priceRaw: 3400000,
          matchRate: '۹۸٪ تطابق قطعی'
        },
        'level-2': {
          porosityLabel: 'تخلخل متوسط (Medium Porosity)',
          porosityColor: 'text-teal-600',
          porosityBarWidth: '52%',
          keratin: 'کمبود کراتین: ۴۵٪',
          dehydration: 'دهیدراتگی کوتیکول: ۵۸٪',
          formulaTitle: 'پروتئینتراپی سرد + کلاژنتراپی و موخورهگیری روسی',
          formulaBadge: 'سبک و طبیعی',
          formulaDesc: 'احیای زنجیرههای کورتکس آسیبدیده از حرارت اتو و سشوار به همراه سیلینگ نوک ساقه مو بدون تغییر حجم طبیعی.',
          repairRate: '۹۲٪ تضمینی',
          straightRate: '۷۵٪ طبیعی',
          priceFormatted: '۲,۱۵۰,۰۰۰ تومان',
          priceRaw: 2150000,
          matchRate: '۹۴٪ تطابق قطعی'
        },
        'level-1': {
          porosityLabel: 'تخلخل نرمال (Low/Normal Porosity)',
          porosityColor: 'text-emerald-600',
          porosityBarWidth: '28%',
          keratin: 'کمبود کراتین: ۲۰٪',
          dehydration: 'دهیدراتگی کوتیکول: ۲۵٪',
          formulaTitle: 'فیلرتراپی ابریشم و خاویارتراپی بلک گلد (Glass Hair)',
          formulaBadge: 'شاین لوکس',
          formulaDesc: 'ایجاد لایه محافظ کریستالی روی کوتیکول مو جهت انعکاس آینهای نور و لطافت ابریشمی بدون سنگینی.',
          repairRate: '۱۰۰٪ ویتامینه',
          straightRate: '۱۰۰٪ شاین آینهای',
          priceFormatted: '۱,۹۵۰,۰۰۰ تومان',
          priceRaw: 1950000,
          matchRate: '۹۹٪ تطابق قطعی'
        }
      };

      const chemicalNotes = {
        'bleached': '⚡ همراه با پلکس‌تراپی و باندبیلدر No.1 قبل از موادگذاری اصلی',
        'balayage': '🎨 محافظت ویژه از تارهای دکلره‌شده در بالیاژ با سرم محافظ حرارتی',
        'henna-dark': '🌿 همراه با تست پیگمنت‌زدایی ملایم قبل از اتوکشی',
        'natural': '✨ جذب حداکثری آمینواسیدها روی تارهای دست‌نخورده طبیعی'
      };

      let selectedLevel = 'level-4';
      let selectedChemical = 'balayage';

      // DOM Elements
      const damageCards = document.querySelectorAll('.damage-card');
      const chemicalCards = document.querySelectorAll('.chemical-card');

      const elPorosityLabel = document.getElementById('ai-porosity-label');
      const elPorosityBar = document.getElementById('ai-porosity-bar');
      const elKeratin = document.getElementById('ai-keratin-deficiency');
      const elDehydration = document.getElementById('ai-dehydration');
      const elFormulaTitle = document.getElementById('ai-formula-title');
      const elFormulaBadge = document.getElementById('ai-formula-badge');
      const elFormulaDesc = document.getElementById('ai-formula-desc');
      const elChemicalNote = document.getElementById('ai-chemical-note');
      const elRepairRate = document.getElementById('ai-repair-rate');
      const elStraightRate = document.getElementById('ai-straight-rate');
      const elEstimatedPrice = document.getElementById('ai-estimated-price');
      const elMatchRate = document.getElementById('ai-match-rate');
      const btnBook = document.getElementById('btn-book-quiz-formula');

      // Toast notification helper
      let toastTimeout = null;
      function showToast(msg) {
        const toast = document.getElementById('quizToast');
        const msgEl = document.getElementById('quizToastMsg');
        if (!toast || !msgEl) return;
        if (toastTimeout) clearTimeout(toastTimeout);
        msgEl.textContent = msg;
        toast.classList.remove('translate-y-20', 'opacity-0', 'pointer-events-none');
        toast.classList.add('translate-y-0', 'opacity-100');
        toastTimeout = setTimeout(() => {
          toast.classList.remove('translate-y-0', 'opacity-100');
          toast.classList.add('translate-y-20', 'opacity-0', 'pointer-events-none');
        }, 3000);
      }

      // Update AI Panel View
      function updateAIPanel() {
        const data = damageData[selectedLevel] || damageData['level-4'];

        if (elPorosityLabel) {
          elPorosityLabel.textContent = data.porosityLabel;
          elPorosityLabel.className = `${data.porosityColor} font-bold transition-all`;
        }
        if (elPorosityBar) {
          elPorosityBar.style.width = data.porosityBarWidth;
        }
        if (elKeratin) elKeratin.textContent = data.keratin;
        if (elDehydration) elDehydration.textContent = data.dehydration;

        if (elFormulaTitle) elFormulaTitle.textContent = data.formulaTitle;
        if (elFormulaBadge) elFormulaBadge.textContent = data.formulaBadge;
        if (elFormulaDesc) elFormulaDesc.textContent = data.formulaDesc;

        if (elChemicalNote) {
          const noteText = chemicalNotes[selectedChemical];
          if (noteText) {
            elChemicalNote.textContent = noteText;
            elChemicalNote.classList.remove('hidden');
          } else {
            elChemicalNote.classList.add('hidden');
          }
        }

        if (elRepairRate) elRepairRate.textContent = data.repairRate;
        if (elStraightRate) elStraightRate.textContent = data.straightRate;
        if (elEstimatedPrice) elEstimatedPrice.textContent = data.priceFormatted;
        if (elMatchRate) elMatchRate.textContent = data.matchRate;
      }

      // Step 1: Damage Cards Click Listeners
      damageCards.forEach(card => {
        card.addEventListener('click', (e) => {
          const level = card.dataset.damageLevel;
          if (!level) return;
          selectedLevel = level;

          damageCards.forEach(c => {
            const isTarget = (c === card);
            const radio = c.querySelector('.radio-indicator');
            const input = c.querySelector('input[type="radio"]');
            if (isTarget) {
              c.className = 'damage-card cursor-pointer rounded-xl p-5 border-2 border-[#d23284] bg-[#fff5f8] shadow-sm hover:shadow-md transition-all flex flex-col justify-between gap-4 relative group';
              if (radio) {
                radio.className = 'radio-indicator w-5 h-5 rounded-full bg-[#d23284] text-white ring-4 ring-[#ffd6e8] flex items-center justify-center text-xs transition-all';
              }
              if (input) input.checked = true;
            } else {
              c.className = 'damage-card cursor-pointer rounded-xl p-5 border border-slate-200 bg-white hover:border-[#debec8] hover:bg-[#fff5f8]/30 transition-all flex flex-col justify-between gap-4 relative group';
              if (radio) {
                radio.className = 'radio-indicator w-5 h-5 rounded-full border-2 border-slate-300 flex items-center justify-center text-transparent transition-all';
              }
              if (input) input.checked = false;
            }
          });

          updateAIPanel();
        });
      });

      // Step 2: Chemical Cards Click Listeners
      chemicalCards.forEach(card => {
        card.addEventListener('click', (e) => {
          const chem = card.dataset.chemicalHistory;
          if (!chem) return;
          selectedChemical = chem;

          chemicalCards.forEach(c => {
            const isTarget = (c === card);
            const title = c.querySelector('.card-title');
            const icon = c.querySelector('.material-symbols-outlined');
            const input = c.querySelector('input[type="radio"]');

            if (isTarget) {
              c.className = 'chemical-card cursor-pointer rounded-xl p-3 text-center border-2 border-[#d23284] bg-[#fff5f8] text-[#d23284] font-bold shadow-xs transition-all flex flex-col items-center gap-2';
              if (title) title.className = 'text-xs font-bold text-[#d23284] card-title';
              if (icon) icon.className = 'material-symbols-outlined text-[#d23284] text-[24px]';
              if (input) input.checked = true;
            } else {
              c.className = 'chemical-card cursor-pointer rounded-xl p-3 text-center border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-[#ffe8ee]/20 transition-all flex flex-col items-center gap-2';
              if (title) title.className = 'text-xs font-bold text-slate-700 card-title';
              if (icon) icon.className = 'material-symbols-outlined text-[#795649] text-[24px]';
              if (input) input.checked = false;
            }
          });

          updateAIPanel();
        });
      });

      // Step 4: Book Formula CTA Click
      if (btnBook) {
        btnBook.addEventListener('click', () => {
          const data = damageData[selectedLevel] || damageData['level-4'];
          const packagePayload = {
            formulaTitle: data.formulaTitle,
            damageLevel: selectedLevel,
            chemicalHistory: selectedChemical,
            priceFormatted: data.priceFormatted,
            priceRaw: data.priceRaw,
            depositFormatted: '۴۰۰,۰۰۰ تومان',
            depositRaw: 400000,
            specialNote: chemicalNotes[selectedChemical] || ''
          };

          try {
            localStorage.setItem('selectedQuizFormula', JSON.stringify(packagePayload));
          } catch (e) {
            console.warn('LocalStorage error:', e);
          }

          showToast('فرمول اختصاصی شما ثبت شد؛ در حال انتقال به تقویم رزرو نوبت...');
          setTimeout(() => {
            window.location.href = 'booking.html';
          }, 800);
        });
      }

      // Initial execution
      updateAIPanel();
    });
  </script>
</body>
</html>'''

if '</body>' in content:
    idx = content.rfind('</body>')
    content = content[:idx] + script_block
    print("Injected script block before </body>")

with open('frontend/hair-quiz.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: hair-quiz.html updated!")
