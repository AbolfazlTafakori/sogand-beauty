import re

with open('frontend/careers-models.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Upgrade the Sliding Switch Container
old_toggle_pattern = r'<div class="flex items-center gap-2 p-1\.5 bg-slate-100 rounded-2xl border border-slate-200 shrink-0" role="tablist">.*?</div>'

new_toggle_html = '''<div class="bg-slate-100 p-1.5 rounded-2xl inline-flex relative shadow-inner border border-slate-200/80 mx-auto lg:mx-0 max-w-md w-full shrink-0" role="tablist" id="slidingTabContainer">
          <!-- Active Pill Indicator (Apple / Linear Segmented Control Style) -->
          <div id="active-tab-indicator" class="absolute inset-y-1.5 bg-[#d23284] rounded-xl shadow-md transition-all duration-300 ease-out pointer-events-none"></div>
          
          <button type="button" class="relative z-10 flex-1 py-2.5 px-3 sm:px-4 rounded-xl text-xs sm:text-sm font-bold text-white transition-colors duration-200 cursor-pointer select-none text-center whitespace-nowrap" id="tab-model-btn" role="tab" aria-selected="true">
            ثبت‌نام مدل موی ورکشاپ
          </button>
          <button type="button" class="relative z-10 flex-1 py-2.5 px-3 sm:px-4 rounded-xl text-xs sm:text-sm font-medium text-slate-600 hover:text-slate-900 transition-colors duration-200 cursor-pointer select-none text-center whitespace-nowrap" id="tab-career-btn" role="tab" aria-selected="false">
            استخدام و ارسال رزومه کاری
          </button>
        </div>'''

html, count_toggle = re.subn(old_toggle_pattern, new_toggle_html, html, count=1, flags=re.DOTALL)
print(f"Replaced Toggle: {count_toggle}")

# 2. Upgrade the Forms Layout and Styling in Main Grid
old_forms_pattern = r'<!-- Left Main \(7 Cols in RTL\): Application Forms -->.*?<!-- Success Modal Popup -->'

new_forms_html = '''<!-- Left Main (7 Cols in RTL): Application Forms -->
      <div class="lg:col-span-7 bg-white p-6 sm:p-8 rounded-2xl border border-slate-200/80 shadow-sm space-y-6 text-right">
        <!-- 1. MODEL REGISTRATION FORM SECTION -->
        <div id="model-section" class="space-y-6 transition-all duration-300 ease-out opacity-100 translate-y-0">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <div>
              <h2 class="text-base font-bold text-slate-800">فرم ثبت‌نام مدل مو ورکشاپ احیا و صافی</h2>
              <p class="text-xs text-slate-500 mt-0.5">دریافت خدمات تخصصی با نظارت مستقیم مستر آرتیست</p>
            </div>
            <span class="bg-pink-50 text-[#d23284] border border-pink-100 text-xs font-semibold px-2.5 py-1 rounded-lg whitespace-nowrap flex items-center gap-1.5">
              <span class="w-1.5 h-1.5 rounded-full bg-[#d23284] animate-ping"></span>
              <span>ظرفیت محدود</span>
            </span>
          </div>

          <form id="model-application-form" class="space-y-5 text-xs" novalidate>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div class="space-y-1.5">
                <label for="model-name-input" class="font-bold text-slate-700">نام و نام خانوادگی *</label>
                <input id="model-name-input" class="placeholder:text-slate-400 input-field w-full h-11 px-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs focus:bg-white focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 focus:outline-none transition-all" placeholder="مثلاً: سارا نوری" type="text" required/>
              </div>
              <div class="space-y-1.5">
                <label for="model-mobile-input" class="font-bold text-slate-700">شماره موبایل جهت هماهنگی واتس‌اپ *</label>
                <input id="model-mobile-input" class="placeholder:text-slate-400 input-field w-full h-11 px-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-left font-mono focus:bg-white focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 focus:outline-none transition-all" placeholder="09123456789" type="tel" required/>
              </div>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div class="space-y-1.5">
                <label for="model-hair-history" class="font-bold text-slate-700">سابقه کارهای قبلی روی مو *</label>
                <select id="model-hair-history" class="w-full h-11 px-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs focus:bg-white focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 focus:outline-none transition-all cursor-pointer">
                  <option value="bleached">دکلره شده یا رنگ روشن (آسیب‌دیده)</option>
                  <option value="natural">موی کاملاً طبیعی و نچرال</option>
                  <option value="color-only">رنگ تیره بدون دکلره</option>
                  <option value="henna-black">رنگ مشکی پرکلاغی یا حنا</option>
                </select>
              </div>
              <div class="space-y-1.5">
                <label for="model-hair-length" class="font-bold text-slate-700">قد حدودی موها *</label>
                <select id="model-hair-length" class="w-full h-11 px-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs focus:bg-white focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 focus:outline-none transition-all cursor-pointer">
                  <option value="short">کوتاه تا روی شانه</option>
                  <option value="medium">متوسط تا بند لباس زیر</option>
                  <option value="long">بلند تا گودی کمر</option>
                  <option value="very-long">بسیار بلند (زیر باسن)</option>
                </select>
              </div>
            </div>

            <!-- 3 Independent Hair Photo Dropzones (Part 1.2) -->
            <div class="space-y-2 pt-2 border-t border-slate-100">
              <div class="flex items-center justify-between flex-wrap gap-2">
                <label class="font-bold text-slate-800 block text-xs">تصویر وضعیت فعلی موها (۳ زاویه در نور طبیعی) *</label>
                <span class="text-[11px] text-slate-400">فرمت‌های مجاز: JPG, PNG, WEBP</span>
              </div>

              <div class="grid grid-cols-1 sm:grid-cols-3 gap-3.5">
                <!-- Dropzone 1: عکس روبه‌رو مو -->
                <div class="upload-dropzone relative p-6 rounded-2xl border-2 border-dashed border-[#debec8] bg-[#fffafb] hover:bg-[#fff0f6] hover:border-[#d23284] text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[190px] group" id="upload-box-1" data-index="1">
                  <input type="file" accept="image/*" class="hidden" id="upload-input-1"/>
                  
                  <!-- Empty State -->
                  <div class="empty-state flex flex-col items-center justify-center space-y-2 pointer-events-none">
                    <div class="w-13 h-13 rounded-2xl bg-gradient-to-br from-pink-50 to-[#ffd9e4]/50 text-[#d23284] flex items-center justify-center shadow-xs ring-4 ring-[#d23284]/15 group-hover:scale-110 group-hover:ring-[#d23284]/30 transition-all duration-200">
                      <span class="material-symbols-outlined text-[26px]">add_photo_alternate</span>
                    </div>
                    <span class="text-xs font-bold text-slate-800 block group-hover:text-[#d23284] transition-colors">عکس روبه‌رو مو</span>
                    <span class="text-[11px] text-slate-400">کلیک یا رها کردن تصویر</span>
                    <span class="px-2 py-0.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284] text-[10px] font-semibold">زاویه روبه‌رو با نور طبیعی</span>
                  </div>

                  <!-- Persistent Success & Preview State -->
                  <div class="preview-state hidden w-full flex flex-col items-center justify-center space-y-2">
                    <div class="relative w-20 h-20 rounded-xl overflow-hidden border-2 border-emerald-400 shadow-md bg-white flex items-center justify-center shrink-0">
                      <img src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64'%3E%3C/svg%3E" alt="پیش‌نمایش روبه‌رو مو" class="preview-img w-full h-full object-cover" id="preview-img-1"/>
                    </div>
                    <div class="text-xs font-bold text-emerald-700 flex items-center justify-center gap-1">
                      <span class="material-symbols-outlined text-[16px]">check_circle</span>
                      <span>تصویر با موفقیت ثبت شد</span>
                    </div>
                    <p class="file-name text-[11px] text-slate-600 font-mono truncate max-w-[150px] dir-ltr text-center" id="file-name-1"></p>
                    <button type="button" class="remove-upload-btn text-[11px] font-bold text-rose-600 hover:text-rose-800 hover:underline pt-1 cursor-pointer flex items-center gap-1" data-index="1">
                      <span class="material-symbols-outlined text-[14px]">delete</span>
                      <span>حذف / تغییر عکس</span>
                    </button>
                  </div>
                </div>

                <!-- Dropzone 2: عکس از نوک ساقه -->
                <div class="upload-dropzone relative p-6 rounded-2xl border-2 border-dashed border-[#debec8] bg-[#fffafb] hover:bg-[#fff0f6] hover:border-[#d23284] text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[190px] group" id="upload-box-2" data-index="2">
                  <input type="file" accept="image/*" class="hidden" id="upload-input-2"/>
                  
                  <!-- Empty State -->
                  <div class="empty-state flex flex-col items-center justify-center space-y-2 pointer-events-none">
                    <div class="w-13 h-13 rounded-2xl bg-gradient-to-br from-pink-50 to-[#ffd9e4]/50 text-[#d23284] flex items-center justify-center shadow-xs ring-4 ring-[#d23284]/15 group-hover:scale-110 group-hover:ring-[#d23284]/30 transition-all duration-200">
                      <span class="material-symbols-outlined text-[26px]">add_photo_alternate</span>
                    </div>
                    <span class="text-xs font-bold text-slate-800 block group-hover:text-[#d23284] transition-colors">عکس از نوک ساقه</span>
                    <span class="text-[11px] text-slate-400">کلیک یا رها کردن تصویر</span>
                    <span class="px-2 py-0.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284] text-[10px] font-semibold">تمرکز روی ساقه و موخوره</span>
                  </div>

                  <!-- Persistent Success & Preview State -->
                  <div class="preview-state hidden w-full flex flex-col items-center justify-center space-y-2">
                    <div class="relative w-20 h-20 rounded-xl overflow-hidden border-2 border-emerald-400 shadow-md bg-white flex items-center justify-center shrink-0">
                      <img src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64'%3E%3C/svg%3E" alt="پیش‌نمایش نوک ساقه" class="preview-img w-full h-full object-cover" id="preview-img-2"/>
                    </div>
                    <div class="text-xs font-bold text-emerald-700 flex items-center justify-center gap-1">
                      <span class="material-symbols-outlined text-[16px]">check_circle</span>
                      <span>تصویر با موفقیت ثبت شد</span>
                    </div>
                    <p class="file-name text-[11px] text-slate-600 font-mono truncate max-w-[150px] dir-ltr text-center" id="file-name-2"></p>
                    <button type="button" class="remove-upload-btn text-[11px] font-bold text-rose-600 hover:text-rose-800 hover:underline pt-1 cursor-pointer flex items-center gap-1" data-index="2">
                      <span class="material-symbols-outlined text-[14px]">delete</span>
                      <span>حذف / تغییر عکس</span>
                    </button>
                  </div>
                </div>

                <!-- Dropzone 3: عکس از پشت سر -->
                <div class="upload-dropzone relative p-6 rounded-2xl border-2 border-dashed border-[#debec8] bg-[#fffafb] hover:bg-[#fff0f6] hover:border-[#d23284] text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[190px] group" id="upload-box-3" data-index="3">
                  <input type="file" accept="image/*" class="hidden" id="upload-input-3"/>
                  
                  <!-- Empty State -->
                  <div class="empty-state flex flex-col items-center justify-center space-y-2 pointer-events-none">
                    <div class="w-13 h-13 rounded-2xl bg-gradient-to-br from-pink-50 to-[#ffd9e4]/50 text-[#d23284] flex items-center justify-center shadow-xs ring-4 ring-[#d23284]/15 group-hover:scale-110 group-hover:ring-[#d23284]/30 transition-all duration-200">
                      <span class="material-symbols-outlined text-[26px]">add_photo_alternate</span>
                    </div>
                    <span class="text-xs font-bold text-slate-800 block group-hover:text-[#d23284] transition-colors">عکس از پشت سر</span>
                    <span class="text-[11px] text-slate-400">کلیک یا رها کردن تصویر</span>
                    <span class="px-2 py-0.5 rounded-full bg-pink-50 border border-pink-100 text-[#d23284] text-[10px] font-semibold">نمای کامل قد و حجم مو</span>
                  </div>

                  <!-- Persistent Success & Preview State -->
                  <div class="preview-state hidden w-full flex flex-col items-center justify-center space-y-2">
                    <div class="relative w-20 h-20 rounded-xl overflow-hidden border-2 border-emerald-400 shadow-md bg-white flex items-center justify-center shrink-0">
                      <img src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64'%3E%3C/svg%3E" alt="پیش‌نمایش پشت سر" class="preview-img w-full h-full object-cover" id="preview-img-3"/>
                    </div>
                    <div class="text-xs font-bold text-emerald-700 flex items-center justify-center gap-1">
                      <span class="material-symbols-outlined text-[16px]">check_circle</span>
                      <span>تصویر با موفقیت ثبت شد</span>
                    </div>
                    <p class="file-name text-[11px] text-slate-600 font-mono truncate max-w-[150px] dir-ltr text-center" id="file-name-3"></p>
                    <button type="button" class="remove-upload-btn text-[11px] font-bold text-rose-600 hover:text-rose-800 hover:underline pt-1 cursor-pointer flex items-center gap-1" data-index="3">
                      <span class="material-symbols-outlined text-[14px]">delete</span>
                      <span>حذف / تغییر عکس</span>
                    </button>
                  </div>
                </div>
              </div>
            </div>

            <!-- Submit Button -->
            <button class="btn btn-primary h-12 w-full rounded-xl text-xs font-bold shadow-md flex items-center justify-center gap-2 whitespace-nowrap cursor-pointer hover:bg-[#b0246b] transition-all" type="submit" id="submit-model-btn">
              <span>ارسال مشخصات و عکس مو جهت بررسی استاد سوگند</span>
              <svg width="18" height="18" class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8"/>
              </svg>
            </button>
          </form>
        </div>

        <!-- 2. STAFF RECRUITMENT FORM SECTION (When "استخدام" is active) -->
        <div id="career-section" class="hidden opacity-0 translate-y-2 space-y-6 transition-all duration-300 ease-out">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <div>
              <h2 class="text-base font-bold text-slate-800">فرم استخدام و جذب همکار در سالن سوگند</h2>
              <p class="text-xs text-slate-500 mt-0.5">شعبه الهیه تهران • شرایط کاری لوکس و تسویه‌حساب هفتگی منظم</p>
            </div>
            <span class="bg-blue-50 text-blue-700 border border-blue-100 text-xs font-semibold px-2.5 py-1 rounded-lg whitespace-nowrap flex items-center gap-1.5">
              <span class="w-1.5 h-1.5 rounded-full bg-blue-600 animate-pulse"></span>
              <span>جذب فوری همکار</span>
            </span>
          </div>

          <form id="career-application-form" class="space-y-5 text-xs" novalidate>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <!-- Field 1: نام و نام خانوادگی -->
              <div class="space-y-1.5">
                <label for="career-name-input" class="font-bold text-slate-700">نام و نام خانوادگی *</label>
                <input id="career-name-input" class="placeholder:text-slate-400 input-field w-full h-11 px-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs focus:bg-white focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 focus:outline-none transition-all" placeholder="مثلاً: نگار عباسی" type="text" required/>
              </div>

              <!-- Field 2: شماره تماس -->
              <div class="space-y-1.5">
                <label for="career-phone-input" class="font-bold text-slate-700">شماره تماس (موبایل) *</label>
                <input id="career-phone-input" class="placeholder:text-slate-400 input-field w-full h-11 px-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-left font-mono focus:bg-white focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 focus:outline-none transition-all" placeholder="09123456789" type="tel" required/>
              </div>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <!-- Field 3: انتخاب سمت شغلی -->
              <div class="space-y-1.5">
                <label for="career-role-select" class="font-bold text-slate-700">انتخاب سمت شغلی مورد نظر *</label>
                <select id="career-role-select" class="w-full h-11 px-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs focus:bg-white focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 focus:outline-none transition-all cursor-pointer">
                  <option value="master">مستر آرتیست احیا و کراتین مو</option>
                  <option value="assistant">دستیار و پشتیبان لاین کراتین</option>
                  <option value="colorist">متخصص رنگ و لایت‌های ژورنالی</option>
                  <option value="reception">مسئول پذیرش و منشی VIP سالن</option>
                  <option value="admin">مدیریت داخلی و امور هماهنگی</option>
                </select>
              </div>

              <!-- Field 4: سابقه کار مفید (سال) -->
              <div class="space-y-1.5">
                <label for="career-exp-select" class="font-bold text-slate-700">سابقه کار مفید (سال) *</label>
                <select id="career-exp-select" class="w-full h-11 px-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs focus:bg-white focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 focus:outline-none transition-all cursor-pointer">
                  <option value="under-1">کمتر از ۱ سال (کارآموز مستعد و پرانرژی)</option>
                  <option value="1-3">۱ الی ۳ سال سابقه کار سالنی</option>
                  <option value="3-5">۳ الی ۵ سال سابقه کار حرفه‌ای</option>
                  <option value="above-5">بیش از ۵ سال (مستر آرتیست ارشد)</option>
                </select>
              </div>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <!-- Field 5: آدرس اینستاگرام کاری -->
              <div class="space-y-1.5">
                <label for="career-instagram-input" class="font-bold text-slate-700">پیج کاری اینستاگرام یا لینک نمونه‌کارها</label>
                <input id="career-instagram-input" class="placeholder:text-slate-400 input-field w-full h-11 px-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-left font-mono focus:bg-white focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 focus:outline-none transition-all" placeholder="@instagram_id" type="text"/>
              </div>

              <!-- Field 6: سطح مهارت و دستگاه‌ها -->
              <div class="space-y-1.5">
                <label for="career-skills-input" class="font-bold text-slate-700">آشنایی با دستگاه‌ها و تکنیک‌ها</label>
                <input id="career-skills-input" class="placeholder:text-slate-400 input-field w-full h-11 px-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs focus:bg-white focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 focus:outline-none transition-all" placeholder="مثلاً: ماکرومیست، مایکرومیست اوزون، فوتون‌تراپی" type="text"/>
              </div>
            </div>

            <!-- Field 7: آپلود فایل رزومه PDF / نمونه کار -->
            <div class="space-y-2 pt-2 border-t border-slate-100">
              <label class="font-bold text-slate-800 block text-xs">رزومه کاری PDF / پورتفولیو نمونه‌کارها *</label>
              
              <div class="upload-dropzone relative p-6 rounded-2xl border-2 border-dashed border-[#debec8] bg-[#fffafb] hover:bg-[#fff0f6] hover:border-[#d23284] text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[160px] group" id="resume-upload-box">
                <input type="file" accept=".pdf,image/*,.doc,.docx" class="hidden" id="resume-upload-input"/>
                
                <!-- Empty State -->
                <div class="empty-state flex flex-col items-center justify-center space-y-2 pointer-events-none">
                  <div class="w-13 h-13 rounded-2xl bg-gradient-to-br from-pink-50 to-[#ffd9e4]/50 text-[#d23284] flex items-center justify-center shadow-xs ring-4 ring-[#d23284]/15 group-hover:scale-110 group-hover:ring-[#d23284]/30 transition-all duration-200">
                    <span class="material-symbols-outlined text-[26px]">upload_file</span>
                  </div>
                  <span class="text-xs font-bold text-slate-800 block group-hover:text-[#d23284] transition-colors">رزومه کاری PDF / پورتفولیو نمونه‌کار</span>
                  <span class="text-[11px] text-slate-400">کلیک یا رها کردن فایل رزومه (PDF یا تصاویر کارهای قبلی)</span>
                  <span class="px-2.5 py-0.5 rounded-full bg-slate-100 text-slate-600 text-[10px] font-medium">حداکثر حجم مجاز: ۱۰ مگابایت</span>
                </div>

                <!-- Persistent Success State -->
                <div class="preview-state hidden w-full flex flex-col items-center justify-center space-y-2">
                  <div class="w-16 h-16 rounded-2xl bg-emerald-100 text-emerald-800 flex items-center justify-center shadow-xs">
                    <span class="material-symbols-outlined text-[32px] text-emerald-700">task_alt</span>
                  </div>
                  <div class="text-xs font-bold text-emerald-800 flex items-center justify-center gap-1">
                    <span class="material-symbols-outlined text-[16px]">check_circle</span>
                    <span>فایل رزومه با موفقیت پیوست شد</span>
                  </div>
                  <p class="file-name text-[11px] text-slate-700 font-mono truncate max-w-[240px] dir-ltr text-center" id="resume-file-name"></p>
                  <button type="button" class="remove-resume-btn text-[11px] font-bold text-rose-600 hover:text-rose-800 hover:underline pt-1 cursor-pointer flex items-center gap-1">
                    <span class="material-symbols-outlined text-[14px]">delete</span>
                    <span>حذف / تغییر فایل رزومه</span>
                  </button>
                </div>
              </div>
            </div>

            <!-- Submit Button -->
            <button class="btn btn-primary h-12 w-full rounded-xl text-xs font-bold shadow-md flex items-center justify-center gap-2 whitespace-nowrap cursor-pointer hover:bg-[#b0246b] transition-all" type="submit" id="submit-career-btn">
              <span>ارسال فرم استخدام و رزومه کاری</span>
              <svg width="18" height="18" class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
              </svg>
            </button>
          </form>
        </div>
      </div>
    </div>

    <!-- Success Modal Popup -->'''

html, count_forms = re.subn(old_forms_pattern, new_forms_html, html, count=1, flags=re.DOTALL)
print(f"Replaced Forms: {count_forms}")

# 3. Upgrade JavaScript
old_js_pattern = r'<script>\s*const DUMMY_SVG =.*?</script>'

new_js_html = '''<script>
    const DUMMY_SVG = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64'%3E%3C/svg%3E";

    // Modal Control Functions
    function showConfirmationModal(title, message) {
      const modal = document.getElementById('success-modal');
      const modalTitle = document.getElementById('modal-title');
      const desc = document.getElementById('modal-desc');
      if (title && modalTitle) modalTitle.textContent = title;
      if (message && desc) desc.textContent = message;
      if (modal) modal.classList.remove('hidden');
    }

    function closeModal() {
      const modal = document.getElementById('success-modal');
      if (modal) modal.classList.add('hidden');
    }

    // Toast Notification Helper
    let toastTimeout = null;
    function showToast(message, isSuccess = true) {
      const toast = document.getElementById('toast-notification');
      const toastMsg = document.getElementById('toast-message');
      const toastIcon = document.getElementById('toast-icon');
      if (!toast) return;

      if (toastTimeout) clearTimeout(toastTimeout);

      toastMsg.textContent = message;
      if (isSuccess) {
        toastIcon.textContent = '✓';
        toastIcon.className = 'text-emerald-400 font-bold';
      } else {
        toastIcon.textContent = '⚠';
        toastIcon.className = 'text-amber-400 font-bold';
      }

      toast.classList.remove('hidden');
      toast.classList.add('flex');

      toastTimeout = setTimeout(() => {
        toast.classList.add('hidden');
        toast.classList.remove('flex');
      }, 4000);
    }

    document.addEventListener('DOMContentLoaded', () => {
      // 1. Sliding Segmented Control & Smooth Tabs (Apple / Linear Segmented Control Style)
      const tabContainer = document.getElementById('slidingTabContainer');
      const tabIndicator = document.getElementById('active-tab-indicator');
      const tabModelBtn = document.getElementById('tab-model-btn');
      const tabCareerBtn = document.getElementById('tab-career-btn');
      const modelSection = document.getElementById('model-section');
      const careerSection = document.getElementById('career-section');
      let currentTab = 'model';

      function updatePillIndicator(activeBtn) {
        if (!tabIndicator || !activeBtn || !tabContainer) return;
        const containerRect = tabContainer.getBoundingClientRect();
        const btnRect = activeBtn.getBoundingClientRect();
        const leftOffset = btnRect.left - containerRect.left;
        tabIndicator.style.left = leftOffset + 'px';
        tabIndicator.style.width = btnRect.width + 'px';
      }

      function switchMainTab(tab) {
        if (currentTab === tab) return;
        currentTab = tab;

        if (tab === 'model') {
          updatePillIndicator(tabModelBtn);
          tabModelBtn.classList.add('text-white', 'font-bold');
          tabModelBtn.classList.remove('text-slate-600', 'font-medium');
          tabCareerBtn.classList.add('text-slate-600', 'font-medium');
          tabCareerBtn.classList.remove('text-white', 'font-bold');
          tabModelBtn.setAttribute('aria-selected', 'true');
          tabCareerBtn.setAttribute('aria-selected', 'false');

          // Soft fade-out & slide-up transition
          careerSection.classList.remove('opacity-100', 'translate-y-0');
          careerSection.classList.add('opacity-0', 'translate-y-2');
          setTimeout(() => {
            careerSection.classList.add('hidden');
            modelSection.classList.remove('hidden');
            void modelSection.offsetWidth; // Force reflow
            modelSection.classList.remove('opacity-0', 'translate-y-2');
            modelSection.classList.add('opacity-100', 'translate-y-0');
          }, 150);
        } else {
          updatePillIndicator(tabCareerBtn);
          tabCareerBtn.classList.add('text-white', 'font-bold');
          tabCareerBtn.classList.remove('text-slate-600', 'font-medium');
          tabModelBtn.classList.add('text-slate-600', 'font-medium');
          tabModelBtn.classList.remove('text-white', 'font-bold');
          tabCareerBtn.setAttribute('aria-selected', 'true');
          tabModelBtn.setAttribute('aria-selected', 'false');

          // Soft fade-out & slide-up transition
          modelSection.classList.remove('opacity-100', 'translate-y-0');
          modelSection.classList.add('opacity-0', 'translate-y-2');
          setTimeout(() => {
            modelSection.classList.add('hidden');
            careerSection.classList.remove('hidden');
            void careerSection.offsetWidth; // Force reflow
            careerSection.classList.remove('opacity-0', 'translate-y-2');
            careerSection.classList.add('opacity-100', 'translate-y-0');
          }, 150);
        }
      }

      if (tabModelBtn) tabModelBtn.addEventListener('click', () => switchMainTab('model'));
      if (tabCareerBtn) tabCareerBtn.addEventListener('click', () => switchMainTab('career'));

      // Position pill indicator on load & window resize
      setTimeout(() => updatePillIndicator(tabModelBtn), 50);
      window.addEventListener('resize', () => {
        updatePillIndicator(currentTab === 'model' ? tabModelBtn : tabCareerBtn);
      });

      // 2. Setup 3 Hair Photo Dropzones (Part 1.2)
      const uploadedFiles = { 1: null, 2: null, 3: null };

      for (let i = 1; i <= 3; i++) {
        const index = i;
        const box = document.getElementById('upload-box-' + index);
        const input = document.getElementById('upload-input-' + index);
        const emptyState = box?.querySelector('.empty-state');
        const previewState = box?.querySelector('.preview-state');
        const previewImg = document.getElementById('preview-img-' + index);
        const fileNameEl = document.getElementById('file-name-' + index);
        const removeBtn = box?.querySelector('.remove-upload-btn');

        if (!box || !input) continue;

        // Prevent click inside input from bubbling back to box
        input.addEventListener('click', (e) => {
          e.stopPropagation();
        });

        // Clicking the dropzone box opens the hidden file picker
        box.addEventListener('click', (e) => {
          if (e.target.closest('.remove-upload-btn')) return;
          input.click();
        });

        // When a file is chosen
        input.addEventListener('change', () => {
          if (input.files && input.files[0]) {
            handleFileUpload(input.files[0], index);
          }
        });

        // Drag & Drop handlers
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
            handleFileUpload(e.dataTransfer.files[0], index);
          }
        });

        // Remove / Change button handler
        if (removeBtn) {
          removeBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            resetDropzone(index);
          });
        }

        // File Handler Function (Retains file name, thumbnail preview, solid emerald border)
        function handleFileUpload(file, idx) {
          if (!file.type.startsWith('image/')) {
            showToast('لطفاً یک فایل تصویری معتبر (JPG, PNG یا WEBP) انتخاب نمایید.', false);
            return;
          }

          uploadedFiles[idx] = file;

          // Generate preview blob URL
          const blobUrl = URL.createObjectURL(file);
          if (previewImg) previewImg.src = blobUrl;
          if (fileNameEl) fileNameEl.textContent = file.name;

          // Transition to Solid Success State without disappearing
          if (emptyState) emptyState.classList.add('hidden');
          if (previewState) {
            previewState.classList.remove('hidden');
            previewState.classList.add('flex');
          }

          box.className = "upload-dropzone relative p-6 rounded-2xl border-2 border-solid border-emerald-500 bg-emerald-50/70 text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[190px]";
        }

        // Reset Dropzone Function
        function resetDropzone(idx) {
          uploadedFiles[idx] = null;
          input.value = '';
          if (previewImg) previewImg.src = DUMMY_SVG;
          if (fileNameEl) fileNameEl.textContent = '';

          if (emptyState) emptyState.classList.remove('hidden');
          if (previewState) {
            previewState.classList.add('hidden');
            previewState.classList.remove('flex');
          }

          box.className = "upload-dropzone relative p-6 rounded-2xl border-2 border-dashed border-[#debec8] bg-[#fffafb] hover:bg-[#fff0f6] hover:border-[#d23284] text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[190px] group";
        }
      }

      // 3. Setup Staff Resume / Portfolio Dropzone (Part 1.2)
      let uploadedResume = null;
      const resumeBox = document.getElementById('resume-upload-box');
      const resumeInput = document.getElementById('resume-upload-input');
      const resumeEmpty = resumeBox?.querySelector('.empty-state');
      const resumePreview = resumeBox?.querySelector('.preview-state');
      const resumeFileNameEl = document.getElementById('resume-file-name');
      const removeResumeBtn = resumeBox?.querySelector('.remove-resume-btn');

      if (resumeBox && resumeInput) {
        resumeInput.addEventListener('click', (e) => {
          e.stopPropagation();
        });

        resumeBox.addEventListener('click', (e) => {
          if (e.target.closest('.remove-resume-btn')) return;
          resumeInput.click();
        });

        resumeInput.addEventListener('change', () => {
          if (resumeInput.files && resumeInput.files[0]) {
            handleResumeUpload(resumeInput.files[0]);
          }
        });

        resumeBox.addEventListener('dragover', (e) => {
          e.preventDefault();
          e.stopPropagation();
          resumeBox.classList.add('border-[#d23284]', 'bg-pink-50/50');
        });

        resumeBox.addEventListener('dragleave', (e) => {
          e.preventDefault();
          e.stopPropagation();
          resumeBox.classList.remove('border-[#d23284]', 'bg-pink-50/50');
        });

        resumeBox.addEventListener('drop', (e) => {
          e.preventDefault();
          e.stopPropagation();
          resumeBox.classList.remove('border-[#d23284]', 'bg-pink-50/50');
          if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            handleResumeUpload(e.dataTransfer.files[0]);
          }
        });

        if (removeResumeBtn) {
          removeResumeBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            resetResume();
          });
        }

        function handleResumeUpload(file) {
          uploadedResume = file;
          if (resumeFileNameEl) resumeFileNameEl.textContent = file.name;
          if (resumeEmpty) resumeEmpty.classList.add('hidden');
          if (resumePreview) {
            resumePreview.classList.remove('hidden');
            resumePreview.classList.add('flex');
          }
          resumeBox.className = "upload-dropzone relative p-6 rounded-2xl border-2 border-solid border-emerald-500 bg-emerald-50/70 text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[160px]";
        }

        function resetResume() {
          uploadedResume = null;
          resumeInput.value = '';
          if (resumeFileNameEl) resumeFileNameEl.textContent = '';
          if (resumeEmpty) resumeEmpty.classList.remove('hidden');
          if (resumePreview) {
            resumePreview.classList.add('hidden');
            resumePreview.classList.remove('flex');
          }
          resumeBox.className = "upload-dropzone relative p-6 rounded-2xl border-2 border-dashed border-[#debec8] bg-[#fffafb] hover:bg-[#fff0f6] hover:border-[#d23284] text-center cursor-pointer transition-all duration-200 flex flex-col items-center justify-center min-h-[160px] group";
        }
      }

      // Close modal on outside click
      const modal = document.getElementById('success-modal');
      if (modal) {
        modal.addEventListener('click', (e) => {
          if (e.target === modal) closeModal();
        });
      }

      // Model Form Submission & Verification
      const modelForm = document.getElementById('model-application-form');
      if (modelForm) {
        modelForm.addEventListener('submit', (e) => {
          e.preventDefault();

          const nameInput = document.getElementById('model-name-input');
          const mobileInput = document.getElementById('model-mobile-input');

          // 1. Text validations
          if (!nameInput.value.trim()) {
            showToast('لطفاً نام و نام خانوادگی خود را وارد کنید.', false);
            nameInput.focus();
            return;
          }

          if (!mobileInput.value.trim() || mobileInput.value.trim().length < 10) {
            showToast('لطفاً شماره موبایل معتبر جهت هماهنگی واتس‌اپ وارد کنید.', false);
            mobileInput.focus();
            return;
          }

          // 2. Image attachment check (All 3 required images)
          const missingPhotos = [];
          if (!uploadedFiles[1]) missingPhotos.push('عکس روبه‌رو مو');
          if (!uploadedFiles[2]) missingPhotos.push('عکس از نوک ساقه');
          if (!uploadedFiles[3]) missingPhotos.push('عکس از پشت سر');

          if (missingPhotos.length > 0) {
            for (let i = 1; i <= 3; i++) {
              if (!uploadedFiles[i]) {
                const b = document.getElementById('upload-box-' + i);
                if (b) {
                  b.classList.add('border-rose-400', 'bg-rose-50/50');
                  setTimeout(() => {
                    b.classList.remove('border-rose-400', 'bg-rose-50/50');
                  }, 3000);
                }
              }
            }

            showToast(`لطفاً تمامی تصاویر مو را بارگذاری نمایید: (${missingPhotos.join('، ')})`, false);
            return;
          }

          // 3. Success state
          const successMsg = 'اطلاعات و تصاویر شما با موفقیت ثبت شد. نوبت مشاوره شما در واتساپ هماهنگ خواهد شد.';
          showConfirmationModal('درخواست مدلینگ با موفقیت ثبت شد!', successMsg);
          showToast(successMsg, true);
        });
      }

      // Career Form Submission & Verification
      const careerForm = document.getElementById('career-application-form');
      if (careerForm) {
        careerForm.addEventListener('submit', (e) => {
          e.preventDefault();
          const careerName = document.getElementById('career-name-input');
          const careerPhone = document.getElementById('career-phone-input');

          if (!careerName.value.trim()) {
            showToast('لطفاً نام و نام خانوادگی خود را وارد کنید.', false);
            careerName.focus();
            return;
          }

          if (!careerPhone.value.trim() || careerPhone.value.trim().length < 10) {
            showToast('لطفاً شماره تماس معتبر جهت هماهنگی مصاحبه وارد نمایید.', false);
            careerPhone.focus();
            return;
          }

          if (!uploadedResume) {
            if (resumeBox) {
              resumeBox.classList.add('border-rose-400', 'bg-rose-50/50');
              setTimeout(() => {
                resumeBox.classList.remove('border-rose-400', 'bg-rose-50/50');
              }, 3000);
            }
            showToast('لطفاً فایل رزومه یا نمونه‌کار خود را بارگذاری نمایید.', false);
            return;
          }

          const roleName = document.getElementById('career-role-select')?.selectedOptions[0]?.text || '';
          const successMsg = `رزومه شما برای سمت «${roleName}» با موفقیت ثبت شد. مدیریت داخلی شعبه الهیه جهت هماهنگی جلسه مصاحبه با شما تماس خواهد گرفت.`;
          showConfirmationModal('درخواست استخدام با موفقیت ثبت شد!', successMsg);
          showToast(successMsg, true);
        });
      }
    });
  </script>'''

html, count_js = re.subn(old_js_pattern, new_js_html, html, count=1, flags=re.DOTALL)
print(f"Replaced JS: {count_js}")

with open('frontend/careers-models.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("careers-models.html successfully updated!")
