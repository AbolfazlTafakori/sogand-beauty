with open('frontend/booking.html', 'r', encoding='utf-8') as f:
    text = f.read()

target_start = '<!-- Calendar Days of Week Header -->'
target_end = '<!-- Time Slots Card (Cleanly Separated Below Calendar) -->'

idx1 = text.find(target_start)
idx2 = text.find(target_end)

if idx1 == -1 or idx2 == -1:
    raise Exception(f"Indices not found: idx1={idx1}, idx2={idx2}")

replacement = '''<!-- 2. TWO-COLUMN SPLIT (12-Column CSS Grid) -->
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start w-full">
      
      <!-- RIGHT COLUMN: Calendar & Time Slots (lg:col-span-8) -->
      <div class="lg:col-span-8 space-y-6">
        
        <!-- Calendar Card -->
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

        '''

text = text[:idx1] + replacement + text[idx2:]

with open('frontend/booking.html', 'w', encoding='utf-8') as f:
    f.write(text)

print("SUCCESS: Calendar card replaced cleanly!")
