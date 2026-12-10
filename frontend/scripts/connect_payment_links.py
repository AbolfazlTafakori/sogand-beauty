import re

# 1. cart.html
with open('frontend/cart.html', 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace('<a href="booking.html" class="btn btn-primary w-full h-12 rounded-xl text-sm font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap">',
              '<a href="payment-callback.html" class="btn btn-primary w-full h-12 rounded-xl text-sm font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap">')
with open('frontend/cart.html', 'w', encoding='utf-8') as f:
    f.write(c)
print('cart.html updated')

# 2. booking.html
with open('frontend/booking.html', 'r', encoding='utf-8') as f:
    c = f.read()
c = re.sub(r'<button class="btn btn-primary w-full h-12 rounded-xl text-sm font-bold shadow-md flex items-center justify-center gap-2">\s*<span class="material-symbols-outlined text-\[18px\]">lock</span>\s*<span>تایید نهایی و پرداخت بیعانه \(۴۰۰,۰۰۰ تومان\)</span>\s*</button>',
           '<a href="payment-callback.html" class="btn btn-primary w-full h-12 rounded-xl text-sm font-bold shadow-md flex items-center justify-center gap-2 whitespace-nowrap">\n              <span class="material-symbols-outlined text-[18px]">lock</span>\n              <span>تایید نهایی و پرداخت بیعانه (۴۰۰,۰۰۰ تومان)</span>\n            </a>',
           c)
with open('frontend/booking.html', 'w', encoding='utf-8') as f:
    f.write(c)
print('booking.html updated')

# 3. workshop-booking.html
with open('frontend/workshop-booking.html', 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace("alert('درگاه بانکی شاپرک شبیه‌سازی شد! صندلی شما با موفقیت رزرو گردید.');",
              "window.location.href = 'payment-callback.html';")
with open('frontend/workshop-booking.html', 'w', encoding='utf-8') as f:
    f.write(c)
print('workshop-booking.html updated')
