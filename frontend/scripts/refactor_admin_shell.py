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

def build_sidebar(current_file):
    active_target = 'client-crm.html' if current_file == 'client-profile.html' else current_file
    
    nav_links = []
    for href, icon, label in menu_items:
        if href == active_target:
            nav_links.append(f'''          <a href="{href}" class="flex items-center gap-2.5 px-3 py-2 rounded-xl transition-all whitespace-nowrap bg-[#d23284]/10 text-[#d23284] font-bold">
            <span class="material-symbols-outlined text-[18px]">{icon}</span>
            <span>{label}</span>
          </a>''')
        else:
            nav_links.append(f'''          <a href="{href}" class="flex items-center gap-2.5 px-3 py-2 rounded-xl transition-all whitespace-nowrap text-slate-600 hover:bg-slate-50 hover:text-slate-900 font-medium">
            <span class="material-symbols-outlined text-[18px]">{icon}</span>
            <span>{label}</span>
          </a>''')
          
    nav_html = '\n'.join(nav_links)
    
    return f'''    <!-- Right Admin Navigation Sidebar (Sole Admin Shell Navigation) -->
    <aside class="w-full lg:w-64 shrink-0 lg:sticky lg:top-6 bg-white p-5 rounded-2xl border border-[#debec8]/60 shadow-sm flex flex-col justify-between gap-6 text-right">
      <div class="space-y-4">
        <!-- Brand Header -->
        <div class="flex items-center gap-3 px-1 pb-3 border-b border-slate-100">
          <div class="w-10 h-10 rounded-xl bg-pink-50 border border-pink-100 flex items-center justify-center text-[#d23284] shrink-0 font-black text-sm">
            SD
          </div>
          <div>
            <h2 class="text-sm font-bold text-slate-800">سالن و آکادمی سوگند</h2>
            <p class="text-[11px] text-slate-500">پنل مدیریت یکپارچه سالن</p>
          </div>
        </div>

        <!-- Primary CTA: ثبت سریع نوبت تلفنی -->
        <a href="admin-quick-booking.html" class="btn btn-primary h-10 w-full rounded-xl text-xs font-semibold shadow-xs flex items-center justify-center gap-1.5 whitespace-nowrap">
          <span class="material-symbols-outlined text-[18px]">add_call</span>
          <span>📞 ثبت سریع نوبت تلفنی</span>
        </a>

        <!-- Navigation Menu Links (Single line, whitespace-nowrap) -->
        <nav class="flex flex-col gap-1 text-xs">
{nav_html}
        </nav>
      </div>

      <!-- Bottom of Sidebar: Logged-in Staff Profile + Compact Action Buttons -->
      <div class="pt-4 border-t border-slate-100 space-y-3">
        <!-- Staff Identity Box -->
        <div class="flex items-center gap-2.5 p-2 rounded-xl bg-slate-50 border border-slate-100">
          <div class="w-8 h-8 rounded-full bg-pink-100 text-[#d23284] flex items-center justify-center font-bold text-xs shrink-0">
            س
          </div>
          <div class="flex-1 min-w-0">
            <div class="font-bold text-slate-800 text-xs truncate">سارا افشار</div>
            <div class="text-[10px] text-slate-400 truncate">مدیر داخلی سالن</div>
          </div>
        </div>

        <!-- Compact Bottom Buttons: Public Site & Logout -->
        <div class="grid grid-cols-2 gap-2 text-xs">
          <a href="index.html" class="flex items-center justify-center gap-1 py-1.5 px-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 font-medium transition-colors whitespace-nowrap text-[11px]" title="مشاهده سایت عمومی">
            <span class="material-symbols-outlined text-[15px]">public</span>
            <span>سایت عمومی</span>
          </a>
          <a href="admin-login.html" class="flex items-center justify-center gap-1 py-1.5 px-2 rounded-xl bg-rose-50 hover:bg-rose-100 text-rose-700 font-medium transition-colors whitespace-nowrap text-[11px]" title="خروج به پرتال ورود">
            <span class="material-symbols-outlined text-[15px]">logout</span>
            <span>خروج امن</span>
          </a>
        </div>
      </div>
    </aside>'''

def refactor_file(filename):
    path = os.path.join(frontend_dir, filename)
    c = open(path, 'r', encoding='utf-8').read()

    # 1. Update body tag
    c = re.sub(
        r'<body[^>]*>',
        '<body class="app-shell antialiased min-h-screen bg-[#fdf8fa] text-on-surface p-4 sm:p-6 lg:p-8">',
        c,
        count=1
    )

    # 2. Extract Head (everything up to </head>)
    head_end_idx = c.find('</head>')
    if head_end_idx == -1:
        print(f"Error: No </head> in {filename}")
        return
    head_part = c[:head_end_idx + 7]

    # 3. Ambient lights
    ambient_match = re.search(r'<!-- Ambient Lighting Accents -->.*?</div>\s*</div>', c, re.DOTALL)
    ambient_html = ambient_match.group(0) if ambient_match else ''

    # 4. Extract Main Workspace Content
    ws_idx = c.find('<!-- Left Main Workspace -->')
    if ws_idx == -1:
        print(f"Error: No '<!-- Left Main Workspace -->' in {filename}")
        return

    # Find where the left div starts
    div_match = re.search(r'<div class="[^"]*flex-1 min-w-0[^"]*">', c[ws_idx:])
    if not div_match:
        print(f"Error: No left div in {filename}")
        return

    content_start_idx = ws_idx + div_match.end()

    # Find the end of main content before footer or scripts
    ftr_idx = c.find('<footer')
    if ftr_idx == -1:
        print(f"Error: No <footer in {filename}")
        return

    before_ftr = c[content_start_idx:ftr_idx]

    # Strip the trailing closing tags of the old layout:
    # </div>\s*</div>\s*</main>
    # Note: some pages may have trailing scripts or modals before footer
    closing_pattern = r'\s*</div>\s*</div>\s*</main>\s*'
    split_parts = re.split(closing_pattern, before_ftr)
    inner_workspace = split_parts[0]
    trailing_elements = split_parts[1] if len(split_parts) > 1 else ''

    # Find footer end
    ftr_end_idx = c.find('</footer>', ftr_idx) + 9
    after_footer = c[ftr_end_idx:]

    # Remove any extra </body></html> from after_footer so we control it
    after_footer = re.sub(r'</body>\s*</html>\s*', '', after_footer).strip()

    # Build new sidebar
    sidebar_html = build_sidebar(filename)

    # Assemble new document
    new_doc = f'''{head_part}
<body class="app-shell antialiased min-h-screen bg-[#fdf8fa] text-on-surface p-4 sm:p-6 lg:p-8">
  {ambient_html}

  <!-- UNIFIED SIDEBAR-ONLY ADMIN LAYOUT SHELL (Max-1440px) -->
  <div class="max-w-[1440px] mx-auto flex flex-col lg:flex-row gap-6 items-start w-full relative z-10">
    
{sidebar_html}

    <!-- Left Main Workspace (Massive Breathing Room) -->
    <main class="flex-1 min-w-0 w-full space-y-6 text-right">
{inner_workspace}
    </main>
  </div>
{trailing_elements}
{after_footer}
</body>
</html>
'''

    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_doc)
    print(f"Successfully refactored {filename} to Sidebar-Only Layout")

target_pages = [
    'admin-reception.html', 'admin-calendar.html', 'admin-quick-booking.html',
    'pos-cashier.html', 'client-crm.html', 'staff-shifts.html',
    'staff-portal.html', 'staff-commission.html', 'inventory.html',
    'inventory-advanced.html'
]

for p in target_pages:
    refactor_file(p)
