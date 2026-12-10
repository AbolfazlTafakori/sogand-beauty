import os
import re

path = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend\admin-roles.html"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update Staff Row 1 (Owner) Actions
old_owner_actions = re.compile(
    r'<!-- Left Side: Actions \(Super Admin Protected: Edit Button & Permanent Access Badge\) -->\s*'
    r'<div class="shrink-0 flex items-center gap-3 ml-auto md:ml-0">.*?</div>',
    re.DOTALL
)

new_owner_actions = '''<!-- Left Side: Actions (Super Admin Protected: Edit Button & Permanent Access Badge) -->
            <div class="shrink-0 flex items-center gap-3 ml-auto md:ml-0">
              <span class="px-3 py-1.5 bg-emerald-50 text-emerald-800 border border-emerald-200 rounded-xl text-xs font-bold whitespace-nowrap">دسترسی دائمی (غیرقابل تغییر)</span>
              <button type="button" onclick="openEditStaffModal('سوگند احمدی', '09121112233', 'ADMIN-001', 'owner')" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl border border-slate-200 bg-white hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] text-xs font-semibold text-slate-700 transition-all whitespace-nowrap shadow-xs cursor-pointer" title="ویرایش اطلاعات مالک سالن">
                <span class="material-symbols-outlined text-[16px]">edit</span>
                <span>ویرایش</span>
              </button>
            </div>'''

content = old_owner_actions.sub(new_owner_actions, content, count=1)

# 2. Update Maryam Saadati Actions
old_maryam_actions = re.compile(
    r'<!-- Staff Row 2: Maryam Saadati.*?<!-- Left Side: Actions \(Edit Button & Toggle Switch\) -->\s*'
    r'<div class="shrink-0 flex items-center gap-3 ml-auto md:ml-0">.*?</div>\s*</div>',
    re.DOTALL
)

new_maryam_actions = '''<!-- Staff Row 2: Maryam Saadati (Morning Reception) -->
          <div class="bg-white p-5 rounded-2xl border border-slate-200 hover:border-slate-300 transition-all flex flex-col md:flex-row items-start md:items-center justify-between gap-4 w-full shadow-2xs">
            <!-- Right Side: Avatar & Info -->
            <div class="flex items-center gap-4 shrink-0">
              <div class="w-12 h-12 rounded-xl bg-blue-100 text-blue-700 shrink-0 flex items-center justify-center font-bold text-base shadow-xs">
                م
              </div>
              <div class="space-y-1">
                <div class="flex items-center gap-2 flex-wrap">
                  <span class="text-sm font-bold text-slate-900 whitespace-nowrap">مریم سعادتی</span>
                  <span class="px-2.5 py-0.5 rounded-full bg-blue-50 text-blue-700 text-[11px] font-bold border border-blue-200 whitespace-nowrap">سرپرست پذیرش شیفت صبح</span>
                </div>
                <div class="text-xs text-slate-500 flex items-center gap-2 flex-wrap">
                  <span dir="ltr" class="font-mono">0912***4567</span>
                  <span>•</span>
                  <span class="font-mono text-slate-400">کد: REC-002</span>
                  <span>•</span>
                  <span class="whitespace-nowrap">آخرین ورود: امروز ۰۸:۱۵ (پذیرش ۱)</span>
                </div>
              </div>
            </div>

            <!-- Middle Section: Permission Badge Pills -->
            <div class="flex flex-wrap items-center gap-2 flex-1 px-4">
              <span class="whitespace-nowrap px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700">تقویم سالن</span>
              <span class="whitespace-nowrap px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700">ثبت سریع نوبت</span>
              <span class="whitespace-nowrap px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700">مشاهده CRM</span>
              <span class="whitespace-nowrap px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700">صندوق POS</span>
            </div>

            <!-- Left Side: Actions (Edit Button & Toggle Switch) -->
            <div class="shrink-0 flex items-center gap-3 ml-auto md:ml-0">
              <button type="button" onclick="openEditStaffModal('مریم سعادتی', '09123454567', 'REC-002', 'receptionist')" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl border border-slate-200 bg-white hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] text-xs font-semibold text-slate-700 transition-all whitespace-nowrap shadow-xs cursor-pointer" title="ویرایش پرسنل">
                <span class="material-symbols-outlined text-[16px]">edit</span>
                <span>ویرایش</span>
              </button>
              <button type="button" onclick="toggleStaffStatus(this, 'مریم سعادتی')" role="switch" aria-checked="true" data-checked="true" class="staff-toggle relative inline-flex h-6 w-11 shrink-0 cursor-pointer rounded-full border-2 border-transparent bg-emerald-500 transition-colors duration-200 ease-in-out focus:outline-hidden" title="فعال / غیرفعال‌سازی دسترسی">
                <span class="toggle-thumb pointer-events-none inline-block h-5 w-5 transform rounded-full bg-white shadow-md ring-0 transition duration-200 ease-in-out"></span>
              </button>
            </div>
          </div>'''

content = old_maryam_actions.sub(new_maryam_actions, content, count=1)

# 3. Update Parinaz Kazemi Actions
old_parinaz_actions = re.compile(
    r'<!-- Staff Row 3: Parinaz Kazemi.*?<!-- Left Side: Actions \(Edit Button & Toggle Switch\) -->\s*'
    r'<div class="shrink-0 flex items-center gap-3 ml-auto md:ml-0">.*?</div>\s*</div>',
    re.DOTALL
)

new_parinaz_actions = '''<!-- Staff Row 3: Parinaz Kazemi (Evening Reception) -->
          <div class="bg-white p-5 rounded-2xl border border-slate-200 hover:border-slate-300 transition-all flex flex-col md:flex-row items-start md:items-center justify-between gap-4 w-full shadow-2xs">
            <!-- Right Side: Avatar & Info -->
            <div class="flex items-center gap-4 shrink-0">
              <div class="w-12 h-12 rounded-xl bg-indigo-100 text-indigo-700 shrink-0 flex items-center justify-center font-bold text-base shadow-xs">
                پ
              </div>
              <div class="space-y-1">
                <div class="flex items-center gap-2 flex-wrap">
                  <span class="text-sm font-bold text-slate-900 whitespace-nowrap">پریناز کاظمی</span>
                  <span class="px-2.5 py-0.5 rounded-full bg-blue-50 text-blue-700 text-[11px] font-bold border border-blue-200 whitespace-nowrap">منشی شیفت عصر</span>
                </div>
                <div class="text-xs text-slate-500 flex items-center gap-2 flex-wrap">
                  <span dir="ltr" class="font-mono">0912***8891</span>
                  <span>•</span>
                  <span class="font-mono text-slate-400">کد: REC-003</span>
                  <span>•</span>
                  <span class="whitespace-nowrap">آخرین ورود: دیروز ۱۵:۳۰</span>
                </div>
              </div>
            </div>

            <!-- Middle Section: Permission Badge Pills -->
            <div class="flex flex-wrap items-center gap-2 flex-1 px-4">
              <span class="whitespace-nowrap px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700">ثبت سریع نوبت تلفنی</span>
              <span class="whitespace-nowrap px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700">تقویم نوبت‌دهی</span>
              <span class="whitespace-nowrap px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700">پذیرش مراجعین</span>
            </div>

            <!-- Left Side: Actions (Edit Button & Toggle Switch) -->
            <div class="shrink-0 flex items-center gap-3 ml-auto md:ml-0">
              <button type="button" onclick="openEditStaffModal('پریناز کاظمی', '09123458891', 'REC-003', 'receptionist')" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl border border-slate-200 bg-white hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] text-xs font-semibold text-slate-700 transition-all whitespace-nowrap shadow-xs cursor-pointer" title="ویرایش پرسنل">
                <span class="material-symbols-outlined text-[16px]">edit</span>
                <span>ویرایش</span>
              </button>
              <button type="button" onclick="toggleStaffStatus(this, 'پریناز کاظمی')" role="switch" aria-checked="true" data-checked="true" class="staff-toggle relative inline-flex h-6 w-11 shrink-0 cursor-pointer rounded-full border-2 border-transparent bg-emerald-500 transition-colors duration-200 ease-in-out focus:outline-hidden" title="فعال / غیرفعال‌سازی دسترسی">
                <span class="toggle-thumb pointer-events-none inline-block h-5 w-5 transform rounded-full bg-white shadow-md ring-0 transition duration-200 ease-in-out"></span>
              </button>
            </div>
          </div>'''

content = old_parinaz_actions.sub(new_parinaz_actions, content, count=1)

# 4. Update Mahsa Nouri Actions
old_mahsa_actions = re.compile(
    r'<!-- Staff Row 4: Mahsa Nouri.*?<!-- Left Side: Actions \(Edit Button & Toggle Switch\) -->\s*'
    r'<div class="shrink-0 flex items-center gap-3 ml-auto md:ml-0">.*?</div>\s*</div>',
    re.DOTALL
)

new_mahsa_actions = '''<!-- Staff Row 4: Mahsa Nouri (Cashier) -->
          <div class="bg-white p-5 rounded-2xl border border-slate-200 hover:border-slate-300 transition-all flex flex-col md:flex-row items-start md:items-center justify-between gap-4 w-full shadow-2xs">
            <!-- Right Side: Avatar & Info -->
            <div class="flex items-center gap-4 shrink-0">
              <div class="w-12 h-12 rounded-xl bg-emerald-100 text-emerald-800 shrink-0 flex items-center justify-center font-bold text-base shadow-xs">
                م
              </div>
              <div class="space-y-1">
                <div class="flex items-center gap-2 flex-wrap">
                  <span class="text-sm font-bold text-slate-900 whitespace-nowrap">مهسا نوری</span>
                  <span class="px-2.5 py-0.5 rounded-full bg-emerald-50 text-emerald-800 text-[11px] font-bold border border-emerald-200 whitespace-nowrap">مسئول صندوق و امور مالی</span>
                </div>
                <div class="text-xs text-slate-500 flex items-center gap-2 flex-wrap">
                  <span dir="ltr" class="font-mono">0919***3312</span>
                  <span>•</span>
                  <span class="font-mono text-slate-400">کد: FIN-001</span>
                  <span>•</span>
                  <span class="whitespace-nowrap">آخرین ورود: امروز ۱۰:۰۰ (پوز مرکزی)</span>
                </div>
              </div>
            </div>

            <!-- Middle Section: Permission Badge Pills -->
            <div class="flex flex-wrap items-center gap-2 flex-1 px-4">
              <span class="whitespace-nowrap px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700">تسویه POS</span>
              <span class="whitespace-nowrap px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700">فاکتورها و دریافت بیعانه</span>
              <span class="whitespace-nowrap px-2.5 py-1 rounded-lg text-xs font-medium bg-slate-50 border border-slate-200 text-slate-700">ثبت متریال مصرفی</span>
            </div>

            <!-- Left Side: Actions (Edit Button & Toggle Switch) -->
            <div class="shrink-0 flex items-center gap-3 ml-auto md:ml-0">
              <button type="button" onclick="openEditStaffModal('مهسا نوری', '09193453312', 'FIN-001', 'cashier')" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl border border-slate-200 bg-white hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] text-xs font-semibold text-slate-700 transition-all whitespace-nowrap shadow-xs cursor-pointer" title="ویرایش پرسنل">
                <span class="material-symbols-outlined text-[16px]">edit</span>
                <span>ویرایش</span>
              </button>
              <button type="button" onclick="toggleStaffStatus(this, 'مهسا نوری')" role="switch" aria-checked="true" data-checked="true" class="staff-toggle relative inline-flex h-6 w-11 shrink-0 cursor-pointer rounded-full border-2 border-transparent bg-emerald-500 transition-colors duration-200 ease-in-out focus:outline-hidden" title="فعال / غیرفعال‌سازی دسترسی">
                <span class="toggle-thumb pointer-events-none inline-block h-5 w-5 transform rounded-full bg-white shadow-md ring-0 transition duration-200 ease-in-out"></span>
              </button>
            </div>
          </div>'''

content = old_mahsa_actions.sub(new_mahsa_actions, content, count=1)

# 5. Update toggleStaffStatus function in JS
old_toggle_fn = re.compile(r'window\.toggleStaffStatus = function\(btn, staffName\)\s*\{.*?\}\;', re.DOTALL)
new_toggle_fn = '''window.toggleStaffStatus = function(btn, staffName) {
      const isActive = btn.getAttribute('aria-checked') === 'true';
      if (isActive) {
        btn.setAttribute('aria-checked', 'false');
        btn.removeAttribute('data-checked');
        btn.setAttribute('data-unchecked', 'true');
        btn.classList.remove('bg-emerald-500');
        btn.classList.add('bg-slate-300');
        showToast(`دسترسی اداری «${staffName}» غیرفعال شد.`);
      } else {
        btn.setAttribute('aria-checked', 'true');
        btn.removeAttribute('data-unchecked');
        btn.setAttribute('data-checked', 'true');
        btn.classList.remove('bg-slate-300');
        btn.classList.add('bg-emerald-500');
        showToast(`دسترسی اداری «${staffName}» مجدداً فعال گردید.`);
      }
    };'''

content = old_toggle_fn.sub(new_toggle_fn, content, count=1)

with open(path, "w", encoding="utf-8") as f:
    f.write(content)

print("Updated admin-roles.html successfully")
