# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('c:/Users/Abolfazl/Desktop/Sogand Salon/frontend/booking.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Let's inspect where to insert the Step 3 OTP block
target_marker = '<!-- Consultation & Upload Box -->'
step3_otp_block = '''<!-- STEP 3: CLIENT IDENTITY & QUICK NOBAT.IR-STYLE OTP VERIFICATION -->
        <div id="step-3-client-info" class="bg-white p-6 sm:p-8 rounded-2xl border border-[#debec8]/60 shadow-sm space-y-6 text-right">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <div class="flex items-center gap-2">
              <span class="material-symbols-outlined text-[#b10e6b] text-[22px]">how_to_reg</span>
              <h2 class="font-bold text-base sm:text-lg text-[#28161d]">مرحله ۳: مشخصات مراجع و تایید هویت سریع پیامکی</h2>
            </div>
            <span class="px-2.5 py-0.5 rounded-full bg-pink-50 text-[#d23284] text-xs font-bold border border-pink-100">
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
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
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
                class="w-full h-11 px-3.5 rounded-xl border border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 outline-none text-slate-800 text-sm transition-all"
              />
            </div>

            <div class="space-y-1.5">
              <label for="client-phone" class="block text-xs sm:text-sm font-bold text-slate-800">
                شماره تلفن همراه <span class="text-rose-500">*</span>
              </label>
              <div class="flex gap-2">
                <input 
                  type="tel" 
                  id="client-phone" 
                  name="client-phone" 
                  dir="ltr" 
                  placeholder="09123456789" 
                  value="09123456789" 
                  maxlength="11" 
                  required 
                  class="flex-1 h-11 px-3.5 rounded-xl border border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 outline-none text-left font-mono text-sm transition-all"
                />
                <button 
                  type="button" 
                  id="btn-send-booking-otp" 
                  class="h-11 px-3.5 rounded-xl bg-pink-50 hover:bg-[#ffe8ee] border border-[#d23284]/30 text-[#d23284] text-xs font-bold whitespace-nowrap transition-all flex items-center gap-1.5 shadow-sm"
                >
                  <span class="material-symbols-outlined text-[16px]">sms</span>
                  <span>ارسال کد تایید سریع</span>
                </button>
              </div>
            </div>
          </div>

          <!-- Inline 5-Digit OTP Verification Box (Interactive) -->
          <div id="booking-otp-box" class="p-4 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-4">
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-2">
                <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                <span class="text-xs font-bold text-slate-800">کد تایید ۵ رقمی پیامک شده را وارد کنید:</span>
              </div>
              <div class="flex items-center gap-1 text-xs text-slate-500 font-mono">
                <span class="material-symbols-outlined text-[16px]">timer</span>
                <span id="booking-timer">01:59</span>
              </div>
            </div>

            <div class="flex items-center justify-center gap-2.5 sm:gap-3" dir="ltr">
              <input type="text" maxlength="1" inputmode="numeric" class="b-otp-input w-10 h-12 sm:w-12 sm:h-12 rounded-xl border-2 border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 text-center font-bold text-lg outline-none bg-white transition-all" value="7" />
              <input type="text" maxlength="1" inputmode="numeric" class="b-otp-input w-10 h-12 sm:w-12 sm:h-12 rounded-xl border-2 border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 text-center font-bold text-lg outline-none bg-white transition-all" value="3" />
              <input type="text" maxlength="1" inputmode="numeric" class="b-otp-input w-10 h-12 sm:w-12 sm:h-12 rounded-xl border-2 border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 text-center font-bold text-lg outline-none bg-white transition-all" value="9" />
              <input type="text" maxlength="1" inputmode="numeric" class="b-otp-input w-10 h-12 sm:w-12 sm:h-12 rounded-xl border-2 border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 text-center font-bold text-lg outline-none bg-white transition-all" value="1" />
              <input type="text" maxlength="1" inputmode="numeric" class="b-otp-input w-10 h-12 sm:w-12 sm:h-12 rounded-xl border-2 border-slate-200 focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 text-center font-bold text-lg outline-none bg-white transition-all" value="5" />
            </div>

            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 text-xs pt-1">
              <span id="otp-status-msg" class="text-emerald-700 font-semibold flex items-center gap-1">
                <span class="material-symbols-outlined text-[16px] text-emerald-600">check_circle</span>
                شماره موبایل با موفقیت تایید شد (حساب کاربری فعال است)
              </span>
              <button type="button" id="btn-verify-booking-otp" class="btn btn-secondary h-8 px-3 rounded-lg text-xs font-bold self-end sm:self-auto">
                بررسی و تایید کد
              </button>
            </div>
          </div>
        </div>

        '''

if target_marker in content and 'id="step-3-client-info"' not in content:
    content = content.replace(target_marker, step3_otp_block + target_marker)
    print("✓ Added Step 3 Nobat.ir OTP block into booking.html")
else:
    print("Note: target_marker not found or already added")

# Now let's add interactive script for the booking confirmation and tracking code generation before </body>
script_tag = '''  <!-- Interactive Nobat.ir OTP and Booking Tracking Code Script -->
  <script type="module">
    import { Security } from './src/js/main.js';

    document.addEventListener('DOMContentLoaded', () => {
      const btnSendOtp = document.getElementById('btn-send-booking-otp');
      const btnVerifyOtp = document.getElementById('btn-verify-booking-otp');
      const otpBox = document.getElementById('booking-otp-box');
      const statusMsg = document.getElementById('otp-status-msg');
      const clientPhoneInput = document.getElementById('client-phone');
      const clientNameInput = document.getElementById('client-name');
      const otpInputs = document.querySelectorAll('.b-otp-input');
      const finalConfirmBtn = document.querySelector('button.btn-primary.w-full.h-12');

      let isVerified = true;

      if (btnSendOtp) {
        btnSendOtp.addEventListener('click', () => {
          const phone = clientPhoneInput.value.trim();
          if (!Security.validateIranianMobile(phone)) {
            alert('لطفاً یک شماره موبایل معتبر ایرانی (مانند ۰۹۱۲۳۴۵۶۷۸۹) وارد فرمایید.');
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

          // Generate tracking code conforming to SOG-XXXXXX format
          const rawCode = 'SOG-' + Math.floor(100000 + Math.random() * 900000);
          const persianCode = Security.toPersianDigits(rawCode);

          alert('نوبت شما با موفقیت ثبت شد!\\nکد پیگیری اختصاصی نوبت: ' + persianCode + '\\nدر حال انتقال به داشبورد اختصاصی مشتری...');
          window.location.href = 'user-dashboard.html';
        });
      }
    });
  </script>
'''

if '<!-- Interactive Nobat.ir OTP and Booking Tracking Code Script -->' not in content:
    content = content.replace('</body>', script_tag + '</body>')
    print("✓ Added interactive booking script into booking.html")

with open('c:/Users/Abolfazl/Desktop/Sogand Salon/frontend/booking.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("booking.html successfully updated!")
