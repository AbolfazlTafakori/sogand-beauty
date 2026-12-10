import re

with open('frontend/booking.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update the Active Selection Summary Pill (lines ~218-229)
pill_old_regex = r'<!-- Active Selection Summary Pill -->\s*<div class="w-full bg-gradient-to-r.*?</div>\s*</div>'

pill_new = '''<!-- Active Selection Summary Pill -->
    <div class="w-full bg-gradient-to-r from-pink-50 via-white to-pink-50 p-4 rounded-xl border border-[#debec8]/50 shadow-sm flex flex-col md:flex-row items-center justify-between gap-3 mb-8">
      <div class="flex items-center gap-3 flex-wrap text-right text-xs sm:text-sm">
        <span class="material-symbols-outlined text-[#b10e6b] text-[20px]">auto_awesome</span>
        <span class="font-bold text-[#28161d]">خدمت برگزیده:</span>
        <span id="header-service-title" class="font-bold text-[#d23284]">کراتین و صافی شیشه‌ای ابریشمی (گلس هیر لوکس)</span>
        <span class="text-slate-300">|</span>
        <span id="header-master-title" class="text-[#574048]">مستر متخصص: نگار رحیمی (شعبه VIP فرشته)</span>
      </div>
      <button type="button" id="btn-open-service-modal" class="btn btn-outline btn-sm h-8 px-3 rounded-lg text-xs font-medium shrink-0 cursor-pointer hover:bg-pink-50 transition-colors">
        <span>تغییر خدمت یا مستر</span>
      </button>
    </div>'''

content, c1 = re.subn(pill_old_regex, lambda m: pill_new, content, flags=re.DOTALL)
print(f"Updated selection summary pill: {c1} matches")

# 2. Update Calendar Card & Month Nav (lines ~238-387)
cal_old_regex = r'<!-- Calendar Card -->.*?<!-- Time Slots Card'

cal_new = '''<!-- Calendar Card -->
        <div class="bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/40 shadow-sm space-y-5">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-[#b10e6b] text-[22px]">event_note</span>
              <h2 id="calendar-month-heading" class="font-bold text-base sm:text-lg text-[#28161d]">تقویم نوبت‌های اردیبهشت ۱۴۰۳</h2>
            </div>
            <div class="flex items-center gap-2">
              <button type="button" id="btn-prev-month" aria-label="ماه قبل" class="w-8 h-8 rounded-lg bg-slate-100 hover:bg-slate-200 flex items-center justify-center text-slate-700 transition-colors cursor-pointer">
                <span class="material-symbols-outlined text-[18px]">chevron_right</span>
              </button>
              <span id="current-month-badge" class="font-bold text-xs sm:text-sm text-[#28161d] px-3 py-1 bg-pink-50 rounded-lg">اردیبهشت ۱۴۰۳</span>
              <button type="button" id="btn-next-month" aria-label="ماه بعد" class="w-8 h-8 rounded-lg bg-slate-100 hover:bg-slate-200 flex items-center justify-center text-slate-700 transition-colors cursor-pointer">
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

          <!-- Calendar 7-Column Grid -->
          <div class="grid grid-cols-7 gap-2 text-center text-xs sm:text-sm" id="calendar-days-grid">
            <!-- Empty offset days -->
            <div class="h-14 rounded-xl opacity-30 flex items-center justify-center text-slate-400">۳۰</div>
            <div class="h-14 rounded-xl opacity-30 flex items-center justify-center text-slate-400">۳۱</div>
            
            <!-- Week 1 -->
            <button type="button" data-day="۱" data-weekday="دوشنبه" data-full-date="دوشنبه ۱ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۱</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۲" data-weekday="سه‌شنبه" data-full-date="سه‌شنبه ۲ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۲</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۳" data-weekday="چهارشنبه" data-full-date="چهارشنبه ۳ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۳</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۴" data-weekday="پنج‌شنبه" data-full-date="پنج‌شنبه ۴ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۴</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <div class="h-14 rounded-xl bg-slate-100/60 text-slate-400 flex flex-col items-center justify-center cursor-not-allowed text-xs">
              <span>۵</span>
              <span class="text-[9px] text-rose-500">تعطیل</span>
            </div>

            <!-- Week 2 -->
            <button type="button" data-day="۶" data-weekday="شنبه" data-full-date="شنبه ۶ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۶</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۷" data-weekday="یکشنبه" data-full-date="یکشنبه ۷ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۷</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۸" data-weekday="دوشنبه" data-full-date="دوشنبه ۸ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۸</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۹" data-weekday="سه‌شنبه" data-full-date="سه‌شنبه ۹ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۹</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۱۰" data-weekday="چهارشنبه" data-full-date="چهارشنبه ۱۰ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۱۰</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۱۱" data-weekday="پنج‌شنبه" data-full-date="پنج‌شنبه ۱۱ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۱۱</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <div class="h-14 rounded-xl bg-slate-100/60 text-slate-400 flex flex-col items-center justify-center cursor-not-allowed text-xs">
              <span>۱۲</span>
              <span class="text-[9px] text-rose-500">تعطیل</span>
            </div>

            <!-- Week 3 (Selected Day Included) -->
            <button type="button" data-day="۱۳" data-weekday="شنبه" data-full-date="شنبه ۱۳ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۱۳</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۱۴" data-weekday="یکشنبه" data-full-date="یکشنبه ۱۴ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۱۴</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۱۵" data-weekday="دوشنبه" data-full-date="دوشنبه ۱۵ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۱۵</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۱۶" data-weekday="سه‌شنبه" data-full-date="سه‌شنبه ۱۶ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۱۶</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            
            <!-- SELECTED ACTIVE DAY: Clean Rounded Square -->
            <button type="button" data-day="۱۷" data-weekday="چهارشنبه" data-full-date="چهارشنبه ۱۷ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-[#d23284] text-white font-bold shadow-md flex flex-col items-center justify-center ring-2 ring-[#d23284]/30 scale-[1.02] cursor-pointer">
              <span class="text-sm font-bold">۱۷</span>
              <span class="text-[10px] opacity-90 day-status-badge">انتخابی</span>
            </button>

            <button type="button" data-day="۱۸" data-weekday="پنج‌شنبه" data-full-date="پنج‌شنبه ۱۸ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۱۸</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <div class="h-14 rounded-xl bg-slate-100/60 text-slate-400 flex flex-col items-center justify-center cursor-not-allowed text-xs">
              <span>۱۹</span>
              <span class="text-[9px] text-rose-500">تعطیل</span>
            </div>

            <!-- Week 4 -->
            <button type="button" data-day="۲۰" data-weekday="شنبه" data-full-date="شنبه ۲۰ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۲۰</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۲۱" data-weekday="یکشنبه" data-full-date="یکشنبه ۲۱ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۲۱</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۲۲" data-weekday="دوشنبه" data-full-date="دوشنبه ۲۲ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۲۲</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۲۳" data-weekday="سه‌شنبه" data-full-date="سه‌شنبه ۲۳ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۲۳</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۲۴" data-weekday="چهارشنبه" data-full-date="چهارشنبه ۲۴ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۲۴</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <button type="button" data-day="۲۵" data-weekday="پنج‌شنبه" data-full-date="پنج‌شنبه ۲۵ اردیبهشت" class="cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer">
              <span class="font-semibold">۲۵</span>
              <span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>
            </button>
            <div class="h-14 rounded-xl bg-slate-100/60 text-slate-400 flex flex-col items-center justify-center cursor-not-allowed text-xs">
              <span>۲۶</span>
              <span class="text-[9px] text-rose-500">تعطیل</span>
            </div>
          </div>
        </div>

        <!-- Time Slots Card'''

content, c2 = re.subn(cal_old_regex, lambda m: cal_new, content, flags=re.DOTALL)
print(f"Updated Calendar: {c2} matches")

# 3. Update Time Slots Card (lines ~390-442)
time_old_regex = r'<!-- Time Slots Card \(Cleanly Separated Below Calendar\) -->.*?<!-- STEP 3: CLIENT IDENTITY'

time_new = '''<!-- Time Slots Card (Cleanly Separated Below Calendar) -->
        <div class="bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/40 shadow-sm space-y-6">
          <div class="flex items-center gap-2 pb-3 border-b border-slate-100">
            <span class="material-symbols-outlined text-[#b10e6b] text-[22px]">schedule</span>
            <h2 id="time-slot-heading" class="font-bold text-base sm:text-lg text-[#28161d]">انتخاب سانس زمانی برای چهارشنبه ۱۷ اردیبهشت</h2>
          </div>

          <!-- Morning Shift -->
          <div class="space-y-3">
            <span class="text-xs font-bold text-[#574048] block">سانس صبح (۱۰:۰۰ الی ۱۳:۳۰)</span>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
              <button type="button" data-time="۱۰:۰۰ صبح" class="time-slot-btn h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors cursor-pointer">
                <span>۱۰:۰۰ صبح</span>
                <span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded status-tag">آزاد</span>
              </button>
              <button type="button" data-time="۱۱:۰۰ صبح" class="time-slot-btn h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors cursor-pointer">
                <span>۱۱:۰۰ صبح</span>
                <span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded status-tag">آزاد</span>
              </button>
              <div class="h-11 px-3 rounded-xl border border-slate-100 bg-slate-100/60 flex items-center justify-between text-xs text-slate-400 cursor-not-allowed">
                <span class="line-through">۱۱:۳۰ صبح</span>
                <span class="text-[10px] text-rose-500">رزرو شد</span>
              </div>
              <button type="button" data-time="۱۲:۳۰ ظهر" class="time-slot-btn h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors cursor-pointer">
                <span>۱۲:۳۰ ظهر</span>
                <span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded status-tag">آزاد</span>
              </button>
            </div>
          </div>

          <!-- Evening Shift -->
          <div class="space-y-3 pt-3 border-t border-slate-100">
            <span class="text-xs font-bold text-[#574048] block">سانس عصر (۱۴:۳۰ الی ۱۹:۰۰)</span>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
              <!-- Selected Slot (Default Active) -->
              <button type="button" data-time="۱۴:۳۰ عصر" class="time-slot-btn h-11 px-3 rounded-xl border-2 border-[#d23284] bg-[#d23284] text-white flex items-center justify-between text-xs font-bold shadow-sm cursor-pointer">
                <span>۱۴:۳۰ عصر</span>
                <span class="material-symbols-outlined text-[16px] status-tag">check_circle</span>
              </button>
              <button type="button" data-time="۱۶:۰۰ عصر" class="time-slot-btn h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors cursor-pointer">
                <span>۱۶:۰۰ عصر</span>
                <span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded status-tag">آزاد</span>
              </button>
              <div class="h-11 px-3 rounded-xl border border-slate-100 bg-slate-100/60 flex items-center justify-between text-xs text-slate-400 cursor-not-allowed">
                <span class="line-through">۱۷:۳۰ عصر</span>
                <span class="text-[10px] text-rose-500">رزرو شد</span>
              </div>
              <button type="button" data-time="۱۹:۰۰ عصر" class="time-slot-btn h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors cursor-pointer">
                <span>۱۹:۰۰ عصر</span>
                <span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded status-tag">آزاد</span>
              </button>
            </div>
          </div>
        </div>

        <!-- STEP 3: CLIENT IDENTITY'''

content, c3 = re.subn(time_old_regex, lambda m: time_new, content, flags=re.DOTALL)
print(f"Updated Time Slots: {c3} matches")

# 4. Update Left Invoice Card (lines ~565-630)
invoice_old_regex = r'<!-- LEFT COLUMN: Transparent Invoice Card.*?<!-- Final Confirm Action -->\s*<div class="pt-2">.*?</div>\s*</div>\s*</div>'

invoice_new = '''<!-- LEFT COLUMN: Transparent Invoice Card (lg:col-span-4 sticky top-24) -->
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
              <span id="invoice-date" class="font-bold text-[#28161d]">چهارشنبه ۱۷ اردیبهشت</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-dashed border-slate-200">
              <span class="text-[#574048]">ساعت حضور:</span>
              <span id="invoice-time" class="font-bold text-[#28161d]">۱۴:۳۰ عصر</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-dashed border-slate-200">
              <span class="text-[#574048]">مستر مسئول:</span>
              <span id="invoice-master" class="font-bold text-[#28161d]">نگار رحیمی</span>
            </div>
            <div class="flex items-center justify-between py-2 border-b border-dashed border-slate-200">
              <span class="text-[#574048]">شعبه سالن:</span>
              <span id="invoice-branch" class="font-bold text-[#28161d]">فرشته (رز گلد)</span>
            </div>
          </div>

          <!-- Pricing Breakdown -->
          <div class="space-y-2 pt-2 border-t border-slate-100 text-xs sm:text-sm">
            <div class="flex items-center justify-between text-[#574048]">
              <span>هزینه پایه تخمینی خدمت:</span>
              <span id="invoice-base-price" class="font-semibold text-[#28161d]">۲,۸۵۰,۰۰۰ تومان</span>
            </div>
            <div class="flex items-center justify-between text-[#b10e6b] font-bold">
              <span>مبلغ بیعانه تضمین صندلی:</span>
              <span id="invoice-deposit">۴۰۰,۰۰۰ تومان</span>
            </div>
            <div class="flex items-center justify-between text-[#574048] text-xs">
              <span>مانده تسویه در سالن:</span>
              <span id="invoice-balance">۲,۴۵۰,۰۰۰ تومان</span>
            </div>
          </div>

          <!-- Trust & Guarantee -->
          <div class="bg-[#fff8fa] p-3 rounded-xl border border-[#debec8]/40 flex items-center gap-2.5 text-xs text-[#b10e6b] font-semibold">
            <span class="material-symbols-outlined text-[18px]">verified_user</span>
            <span>تضمین ۱۰۰٪ سلامت مو با گارانتی ترمیم رایگان</span>
          </div>

          <!-- Final Confirm Action -->
          <div class="pt-2">
            <button type="button" id="finalConfirmBtn" class="btn btn-primary w-full h-12 rounded-xl text-sm font-bold shadow-md flex items-center justify-center gap-2 whitespace-nowrap cursor-pointer active:scale-98 transition-all">
              <span class="material-symbols-outlined text-[18px]">lock</span>
              <span id="finalConfirmBtnText">تایید نهایی و پرداخت بیعانه (۴۰۰,۰۰۰ تومان)</span>
            </button>
            <p class="text-[11px] text-[#574048] text-center mt-2">
              قابلیت کنسلی و استرداد کامل تا ۲۴ ساعت قبل از نوبت
            </p>
          </div>

        </div>
      </div>'''

content, c4 = re.subn(invoice_old_regex, lambda m: invoice_new, content, flags=re.DOTALL)
print(f"Updated Left Invoice Card: {c4} matches")

# 5. Add Interactive Modal for Changing Service & Master before </main>
modal_markup = '''
    <!-- Service & Master Selection Modal -->
    <div id="serviceMasterModal" class="fixed inset-0 z-50 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4 hidden">
      <div class="bg-white rounded-2xl max-w-lg w-full p-6 space-y-5 border border-slate-200 shadow-2xl text-right animate-in fade-in zoom-in-95 duration-200">
        
        <div class="flex items-center justify-between pb-3 border-b border-slate-100">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[#d23284] text-[22px]">tune</span>
            <h3 class="font-bold text-base text-slate-800">تغییر خدمت برگزیده و مستر متخصص</h3>
          </div>
          <button type="button" id="btn-close-service-modal" class="w-8 h-8 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-600 flex items-center justify-center cursor-pointer transition-colors">
            <span class="material-symbols-outlined text-[18px]">close</span>
          </button>
        </div>

        <!-- Service Picker -->
        <div class="space-y-2">
          <label class="block text-xs font-bold text-slate-700">انتخاب لاین تخصصی مو:</label>
          <div class="space-y-2" id="modal-service-options">
            <label class="cursor-pointer rounded-xl p-3 border-2 border-[#d23284] bg-[#fff5f8] flex items-center justify-between gap-3 text-xs transition-all">
              <div class="flex items-center gap-2">
                <input type="radio" name="modal_service" value="keratin_gold" checked class="sr-only" />
                <span class="font-bold text-[#d23284]">کراتین و صافی شیشه‌ای ابریشمی (گلس هیر)</span>
              </div>
              <span class="text-xs font-semibold text-slate-600">۲,۸۵۰,۰۰۰ تومان</span>
            </label>

            <label class="cursor-pointer rounded-xl p-3 border border-slate-200 hover:border-[#d23284] bg-white flex items-center justify-between gap-3 text-xs transition-all">
              <div class="flex items-center gap-2">
                <input type="radio" name="modal_service" value="nanobotox_olaplex" class="sr-only" />
                <span class="font-bold text-slate-800">نانوبوتاکس + اولاپلکس تراپی ترکیبی (VIP)</span>
              </div>
              <span class="text-xs font-semibold text-slate-600">۲,۸۰۰,۰۰۰ تومان</span>
            </label>

            <label class="cursor-pointer rounded-xl p-3 border border-slate-200 hover:border-[#d23284] bg-white flex items-center justify-between gap-3 text-xs transition-all">
              <div class="flex items-center gap-2">
                <input type="radio" name="modal_service" value="balayage_russian" class="sr-only" />
                <span class="font-bold text-slate-800">بالیاژ روسی و کالرملتینگ ژورنالی</span>
              </div>
              <span class="text-xs font-semibold text-slate-600">۳,۶۰۰,۰۰۰ تومان</span>
            </label>

            <label class="cursor-pointer rounded-xl p-3 border border-slate-200 hover:border-[#d23284] bg-white flex items-center justify-between gap-3 text-xs transition-all">
              <div class="flex items-center gap-2">
                <input type="radio" name="modal_service" value="protein_cold" class="sr-only" />
                <span class="font-bold text-slate-800">پروتئین‌تراپی سرد و کلاژن‌تراپی روسی</span>
              </div>
              <span class="text-xs font-semibold text-slate-600">۲,۱۵۰,۰۰۰ تومان</span>
            </label>

            <label class="cursor-pointer rounded-xl p-3 border border-slate-200 hover:border-[#d23284] bg-white flex items-center justify-between gap-3 text-xs transition-all">
              <div class="flex items-center gap-2">
                <input type="radio" name="modal_service" value="filler_silk" class="sr-only" />
                <span class="font-bold text-slate-800">فیلرتراپی ابریشم و خاویارتراپی (بلک گلد)</span>
              </div>
              <span class="text-xs font-semibold text-slate-600">۱,۹۵۰,۰۰۰ تومان</span>
            </label>
          </div>
        </div>

        <!-- Master Picker -->
        <div class="space-y-2 pt-2 border-t border-slate-100">
          <label class="block text-xs font-bold text-slate-700">انتخاب مستر متخصص:</label>
          <div class="grid grid-cols-1 sm:grid-cols-3 gap-2" id="modal-master-options">
            <label class="cursor-pointer rounded-xl p-2.5 border-2 border-[#d23284] bg-[#fff5f8] text-center text-xs transition-all flex flex-col items-center gap-1">
              <input type="radio" name="modal_master" value="negar" checked class="sr-only" />
              <span class="font-bold text-[#d23284]">نگار رحیمی</span>
              <span class="text-[10px] text-slate-500">مستر ارشد احیا</span>
            </label>
            <label class="cursor-pointer rounded-xl p-2.5 border border-slate-200 hover:border-[#d23284] bg-white text-center text-xs transition-all flex flex-col items-center gap-1">
              <input type="radio" name="modal_master" value="sogand" class="sr-only" />
              <span class="font-bold text-slate-800">استاد سوگند احمدی</span>
              <span class="text-[10px] text-slate-500">مدیریت آکادمی</span>
            </label>
            <label class="cursor-pointer rounded-xl p-2.5 border border-slate-200 hover:border-[#d23284] bg-white text-center text-xs transition-all flex flex-col items-center gap-1">
              <input type="radio" name="modal_master" value="mona" class="sr-only" />
              <span class="font-bold text-slate-800">مونا کاظمی</span>
              <span class="text-[10px] text-slate-500">تکنیک روسی</span>
            </label>
          </div>
        </div>

        <div class="pt-3 border-t border-slate-100 flex items-center justify-end gap-3">
          <button type="button" id="btn-cancel-service-modal" class="btn btn-outline h-10 px-4 rounded-xl text-xs font-semibold">
            انصراف
          </button>
          <button type="button" id="btn-save-service-modal" class="btn btn-primary h-10 px-5 rounded-xl text-xs font-bold shadow-sm">
            تایید و اعمال انتخاب
          </button>
        </div>

      </div>
    </div>
'''

if '</main>' in content and 'id="serviceMasterModal"' not in content:
    content = content.replace('</main>', modal_markup + '\n  </main>')
    print("Added serviceMasterModal before </main>")

# 6. Update scripts at bottom of booking.html
old_script_regex = r'<script>\s*document\.addEventListener\(\'DOMContentLoaded\', \(\) => \{.*?<\/script>'

new_script = '''<script>
    document.addEventListener('DOMContentLoaded', () => {
      // 1. Service Data & State
      const servicesCatalog = {
        'keratin_gold': {
          title: 'کراتین و صافی شیشه‌ای ابریشمی (گلس هیر لوکس)',
          priceRaw: 2850000,
          priceFormatted: '۲,۸۵۰,۰۰۰ تومان',
          depositRaw: 400000,
          depositFormatted: '۴۰۰,۰۰۰ تومان',
          balanceFormatted: '۲,۴۵۰,۰۰۰ تومان'
        },
        'nanobotox_olaplex': {
          title: 'نانوبوتاکس + اولاپلکس تراپی ترکیبی (VIP)',
          priceRaw: 2800000,
          priceFormatted: '۲,۸۰۰,۰۰۰ تومان',
          depositRaw: 400000,
          depositFormatted: '۴۰۰,۰۰۰ تومان',
          balanceFormatted: '۲,۴۰۰,۰۰۰ تومان'
        },
        'balayage_russian': {
          title: 'بالیاژ روسی و کالرملتینگ ژورنالی',
          priceRaw: 3600000,
          priceFormatted: '۳,۶۰۰,۰۰۰ تومان',
          depositRaw: 500000,
          depositFormatted: '۵۰۰,۰۰۰ تومان',
          balanceFormatted: '۳,۱۰۰,۰۰۰ تومان'
        },
        'protein_cold': {
          title: 'پروتئین‌تراپی سرد و کلاژن‌تراپی روسی',
          priceRaw: 2150000,
          priceFormatted: '۲,۱۵۰,۰۰۰ تومان',
          depositRaw: 300000,
          depositFormatted: '۳۰۰,۰۰۰ تومان',
          balanceFormatted: '۱,۸۵۰,۰۰۰ تومان'
        },
        'filler_silk': {
          title: 'فیلرتراپی ابریشم و خاویارتراپی (بلک گلد)',
          priceRaw: 1950000,
          priceFormatted: '۱,۹۵۰,۰۰۰ تومان',
          depositRaw: 300000,
          depositFormatted: '۳۰۰,۰۰۰ تومان',
          balanceFormatted: '۱,۶۵۰,۰۰۰ تومان'
        }
      };

      const mastersCatalog = {
        'negar': 'نگار رحیمی (مستر ارشد احیا و صافی)',
        'sogand': 'استاد سوگند احمدی (مدیریت آکادمی)',
        'mona': 'مونا کاظمی (متخصص تکنیک روسی)'
      };

      let currentServiceKey = 'keratin_gold';
      let currentMasterKey = 'negar';
      let selectedDate = 'چهارشنبه ۱۷ اردیبهشت';
      let selectedTime = '۱۴:۳۰ عصر';

      // Elements
      const headerServiceEl = document.getElementById('header-service-title');
      const headerMasterEl = document.getElementById('header-master-title');
      const invoiceDateEl = document.getElementById('invoice-date');
      const invoiceTimeEl = document.getElementById('invoice-time');
      const invoiceMasterEl = document.getElementById('invoice-master');
      const invoiceBasePriceEl = document.getElementById('invoice-base-price');
      const invoiceDepositEl = document.getElementById('invoice-deposit');
      const invoiceBalanceEl = document.getElementById('invoice-balance');
      const finalConfirmBtnText = document.getElementById('finalConfirmBtnText');
      const timeSlotHeading = document.getElementById('time-slot-heading');

      function updateServiceDisplay() {
        const s = servicesCatalog[currentServiceKey] || servicesCatalog['keratin_gold'];
        const masterName = mastersCatalog[currentMasterKey] || 'نگار رحیمی';

        if (headerServiceEl) headerServiceEl.textContent = s.title;
        if (headerMasterEl) headerMasterEl.textContent = `مستر متخصص: ${masterName}`;
        if (invoiceMasterEl) invoiceMasterEl.textContent = masterName.split('(')[0].trim();
        if (invoiceBasePriceEl) invoiceBasePriceEl.textContent = s.priceFormatted;
        if (invoiceDepositEl) invoiceDepositEl.textContent = s.depositFormatted;
        if (invoiceBalanceEl) invoiceBalanceEl.textContent = s.balanceFormatted;
        if (finalConfirmBtnText) finalConfirmBtnText.textContent = `تایید نهایی و پرداخت بیعانه (${s.depositFormatted})`;
      }

      // Check if arriving from hair-quiz.html
      const savedQuiz = localStorage.getItem('selectedQuizFormula');
      if (savedQuiz) {
        try {
          const q = JSON.parse(savedQuiz);
          if (q.formulaTitle) {
            // Find best matching key or custom
            if (q.formulaTitle.includes('نانوبوتاکس')) currentServiceKey = 'nanobotox_olaplex';
            else if (q.formulaTitle.includes('نانوکراتین')) currentServiceKey = 'keratin_gold';
            else if (q.formulaTitle.includes('پروتئین')) currentServiceKey = 'protein_cold';
            else if (q.formulaTitle.includes('فیلرتراپی')) currentServiceKey = 'filler_silk';
            updateServiceDisplay();
          }
        } catch (e) {
          console.warn('Quiz load error:', e);
        }
      }

      // 2. Interactive Calendar Days Selection
      const calDayBtns = document.querySelectorAll('.cal-day-btn');
      calDayBtns.forEach(btn => {
        btn.addEventListener('click', () => {
          const fullDate = btn.dataset.fullDate || `${btn.dataset.weekday} ${btn.dataset.day} اردیبهشت`;
          selectedDate = fullDate;

          calDayBtns.forEach(b => {
            const isTarget = (b === btn);
            if (isTarget) {
              b.className = 'cal-day-btn h-14 rounded-xl bg-[#d23284] text-white font-bold shadow-md flex flex-col items-center justify-center ring-2 ring-[#d23284]/30 scale-[1.02] cursor-pointer transition-all';
              b.innerHTML = `<span class="text-sm font-bold">${b.dataset.day}</span><span class="text-[10px] opacity-90 day-status-badge">انتخابی</span>`;
            } else {
              b.className = 'cal-day-btn h-14 rounded-xl bg-slate-50 hover:bg-pink-50 border border-slate-100 flex flex-col items-center justify-center text-slate-800 transition-all cursor-pointer';
              b.innerHTML = `<span class="font-semibold">${b.dataset.day}</span><span class="w-1.5 h-1.5 rounded-full bg-teal-600 mt-1"></span>`;
            }
          });

          // Update Time Slot Heading
          if (timeSlotHeading) {
            timeSlotHeading.textContent = `انتخاب سانس زمانی برای ${fullDate}`;
          }

          // Update Invoice Date
          if (invoiceDateEl) {
            invoiceDateEl.textContent = fullDate;
          }
        });
      });

      // Month Navigation Toggles
      const btnPrevMonth = document.getElementById('btn-prev-month');
      const btnNextMonth = document.getElementById('btn-next-month');
      const monthHeading = document.getElementById('calendar-month-heading');
      const monthBadge = document.getElementById('current-month-badge');
      let currentMonthIndex = 0; // 0 = اردیبهشت, 1 = خرداد
      const months = ['اردیبهشت ۱۴۰۳', 'خرداد ۱۴۰۳'];

      function setMonth(idx) {
        currentMonthIndex = idx;
        const name = months[idx];
        if (monthHeading) monthHeading.textContent = `تقویم نوبت‌های ${name}`;
        if (monthBadge) monthBadge.textContent = name;
      }

      if (btnPrevMonth) btnPrevMonth.addEventListener('click', () => setMonth(0));
      if (btnNextMonth) btnNextMonth.addEventListener('click', () => setMonth(1));

      // 3. Interactive Time Slots Selection
      const timeSlotBtns = document.querySelectorAll('.time-slot-btn');
      timeSlotBtns.forEach(btn => {
        btn.addEventListener('click', () => {
          const t = btn.dataset.time || btn.querySelector('span:first-child')?.textContent || '';
          selectedTime = t;

          timeSlotBtns.forEach(b => {
            const isTarget = (b === btn);
            const slotTime = b.dataset.time || b.querySelector('span:first-child')?.textContent || '';
            if (isTarget) {
              b.className = 'time-slot-btn h-11 px-3 rounded-xl border-2 border-[#d23284] bg-[#d23284] text-white flex items-center justify-between text-xs font-bold shadow-sm cursor-pointer transition-all';
              b.innerHTML = `<span>${slotTime}</span><span class="material-symbols-outlined text-[16px] status-tag">check_circle</span>`;
            } else {
              b.className = 'time-slot-btn h-11 px-3 rounded-xl border border-slate-200 hover:border-[#d23284] bg-slate-50 hover:bg-pink-50 flex items-center justify-between text-xs font-semibold text-slate-800 transition-colors cursor-pointer';
              b.innerHTML = `<span>${slotTime}</span><span class="text-[10px] text-teal-700 bg-teal-50 px-1.5 py-0.5 rounded status-tag">آزاد</span>`;
            }
          });

          // Update Invoice Time
          if (invoiceTimeEl) {
            invoiceTimeEl.textContent = t;
          }
        });
      });

      // 4. Service & Master Modal Wiring
      const modal = document.getElementById('serviceMasterModal');
      const btnOpenModal = document.getElementById('btn-open-service-modal');
      const btnCloseModal = document.getElementById('btn-close-service-modal');
      const btnCancelModal = document.getElementById('btn-cancel-service-modal');
      const btnSaveModal = document.getElementById('btn-save-service-modal');

      function openModal() {
        if (!modal) return;
        modal.classList.remove('hidden');
      }

      function closeModal() {
        if (!modal) return;
        modal.classList.add('hidden');
      }

      if (btnOpenModal) btnOpenModal.addEventListener('click', openModal);
      if (btnCloseModal) btnCloseModal.addEventListener('click', closeModal);
      if (btnCancelModal) btnCancelModal.addEventListener('click', closeModal);

      // Modal options selection styling
      const serviceLabels = document.querySelectorAll('#modal-service-options label');
      serviceLabels.forEach(lbl => {
        lbl.addEventListener('click', () => {
          serviceLabels.forEach(l => {
            const isT = (l === lbl);
            const input = l.querySelector('input');
            const title = l.querySelector('span:first-of-type');
            if (isT) {
              l.className = 'cursor-pointer rounded-xl p-3 border-2 border-[#d23284] bg-[#fff5f8] flex items-center justify-between gap-3 text-xs transition-all';
              if (title) title.className = 'font-bold text-[#d23284]';
              if (input) input.checked = true;
            } else {
              l.className = 'cursor-pointer rounded-xl p-3 border border-slate-200 hover:border-[#d23284] bg-white flex items-center justify-between gap-3 text-xs transition-all';
              if (title) title.className = 'font-bold text-slate-800';
              if (input) input.checked = false;
            }
          });
        });
      });

      const masterLabels = document.querySelectorAll('#modal-master-options label');
      masterLabels.forEach(lbl => {
        lbl.addEventListener('click', () => {
          masterLabels.forEach(l => {
            const isT = (l === lbl);
            const input = l.querySelector('input');
            const title = l.querySelector('span:first-of-type');
            if (isT) {
              l.className = 'cursor-pointer rounded-xl p-2.5 border-2 border-[#d23284] bg-[#fff5f8] text-center text-xs transition-all flex flex-col items-center gap-1';
              if (title) title.className = 'font-bold text-[#d23284]';
              if (input) input.checked = true;
            } else {
              l.className = 'cursor-pointer rounded-xl p-2.5 border border-slate-200 hover:border-[#d23284] bg-white text-center text-xs transition-all flex flex-col items-center gap-1';
              if (title) title.className = 'font-bold text-slate-800';
              if (input) input.checked = false;
            }
          });
        });
      });

      if (btnSaveModal) {
        btnSaveModal.addEventListener('click', () => {
          const selectedServiceInput = document.querySelector('input[name="modal_service"]:checked');
          const selectedMasterInput = document.querySelector('input[name="modal_master"]:checked');

          if (selectedServiceInput) currentServiceKey = selectedServiceInput.value;
          if (selectedMasterInput) currentMasterKey = selectedMasterInput.value;

          updateServiceDisplay();
          closeModal();
        });
      }

      // 5. Nobat.ir Style OTP Verification
      const btnSendOtp = document.getElementById('btn-send-booking-otp');
      const btnVerifyOtp = document.getElementById('btn-verify-booking-otp');
      const otpBox = document.getElementById('booking-otp-box');
      const otpInputs = document.querySelectorAll('.b-otp-input');
      const statusMsg = document.getElementById('otp-status-msg');
      const clientPhoneInput = document.getElementById('client-phone');
      const clientNameInput = document.getElementById('client-name');
      const finalConfirmBtn = document.getElementById('finalConfirmBtn');

      let isVerified = true;

      if (btnSendOtp) {
        btnSendOtp.addEventListener('click', () => {
          const phone = clientPhoneInput ? clientPhoneInput.value.trim() : '';
          if (!Security.validateIranianMobile(phone)) {
            alert('لطفاً یک شماره همراه معتبر ایرانی (مانند ۰۹۱۲۳۴۵۶۷۸۹) وارد فرمایید.');
            return;
          }
          otpBox.classList.remove('hidden');
          statusMsg.innerHTML = '<span class="text-amber-600">کد تایید پیامک شد. لطفاً ۵ رقم را وارد کنید.</span>';
          if (otpInputs[0]) otpInputs[0].focus();
        });
      }

      if (btnVerifyOtp) {
        btnVerifyOtp.addEventListener('click', () => {
          isVerified = true;
          statusMsg.innerHTML = '<span class="text-emerald-700 flex items-center gap-1 font-bold"><span class="material-symbols-outlined text-[16px] text-emerald-600">check_circle</span>شماره موبایل تایید شد (نوبت آماده ثبت نهایی است)</span>';
        });
      }

      otpInputs.forEach((input, index) => {
        input.addEventListener('input', (e) => {
          if (e.target.value.length === 1 && index < otpInputs.length - 1) {
            otpInputs[index + 1].focus();
          }
        });
        input.addEventListener('keydown', (e) => {
          if (e.key === 'Backspace' && !e.target.value && index > 0) {
            otpInputs[index - 1].focus();
          }
        });
      });

      // 6. Final Confirmation & Booking Redirection
      if (finalConfirmBtn) {
        finalConfirmBtn.addEventListener('click', (e) => {
          e.preventDefault();
          const name = clientNameInput ? clientNameInput.value.trim() : '';
          const phone = clientPhoneInput ? clientPhoneInput.value.trim() : '';

          if (name.length < 3) {
            alert('لطفاً نام و نام خانوادگی مراجع را کامل (حداقل ۳ حرف) وارد نمایید.');
            return;
          }

          if (!Security.validateIranianMobile(phone)) {
            alert('لطفاً شماره تلفن همراه معتبر ۱۱ رقمی وارد نمایید.');
            return;
          }

          // Conforms to SOG-XXXXXX format
          const rawCode = 'SOG-' + Math.floor(100000 + Math.random() * 900000);
          const persianCode = Security.toPersianDigits(rawCode);

          const s = servicesCatalog[currentServiceKey] || servicesCatalog['keratin_gold'];
          const appointmentData = {
            trackingCode: rawCode,
            persianTrackingCode: persianCode,
            clientName: name,
            clientPhone: phone,
            serviceTitle: s.title,
            masterName: mastersCatalog[currentMasterKey] || 'نگار رحیمی',
            date: selectedDate,
            time: selectedTime,
            depositFormatted: s.depositFormatted,
            totalPriceFormatted: s.priceFormatted
          };

          try {
            localStorage.setItem('sogand_active_booking', JSON.stringify(appointmentData));
          } catch(err) {
            console.warn(err);
          }

          alert(`نوبت شما با موفقیت رزرو شد!\nتاریخ: ${selectedDate} ساعت: ${selectedTime}\nکد رهگیری: ${persianCode}\nدر حال انتقال به درگاه پرداخت بیعانه...`);
          window.location.href = 'payment-callback.html';
        });
      }

      // Initial execution
      updateServiceDisplay();
    });
  </script>'''

content, c5 = re.subn(old_script_regex, lambda m: new_script, content, flags=re.DOTALL)
print(f"Updated booking JavaScript: {c5} matches")

with open('frontend/booking.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: booking.html updated!")
