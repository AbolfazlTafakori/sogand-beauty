# -*- coding: utf-8 -*-
import os
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')
frontend_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"

menu_items = [
    ('admin-reception.html', 'grid_view', 'داشبورد پذیرش'),
    ('admin-quick-booking.html', 'phone_in_talk', 'ثبت سریع نوبت تلفنی'),
    ('admin-calendar.html', 'calendar_month', 'تقویم و نوبت‌دهی'),
    ('pos-cashier.html', 'payments', 'صندوق و پوز فروش'),
    ('client-crm.html', 'perm_contact_calendar', 'پرونده کلاینت‌ها (CRM)'),
    ('staff-shifts.html', 'schedule', 'شیفت و حضور پرسنل'),
    ('staff-portal.html', 'badge', 'پورتال آرتیست'),
    ('staff-commission.html', 'price_change', 'پورسانت و مالی'),
    ('inventory.html', 'inventory_2', 'انبار و ملزومات'),
    ('inventory-advanced.html', 'science', 'فرمولاسیون و میلی‌گرم'),
    ('admin-roles.html', 'admin_panel_settings', 'مدیران و دسترسی‌ها (RBAC)')
]

def build_nav(current_file):
    lines = ['      <!-- Navigation Menu Links -->', '      <nav class="flex flex-col gap-1 text-xs">']
    for href, icon, label in menu_items:
        if href == current_file:
            lines.append(f'        <a href="{href}" class="flex items-center gap-2.5 px-3.5 py-2 rounded-xl transition-all whitespace-nowrap bg-[#d23284]/10 text-[#d23284] font-bold">')
        else:
            lines.append(f'        <a href="{href}" class="flex items-center gap-2.5 px-3.5 py-2 rounded-xl transition-all whitespace-nowrap text-slate-600 hover:bg-slate-50 hover:text-slate-900 font-medium">')
        lines.append(f'          <span class="material-symbols-outlined text-[18px]">{icon}</span>')
        lines.append(f'          <span>{label}</span>')
        lines.append('        </a>')
    lines.append('      </nav>')
    return '\n'.join(lines)

target_files = [
    'admin-reception.html', 'admin-calendar.html', 'pos-cashier.html',
    'client-crm.html', 'staff-shifts.html', 'staff-portal.html',
    'staff-commission.html', 'inventory.html', 'inventory-advanced.html',
    'admin-roles.html', 'admin-quick-booking.html'
]

for tf in target_files:
    path = os.path.join(frontend_dir, tf)
    content = open(path, 'r', encoding='utf-8').read()
    
    # 1. Update quick action button in sidebar
    old_btn_pattern = r'<!-- Quick Action: [^\n]+ -->\s*<a href="[^"]+" class="btn btn-primary h-10 w-full[^>]+>.*?</a>'
    new_btn = '''<!-- Quick Action: ثبت سریع نوبت -->
      <a href="admin-quick-booking.html" class="btn btn-primary h-10 w-full rounded-xl text-xs font-semibold shadow-xs flex items-center justify-center gap-1.5 whitespace-nowrap">
        <span class="material-symbols-outlined text-[18px]">add_call</span>
        <span>ثبت سریع نوبت تلفنی</span>
      </a>'''
    content = re.sub(old_btn_pattern, new_btn, content, flags=re.DOTALL)
    
    # 2. Update nav
    nav_pattern = r'<!-- Navigation Menu Links -->\s*<nav class="flex flex-col gap-1 text-xs">.*?</nav>'
    new_nav = build_nav(tf)
    content = re.sub(nav_pattern, new_nav, content, flags=re.DOTALL)
    
    # Specific top button updates
    if tf == 'admin-calendar.html':
        content = re.sub(
            r'<a href="booking\.html" class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1 whitespace-nowrap">\s*<span class="material-symbols-outlined text-\[16px\]">add</span>\s*<span>ثبت نوبت تلفنی</span>\s*</a>',
            '<a href="admin-quick-booking.html" class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1.5 whitespace-nowrap"><span class="material-symbols-outlined text-[16px]">add_call</span><span>ثبت سریع نوبت تلفنی</span></a>',
            content
        )
    elif tf == 'admin-reception.html':
        content = re.sub(
            r'<button type="button" class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1\.5 whitespace-nowrap">\s*<span class="material-symbols-outlined text-\[16px\]">send</span>\s*<span>پیامک تخفیف فوری</span>\s*</button>',
            '<a href="admin-quick-booking.html" class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1.5 whitespace-nowrap"><span class="material-symbols-outlined text-[16px]">add_call</span><span>ثبت نوبت تلفنی / حضوری</span></a>',
            content
        )
        
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Successfully updated sidebar and links in {tf}')
