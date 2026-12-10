# -*- coding: utf-8 -*-
import os
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')
frontend_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"

# 1. Update client-crm.html
crm_path = os.path.join(frontend_dir, 'client-crm.html')
crm_content = open(crm_path, 'r', encoding='utf-8').read()

# Replace "+ پرونده جدید" button
crm_content = re.sub(
    r'<button\s+class="btn btn-primary h-9 px-3\.5 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1 whitespace-nowrap">\s*<span class="material-symbols-outlined text-\[16px\]">person_add</span>\s*<span>پرونده جدید</span>\s*</button>',
    '''<button type="button" onclick="window.openNewDossierModal()" class="btn btn-primary h-9 px-3.5 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1.5 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">person_add</span>
              <span>+ پرونده جدید</span>
            </button>''',
    crm_content
)

# Replace the table rows action buttons
# Row 1: Sahar
crm_content = re.sub(
    r'(سحر رادمنش.*?)(<button class="text-\[#d23284\] font-semibold hover:underline">مشاهده پرونده</button>)',
    r'\1<a href="client-profile.html?client=sahar" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-[#fff5f8] text-[#d23284] hover:bg-[#d23284] hover:text-white text-xs font-bold whitespace-nowrap transition-all"><span class="material-symbols-outlined text-[15px]">clinical_notes</span><span>مشاهده پرونده ۳۶۰°</span></a>',
    crm_content,
    flags=re.DOTALL
)

# Row 2: Behnaz
crm_content = re.sub(
    r'(دکتر بهناز صبوری.*?)(<button class="text-\[#d23284\] font-semibold hover:underline">مشاهده پرونده</button>)',
    r'\1<a href="client-profile.html?client=behnaz" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-[#fff5f8] text-[#d23284] hover:bg-[#d23284] hover:text-white text-xs font-bold whitespace-nowrap transition-all"><span class="material-symbols-outlined text-[15px]">clinical_notes</span><span>مشاهده پرونده ۳۶۰°</span></a>',
    crm_content,
    flags=re.DOTALL
)

# Row 3: Mona
crm_content = re.sub(
    r'(مونا حسینی.*?)(<button class="text-\[#d23284\] font-semibold hover:underline">مشاهده پرونده</button>)',
    r'\1<a href="client-profile.html?client=mona" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-[#fff5f8] text-[#d23284] hover:bg-[#d23284] hover:text-white text-xs font-bold whitespace-nowrap transition-all"><span class="material-symbols-outlined text-[15px]">clinical_notes</span><span>مشاهده پرونده ۳۶۰°</span></a>',
    crm_content,
    flags=re.DOTALL
)

# Add Modal & JS to client-crm.html if not already present
modal_markup = '''
  <!-- Modal: ایجاد پرونده جدید کلاینت -->
  <div id="newDossierModal" class="fixed inset-0 z-50 hidden bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-lg w-full p-6 shadow-2xl border border-slate-200 space-y-4 text-right transform transition-all animate-fade-in">
      <div class="flex items-center justify-between pb-3 border-b border-slate-100">
        <div class="flex items-center gap-2">
          <div class="w-8 h-8 rounded-xl bg-pink-100 text-[#d23284] flex items-center justify-center">
            <span class="material-symbols-outlined text-[18px]">person_add</span>
          </div>
          <div>
            <h3 class="text-sm font-bold text-slate-900">ایجاد پرونده الکترونیک کلاینت جدید</h3>
            <p class="text-[11px] text-slate-500">ثبت مشخصات، تیپ مو، آلرژی‌ها و تشکیل پرونده ۳۶۰°</p>
          </div>
        </div>
        <button type="button" onclick="window.closeNewDossierModal()" class="text-slate-400 hover:text-slate-700">
          <span class="material-symbols-outlined text-[20px]">close</span>
        </button>
      </div>

      <form id="newDossierForm" onsubmit="event.preventDefault(); window.submitNewDossier();" class="space-y-3.5 text-xs">
        <div>
          <label class="block font-bold text-slate-700 mb-1">نام و نام خانوادگی کلاینت *</label>
          <input type="text" id="modalClientName" required placeholder="مثال: رویا کمالی" class="w-full px-3 py-2 rounded-xl border border-slate-200 focus:border-[#d23284] focus:ring-1 focus:ring-[#d23284] focus:outline-none text-xs" />
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label class="block font-bold text-slate-700 mb-1">شماره همراه کلاینت *</label>
            <input type="tel" id="modalClientPhone" dir="ltr" required placeholder="09123456789" class="w-full px-3 py-2 rounded-xl border border-slate-200 focus:border-[#d23284] focus:ring-1 focus:ring-[#d23284] focus:outline-none text-xs font-mono text-left" />
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">نوع و ساختار مو (Hair Type) *</label>
            <select id="modalHairType" class="w-full px-3 py-2 rounded-xl border border-slate-200 bg-white focus:border-[#d23284] focus:ring-1 focus:ring-[#d23284] focus:outline-none text-xs">
              <option value="نازک و آسیب‌دیده با دکلره">نازک و آسیب‌دیده با دکلره</option>
              <option value="وز و فر طبیعی و مجعد">وز و فر طبیعی و مجعد</option>
              <option value="نچرال، لخت و بدون رنگ">نچرال، لخت و بدون رنگ</option>
              <option value="ضخیم، مقاوم و زبر">ضخیم، مقاوم و زبر</option>
            </select>
          </div>
        </div>

        <div class="space-y-2 pt-1 border-t border-slate-100">
          <label class="block font-bold text-slate-700">هشدارهای بالینی و حساسیت‌ها (Allergy Check):</label>
          <div class="space-y-1.5 bg-slate-50 p-3 rounded-xl border border-slate-200 text-[11px]">
            <label class="flex items-center gap-2 text-slate-700 cursor-pointer">
              <input type="checkbox" id="modalAllergyBleach" class="rounded text-[#d23284] focus:ring-[#d23284]" />
              <span>سابقه سوختگی با دکلره یا کشسانی شدید تار مو</span>
            </label>
            <label class="flex items-center gap-2 text-rose-700 font-semibold cursor-pointer">
              <input type="checkbox" id="modalAllergyFormaldehyde" class="rounded text-rose-600 focus:ring-rose-500" />
              <span>حساسیت ریوی به فرمالدهید و بوی تند مواد گرم</span>
            </label>
            <label class="flex items-center gap-2 text-slate-700 cursor-pointer">
              <input type="checkbox" id="modalPatchTestPassed" checked class="rounded text-emerald-600 focus:ring-emerald-500" />
              <span>تست پچ حساسیت پوستی ۴۸ ساعته انجام و منفی شده است</span>
            </label>
          </div>
        </div>

        <div>
          <label class="block font-bold text-slate-700 mb-1">یادداشت اولیه کارشناس تریکولوژی سالن:</label>
          <textarea id="modalInitialNotes" rows="2" placeholder="توضیحات تمایلات کلاینت، تاریخچه تراپی‌های قبلی در سایر سالن‌ها..." class="w-full p-2.5 rounded-xl border border-slate-200 focus:border-[#d23284] focus:ring-1 focus:ring-[#d23284] focus:outline-none text-xs"></textarea>
        </div>

        <div class="flex items-center justify-end gap-2 pt-2 border-t border-slate-100">
          <button type="button" onclick="window.closeNewDossierModal()" class="btn btn-outline h-9 px-4 rounded-xl text-xs font-semibold text-slate-600 border-slate-200 hover:bg-slate-50">
            انصراف
          </button>
          <button type="submit" class="btn btn-primary h-9 px-4 rounded-xl text-xs font-bold shadow-xs flex items-center gap-1.5">
            <span class="material-symbols-outlined text-[16px]">check_circle</span>
            <span>افتتاح و مشاهده پرونده ۳۶۰°</span>
          </button>
        </div>
      </form>
    </div>
  </div>

  <script>
    window.openNewDossierModal = function() {
      document.getElementById('newDossierModal').classList.remove('hidden');
    };
    window.closeNewDossierModal = function() {
      document.getElementById('newDossierModal').classList.add('hidden');
    };
    window.submitNewDossier = function() {
      const name = document.getElementById('modalClientName').value;
      alert('✅ پرونده الکترونیک جدید برای کلاینت ' + name + ' با موفقیت افتتاح شد.\\nدر حال انتقال به پرونده ۳۶۰ درجه تریکولوژی...');
      window.location.href = 'client-profile.html';
    };
  </script>
'''

if 'id="newDossierModal"' not in crm_content:
    crm_content = crm_content.replace('</body>', modal_markup + '\n</body>')

with open(crm_path, 'w', encoding='utf-8') as f:
    f.write(crm_content)
print("Updated client-crm.html with modal and profile links")

# 2. Update admin-quick-booking.html
qb_path = os.path.join(frontend_dir, 'admin-quick-booking.html')
qb_content = open(qb_path, 'r', encoding='utf-8').read()

old_preview_link = '''<a href="client-crm.html" class="text-[11px] text-[#d23284] hover:underline font-bold whitespace-nowrap">
                    مشاهده سوابق پرونده →
                  </a>'''

new_preview_link = '''<div class="flex items-center gap-2 shrink-0">
                    <a href="client-profile.html?client=sahar" class="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-[#d23284]/10 hover:bg-[#d23284] hover:text-white text-[#d23284] text-[11px] font-bold transition-all whitespace-nowrap">
                      <span class="material-symbols-outlined text-[14px]">clinical_notes</span>
                      <span>مشاهده پرونده کامل بالینی</span>
                    </a>
                  </div>'''

if old_preview_link in qb_content:
    qb_content = qb_content.replace(old_preview_link, new_preview_link)
    with open(qb_path, 'w', encoding='utf-8') as f:
        f.write(qb_content)
    print("Updated admin-quick-booking.html with dossier link")

# 3. Update admin-reception.html
rec_path = os.path.join(frontend_dir, 'admin-reception.html')
rec_content = open(rec_path, 'r', encoding='utf-8').read()

# Sahar
rec_content = rec_content.replace(
    '<td class="py-3 px-3 whitespace-nowrap"><a href="pos-cashier.html" class="text-[#d23284] font-semibold hover:underline">فاکتور</a></td>',
    '<td class="py-3 px-3 whitespace-nowrap flex items-center gap-2"><a href="client-profile.html?client=sahar" class="text-xs text-[#d23284] font-semibold hover:underline inline-flex items-center gap-0.5" title="پرونده بالینی"><span class="material-symbols-outlined text-[14px]">clinical_notes</span><span>پرونده</span></a><span class="text-slate-300">|</span><a href="pos-cashier.html" class="text-[#d23284] font-semibold hover:underline">فاکتور</a></td>',
    1
)

# Behnaz
rec_content = rec_content.replace(
    '<td class="py-3 px-3 whitespace-nowrap"><a href="pos-cashier.html" class="text-[#d23284] font-semibold hover:underline">تسویه نهایی</a></td>',
    '<td class="py-3 px-3 whitespace-nowrap flex items-center gap-2"><a href="client-profile.html?client=behnaz" class="text-xs text-[#d23284] font-semibold hover:underline inline-flex items-center gap-0.5" title="پرونده بالینی"><span class="material-symbols-outlined text-[14px]">clinical_notes</span><span>پرونده</span></a><span class="text-slate-300">|</span><a href="pos-cashier.html" class="text-[#d23284] font-semibold hover:underline">تسویه نهایی</a></td>',
    1
)

# Mona
rec_content = rec_content.replace(
    '<td class="py-3 px-3 whitespace-nowrap"><a href="pos-cashier.html" class="text-[#d23284] font-semibold hover:underline">فاکتور</a></td>',
    '<td class="py-3 px-3 whitespace-nowrap flex items-center gap-2"><a href="client-profile.html?client=mona" class="text-xs text-[#d23284] font-semibold hover:underline inline-flex items-center gap-0.5" title="پرونده بالینی"><span class="material-symbols-outlined text-[14px]">clinical_notes</span><span>پرونده</span></a><span class="text-slate-300">|</span><a href="pos-cashier.html" class="text-[#d23284] font-semibold hover:underline">فاکتور</a></td>',
    1
)

with open(rec_path, 'w', encoding='utf-8') as f:
    f.write(rec_content)
print("Updated admin-reception.html with dossier links")
