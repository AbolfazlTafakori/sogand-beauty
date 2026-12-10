import re

with open('frontend/academy-player.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Upgrade Tab 3 Dropzones with Apple-Grade Interactive Design
old_tab3_pattern = r'<!-- TAB CONTENT 3: PRACTICAL MODEL ASSIGNMENT UPLOADER.*?<!-- Left Sidebar \(4 Cols in RTL\): Curriculum & Chapters -->'

new_tab3_html = '''<!-- TAB CONTENT 3: PRACTICAL MODEL ASSIGNMENT UPLOADER (Hidden by Default) -->
          <div class="hidden space-y-6" id="tab-content-assignment">
            
            <!-- Explanatory Banner -->
            <div class="p-4 rounded-xl bg-amber-50/80 border border-amber-200 flex items-start gap-3">
              <span class="material-symbols-outlined text-amber-600 text-[22px] shrink-0 mt-0.5">verified_user</span>
              <div class="text-xs text-amber-900 leading-relaxed">
                <h4 class="font-bold mb-1">الزام تایید تکلیف عملی جهت شرکت در آزمون نهایی QAL</h4>
                <p>ارسال تصاویر باکیفیت قبل و بعد مدل زنده و ثبت مقادیر مصرفی، توسط سرکار خانم سوگند احمدی بررسی و نمره‌گذاری می‌شود.</p>
              </div>
            </div>

            <!-- Previous Assignment Status Badge -->
            <div id="assignmentStatusBox" class="p-3.5 rounded-xl bg-emerald-50 border border-emerald-200 flex items-center justify-between text-xs text-emerald-800 transition-all">
              <div class="flex items-center gap-2">
                <span class="material-symbols-outlined text-emerald-600 text-[18px]">check_circle</span>
                <span class="font-bold">وضعیت تمرین جلسه ۳: تایید شده توسط استاد سوگند (نمره عملی: ۹۵ از ۱۰۰)</span>
              </div>
              <span class="bg-emerald-100 text-emerald-800 text-[10px] font-bold px-2.5 py-0.5 rounded-full">عالی</span>
            </div>

            <!-- Upload Form -->
            <form id="assignmentForm" class="space-y-5 text-xs" novalidate>
              
              <!-- Two Refined Interactive Dropzones (Apple-grade) -->
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                
                <!-- Dropzone 1: Before Photo -->
                <div class="space-y-1.5 text-right">
                  <label class="block font-bold text-slate-700">۱. عکس قبل از کار (موی آسیب‌دیده مدل) *</label>
                  
                  <div class="upload-dropzone relative p-6 rounded-2xl border-2 border-dashed border-[#debec8] bg-[#fffafb] hover:bg-[#fff0f6] hover:border-[#d23284] text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[180px] group" id="assign-dropzone-before">
                    <input type="file" accept="image/*" class="hidden" id="assign-input-before" />
                    
                    <!-- Empty State -->
                    <div class="empty-state flex flex-col items-center justify-center space-y-2 pointer-events-none">
                      <div class="w-13 h-13 rounded-2xl bg-gradient-to-br from-pink-50 to-[#ffd9e4]/50 text-[#d23284] flex items-center justify-center shadow-xs ring-4 ring-[#d23284]/15 group-hover:scale-110 group-hover:ring-[#d23284]/30 transition-all duration-200">
                        <span class="material-symbols-outlined text-[26px]">add_photo_alternate</span>
                      </div>
                      <span class="text-xs font-bold text-slate-800 block group-hover:text-[#d23284] transition-colors">انتخاب تصویر قبل از احیا</span>
                      <span class="text-[11px] text-slate-400">فرمت‌های JPG، PNG (حداکثر ۵MB)</span>
                      <span class="px-2 py-0.5 rounded-full bg-slate-100 text-slate-600 text-[10px] font-medium">موی خام بدون اتوکشی</span>
                    </div>

                    <!-- Preview State -->
                    <div class="preview-state hidden w-full flex flex-col items-center justify-center space-y-2">
                      <div class="relative w-24 h-24 rounded-xl overflow-hidden border-2 border-emerald-400 shadow-md bg-white flex items-center justify-center shrink-0">
                        <img src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64'%3E%3C/svg%3E" alt="تصویر قبل از کار" class="preview-img w-full h-full object-cover" id="assign-preview-before" />
                      </div>
                      <div class="text-xs font-bold text-emerald-700 flex items-center justify-center gap-1">
                        <span class="material-symbols-outlined text-[16px]">check_circle</span>
                        <span>تصویر قبل ثبت شد</span>
                      </div>
                      <p class="file-name text-[11px] text-slate-600 font-mono truncate max-w-[150px] dir-ltr text-center" id="assign-filename-before"></p>
                      <button type="button" class="remove-assign-btn text-[11px] font-bold text-rose-600 hover:text-rose-800 hover:underline pt-1 cursor-pointer flex items-center gap-1" data-target="before">
                        <span class="material-symbols-outlined text-[14px]">delete</span>
                        <span>حذف / تغییر تصویر</span>
                      </button>
                    </div>
                  </div>
                </div>

                <!-- Dropzone 2: After Photo -->
                <div class="space-y-1.5 text-right">
                  <label class="block font-bold text-slate-700">۲. عکس بعد از اتوکشی و شستشو (شاین شیشه‌ای) *</label>
                  
                  <div class="upload-dropzone relative p-6 rounded-2xl border-2 border-dashed border-[#debec8] bg-[#fffafb] hover:bg-[#fff0f6] hover:border-[#d23284] text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[180px] group" id="assign-dropzone-after">
                    <input type="file" accept="image/*" class="hidden" id="assign-input-after" />
                    
                    <!-- Empty State -->
                    <div class="empty-state flex flex-col items-center justify-center space-y-2 pointer-events-none">
                      <div class="w-13 h-13 rounded-2xl bg-gradient-to-br from-pink-50 to-[#ffd9e4]/50 text-[#d23284] flex items-center justify-center shadow-xs ring-4 ring-[#d23284]/15 group-hover:scale-110 group-hover:ring-[#d23284]/30 transition-all duration-200">
                        <span class="material-symbols-outlined text-[26px]">auto_fix_high</span>
                      </div>
                      <span class="text-xs font-bold text-slate-800 block group-hover:text-[#d23284] transition-colors">انتخاب تصویر نتیجه کار</span>
                      <span class="text-[11px] text-slate-400">عکاسی با نور طبیعی یا رینگ‌لایت</span>
                      <span class="px-2 py-0.5 rounded-full bg-pink-50 text-[#d23284] text-[10px] font-semibold">شاین نهایی بعد از آبکشی</span>
                    </div>

                    <!-- Preview State -->
                    <div class="preview-state hidden w-full flex flex-col items-center justify-center space-y-2">
                      <div class="relative w-24 h-24 rounded-xl overflow-hidden border-2 border-emerald-400 shadow-md bg-white flex items-center justify-center shrink-0">
                        <img src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64'%3E%3C/svg%3E" alt="تصویر بعد از کار" class="preview-img w-full h-full object-cover" id="assign-preview-after" />
                      </div>
                      <div class="text-xs font-bold text-emerald-700 flex items-center justify-center gap-1">
                        <span class="material-symbols-outlined text-[16px]">check_circle</span>
                        <span>تصویر نتیجه ثبت شد</span>
                      </div>
                      <p class="file-name text-[11px] text-slate-600 font-mono truncate max-w-[150px] dir-ltr text-center" id="assign-filename-after"></p>
                      <button type="button" class="remove-assign-btn text-[11px] font-bold text-rose-600 hover:text-rose-800 hover:underline pt-1 cursor-pointer flex items-center gap-1" data-target="after">
                        <span class="material-symbols-outlined text-[14px]">delete</span>
                        <span>حذف / تغییر تصویر</span>
                      </button>
                    </div>
                  </div>
                </div>

              </div>

              <!-- Technical Formula Inputs -->
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div class="space-y-1.5">
                  <label for="assignmentFormulaInput" class="block font-bold text-slate-700">ترکیب و گرم مواد مصرفی هنرجو *</label>
                  <input type="text" id="assignmentFormulaInput" value="۶۰ گرم نانوپروتئین + ۱۰ گرم پلکس شماره ۱" required placeholder="مثلاً: ۵۰ گرم کراتین فلوراکتیو + ۱۰ گرم بوتاکس" class="w-full h-11 px-3.5 rounded-xl border border-slate-200 text-xs bg-slate-50 text-slate-900 focus:bg-white focus:ring-2 focus:ring-[#d23284]/20 focus:border-[#d23284] focus:outline-none transition-all" />
                </div>
                <div class="space-y-1.5">
                  <label for="assignmentTempInput" class="block font-bold text-slate-700">دمای اتوکشی و تعداد کشش *</label>
                  <input type="text" id="assignmentTempInput" value="۲۰۰ درجه سانتی‌گراد - ۱۲ بار کشش" required placeholder="مثلاً: ۱۹۰ درجه - ۸ بار کشش" class="w-full h-11 px-3.5 rounded-xl border border-slate-200 text-xs bg-slate-50 text-slate-900 focus:bg-white focus:ring-2 focus:ring-[#d23284]/20 focus:border-[#d23284] focus:outline-none transition-all" />
                </div>
              </div>

              <!-- Submit Button -->
              <div class="flex items-center justify-end pt-2">
                <button type="submit" id="submitAssignmentBtn" class="btn btn-primary h-11 px-6 rounded-xl font-bold shadow-xs flex items-center gap-2 cursor-pointer transition-all hover:bg-[#b0246b]">
                  <span class="material-symbols-outlined text-[18px]">publish</span>
                  <span>ارسال تمرین عملی جهت داوری استاد سوگند</span>
                </button>
              </div>

            </form>

          </div>

        </div>

      </div>

      <!-- Left Sidebar (4 Cols in RTL): Curriculum & Chapters -->'''

html, count_tab3 = re.subn(old_tab3_pattern, new_tab3_html, html, count=1, flags=re.DOTALL)
print(f"Replaced Tab 3: {count_tab3}")

# 2. Upgrade Video Controls Bar and Keyboard Support
# Replace script with fully-wired LMS Engine
old_script_pattern = r'<script>\s*(?:const DUMMY_SVG =|// 1\. LESSON DATASET).*?</script>'

new_script_html = r'''<script>
    const DUMMY_SVG = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64'%3E%3C/svg%3E";

    // 1. LESSON DATASET (5 Lessons)
    const lessonsData = {
      1: {
        id: 1,
        title: "جلسه ۱: آناتومی کوتیکول، کورتکس و پیوندهای دیسولفیدی مو",
        shortTitle: "جلسه ۱: آناتومی کوتیکول و کورتکس مو",
        duration: "۱۸:۴۰",
        durationSec: 1120,
        progress: "۲۰٪",
        progressWidth: "20%",
        pdfName: "Sogand-Lesson1-Cuticle-Anatomy.pdf",
        pdfSize: "۲.۱ مگابایت",
        notes: [
          "۱. شناخت ساختار سه لایه مو: مدولا، کورتکس و کوتیکول و تفاوت منافذ در موهای متخلخل.",
          "۲. پیوندهای دی‌سولفیدی قوی‌ترین پیوندهای عرضی کورتکس هستند که شکل ساختاری مو را تعیین می‌کنند.",
          "۳. بررسی تست تریکولوژی PH اسیدی و باز شدن فلس‌های مو در شوینده‌های قلیایی."
        ]
      },
      2: {
        id: 2,
        title: "جلسه ۲: شناخت درجات آسیب دکلره و تست کشسانی خیس",
        shortTitle: "جلسه ۲: شناخت درجات آسیب دکلره",
        duration: "۲۲:۱۵",
        durationSec: 1335,
        progress: "۳۵٪",
        progressWidth: "35%",
        pdfName: "Sogand-Lesson2-Bleach-Damage-Scale.pdf",
        pdfSize: "۲.۸ مگابایت",
        notes: [
          "۱. درجات کشسانی الاستیسیته مو از گرید ۱ (سالم) تا گرید ۵ (موی آدامسی در آستانه قطع شدن).",
          "۲. انجام تست وت‌استرچ (Wet Stretch Test) بر روی ۱۰ تار مو در بخش پشت سر.",
          "۳. منع اتوکشی مستقیم در موهای گرید ۵ بدون پیش‌تراپی پروتئینی با نانوذرات."
        ]
      },
      3: {
        id: 3,
        title: "جلسه ۳: شیمی فرمولاسیون اسیدی و خنثی‌سازی قلیا",
        shortTitle: "جلسه ۳: فرمولاسیون اسیدی و خنثی‌سازی",
        duration: "۳۰:۰۰",
        durationSec: 1800,
        progress: "۴۰٪",
        progressWidth: "40%",
        pdfName: "Sogand-Lesson3-Acid-Neutralization.pdf",
        pdfSize: "۳.۲ مگابایت",
        notes: [
          "۱. کالیبراسیون اسیدیته متریال کراتین در محدوده PH بین ۲.۰ تا ۳.۲ برای همپوشانی فلس‌ها.",
          "۲. متد نوتالیزاسیون با آمینواسیدهای زنجیره‌ای جهت جلوگیری از پس‌زدن مواد در موهای به شدت دکلره.",
          "۳. نحوه اندازه‌گیری و تراز دقیق مواد میلی‌گرمی بر اساس حجم و ضخامت تار مو."
        ]
      },
      4: {
        id: 4,
        title: "جلسه ۴: تکنیک تزریق نانوذرات پروتئین و کالیبراسیون حرارتی اتوکشی",
        shortTitle: "جلسه ۴: تزریق نانوذرات و اتوکشی (جلسه جاری)",
        duration: "۲۴:۲۰",
        durationSec: 1460,
        progress: "۴۸٪",
        progressWidth: "48%",
        pdfName: "Sogand-Lesson4-Nano-Injection-Heat.pdf",
        pdfSize: "۲.۴ مگابایت",
        notes: [
          "۱. دمای اتوکشی برای موهای دکلره شده آسیب‌دیده هرگز نباید از ۱۹۰ درجه سانتی‌گراد تجاوز کند.",
          "۲. قبل از اتوکشی حتماً اطمینان حاصل کنید موها تا ۸۵٪ با باد سشوار خشک شده باشند (رطوبت اضافی باعث پخته شدن تار مو می‌شود).",
          "۳. ضخامت لایه‌های جدا شده برای اتوکشی نباید بیشتر از ۰.۵ سانتی‌متر باشد تا حرارت به صورت یکدست به تمام تارها برسد."
        ]
      },
      5: {
        id: 5,
        title: "جلسه ۵: سیلینگ نهایی کوتیکول، شستشو و تثبیت شاین شیشه‌ای",
        shortTitle: "جلسه ۵: سیلینگ نهایی و شستشو",
        duration: "۲۵:۱۰",
        durationSec: 1510,
        progress: "۶۵٪",
        progressWidth: "65%",
        pdfName: "Sogand-Lesson5-Cuticle-Sealing-Shine.pdf",
        pdfSize: "۳.۰ مگابایت",
        notes: [
          "۱. آبکشی با آب خنک تا ولرم بدون استفاده از شامپو قلیایی در مرحله پایانی سالن.",
          "۲. اعمال ماسک تثبیت‌کننده با PH ۴.۵ به مدت ۱۰ دقیقه جهت قفل شدن شاین آینه‌ای روی کوتیکول.",
          "۳. آموزش پروتکل هوم‌کر کلاینت برای تداوم ماندگاری ۱۲ ماهه احیا."
        ]
      }
    };

    let currentLessonId = 4;
    let isPlaying = false;
    let playInterval = null;
    let currentSeconds = 252; // 04:12 initial
    let playbackSpeed = 1.0;
    const speeds = [1.0, 1.25, 1.5, 2.0];
    let isMuted = false;

    // Toast Utility
    let toastTimer = null;
    function showToast(message, isSuccess = true) {
      const toast = document.getElementById('toastNotification');
      const msgEl = document.getElementById('toastMessage');
      const icon = document.getElementById('toastIcon');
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

    // Number to Persian String Helper
    function toPersianDigits(n) {
      const p = ['۰','۱','۲','۳','۴','۵','۶','۷','۸','۹'];
      return String(n).replace(/\d/g, d => p[d]);
    }

    function formatTime(sec) {
      const m = Math.floor(sec / 60);
      const s = Math.floor(sec % 60);
      const mm = (m < 10 ? '0' : '') + m;
      const ss = (s < 10 ? '0' : '') + s;
      return toPersianDigits(mm) + ':' + toPersianDigits(ss);
    }

    // 2. LESSON SWITCHING
    function selectLesson(lessonId) {
      if (!lessonsData[lessonId]) return;
      currentLessonId = lessonId;
      const lesson = lessonsData[lessonId];

      // Update H1 title
      const titleEl = document.getElementById('mainLessonTitle');
      if (titleEl) titleEl.textContent = lesson.title;

      // Update Progress
      const progText = document.getElementById('courseProgressText');
      const progBar = document.getElementById('courseProgressBar');
      if (progText) progText.textContent = lesson.progress;
      if (progBar) progBar.style.width = lesson.progressWidth;

      // Update Sidebar Active Highlights
      for (let i = 1; i <= 5; i++) {
        const item = document.getElementById('lessonItem-' + i);
        if (item) {
          if (i === lessonId) {
            item.className = 'lesson-item flex items-center justify-between p-2.5 rounded-xl bg-[#fff0f6] text-[#d23284] font-bold border-r-4 border-[#d23284] cursor-pointer transition-all shadow-xs';
            const icon = item.querySelector('.material-symbols-outlined');
            if (icon) {
              icon.textContent = 'play_circle';
              icon.className = 'material-symbols-outlined text-[#d23284] text-[16px]';
            }
          } else {
            item.className = 'lesson-item flex items-center justify-between p-2.5 rounded-xl bg-slate-50/60 hover:bg-pink-50/50 cursor-pointer transition-all border border-transparent';
            const icon = item.querySelector('.material-symbols-outlined');
            if (icon) {
              if (i < lessonId) {
                icon.textContent = 'check_circle';
                icon.className = 'material-symbols-outlined text-emerald-500 text-[16px]';
              } else {
                icon.textContent = 'lock';
                icon.className = 'material-symbols-outlined text-slate-400 text-[16px]';
              }
            }
          }
        }
      }

      // Update Tab 1 Notes & PDF Info
      const notesTitle = document.getElementById('lessonNotesTitle');
      if (notesTitle) {
        notesTitle.innerHTML = `<span class="material-symbols-outlined text-[18px] text-[#d23284]">menu_book</span><span>نکات کلیدی و پروتکل اجرایی جلسه ${toPersianDigits(lessonId)}:</span>`;
      }
      const notesList = document.getElementById('lessonNotesList');
      if (notesList) {
        notesList.innerHTML = lesson.notes.map(n => `<p>${n}</p>`).join('');
      }

      // Reset Player Timer & state
      currentSeconds = 0;
      updatePlayerUI();

      // Update Prev / Next Buttons
      const prevBtn = document.getElementById('prevLessonBtn');
      const nextBtn = document.getElementById('nextLessonBtn');
      const nextText = document.getElementById('nextLessonBtnText');
      const nextIcon = document.getElementById('nextLessonBtnIcon');

      if (prevBtn) {
        if (lessonId === 1) {
          prevBtn.disabled = true;
          prevBtn.classList.add('opacity-40', 'cursor-not-allowed');
          prevBtn.classList.remove('hover:bg-slate-50', 'cursor-pointer');
        } else {
          prevBtn.disabled = false;
          prevBtn.classList.remove('opacity-40', 'cursor-not-allowed');
          prevBtn.classList.add('hover:bg-slate-50', 'cursor-pointer');
        }
      }

      if (nextBtn && nextText && nextIcon) {
        if (lessonId === 5) {
          nextText.textContent = 'شرکت در آزمون مدرک';
          nextIcon.textContent = 'workspace_premium';
        } else {
          nextText.textContent = 'جلسه بعدی';
          nextIcon.textContent = 'arrow_back';
        }
      }

      showToast(`جلسه ${toPersianDigits(lessonId)} بارگذاری شد.`);
    }

    function goToPrevLesson() {
      if (currentLessonId > 1) {
        selectLesson(currentLessonId - 1);
      }
    }

    function goToNextLesson() {
      if (currentLessonId < 5) {
        selectLesson(currentLessonId + 1);
      } else {
        window.location.href = 'academy-exam.html';
      }
    }

    // 3. SPOTPLAYER VIDEO CONTROLS
    function togglePlayPause() {
      isPlaying = !isPlaying;
      const centerBtn = document.getElementById('centerPlayBtn');
      const centerIcon = document.getElementById('centerPlayIcon');
      const controlIcon = document.getElementById('controlPlayIcon');
      const badge = document.getElementById('playingBadge');

      if (isPlaying) {
        if (centerIcon) centerIcon.textContent = 'pause';
        if (controlIcon) controlIcon.textContent = 'pause';
        if (centerBtn) centerBtn.classList.add('opacity-0', 'scale-90', 'pointer-events-none');
        if (badge) badge.classList.remove('hidden');

        playInterval = setInterval(() => {
          const maxSec = lessonsData[currentLessonId].durationSec;
          if (currentSeconds < maxSec) {
            currentSeconds += 1;
            updatePlayerUI();
          } else {
            togglePlayPause();
          }
        }, 1000 / playbackSpeed);
      } else {
        if (playInterval) clearInterval(playInterval);
        if (centerIcon) centerIcon.textContent = 'play_arrow';
        if (controlIcon) controlIcon.textContent = 'play_arrow';
        if (centerBtn) centerBtn.classList.remove('opacity-0', 'scale-90', 'pointer-events-none');
        if (badge) badge.classList.add('hidden');
      }
    }

    function updatePlayerUI() {
      const maxSec = lessonsData[currentLessonId].durationSec;
      const pct = Math.min(100, Math.max(0, (currentSeconds / maxSec) * 100));
      
      const bar = document.getElementById('videoProgressBar');
      if (bar) bar.style.width = pct + '%';

      const timerEl = document.getElementById('videoTimerText');
      if (timerEl) {
        timerEl.textContent = `${formatTime(currentSeconds)} / ${lessonsData[currentLessonId].duration}`;
      }

      const noteTime = document.getElementById('currentNoteTimestamp');
      if (noteTime) {
        noteTime.textContent = `ثبت در زمان: ${formatTime(currentSeconds)}`;
      }
    }

    function seekVideo(event) {
      const container = document.getElementById('videoTimelineContainer');
      if (!container) return;
      const rect = container.getBoundingClientRect();
      const clickX = event.clientX - rect.left;
      const ratio = Math.max(0, Math.min(1, clickX / rect.width));
      const maxSec = lessonsData[currentLessonId].durationSec;
      currentSeconds = Math.floor(ratio * maxSec);
      updatePlayerUI();
      showToast(`پرش به زمان ${formatTime(currentSeconds)}`);
    }

    function cyclePlaybackSpeed() {
      let idx = speeds.indexOf(playbackSpeed);
      idx = (idx + 1) % speeds.length;
      playbackSpeed = speeds[idx];
      const btn = document.getElementById('playbackSpeedBtn');
      if (btn) btn.textContent = playbackSpeed + 'x';
      
      if (isPlaying) {
        clearInterval(playInterval);
        playInterval = setInterval(() => {
          const maxSec = lessonsData[currentLessonId].durationSec;
          if (currentSeconds < maxSec) {
            currentSeconds += 1;
            updatePlayerUI();
          } else {
            togglePlayPause();
          }
        }, 1000 / playbackSpeed);
      }
      showToast(`سرعت پخش به ${playbackSpeed}x تغییر کرد.`);
    }

    function toggleMute() {
      isMuted = !isMuted;
      const icon = document.getElementById('volumeIcon');
      if (icon) {
        icon.textContent = isMuted ? 'volume_off' : 'volume_up';
      }
      showToast(isMuted ? 'صدا قطع شد' : 'صدا فعال شد');
    }

    function toggleFullscreen() {
      const el = document.getElementById('videoContainer');
      if (!el) return;
      if (!document.fullscreenElement) {
        el.requestFullscreen().catch(() => {});
      } else {
        document.exitFullscreen().catch(() => {});
      }
    }

    // Keyboard Shortcuts for SpotPlayer
    document.addEventListener('keydown', (e) => {
      // Don't trigger if user is typing in input or textarea
      if (['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target.tagName)) return;

      if (e.code === 'Space') {
        e.preventDefault();
        togglePlayPause();
      } else if (e.code === 'ArrowRight') {
        e.preventDefault();
        const maxSec = lessonsData[currentLessonId].durationSec;
        currentSeconds = Math.min(maxSec, currentSeconds + 10);
        updatePlayerUI();
        showToast(`+۱۰ ثانیه (${formatTime(currentSeconds)})`);
      } else if (e.code === 'ArrowLeft') {
        e.preventDefault();
        currentSeconds = Math.max(0, currentSeconds - 10);
        updatePlayerUI();
        showToast(`-۱۰ ثانیه (${formatTime(currentSeconds)})`);
      } else if (e.key === 'm' || e.key === 'M') {
        toggleMute();
      } else if (e.key === 'f' || e.key === 'F') {
        toggleFullscreen();
      }
    });

    // 4. ACCORDIONS
    function toggleAccordion(chId) {
      const content = document.getElementById(chId + '-content');
      const icon = document.getElementById(chId + '-icon');
      if (!content || !icon) return;
      if (content.classList.contains('hidden')) {
        content.classList.remove('hidden');
        content.classList.add('flex');
        icon.classList.remove('rotate-180');
      } else {
        content.classList.add('hidden');
        content.classList.remove('flex');
        icon.classList.add('rotate-180');
      }
    }

    // 5. TABS LOGIC
    function switchCourseTab(tabKey) {
      const tabs = ['notes', 'qa', 'assignment'];
      const activeClasses = ['active', 'bg-[#d23284]', 'text-white', 'hover:bg-[#b0246b]', 'shadow-xs', 'font-semibold'];
      const inactiveClasses = ['bg-white', 'border', 'border-slate-200', 'text-slate-700', 'hover:bg-[#fff5f8]', 'hover:border-[#d23284]', 'hover:text-[#d23284]', 'font-medium'];

      tabs.forEach(key => {
        const btn = document.getElementById('tab-btn-' + key);
        const content = document.getElementById('tab-content-' + key);
        if (btn) {
          if (key === tabKey) {
            btn.classList.remove(...inactiveClasses);
            btn.classList.add(...activeClasses);
          } else {
            btn.classList.remove(...activeClasses);
            btn.classList.add(...inactiveClasses);
          }
        }
        if (content) {
          if (key === tabKey) {
            content.classList.remove('hidden');
          } else {
            content.classList.add('hidden');
          }
        }
      });
    }

    // 6. TAB 1: NOTES & PDF DOWNLOAD SIMULATION
    function downloadLessonPDF() {
      const cur = lessonsData[currentLessonId];
      const filename = cur.pdfName || `Sogand-Lesson-${currentLessonId}.pdf`;
      
      // Create blob and trigger real browser download
      const sampleText = `جزوه تخصصی جلسه ${currentLessonId}: ${cur.title}\nمدرس: سرکار خانم دکتر سوگند احمدی\nآکادمی بین‌المللی گلس دریم (QAL انگلیس)\n\nنکات کلیدی:\n` + cur.notes.join('\n');
      const blob = new Blob([sampleText], { type: 'text/plain;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);

      showToast(`دانلود جزوه «${filename}» آغاز شد (${cur.pdfSize || '۲.۴ مگابایت'})`);
    }

    function saveStudentNote() {
      const input = document.getElementById('studentNoteInput');
      const container = document.getElementById('savedNotesContainer');
      if (!input || !input.value.trim() || !container) return;

      const timeStr = formatTime(currentSeconds);
      const noteDiv = document.createElement('div');
      noteDiv.className = 'p-2.5 rounded-lg bg-pink-50/60 border border-pink-100 flex items-start justify-between gap-2 text-xs transition-all';
      noteDiv.innerHTML = `
        <div>
          <span class="font-bold text-[#d23284] text-[11px]">زمان ${timeStr}:</span>
          <p class="text-slate-800 text-[11px] mt-0.5">${input.value.trim()}</p>
        </div>
        <span class="material-symbols-outlined text-emerald-500 text-[16px]">check_circle</span>
      `;
      container.prepend(noteDiv);
      input.value = '';
      showToast(`یادداشت ثانیه ${timeStr} در پرونده آموزشی ذخیره شد.`);
    }

    // 7. TAB 2: Q&A SUBMIT
    let qaCount = 14;
    function submitInstructorQuestion() {
      const input = document.getElementById('askQuestionInput');
      const thread = document.getElementById('qaThreadList');
      if (!input || !input.value.trim() || !thread) return;

      qaCount += 1;
      const countEl = document.getElementById('qaTabCounter');
      if (countEl) countEl.textContent = `(${toPersianDigits(qaCount)})`;

      const qCard = document.createElement('div');
      qCard.className = 'p-4 rounded-xl bg-white border border-pink-200 shadow-2xs space-y-2.5 transition-all';
      qCard.innerHTML = `
        <div class="flex justify-between items-center font-bold text-slate-800 text-xs">
          <div class="flex items-center gap-2">
            <div class="w-7 h-7 rounded-full bg-pink-100 text-[#d23284] flex items-center justify-center font-bold text-[11px]">شما</div>
            <span>پرسش شما</span>
          </div>
          <span class="text-[10px] text-amber-600 bg-amber-50 px-2 py-0.5 rounded border border-amber-200">در انتظار پاسخ مدرس</span>
        </div>
        <p class="text-xs text-slate-800 leading-relaxed font-medium">«${input.value.trim()}»</p>
      `;
      thread.prepend(qCard);
      input.value = '';
      showToast('سوال شما ثبت گردید و برای استاد سوگند ارسال شد.');
    }

    // 8. TAB 3: ASSIGNMENT UPLOADER ENGINE
    const assignmentFiles = { before: null, after: null };

    function setupAssignmentDropzone(type) {
      const box = document.getElementById('assign-dropzone-' + type);
      const input = document.getElementById('assign-input-' + type);
      const emptyState = box?.querySelector('.empty-state');
      const previewState = box?.querySelector('.preview-state');
      const previewImg = document.getElementById('assign-preview-' + type);
      const fileNameEl = document.getElementById('assign-filename-' + type);
      const removeBtn = box?.querySelector('.remove-assign-btn');

      if (!box || !input) return;

      input.addEventListener('click', (e) => e.stopPropagation());
      box.addEventListener('click', (e) => {
        if (e.target.closest('.remove-assign-btn')) return;
        input.click();
      });

      input.addEventListener('change', () => {
        if (input.files && input.files[0]) {
          handleFile(input.files[0]);
        }
      });

      box.addEventListener('dragover', (e) => {
        e.preventDefault();
        e.stopPropagation();
        box.classList.add('border-[#d23284]', 'bg-pink-50/50');
      });

      box.addEventListener('dragleave', (e) => {
        e.preventDefault();
        e.stopPropagation();
        box.classList.remove('border-[#d23284]', 'bg-pink-50/50');
      });

      box.addEventListener('drop', (e) => {
        e.preventDefault();
        e.stopPropagation();
        box.classList.remove('border-[#d23284]', 'bg-pink-50/50');
        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
          handleFile(e.dataTransfer.files[0]);
        }
      });

      if (removeBtn) {
        removeBtn.addEventListener('click', (e) => {
          e.stopPropagation();
          reset();
        });
      }

      function handleFile(file) {
        if (!file.type.startsWith('image/')) {
          showToast('لطفاً یک فایل تصویری (JPG یا PNG) انتخاب کنید.', false);
          return;
        }
        assignmentFiles[type] = file;
        const blobUrl = URL.createObjectURL(file);
        if (previewImg) previewImg.src = blobUrl;
        if (fileNameEl) fileNameEl.textContent = file.name;

        if (emptyState) emptyState.classList.add('hidden');
        if (previewState) {
          previewState.classList.remove('hidden');
          previewState.classList.add('flex');
        }
        box.className = "upload-dropzone relative p-6 rounded-2xl border-2 border-solid border-emerald-500 bg-emerald-50/70 text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[180px]";
        showToast(`تصویر ${type === 'before' ? 'قبل' : 'بعد'} پیوست شد.`);
      }

      function reset() {
        assignmentFiles[type] = null;
        input.value = '';
        if (previewImg) previewImg.src = DUMMY_SVG;
        if (fileNameEl) fileNameEl.textContent = '';
        if (emptyState) emptyState.classList.remove('hidden');
        if (previewState) {
          previewState.classList.add('hidden');
          previewState.classList.remove('flex');
        }
        box.className = "upload-dropzone relative p-6 rounded-2xl border-2 border-dashed border-[#debec8] bg-[#fffafb] hover:bg-[#fff0f6] hover:border-[#d23284] text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[180px] group";
      }
    }

    // Submit assignment
    const assignForm = document.getElementById('assignmentForm');
    if (assignForm) {
      assignForm.addEventListener('submit', (e) => {
        e.preventDefault();
        if (!assignmentFiles.before || !assignmentFiles.after) {
          showToast('لطفاً هر دو تصویر (قبل و بعد) را بارگذاری نمایید.', false);
          return;
        }

        const formula = document.getElementById('assignmentFormulaInput')?.value.trim();
        const temp = document.getElementById('assignmentTempInput')?.value.trim();
        if (!formula || !temp) {
          showToast('لطفاً مقادیر فرمولاسیون و دمای اتوکشی را تکمیل نمایید.', false);
          return;
        }

        const statusBox = document.getElementById('assignmentStatusBox');
        if (statusBox) {
          statusBox.className = 'p-3.5 rounded-xl bg-pink-50 border border-pink-200 flex items-center justify-between text-xs text-[#d23284] transition-all';
          statusBox.innerHTML = `
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-[#d23284] text-[18px]">hourglass_top</span>
              <span class="font-bold">تمرین جلسه ${toPersianDigits(currentLessonId)} با موفقیت ارسال شد و در صف داوری استاد سوگند قرار گرفت.</span>
            </div>
            <span class="bg-[#d23284] text-white text-[10px] font-bold px-2.5 py-0.5 rounded-full">در صف داوری</span>
          `;
        }
        showToast(`تمرین عملی جلسه ${toPersianDigits(currentLessonId)} با موفقیت ثبت شد.`);
      });
    }

    // Initialize Default State
    document.addEventListener('DOMContentLoaded', () => {
      selectLesson(4);
      updatePlayerUI();
      setupAssignmentDropzone('before');
      setupAssignmentDropzone('after');
    });
  </script>'''

html, count_script = re.subn(old_script_pattern, lambda m: new_script_html, html, count=1, flags=re.DOTALL)
print(f"Replaced Script: {count_script}")

with open('frontend/academy-player.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("academy-player.html successfully updated!")
