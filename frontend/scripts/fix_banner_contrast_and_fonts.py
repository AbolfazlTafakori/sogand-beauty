import os
import glob
import re

print("Auditing and enhancing dark banners and numeric/English fonts...")

# 1. Update courses.html specifically
courses_path = 'frontend/courses.html'
with open(courses_path, 'r', encoding='utf-8') as f:
    courses_c = f.read()

# Fix hero banner in courses.html
courses_hero_old = '''    <!-- Full-Width Hero Banner -->
    <div class="bg-gradient-to-r from-[#28161d] to-[#451f30] text-white p-6 sm:p-10 rounded-3xl shadow-sm space-y-4 text-right relative overflow-hidden">
      <div class="relative z-10 space-y-3 max-w-3xl">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-pink-500/20 border border-pink-400/30 text-pink-200 text-xs font-semibold whitespace-nowrap">
          <span class="material-symbols-outlined text-[16px] text-pink-300">verified</span>
          <span>آکادمی بین‌المللی سوگند — تحت نظارت QAL انگلستان و سازمان فنی و حرفه‌ای</span>
        </div>
        <h1 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold leading-tight">
          کاتالوگ جامع دوره‌های تخصصی احیا، تریکولوژی و رنگ مو
        </h1>
        <p class="text-xs sm:text-sm text-pink-100/90 leading-relaxed">
          از صفر تا ورود قطعی به بازار کار؛ آموزش متدهای نوین روسی و برزیلی شاین شیشه‌ای، تمرین روی مدل زنده، متریال کارگاهی رایگان و اعطای گواهینامه معتبر با کد ریجستری آنلاین.
        </p>

        <!-- 3 Core Stats -->
        <div class="grid grid-cols-2 sm:grid-cols-3 gap-4 pt-3 text-right">
          <div class="border-r border-pink-400/30 pr-3">
            <span class="text-xl sm:text-2xl font-extrabold font-mono block text-white">+۱,۴۵۰</span>
            <span class="text-[11px] text-pink-200">هنرجوی فارغ‌التحصیل</span>
          </div>
          <div class="border-r border-pink-400/30 pr-3">
            <span class="text-xl sm:text-2xl font-extrabold font-mono block text-white">۱۰۰٪</span>
            <span class="text-[11px] text-pink-200">پشتیبانی نامحدود مربی</span>
          </div>
          <div class="border-r border-pink-400/30 pr-3 col-span-2 sm:col-span-1">
            <span class="text-xl sm:text-2xl font-extrabold font-mono block text-white">QAL</span>
            <span class="text-[11px] text-pink-200">مدرک بین‌المللی انگلستان</span>
          </div>
        </div>
      </div>
    </div>'''

courses_hero_new = '''    <!-- Full-Width Hero Banner (High-Contrast White Text & Bidi Isolation) -->
    <div class="bg-gradient-to-r from-[#28161d] to-[#451f30] text-white p-6 sm:p-10 rounded-3xl shadow-md space-y-4 text-right relative overflow-hidden border border-pink-500/20">
      <div class="relative z-10 space-y-3 max-w-3xl">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-white/10 border border-white/20 text-white text-xs font-bold whitespace-nowrap shadow-xs">
          <span class="material-symbols-outlined text-[16px] text-pink-300">verified</span>
          <span>آکادمی بین‌المللی سوگند — تحت نظارت <span dir="ltr" class="font-sans inline-block tracking-normal font-black text-pink-200">QAL</span> انگلستان و سازمان فنی و حرفه‌ای</span>
        </div>
        <h1 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold leading-tight text-white drop-shadow-sm">
          کاتالوگ جامع دوره‌های تخصصی احیا، تریکولوژی و رنگ مو
        </h1>
        <p class="text-xs sm:text-sm text-white/95 leading-relaxed font-normal">
          از صفر تا ورود قطعی به بازار کار؛ آموزش متدهای نوین روسی و برزیلی شاین شیشه‌ای، تمرین روی مدل زنده، متریال کارگاهی رایگان و اعطای گواهینامه معتبر با کد ریجستری آنلاین.
        </p>

        <!-- 3 Core Stats with Explicit Bidi Isolation -->
        <div class="grid grid-cols-2 sm:grid-cols-3 gap-4 pt-3 text-right">
          <div class="border-r-2 border-pink-400/40 pr-3.5">
            <span class="text-xl sm:text-2xl font-extrabold block text-white font-mono"><span dir="ltr" class="font-sans inline-block tracking-normal">+۱,۴۵۰</span></span>
            <span class="text-[11px] text-pink-100 font-medium">هنرجوی فارغ‌التحصیل</span>
          </div>
          <div class="border-r-2 border-pink-400/40 pr-3.5">
            <span class="text-xl sm:text-2xl font-extrabold block text-white font-mono"><span dir="ltr" class="font-sans inline-block tracking-normal">۱۰۰٪</span></span>
            <span class="text-[11px] text-pink-100 font-medium">پشتیبانی نامحدود مربی</span>
          </div>
          <div class="border-r-2 border-pink-400/40 pr-3.5 col-span-2 sm:col-span-1">
            <span class="text-xl sm:text-2xl font-extrabold block text-white font-mono"><span dir="ltr" class="font-sans inline-block tracking-normal font-black">QAL</span></span>
            <span class="text-[11px] text-pink-100 font-medium">مدرک بین‌المللی انگلستان</span>
          </div>
        </div>
      </div>
    </div>'''

if courses_hero_old in courses_c:
    courses_c = courses_c.replace(courses_hero_old, courses_hero_new)
    with open(courses_path, 'w', encoding='utf-8') as f:
        f.write(courses_c)
    print("Updated courses.html hero banner")
else:
    print("courses.html hero banner not exact match, applying regex")
    courses_c = re.sub(r'<!-- Full-Width Hero Banner -->\s*<div class="bg-gradient-to-r from-\[#28161d\].*?</div>\s*</div>\s*</div>',
                      courses_hero_new, courses_c, flags=re.DOTALL)
    with open(courses_path, 'w', encoding='utf-8') as f:
        f.write(courses_c)
    print("Updated courses.html hero banner via regex")

# Check all HTML files for dark hero banners
all_files = glob.glob('frontend/*.html')
for fpath in all_files:
    fname = os.path.basename(fpath)
    with open(fpath, 'r', encoding='utf-8') as f:
        c = f.read()
    orig = c

    # If file has dark gradient banner, ensure h1 inside has text-white font-extrabold
    # Replace <h1 class="... font-extrabold ..."> inside dark banners with text-white
    def fix_dark_h1(m):
        block = m.group(0)
        # ensure h1 has text-white
        block = re.sub(r'<h1 class="([^"]*)"', lambda hm: f'<h1 class="{hm.group(1)} text-white"' if 'text-white' not in hm.group(1) else hm.group(0), block)
        # ensure p has text-white/90
        block = re.sub(r'<p class="([^"]*)"', lambda pm: f'<p class="{pm.group(1)} text-white/90"' if 'text-white' not in pm.group(1) else pm.group(0), block)
        return block

    c = re.sub(r'<div class="[^"]*(?:from-\[#28161d\]|bg-\[#28161d\]|bg-\[#2b1520\]|from-pink-900|bg-slate-900)[^"]*">.*?</div>\s*</div>', fix_dark_h1, c, flags=re.DOTALL)

    if c != orig:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(c)
        print(f"Fixed dark banner contrast in {fname}")

print("Hero banners contrast check complete.")
