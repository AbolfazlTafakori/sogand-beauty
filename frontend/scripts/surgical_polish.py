# -*- coding: utf-8 -*-
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

FRONTEND_DIR = os.path.abspath('c:/Users/Abolfazl/Desktop/Sogand Salon/frontend')

def polish_booking_step3():
    booking_path = os.path.join(FRONTEND_DIR, 'booking.html')
    with open(booking_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Step 3 Polish: Mobile input + button alignment, OTP box 5-digit styling
    step3_pattern = r'<!-- STEP 3: CLIENT IDENTITY & QUICK NOBAT\.IR-STYLE OTP VERIFICATION -->.*?<!-- Consultation & Upload Box -->'
    
    new_step3 = '''<!-- STEP 3: CLIENT IDENTITY & QUICK NOBAT.IR-STYLE OTP VERIFICATION -->
        <div id="step-3-client-info" class="bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/60 shadow-sm space-y-6 text-right">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-[#b10e6b] text-[22px]">how_to_reg</span>
              <h2 class="font-bold text-base sm:text-lg text-[#28161d]">مرحله ۳: مشخصات مراجع و تایید هویت سریع پیامکی</h2>
            </div>
            <span class="px-2.5 py-0.5 rounded-full bg-pink-50 text-[#d23284] text-xs font-bold border border-pink-100 whitespace-nowrap">
              تایید فوری ۲ دقیقه‌ای
            </span>
          </div>

          <!-- Informative Helper Note (Nobat.ir Style) -->
          <div class="p-3.5 rounded-xl bg-pink-50/70 border border-pink-200/60 flex items-start gap-3 text-xs sm:text-sm text-slate-700 leading-relaxed">
            <span class="material-symbols-outlined text-[#d23284] text-[20px] shrink-0 mt-0.5">verified_user</span>
            <p>
              با تایید شماره موبایل، نوبت شما ثبت شده و حساب کاربری شما برای پیگیری نوبت، خرید محصولات و دوره‌ها به صورت خودکار فعال می‌شود.
            </p>
          </div>

          <!-- Name & Phone Fields -->
          <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
            <div class="space-y-1.5">
              <label for="client-name" class="block text-xs sm:text-sm font-bold text-slate-800">
                نام و نام خانوادگی مراجع <span class="text-rose-500">*</span>
              </label>
              <input 
                type="text" 
                id="client-name" 
                name="client-name" 
                placeholder="مثال: سارا محمدی" 
                value="سارا محمدی" 
                required 
                class="w-full h-[42px] px-3.5 rounded-xl border border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 outline-none text-slate-800 text-sm transition-all"
              />
            </div>

            <div class="space-y-1.5">
              <label for="client-phone" class="block text-xs sm:text-sm font-bold text-slate-800">
                شماره تلفن همراه <span class="text-rose-500">*</span>
              </label>
              <div class="flex flex-col sm:flex-row items-stretch sm:items-end gap-3">
                <input 
                  type="tel" 
                  id="client-phone" 
                  name="client-phone" 
                  dir="ltr" 
                  placeholder="09123456789" 
                  value="09123456789" 
                  maxlength="11" 
                  required 
                  class="flex-1 h-[42px] px-3.5 rounded-xl border border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 outline-none text-left font-mono text-sm transition-all"
                />
                <button 
                  type="button" 
                  id="btn-send-booking-otp" 
                  class="h-[42px] px-4 rounded-xl bg-pink-50 hover:bg-[#ffe8ee] border border-[#d23284]/30 text-[#d23284] text-xs font-bold whitespace-nowrap transition-all flex items-center justify-center gap-1.5 shadow-sm shrink-0"
                >
                  <span class="material-symbols-outlined text-[16px]">sms</span>
                  <span>ارسال کد تایید سریع</span>
                </button>
              </div>
            </div>
          </div>

          <!-- Inline 5-Digit OTP Verification Box (Interactive) -->
          <div id="booking-otp-box" class="p-5 rounded-2xl bg-[#fffbfc] border border-[#debec8]/60 space-y-4">
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-2">
                <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                <span class="text-xs font-bold text-slate-800">کد ۵ رقمی تایید پیامک شده را وارد کنید:</span>
              </div>
              <div class="flex items-center gap-1 text-xs text-slate-500 font-mono">
                <span class="material-symbols-outlined text-[16px]">timer</span>
                <span id="booking-timer">01:59</span>
              </div>
            </div>

            <!-- 5 Digits Container (Strict dir="ltr" flex items-center justify-center gap-3 my-4) -->
            <div class="dir-ltr flex items-center justify-center gap-3 my-4" dir="ltr">
              <input type="text" maxlength="1" inputmode="numeric" class="b-otp-input w-12 h-14 rounded-xl border-2 border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 text-center font-bold text-lg outline-none bg-white transition-all shadow-xs" value="7" />
              <input type="text" maxlength="1" inputmode="numeric" class="b-otp-input w-12 h-14 rounded-xl border-2 border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 text-center font-bold text-lg outline-none bg-white transition-all shadow-xs" value="3" />
              <input type="text" maxlength="1" inputmode="numeric" class="b-otp-input w-12 h-14 rounded-xl border-2 border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 text-center font-bold text-lg outline-none bg-white transition-all shadow-xs" value="9" />
              <input type="text" maxlength="1" inputmode="numeric" class="b-otp-input w-12 h-14 rounded-xl border-2 border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 text-center font-bold text-lg outline-none bg-white transition-all shadow-xs" value="1" />
              <input type="text" maxlength="1" inputmode="numeric" class="b-otp-input w-12 h-14 rounded-xl border-2 border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 text-center font-bold text-lg outline-none bg-white transition-all shadow-xs" value="5" />
            </div>

            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs pt-1 border-t border-slate-100">
              <span id="otp-status-msg" class="text-emerald-700 font-semibold flex items-center gap-1">
                <span class="material-symbols-outlined text-[16px] text-emerald-600">check_circle</span>
                شماره موبایل با موفقیت تایید شد (حساب کاربری فعال است)
              </span>
              <button type="button" id="btn-verify-booking-otp" class="btn btn-secondary h-8 px-3.5 rounded-lg text-xs font-bold self-end sm:self-auto whitespace-nowrap">
                بررسی مجدد کد
              </button>
            </div>
          </div>
        </div>

        <!-- Consultation & Upload Box -->'''

    content = re.sub(step3_pattern, new_step3, content, flags=re.DOTALL)
    with open(booking_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("✓ booking.html Step 3 surgically polished.")

if __name__ == '__main__':
    polish_booking_step3()
