with open('c:/Users/Abolfazl/Desktop/Sogand Salon/frontend/booking.html', 'r', encoding='utf-8') as f:
    c = f.read()

target = """  <!-- Interactive Nobat.ir OTP and Booking Tracking Code Script -->
  <script type="module">
    import { Security } from './src/js/main.js';

    document.addEventListener('DOMContentLoaded', () => {
      const btnSendOtp = document.getElementById('btn-send-booking-otp');"""

replacement = """  <!-- Interactive Nobat.ir OTP and Booking Tracking Code Script -->
  <script>
    document.addEventListener('DOMContentLoaded', () => {
      const Security = window.Security || {
        validateIranianMobile(phone) {
          const cleaned = String(phone).replace(/\\s+/g, '').replace(/^(\\+98|0098)/, '0');
          return /^09\\d{9}$/.test(cleaned);
        },
        toPersianDigits(n) {
          const farsiDigits = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
          return String(n).replace(/[0-9]/g, (w) => farsiDigits[+w]);
        }
      };

      const btnSendOtp = document.getElementById('btn-send-booking-otp');"""

if target in c:
    c = c.replace(target, replacement, 1)
    with open('c:/Users/Abolfazl/Desktop/Sogand Salon/frontend/booking.html', 'w', encoding='utf-8') as f:
        f.write(c)
    print("Replaced successfully!")
else:
    # Try normalizing newlines
    c_norm = c.replace('\r\n', '\n')
    target_norm = target.replace('\r\n', '\n')
    replacement_norm = replacement.replace('\r\n', '\n')
    if target_norm in c_norm:
        c_norm = c_norm.replace(target_norm, replacement_norm, 1)
        with open('c:/Users/Abolfazl/Desktop/Sogand Salon/frontend/booking.html', 'w', encoding='utf-8') as f:
            f.write(c_norm)
        print("Replaced successfully with normalized newlines!")
    else:
        print("Still not found!")
