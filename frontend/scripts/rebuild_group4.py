import sys, os, re

sys.stdout.reconfigure(encoding='utf-8')
FRONTEND_DIR = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"

def get_header(html_text):
    m = re.search(r'(<!DOCTYPE html>.*?<main[^>]*>)', html_text, re.DOTALL)
    if not m:
        raise ValueError("Could not find opening main tag")
    return m.group(1)

def get_footer(html_text):
    idx = html_text.rfind('</main>')
    if idx == -1:
        raise ValueError("Could not find closing main tag")
    return html_text[idx:]

def get_sidebar(active_page):
    links = [
        ('admin-reception.html', 'grid_view', 'داشبورد پذیرش'),
        ('admin-calendar.html', 'calendar_month', 'تقویم و نوبت‌دهی'),
        ('pos-cashier.html', 'payments', 'صندوق و پوز فروش'),
        ('client-crm.html', 'perm_contact_calendar', 'پرونده کلاینت‌ها (CRM)'),
        ('staff-shifts.html', 'schedule', 'شیفت و حضور پرسنل'),
        ('staff-portal.html', 'badge', 'پورتال آرتیست'),
        ('staff-commission.html', 'price_change', 'پورسانت و مالی'),
        ('inventory.html', 'inventory_2', 'انبار و ملزومات'),
        ('inventory-advanced.html', 'science', 'فرمولاسیون و میلی‌گرم'),
    ]

    nav_links = ""
    for path, icon, title in links:
        if path == active_page:
            cls = "bg-[#d23284]/10 text-[#d23284] font-bold"
        else:
            cls = "text-slate-600 hover:bg-slate-50 hover:text-slate-900 font-medium"
        nav_links += f'''
        <a href="{path}" class="flex items-center gap-2.5 px-3.5 py-2 rounded-xl transition-all whitespace-nowrap {cls}">
          <span class="material-symbols-outlined text-[18px]">{icon}</span>
          <span>{title}</span>
        </a>'''

    return f'''
    <!-- Right Admin Navigation Sidebar -->
    <aside class="w-full lg:w-64 shrink-0 bg-white p-4 rounded-2xl border border-slate-200/80 shadow-sm space-y-4 lg:sticky lg:top-24 text-right">
      <!-- Brand Header -->
      <div class="flex items-center gap-3 px-2 pb-3 border-b border-slate-100">
        <div class="w-10 h-10 rounded-xl bg-pink-50 border border-pink-100 flex items-center justify-center text-[#d23284] shrink-0">
          <span class="material-symbols-outlined text-[20px]">auto_awesome</span>
        </div>
        <div>
          <h2 class="text-sm font-bold text-slate-800">گَلَس دریم</h2>
          <p class="text-[11px] text-slate-500">پنل مدیریت سالن و آکادمی</p>
        </div>
      </div>

      <!-- Quick Action: ثبت نوبت جدید -->
      <a href="booking.html" class="btn btn-primary h-10 w-full rounded-xl text-xs font-semibold shadow-xs flex items-center justify-center gap-1.5 whitespace-nowrap">
        <span class="material-symbols-outlined text-[18px]">add</span>
        <span>ثبت نوبت جدید</span>
      </a>

      <!-- Navigation Menu Links -->
      <nav class="flex flex-col gap-1 text-xs">
        {nav_links}
      </nav>

      <!-- User Profile Card -->
      <div class="pt-3 border-t border-slate-100 flex items-center justify-between text-xs">
        <div class="flex items-center gap-2">
          <div class="w-8 h-8 rounded-full bg-pink-100 text-[#d23284] flex items-center justify-center font-bold text-xs">س</div>
          <div>
            <div class="font-bold text-slate-800">سارا افشار</div>
            <div class="text-[10px] text-slate-400">مدیر داخلی سالن</div>
          </div>
        </div>
        <a href="index.html" class="text-slate-400 hover:text-slate-700" title="خروج به سایت">
          <span class="material-symbols-outlined text-[18px]">logout</span>
        </a>
      </div>
    </aside>
    '''

print("Group 4 helper loaded")
def rebuild_admin_reception():
    path = os.path.join(FRONTEND_DIR, 'admin-reception.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*function switchTimeframe.*?)(?:\s*</body>|\Z)', content, re.DOTALL)
    reception_script = script_m.group(1) if script_m else ""
    if reception_script and reception_script not in footer:
        footer = footer.replace('</body>', f'{reception_script}\n</body>')

    sidebar = get_sidebar('admin-reception.html')

    body = f'''
    <div class="flex flex-col lg:flex-row gap-8 items-start w-full">
      {sidebar}

      <!-- Left Main Workspace -->
      <div class="flex-1 min-w-0 space-y-6 text-right w-full">
        <!-- 1. Top Page Title + Quick Action Buttons Bar -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-wrap items-center justify-between gap-4">
          <div class="space-y-1">
            <div class="flex items-center gap-2 text-xs text-[#d23284] font-semibold">
              <span class="w-2 h-2 rounded-full bg-[#d23284] animate-pulse"></span>
              <span>پایش زنده و هوشمند شعبه فرشته • سالن و آکادمی VIP</span>
            </div>
            <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
              سلام سارا عزیز <span class="text-[#d23284]">✨</span>
            </h1>
            <p class="text-xs text-slate-500">
              نمای کلی عملکرد امروز سالن و آکادمی. کلیه ۸ یونیت بیوتی فعال بوده و ۲ کارگاه حضوری در جریان است.
            </p>
          </div>

          <div class="flex flex-wrap items-center gap-2">
            <button type="button" class="btn btn-outline h-9 px-3.5 rounded-xl text-xs font-semibold text-slate-700 border-slate-200 hover:bg-slate-50 flex items-center gap-1.5 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px] text-[#d23284]">account_balance_wallet</span>
              <span>ثبت هزینه متریال</span>
            </button>
            <button type="button" class="btn btn-outline h-9 px-3.5 rounded-xl text-xs font-semibold text-slate-700 border-slate-200 hover:bg-slate-50 flex items-center gap-1.5 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px] text-blue-600">verified</span>
              <span>صدور مدرک هنرجو</span>
            </button>
            <button type="button" class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1.5 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">send</span>
              <span>پیامک تخفیف فوری</span>
            </button>
          </div>
        </div>

        <!-- 2. KPI Stat Cards Row -->
        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-3">
            <div class="flex items-start justify-between">
              <div class="w-10 h-10 rounded-xl bg-pink-50 text-[#d23284] flex items-center justify-center">
                <span class="material-symbols-outlined text-[20px]">payments</span>
              </div>
              <span class="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[11px] font-bold">۱۸٪+ رشد</span>
            </div>
            <div>
              <span class="text-xs text-slate-500 block mb-1">درآمد خالص امروز سالن</span>
              <div class="flex items-baseline gap-1">
                <span class="text-xl font-bold text-slate-900 price-val">۲۸,۴۵۰,۰۰۰</span>
                <span class="text-xs text-slate-500">تومان</span>
              </div>
            </div>
          </div>

          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-3">
            <div class="flex items-start justify-between">
              <div class="w-10 h-10 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center">
                <span class="material-symbols-outlined text-[20px]">calendar_month</span>
              </div>
              <span class="px-2 py-0.5 rounded-md bg-blue-50 text-blue-700 text-[11px] font-bold">۸۵٪ پر</span>
            </div>
            <div>
              <span class="text-xs text-slate-500 block mb-1">نوبت‌های تکمیل شده امروز</span>
              <div class="flex items-baseline gap-1">
                <span class="text-xl font-bold text-slate-900 price-val">۲۴</span>
                <span class="text-xs text-slate-500">نوبت (۴ سانس مانده)</span>
              </div>
            </div>
          </div>

          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-3">
            <div class="flex items-start justify-between">
              <div class="w-10 h-10 rounded-xl bg-amber-50 text-amber-700 flex items-center justify-center">
                <span class="material-symbols-outlined text-[20px]">science</span>
              </div>
              <span class="px-2 py-0.5 rounded-md bg-amber-50 text-amber-800 text-[11px] font-bold">موجودی امن</span>
            </div>
            <div>
              <span class="text-xs text-slate-500 block mb-1">مصرف مواد نانوکراتین</span>
              <div class="flex items-baseline gap-1">
                <span class="text-xl font-bold text-slate-900 price-val">۱,۳۴۰</span>
                <span class="text-xs text-slate-500">گرم (توزین دقیق)</span>
              </div>
            </div>
          </div>

          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-3">
            <div class="flex items-start justify-between">
              <div class="w-10 h-10 rounded-xl bg-purple-50 text-purple-700 flex items-center justify-center">
                <span class="material-symbols-outlined text-[20px]">star</span>
              </div>
              <span class="px-2 py-0.5 rounded-md bg-purple-50 text-purple-700 text-[11px] font-bold">۱۰۰٪ رضایت</span>
            </div>
            <div>
              <span class="text-xs text-slate-500 block mb-1">امتیاز تجربه مشتریان</span>
              <div class="flex items-baseline gap-1">
                <span class="text-xl font-bold text-slate-900 price-val">۴.۹۸</span>
                <span class="text-xs text-slate-500">از ۵.۰ (۱۸ نظر)</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 3. Revenue Chart Section -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-4">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-3 border-b border-slate-100">
            <div>
              <h2 class="text-sm font-bold text-slate-800">نمودار پایش فروش و ثبت نام آکادمی</h2>
              <p class="text-xs text-slate-500 mt-0.5">مقایسه تفکیکی درآمد خدمات سالن در برابر ورکشاپ‌های آموزشی</p>
            </div>
            <div class="flex items-center gap-1.5 p-1 bg-slate-100 rounded-xl text-xs" id="chart-filter-group">
              <button class="px-3 py-1 rounded-lg bg-[#d23284] text-white font-bold whitespace-nowrap" onclick="switchTimeframe('day', this)">امروز</button>
              <button class="px-3 py-1 rounded-lg text-slate-600 hover:text-slate-900 whitespace-nowrap" onclick="switchTimeframe('week', this)">هفته</button>
              <button class="px-3 py-1 rounded-lg text-slate-600 hover:text-slate-900 whitespace-nowrap" onclick="switchTimeframe('month', this)">ماه</button>
            </div>
          </div>

          <!-- SVG Chart Area -->
          <div class="w-full h-56 relative flex items-center justify-center">
            <svg class="w-full h-full overflow-visible" id="revenueChartSvg" viewBox="0 0 800 200">
              <defs>
                <linearGradient id="salonAreaGrad" x1="0" x2="0" y1="0" y2="1">
                  <stop offset="0%" stop-color="#d23284" stop-opacity="0.3"></stop>
                  <stop offset="100%" stop-color="#d23284" stop-opacity="0.0"></stop>
                </linearGradient>
                <linearGradient id="academyAreaGrad" x1="0" x2="0" y1="0" y2="1">
                  <stop offset="0%" stop-color="#3b82f6" stop-opacity="0.25"></stop>
                  <stop offset="100%" stop-color="#3b82f6" stop-opacity="0.0"></stop>
                </linearGradient>
              </defs>
              <path d="M 0,160 Q 200,60 400,90 T 800,40 L 800,200 L 0,200 Z" fill="url(#salonAreaGrad)" id="salonArea"></path>
              <path d="M 0,160 Q 200,60 400,90 T 800,40" fill="none" id="salonLine" stroke="#d23284" stroke-width="3"></path>
              <path d="M 0,180 Q 200,120 400,140 T 800,90 L 800,200 L 0,200 Z" fill="url(#academyAreaGrad)" id="academyArea"></path>
              <path d="M 0,180 Q 200,120 400,140 T 800,90" fill="none" id="academyLine" stroke="#3b82f6" stroke-width="2.5"></path>
            </svg>
          </div>
          <div class="flex items-center justify-center gap-6 text-xs text-slate-500 pt-2 border-t border-slate-100">
            <span class="flex items-center gap-1.5"><span class="w-3 h-3 rounded-full bg-[#d23284]"></span>درآمد خدمات احیا و سالن</span>
            <span class="flex items-center gap-1.5"><span class="w-3 h-3 rounded-full bg-blue-500"></span>شهریه آکادمی و ورکشاپ</span>
          </div>
        </div>

        <!-- 4. Today's Appointments Data Table -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800">نوبت‌های جاری شیفت امروز سالن</h2>
            <a href="admin-calendar.html" class="text-xs text-[#d23284] hover:underline whitespace-nowrap">مشاهده در تقویم کامل</a>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-right border-collapse min-w-[700px] text-xs">
              <thead>
                <tr class="border-b border-slate-200 text-slate-700 font-bold">
                  <th class="py-3 px-3 whitespace-nowrap">ساعت سانس</th>
                  <th class="py-3 px-3 whitespace-nowrap">نام کلاینت</th>
                  <th class="py-3 px-3 whitespace-nowrap">خدمت درخواستی</th>
                  <th class="py-3 px-3 whitespace-nowrap">مستر آرتیست</th>
                  <th class="py-3 px-3 whitespace-nowrap">مبلغ فاکتور</th>
                  <th class="py-3 px-3 whitespace-nowrap">وضعیت پرداخت</th>
                  <th class="py-3 px-3 whitespace-nowrap">عملیات</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-600">
                <tr>
                  <td class="py-3 px-3 font-mono font-bold text-slate-800 whitespace-nowrap">۱۰:۰۰ - ۱۳:۰۰</td>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">سحر رادمنش</td>
                  <td class="py-3 px-3 whitespace-nowrap">نانوریباندینگ و فیلرتراپی مو</td>
                  <td class="py-3 px-3 whitespace-nowrap">نگار رادفر</td>
                  <td class="py-3 px-3 font-mono font-bold whitespace-nowrap">۲,۴۰۰,۰۰۰ ت</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[11px] font-bold">تسویه کامل ✓</span></td>
                  <td class="py-3 px-3 whitespace-nowrap"><a href="pos-cashier.html" class="text-[#d23284] font-semibold hover:underline">فاکتور</a></td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-mono font-bold text-slate-800 whitespace-nowrap">۱۳:۳۰ - ۱۵:۳۰</td>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">دکتر بهناز صبوری</td>
                  <td class="py-3 px-3 whitespace-nowrap">بوتاکس سرد کلاژن و اسپا</td>
                  <td class="py-3 px-3 whitespace-nowrap">مهسا تهرانی</td>
                  <td class="py-3 px-3 font-mono font-bold whitespace-nowrap">۱,۸۵۰,۰۰۰ ت</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-pink-50 text-[#d23284] text-[11px] font-bold">بیعانه ۸۵۰ ت</span></td>
                  <td class="py-3 px-3 whitespace-nowrap"><a href="pos-cashier.html" class="text-[#d23284] font-semibold hover:underline">تسویه نهایی</a></td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-mono font-bold text-slate-800 whitespace-nowrap">۱۶:۰۰ - ۲۰:۰۰</td>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">مونا حسینی (عروس VIP)</td>
                  <td class="py-3 px-3 whitespace-nowrap">پکیج گلدن پرنسس و بالیاژ</td>
                  <td class="py-3 px-3 whitespace-nowrap">آیدا مقدم</td>
                  <td class="py-3 px-3 font-mono font-bold whitespace-nowrap">۱۲,۸۰۰,۰۰۰ ت</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[11px] font-bold">تسویه کامل ✓</span></td>
                  <td class="py-3 px-3 whitespace-nowrap"><a href="pos-cashier.html" class="text-[#d23284] font-semibold hover:underline">فاکتور</a></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
    '''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ admin-reception.html rebuilt successfully!")

def rebuild_admin_calendar():
    path = os.path.join(FRONTEND_DIR, 'admin-calendar.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*function toggleQuickModal.*?)(?:\s*</body>|\Z)', content, re.DOTALL)
    cal_script = script_m.group(1) if script_m else ""
    if cal_script and cal_script not in footer:
        footer = footer.replace('</body>', f'{cal_script}\n</body>')

    sidebar = get_sidebar('admin-calendar.html')

    body = f'''
    <div class="flex flex-col lg:flex-row gap-8 items-start w-full">
      {sidebar}

      <!-- Left Main Workspace -->
      <div class="flex-1 min-w-0 space-y-6 text-right w-full">
        <!-- 1. Top Bar -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-wrap items-center justify-between gap-4">
          <div class="space-y-1">
            <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
              تقویم و جدول زمان‌بندی نوبت‌ها 📅
            </h1>
            <p class="text-xs text-slate-500">
              مدیریت سانس‌های لاین‌های زیبایی، وضعیت یونیت‌ها و رزروهای کلاینت در شعبه الهیه.
            </p>
          </div>

          <div class="flex flex-wrap items-center gap-2">
            <div class="flex items-center gap-1 bg-slate-50 border border-slate-200 px-3 py-1.5 rounded-xl text-xs font-bold text-slate-800">
              <span class="material-symbols-outlined text-[16px] text-[#d23284]">calendar_today</span>
              <span>پنج‌شنبه، ۲۰ اردیبهشت ۱۴۰۳</span>
            </div>
            <button type="button" class="btn btn-outline h-9 px-3 rounded-xl text-xs font-semibold text-slate-700 border-slate-200" id="blockSlotBtn">
              <span id="blockSlotText">بلاک زمان ناهار/نظافت</span>
            </button>
            <a href="booking.html" class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">add</span>
              <span>ثبت نوبت تلفنی</span>
            </a>
          </div>
        </div>

        <!-- 2. KPI Cards Row -->
        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">ظرفیت سانس‌های امروز:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-slate-900 price-val">۸۵٪</span>
              <span class="text-xs text-emerald-600 font-bold">(۲۸ از ۳۲ سانس)</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">یونیت‌های فعال در شیفت:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-[#d23284] price-val">۸</span>
              <span class="text-xs text-slate-500">صندلی بیوتی</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">مجموع دریافتی بیعانه‌ها:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-slate-900 price-val">۱۲,۲۰۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">کنسلی یا جابجایی:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-emerald-600 price-val">۰</span>
              <span class="text-xs text-slate-500">مورد در ۴۸ ساعت گذشته</span>
            </div>
          </div>
        </div>

        <!-- 3. Calendar Grid Panel -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800">تایم‌لاین ستونی مستر آرتیست‌ها</h2>
            <div class="flex items-center gap-3 text-xs text-slate-500">
              <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-full bg-pink-500"></span>رزرو قطعی</span>
              <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-full bg-amber-400"></span>در انتظار مراجعه</span>
              <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-full bg-slate-300"></span>بلاک شده</span>
            </div>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-right border-collapse min-w-[700px] text-xs">
              <thead>
                <tr class="border-b border-slate-200 text-slate-700 font-bold">
                  <th class="py-3 px-3 w-20 whitespace-nowrap">ساعت</th>
                  <th class="py-3 px-3 whitespace-nowrap">نگار رادفر (لاین احیا)</th>
                  <th class="py-3 px-3 whitespace-nowrap">مهسا تهرانی (لاین بوتاکس)</th>
                  <th class="py-3 px-3 whitespace-nowrap">آیدا مقدم (رنگ و بالیاژ)</th>
                  <th class="py-3 px-3 whitespace-nowrap">نیلوفر رستمی (ناخن و اسپا)</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-600">
                <tr>
                  <td class="py-3 px-3 font-mono font-bold text-slate-800 whitespace-nowrap">۱۰:۰۰</td>
                  <td class="py-3 px-3" rowspan="2">
                    <div class="p-2.5 rounded-xl bg-pink-50 border border-pink-100 text-right space-y-1">
                      <span class="font-bold text-[#d23284] block">سحر رادمنش (نانوریباندینگ)</span>
                      <span class="text-[11px] text-slate-500 block">مدت: ۱۸۰ دقیقه • تسویه شد</span>
                    </div>
                  </td>
                  <td class="py-3 px-3">
                    <div class="p-2.5 rounded-xl bg-emerald-50 border border-emerald-100 text-right space-y-1">
                      <span class="font-bold text-emerald-800 block">مریم حسینی (بوتاکس)</span>
                      <span class="text-[11px] text-slate-500 block">مدت: ۹۰ دقیقه</span>
                    </div>
                  </td>
                  <td class="py-3 px-3" rowspan="3">
                    <div class="p-2.5 rounded-xl bg-purple-50 border border-purple-100 text-right space-y-1">
                      <span class="font-bold text-purple-900 block">مونا حسینی (بالیاژ روسی)</span>
                      <span class="text-[11px] text-slate-500 block">مدت: ۴ ساعت کامل</span>
                    </div>
                  </td>
                  <td class="py-3 px-3">
                    <div class="p-2.5 rounded-xl bg-slate-50 border border-slate-100 text-right space-y-1">
                      <span class="font-bold text-slate-800 block">ساناز پیروز (ژلیش ناخن)</span>
                      <span class="text-[11px] text-slate-500 block">مدت: ۶۰ دقیقه</span>
                    </div>
                  </td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-mono font-bold text-slate-800 whitespace-nowrap">۱۲:۰۰</td>
                  <td class="py-3 px-3">
                    <span class="text-slate-400 font-medium">آماده‌سازی یونیت</span>
                  </td>
                  <td class="py-3 px-3">
                    <span class="text-slate-400 font-medium">سانس آزاد برای رزرو</span>
                  </td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-mono font-bold text-slate-800 whitespace-nowrap">۱۴:۰۰</td>
                  <td class="py-3 px-3" colspan="4">
                    <div class="p-2 rounded-xl bg-slate-100 text-slate-600 text-center font-bold">
                      بازه استراحت ناهار، نظافت و استریلیزاسیون ابزار سالن
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- Modals -->
        <div id="hairModal" class="hidden fixed inset-0 z-50 bg-black/50 backdrop-blur-sm flex items-center justify-center p-4">
          <div class="bg-white rounded-2xl p-6 max-w-md w-full text-right space-y-3">
            <h3 class="font-bold text-slate-800 text-sm" id="hairModalClient">جزئیات پرونده مو</h3>
            <p class="text-xs text-slate-600" id="hairModalService"></p>
            <p class="text-xs text-slate-500" id="hairModalDiagnosis"></p>
            <button class="btn btn-primary h-9 w-full rounded-xl text-xs font-semibold" onclick="toggleQuickModal('hairModal')">بستن</button>
          </div>
        </div>
        <div id="booking-modal" class="hidden"></div>
        <div id="course-modal" class="hidden"></div>
      </div>
    </div>
    '''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ admin-calendar.html rebuilt successfully!")

def rebuild_pos_cashier():
    path = os.path.join(FRONTEND_DIR, 'pos-cashier.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    sidebar = get_sidebar('pos-cashier.html')

    body = f'''
    <div class="flex flex-col lg:flex-row gap-8 items-start w-full">
      {sidebar}

      <!-- Left Main Workspace -->
      <div class="flex-1 min-w-0 space-y-6 text-right w-full">
        <!-- 1. Top Bar -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-wrap items-center justify-between gap-4">
          <div class="space-y-1">
            <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
              صندوق پوز فروش و صدور فاکتور 💳
            </h1>
            <p class="text-xs text-slate-500">
              ثبت دریافتی خدمات سالن، دوره‌های آکادمی و محصولات هوم‌کر همراه با چاپ آنی فاکتور مالیاتی.
            </p>
          </div>

          <div class="flex items-center gap-2">
            <span class="px-3 py-1.5 rounded-xl bg-pink-50 text-[#d23284] text-xs font-semibold border border-pink-100 whitespace-nowrap">
              صندوق فعال: شماره ۱ (شعبه الهیه)
            </span>
          </div>
        </div>

        <!-- 2. 12-Column POS Layout -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          <!-- Right (7 Cols in RTL): Product/Service Selector -->
          <div class="lg:col-span-7 bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-5">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100">
              <h2 class="text-sm font-bold text-slate-800">انتخاب خدمات و محصولات:</h2>
              <div class="relative w-48 sm:w-64">
                <input class="input-field w-full h-9 pr-3 pl-8 text-xs bg-slate-50 border border-slate-200 rounded-xl" placeholder="جستجو با بارکد یا نام..." type="text"/>
                <span class="material-symbols-outlined absolute left-2 top-2 text-slate-400 text-[18px]">search</span>
              </div>
            </div>

            <!-- Quick Items Grid -->
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 hover:border-[#d23284] cursor-pointer transition-all flex items-center justify-between">
                <div>
                  <span class="font-bold text-slate-800 block">کراتین ابریشمی نانو</span>
                  <span class="text-[11px] text-slate-500">لاین احیای مو</span>
                </div>
                <div class="text-left">
                  <span class="font-bold text-slate-900 block">۲,۴۰۰,۰۰۰ ت</span>
                  <span class="text-[10px] text-[#d23284] font-semibold">+ افزودن</span>
                </div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 hover:border-[#d23284] cursor-pointer transition-all flex items-center justify-between">
                <div>
                  <span class="font-bold text-slate-800 block">بوتاکس سرد کلاژن</span>
                  <span class="text-[11px] text-slate-500">لاین پروتئین‌تراپی</span>
                </div>
                <div class="text-left">
                  <span class="font-bold text-slate-900 block">۱,۸۵۰,۰۰۰ ت</span>
                  <span class="text-[10px] text-[#d23284] font-semibold">+ افزودن</span>
                </div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 hover:border-[#d23284] cursor-pointer transition-all flex items-center justify-between">
                <div>
                  <span class="font-bold text-slate-800 block">بالیاژ روسی و لایت</span>
                  <span class="text-[11px] text-slate-500">لاین رنگ و مش</span>
                </div>
                <div class="text-left">
                  <span class="font-bold text-slate-900 block">۳,۲۰۰,۰۰۰ ت</span>
                  <span class="text-[10px] text-[#d23284] font-semibold">+ افزودن</span>
                </div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 hover:border-[#d23284] cursor-pointer transition-all flex items-center justify-between">
                <div>
                  <span class="font-bold text-slate-800 block">اولاپلکس No.3 (هوم‌کر)</span>
                  <span class="text-[11px] text-slate-500">محصول مصرف خانگی</span>
                </div>
                <div class="text-left">
                  <span class="font-bold text-slate-900 block">۱,۳۸۰,۰۰۰ ت</span>
                  <span class="text-[10px] text-[#d23284] font-semibold">+ افزودن</span>
                </div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 hover:border-[#d23284] cursor-pointer transition-all flex items-center justify-between">
                <div>
                  <span class="font-bold text-slate-800 block">شامپو فری‌سولفات K-Pro</span>
                  <span class="text-[11px] text-slate-500">محصول ۵۰۰ میل</span>
                </div>
                <div class="text-left">
                  <span class="font-bold text-slate-900 block">۹۸۰,۰۰۰ ت</span>
                  <span class="text-[10px] text-[#d23284] font-semibold">+ افزودن</span>
                </div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 hover:border-[#d23284] cursor-pointer transition-all flex items-center justify-between">
                <div>
                  <span class="font-bold text-slate-800 block">ورکشاپ نانوریباندینگ</span>
                  <span class="text-[11px] text-slate-500">دوره آکادمی حضوری</span>
                </div>
                <div class="text-left">
                  <span class="font-bold text-slate-900 block">۳,۶۵۰,۰۰۰ ت</span>
                  <span class="text-[10px] text-[#d23284] font-semibold">+ افزودن</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Left (5 Cols in RTL): Live Cashier Receipt Invoice -->
          <div class="lg:col-span-5 sticky top-24 bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm space-y-5">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100">
              <h2 class="text-base font-bold text-slate-800">پیش‌فاکتور جاری صندوق</h2>
              <span class="text-xs text-slate-400 font-mono">INV-8492</span>
            </div>

            <div class="space-y-1.5">
              <label class="text-xs text-slate-500">نام کلاینت / شماره اشتراک:</label>
              <input class="input-field w-full h-9 px-3 rounded-xl bg-slate-50 border border-slate-200 text-xs" placeholder="نام مشتری یا شماره موبایل..." type="text" value="سحر رادمنش (09121112233)"/>
            </div>

            <!-- Items in Cart -->
            <div class="space-y-2 pt-2 border-t border-slate-100 text-xs">
              <div class="flex justify-between items-center p-2 rounded-lg bg-slate-50">
                <div>
                  <span class="font-bold text-slate-800 block">کراتین ابریشمی نانو</span>
                  <span class="text-[10px] text-slate-400">آرتیست: نگار رادفر</span>
                </div>
                <span class="font-bold text-slate-900">۲,۴۰۰,۰۰۰ ت</span>
              </div>
              <div class="flex justify-between items-center p-2 rounded-lg bg-slate-50">
                <div>
                  <span class="font-bold text-slate-800 block">شامپو فری‌سولفات K-Pro</span>
                  <span class="text-[10px] text-slate-400">تعداد: ۱ عدد</span>
                </div>
                <span class="font-bold text-slate-900">۹۸۰,۰۰۰ ت</span>
              </div>
            </div>

            <!-- Price Breakdown -->
            <div class="pt-3 border-t border-dashed border-slate-200 space-y-2 text-xs text-slate-600">
              <div class="flex justify-between items-center">
                <span>جمع اقلام:</span>
                <span>۳,۳۸۰,۰۰۰ ت</span>
              </div>
              <div class="flex justify-between items-center text-[#d23284]">
                <span>تخفیف باشگاه مشتریان (۱۰٪):</span>
                <span class="font-bold">- ۳۳۸,۰۰۰ ت</span>
              </div>
              <div class="flex justify-between items-center text-slate-800 font-bold pt-2 border-t border-slate-100">
                <span class="text-sm">مبلغ کل قابل تسویه:</span>
                <span class="text-lg text-[#d23284] price-val">۳,۰۴۲,۰۰۰ ت</span>
              </div>
            </div>

            <!-- Payment Button -->
            <button class="btn btn-primary h-12 w-full rounded-xl text-xs font-semibold shadow-md flex items-center justify-center gap-2 whitespace-nowrap" type="button">
              <span class="material-symbols-outlined text-[20px]">point_of_sale</span>
              <span>ارسال به دستگاه کارت‌خوان پوز (سامان)</span>
            </button>
          </div>
        </div>
      </div>
    </div>
    '''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ pos-cashier.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_admin_reception()
    rebuild_admin_calendar()
    rebuild_pos_cashier()
def rebuild_client_crm():
    path = os.path.join(FRONTEND_DIR, 'client-crm.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*// Simple interactive feedback for client selection.*?)(?:\s*</body>|\Z)', content, re.DOTALL)
    crm_script = script_m.group(1) if script_m else ""
    if crm_script and crm_script not in footer:
        footer = footer.replace('</body>', f'{crm_script}\n</body>')

    sidebar = get_sidebar('client-crm.html')

    body = f'''
    <div class="flex flex-col lg:flex-row gap-8 items-start w-full">
      {sidebar}

      <!-- Left Main Workspace -->
      <div class="flex-1 min-w-0 space-y-6 text-right w-full">
        <!-- 1. Top Bar -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-wrap items-center justify-between gap-4">
          <div class="space-y-1">
            <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
              پرونده مراجعین و سامانه مدیریت مشتریان (CRM) 📋
            </h1>
            <p class="text-xs text-slate-500">
              سوابق تریکولوژی، آنالیز میکروسکوپی مو، سابقه رنگ و دکلره، و امتیازات باشگاه وفاداری کلاینت‌ها.
            </p>
          </div>

          <div class="flex flex-wrap items-center gap-2">
            <div class="relative w-48 sm:w-64">
              <input class="input-field w-full h-9 pr-3 pl-8 text-xs bg-slate-50 border border-slate-200 rounded-xl" placeholder="جستجوی نام یا شماره موبایل..." type="text"/>
              <span class="material-symbols-outlined absolute left-2 top-2 text-slate-400 text-[18px]">search</span>
            </div>
            <button class="btn btn-primary h-9 px-3.5 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">person_add</span>
              <span>پرونده جدید</span>
            </button>
          </div>
        </div>

        <!-- 2. KPI Cards Row -->
        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">کل پرونده‌های ثبت‌شده:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-slate-900 price-val">۱,۴۲۰</span>
              <span class="text-xs text-slate-500">نفر کلاینت</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">نرخ بازگشت مشتری (Retention):</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-emerald-600 price-val">۷۸٪</span>
              <span class="text-xs text-slate-500">مراجعات ماهانه</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">اعضای سطح طلایی و VIP:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-[#d23284] price-val">۳۴۰</span>
              <span class="text-xs text-slate-500">نفر</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">ارزش میانگین کلاینت (LTV):</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-slate-900 price-val">۲,۱۰۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان در سال</span>
            </div>
          </div>
        </div>

        <!-- 3. Client Records Table -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800">لیست کلاینت‌های وفادار و پرونده‌های فعال</h2>
            <span class="text-xs text-slate-400">نمایش ۱۰ پرونده اخیر</span>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-right border-collapse min-w-[700px] text-xs">
              <thead>
                <tr class="border-b border-slate-200 text-slate-700 font-bold">
                  <th class="py-3 px-3 whitespace-nowrap">کلاینت</th>
                  <th class="py-3 px-3 whitespace-nowrap">شماره تماس</th>
                  <th class="py-3 px-3 whitespace-nowrap">سطح باشگاه</th>
                  <th class="py-3 px-3 whitespace-nowrap">آخرین خدمت دریافتی</th>
                  <th class="py-3 px-3 whitespace-nowrap">تاریخ مراجعه</th>
                  <th class="py-3 px-3 whitespace-nowrap">موجودی امتیاز</th>
                  <th class="py-3 px-3 whitespace-nowrap">عملیات</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-600">
                <tr>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">سحر رادمنش</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">09121112233</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-pink-100 text-[#d23284] text-[11px] font-bold">رز طلایی</span></td>
                  <td class="py-3 px-3 whitespace-nowrap">نانوریباندینگ و فیلرتراپی</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۴۰۳/۰۲/۲۰</td>
                  <td class="py-3 px-3 font-mono font-bold text-emerald-600 whitespace-nowrap">۱,۴۵۰ 🌸</td>
                  <td class="py-3 px-3 whitespace-nowrap"><button class="text-[#d23284] font-semibold hover:underline">مشاهده پرونده</button></td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">دکتر بهناز صبوری</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">09124445566</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-amber-100 text-amber-900 text-[11px] font-bold">دایموند VIP</span></td>
                  <td class="py-3 px-3 whitespace-nowrap">بوتاکس سرد کلاژن و اسپا</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۴۰۳/۰۲/۱۸</td>
                  <td class="py-3 px-3 font-mono font-bold text-emerald-600 whitespace-nowrap">۲,۸۰۰ 🌸</td>
                  <td class="py-3 px-3 whitespace-nowrap"><button class="text-[#d23284] font-semibold hover:underline">مشاهده پرونده</button></td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">مونا حسینی</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">09127778899</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-pink-100 text-[#d23284] text-[11px] font-bold">عروس رویال</span></td>
                  <td class="py-3 px-3 whitespace-nowrap">پکیج گلدن پرنسس عروس</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۴۰۳/۰۲/۱۵</td>
                  <td class="py-3 px-3 font-mono font-bold text-emerald-600 whitespace-nowrap">۳,۵۰۰ 🌸</td>
                  <td class="py-3 px-3 whitespace-nowrap"><button class="text-[#d23284] font-semibold hover:underline">مشاهده پرونده</button></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- Consent Toggle hidden anchor -->
        <input type="checkbox" id="consentToggle" class="hidden" checked/>
      </div>
    </div>
    '''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ client-crm.html rebuilt successfully!")

def rebuild_staff_shifts():
    path = os.path.join(FRONTEND_DIR, 'staff-shifts.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*// Simple Vanilla JS Interactive Modal State Handling.*?)(?:\s*</body>|\Z)', content, re.DOTALL)
    shifts_script = script_m.group(1) if script_m else ""
    if shifts_script and shifts_script not in footer:
        footer = footer.replace('</body>', f'{shifts_script}\n</body>')

    sidebar = get_sidebar('staff-shifts.html')

    body = f'''
    <div class="flex flex-col lg:flex-row gap-8 items-start w-full">
      {sidebar}

      <!-- Left Main Workspace -->
      <div class="flex-1 min-w-0 space-y-6 text-right w-full">
        <!-- 1. Top Bar -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-wrap items-center justify-between gap-4">
          <div class="space-y-1">
            <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
              مدیریت شیفت‌ها، تقویم حضور و مرخصی پرسنل ⏰
            </h1>
            <p class="text-xs text-slate-500">
              سامانه پایش ساعات کاری آرتیست‌ها، دستیاران و پذیرش شعبه الهیه و سالن آموزش.
            </p>
          </div>

          <div class="flex flex-wrap items-center gap-2">
            <button type="button" class="btn btn-outline h-9 px-3 rounded-xl text-xs font-semibold text-slate-700 border-slate-200" id="modalOpenBtn">
              <span id="blockSlotBtn">ثبت مرخصی یا بلاک شیفت</span>
            </button>
            <button type="button" class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">add</span>
              <span>تعریف شیفت جدید</span>
            </button>
          </div>
        </div>

        <!-- 2. KPI Cards Row -->
        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">پرسنل حاضر در شیفت امروز:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-slate-900 price-val">۱۲</span>
              <span class="text-xs text-slate-500">نفر فعال</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">ساعات اضافه کاری هفته:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-[#d23284] price-val">۴۲</span>
              <span class="text-xs text-slate-500">ساعت</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">مرخصی‌های تایید شده:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-amber-600 price-val">۲</span>
              <span class="text-xs text-slate-500">نفر در ماه جاری</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">نرخ پوشش شیفت‌ها:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-emerald-600 price-val">۱۰۰٪</span>
              <span class="text-xs text-slate-500">بدون تداخل</span>
            </div>
          </div>
        </div>

        <!-- 3. Shifts Timeline & Table -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden space-y-4" id="timelineContainer">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800">برنامه کاری هفتگی پرسنل (اردیبهشت ۱۴۰۳)</h2>
            <span class="text-xs text-slate-400">هفته سوم ماه</span>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-right border-collapse min-w-[700px] text-xs">
              <thead>
                <tr class="border-b border-slate-200 text-slate-700 font-bold">
                  <th class="py-3 px-3 whitespace-nowrap">نام همکار</th>
                  <th class="py-3 px-3 whitespace-nowrap">سمت و لاین</th>
                  <th class="py-3 px-3 whitespace-nowrap">شنبه</th>
                  <th class="py-3 px-3 whitespace-nowrap">یکشنبه</th>
                  <th class="py-3 px-3 whitespace-nowrap">دوشنبه</th>
                  <th class="py-3 px-3 whitespace-nowrap">سه‌شنبه</th>
                  <th class="py-3 px-3 whitespace-nowrap">چهارشنبه</th>
                  <th class="py-3 px-3 whitespace-nowrap">پنج‌شنبه</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-600">
                <tr>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">نگار رادفر</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-pink-100 text-[#d23284] text-[11px] font-bold">مستر احیا</span></td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰ - ۱۸</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰ - ۱۸</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰ - ۱۸</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰ - ۱۸</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰ - ۱۸</td>
                  <td class="py-3 px-3 font-mono font-bold text-[#d23284] whitespace-nowrap">۱۰ - ۲۰ (VIP)</td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">مهسا تهرانی</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-purple-100 text-purple-800 text-[11px] font-bold">استاد آکادمی</span></td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۲ - ۲۰</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۲ - ۲۰</td>
                  <td class="py-3 px-3 text-slate-400 whitespace-nowrap">آف هفتگی</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۲ - ۲۰</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۲ - ۲۰</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">ورکشاپ عملی</td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">آیدا مقدم</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-amber-100 text-amber-800 text-[11px] font-bold">رنگ و بالیاژ</span></td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰ - ۱۹</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰ - ۱۹</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰ - ۱۹</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰ - ۱۹</td>
                  <td class="py-3 px-3 text-slate-400 whitespace-nowrap">آف هفتگی</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰ - ۲۰</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- Blocker Modal -->
        <div id="blockerModal" class="hidden fixed inset-0 z-50 bg-black/50 backdrop-blur-sm flex items-center justify-center p-4">
          <div class="bg-white rounded-2xl p-6 max-w-md w-full text-right space-y-4 shadow-xl" id="blockerModalContent">
            <h3 class="text-sm font-bold text-slate-800">ثبت مرخصی یا بلاک سانس</h3>
            <p class="text-xs text-slate-500">زمان مورد نظر در تقویم نوبت‌دهی آنلاین غیرفعال خواهد شد.</p>
            <div class="flex gap-2">
              <button class="btn btn-primary h-9 flex-1 rounded-xl text-xs" id="saveBlockBtn">ذخیره</button>
              <button class="btn btn-outline h-9 flex-1 rounded-xl text-xs" id="cancelModalBtn">انصراف</button>
              <button class="hidden" id="closeModalBtn"></button>
            </div>
          </div>
        </div>
      </div>
    </div>
    '''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ staff-shifts.html rebuilt successfully!")

def rebuild_staff_portal():
    path = os.path.join(FRONTEND_DIR, 'staff-portal.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*// Shift Status Toggle Micro-Interaction.*?)(?:\s*</body>|\Z)', content, re.DOTALL)
    portal_script = script_m.group(1) if script_m else ""
    if portal_script and portal_script not in footer:
        footer = footer.replace('</body>', f'{portal_script}\n</body>')

    sidebar = get_sidebar('staff-portal.html')

    body = f'''
    <div class="flex flex-col lg:flex-row gap-8 items-start w-full">
      {sidebar}

      <!-- Left Main Workspace -->
      <div class="flex-1 min-w-0 space-y-6 text-right w-full">
        <!-- 1. Top Bar -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-wrap items-center justify-between gap-4">
          <div class="space-y-1">
            <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
              پورتال شخصی آرتیست: نگار رادفر 👩‍🎨
            </h1>
            <p class="text-xs text-slate-500">
              مدیریت نوبت‌های اختصاصی، ثبت عکس‌های قبل/بعد و محاسبه درآمد و پورسانت آنلاین.
            </p>
          </div>

          <div class="flex items-center gap-3">
            <div class="flex items-center gap-2 bg-slate-50 border border-slate-200 px-3 py-1.5 rounded-xl text-xs font-mono">
              <span class="material-symbols-outlined text-emerald-500 text-[16px]">timer</span>
              <span id="liveStopwatch">۰۲:۴۵:۱۰</span>
            </div>
            <button class="btn btn-outline h-9 px-3 rounded-xl text-xs font-semibold text-slate-700 border-slate-200" id="toggleCommissionBtn">
              <span class="material-symbols-outlined text-[16px]" id="commissionEyeIcon">visibility_off</span>
            </button>
          </div>
        </div>

        <!-- 2. KPI Cards Row -->
        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">نوبت‌های امروز من:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-slate-900 price-val">۳</span>
              <span class="text-xs text-slate-500">کلاینت (۱ مورد در حال اجرا)</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">پورسانت خالص قابل تسویه:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-[#d23284] price-val" id="commissionValue">۲,۶۵۰,۰۰۰</span>
              <span class="hidden text-xl font-bold text-slate-400" id="commissionHidden">••••••••</span>
              <span class="text-xs text-slate-500">تومان</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">امتیاز رضایت کلاینت‌های من:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-amber-500 price-val">۵.۰</span>
              <span class="text-xs text-slate-500">از ۵.۰ (۴۸ نظر)</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">انعام‌های ثبت‌شده امروز:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-emerald-600 price-val">۱۸۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان</span>
            </div>
          </div>
        </div>

        <!-- 3. Artist Schedule Table -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800">کلاینت‌های سانس امروز نگار رادفر</h2>
            <span class="text-xs text-slate-400">۳ نوبت</span>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-right border-collapse min-w-[700px] text-xs">
              <thead>
                <tr class="border-b border-slate-200 text-slate-700 font-bold">
                  <th class="py-3 px-3 whitespace-nowrap">ساعت</th>
                  <th class="py-3 px-3 whitespace-nowrap">نام کلاینت</th>
                  <th class="py-3 px-3 whitespace-nowrap">خدمت</th>
                  <th class="py-3 px-3 whitespace-nowrap">وضعیت ساقه مو</th>
                  <th class="py-3 px-3 whitespace-nowrap">سهم آرتیست (۴۰٪)</th>
                  <th class="py-3 px-3 whitespace-nowrap">عکس قبل/بعد</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-600">
                <tr>
                  <td class="py-3 px-3 font-mono font-bold whitespace-nowrap">۱۰:۰۰</td>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">سحر رادمنش</td>
                  <td class="py-3 px-3 whitespace-nowrap">نانوریباندینگ و ابریشم‌سازی</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-amber-50 text-amber-800 text-[11px] font-bold">دکلره آسیب‌دیده</span></td>
                  <td class="py-3 px-3 font-mono font-bold text-emerald-600 whitespace-nowrap">۹۶۰,۰۰۰ ت</td>
                  <td class="py-3 px-3 whitespace-nowrap"><button class="text-[#d23284] hover:underline font-semibold">ثبت عکس</button></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <div id="photoModal" class="hidden"></div>
        <div id="passportModal" class="hidden"></div>
      </div>
    </div>
    '''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ staff-portal.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_admin_reception()
    rebuild_admin_calendar()
    rebuild_pos_cashier()
    rebuild_client_crm()
    rebuild_staff_shifts()
    rebuild_staff_portal()
def rebuild_staff_commission():
    path = os.path.join(FRONTEND_DIR, 'staff-commission.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    # Extract inline script
    script_m = re.search(r'(<script>\s*\(function\(\)\s*\{\s*// Interactive payment mode switcher.*?)(?:\s*</body>|\Z)', content, re.DOTALL)
    comm_script = script_m.group(1) if script_m else ""
    if comm_script and comm_script not in footer:
        footer = footer.replace('</body>', f'{comm_script}\n</body>')

    sidebar = get_sidebar('staff-commission.html')

    body = f'''
    <div class="flex flex-col lg:flex-row gap-8 items-start w-full">
      {sidebar}

      <!-- Left Main Workspace -->
      <div class="flex-1 min-w-0 space-y-6 text-right w-full">
        <!-- 1. Top Bar -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-wrap items-center justify-between gap-4">
          <div class="space-y-1">
            <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
              سامانه تسویه‌حساب مالی و پورسانت پرسنل 💰
            </h1>
            <p class="text-xs text-slate-500">
              محاسبه سهم درصدی آرتیست‌ها، کسر بهای متریال مصرفی و گزارشات واریز شبا و پایا.
            </p>
          </div>

          <div class="flex items-center gap-2">
            <button class="btn btn-outline h-9 px-3 rounded-xl text-xs font-semibold text-slate-700 border-slate-200 hover:bg-slate-50 flex items-center gap-1.5 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">file_download</span>
              <span>خروجی اکسل و پایا بانکی</span>
            </button>
            <button class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1.5 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">payments</span>
              <span>تسویه گروهی دوره جاری</span>
            </button>
          </div>
        </div>

        <!-- 2. KPI Cards Row -->
        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">کل فروش ناخالص ماه:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-slate-900 price-val">۱۸۴,۰۰۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">کل پورسانت پرداختی:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-[#d23284] price-val">۷۳,۶۰۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان (۴۰٪)</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">سود خالص سالن:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-emerald-600 price-val">۱۱۰,۴۰۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان (۶۰٪)</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">تسویه‌نشده در انتظار تایید:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-amber-600 price-val">۱۲,۴۰۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان</span>
            </div>
          </div>
        </div>

        <!-- 3. Commission Table -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800">تفکیک کارکرد و پورسانت پرسنل در دوره جاری</h2>
            <span class="text-xs text-slate-400">۱ الی ۲۰ اردیبهشت ۱۴۰۳</span>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-right border-collapse min-w-[700px] text-xs">
              <thead>
                <tr class="border-b border-slate-200 text-slate-700 font-bold">
                  <th class="py-3 px-3 whitespace-nowrap">نام آرتیست</th>
                  <th class="py-3 px-3 whitespace-nowrap">تعداد نوبت</th>
                  <th class="py-3 px-3 whitespace-nowrap">کل فروش ناخالص</th>
                  <th class="py-3 px-3 whitespace-nowrap">درصد پورسانت</th>
                  <th class="py-3 px-3 whitespace-nowrap">کسورات مواد</th>
                  <th class="py-3 px-3 whitespace-nowrap">پورسانت خالص</th>
                  <th class="py-3 px-3 whitespace-nowrap">وضعیت پرداخت</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-600">
                <tr>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">نگار رادفر (احیا)</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۳۲ نوبت</td>
                  <td class="py-3 px-3 font-mono font-bold text-slate-800 whitespace-nowrap">۷۶,۸۰۰,۰۰۰ ت</td>
                  <td class="py-3 px-3 whitespace-nowrap">۴۰٪</td>
                  <td class="py-3 px-3 font-mono text-red-500 whitespace-nowrap">- ۲,۴۰۰,۰۰۰ ت</td>
                  <td class="py-3 px-3 font-mono font-bold text-emerald-600 whitespace-nowrap">۲۸,۳۲۰,۰۰۰ ت</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[11px] font-bold">واریز پایا شد ✓</span></td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">آیدا مقدم (رنگ)</td>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۸ نوبت</td>
                  <td class="py-3 px-3 font-mono font-bold text-slate-800 whitespace-nowrap">۵۷,۶۰۰,۰۰۰ ت</td>
                  <td class="py-3 px-3 whitespace-nowrap">۳۵٪</td>
                  <td class="py-3 px-3 font-mono text-red-500 whitespace-nowrap">- ۳,۱۰۰,۰۰۰ ت</td>
                  <td class="py-3 px-3 font-mono font-bold text-emerald-600 whitespace-nowrap">۱۷,۰۶۰,۰۰۰ ت</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-pink-50 text-[#d23284] text-[11px] font-bold">در انتظار تایید</span></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
    '''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ staff-commission.html rebuilt successfully!")

def rebuild_inventory():
    path = os.path.join(FRONTEND_DIR, 'inventory.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    sidebar = get_sidebar('inventory.html')

    body = f'''
    <div class="flex flex-col lg:flex-row gap-8 items-start w-full">
      {sidebar}

      <!-- Left Main Workspace -->
      <div class="flex-1 min-w-0 space-y-6 text-right w-full">
        <!-- 1. Top Bar -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-wrap items-center justify-between gap-4">
          <div class="space-y-1">
            <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
              مدیریت انبار، کنترل موجودی و سفارش کالا 📦
            </h1>
            <p class="text-xs text-slate-500">
              پایش آنلاین تعداد محصولات سالنی و هوم‌کر، نقطه سفارش مجدد و تاریخ انقضای متریال مصرفی.
            </p>
          </div>

          <div class="flex items-center gap-2">
            <a href="inventory-advanced.html" class="btn btn-outline h-9 px-3 rounded-xl text-xs font-semibold text-slate-700 border-slate-200 hover:bg-slate-50 flex items-center gap-1.5 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px] text-[#d23284]">scale</span>
              <span>پایش میلی‌گرمی فرمولاسیون</span>
            </a>
            <button class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1.5 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">add</span>
              <span>ثبت فاکتور ورود کالا</span>
            </button>
          </div>
        </div>

        <!-- 2. KPI Cards Row -->
        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">کل تنوع اقلام موجود:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-slate-900 price-val">۱۴۲</span>
              <span class="text-xs text-slate-500">قلم کالا</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">اقلام در وضعیت بحرانی:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-red-500 price-val">۳</span>
              <span class="text-xs text-slate-500">قلم زیر حداقل موجودی</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">ارزش کل ریالی انبار:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-[#d23284] price-val">۳۴۰,۰۰۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">سفارشات در حال ارسال:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-emerald-600 price-val">۲</span>
              <span class="text-xs text-slate-500">پارت جدید از برزیل</span>
            </div>
          </div>
        </div>

        <!-- 3. Inventory Table -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800">موجودی انبار مرکزی شعبه الهیه</h2>
            <div class="relative w-48 sm:w-64">
              <input class="input-field w-full h-8 pr-3 pl-8 text-xs bg-slate-50 border border-slate-200 rounded-xl" placeholder="فیلتر بر اساس نام کالا..." type="text"/>
            </div>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-right border-collapse min-w-[700px] text-xs">
              <thead>
                <tr class="border-b border-slate-200 text-slate-700 font-bold">
                  <th class="py-3 px-3 whitespace-nowrap">کد انبار (SKU)</th>
                  <th class="py-3 px-3 whitespace-nowrap">نام کالا</th>
                  <th class="py-3 px-3 whitespace-nowrap">دسته‌بندی</th>
                  <th class="py-3 px-3 whitespace-nowrap">موجودی فعلی</th>
                  <th class="py-3 px-3 whitespace-nowrap">حداقل آلارم</th>
                  <th class="py-3 px-3 whitespace-nowrap">وضعیت تامین</th>
                  <th class="py-3 px-3 whitespace-nowrap">عملیات</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-600">
                <tr>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">OLX-N3-100</td>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">اولاپلکس No.3 هیر پرفکتور</td>
                  <td class="py-3 px-3 whitespace-nowrap">هوم‌کر</td>
                  <td class="py-3 px-3 font-mono font-bold whitespace-nowrap">۱۸ عدد</td>
                  <td class="py-3 px-3 font-mono text-slate-400 whitespace-nowrap">۵ عدد</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[11px] font-bold">موجودی امن ✓</span></td>
                  <td class="py-3 px-3 whitespace-nowrap"><button class="text-[#d23284] hover:underline font-semibold">ویرایش</button></td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">KPRO-COL-500</td>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">ماسک کلاژن K-Pro برزیلی</td>
                  <td class="py-3 px-3 whitespace-nowrap">مصرف سالنی</td>
                  <td class="py-3 px-3 font-mono font-bold text-red-600 whitespace-nowrap">۲ عدد</td>
                  <td class="py-3 px-3 font-mono text-slate-400 whitespace-nowrap">۴ عدد</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-red-50 text-red-700 text-[11px] font-bold">نیاز به سفارش فوری!</span></td>
                  <td class="py-3 px-3 whitespace-nowrap"><button class="text-[#d23284] hover:underline font-semibold">سفارش کالا</button></td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">BRAE-SER-260</td>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">سرم دوفاز محافظ حرارت Braé</td>
                  <td class="py-3 px-3 whitespace-nowrap">هوم‌کر</td>
                  <td class="py-3 px-3 font-mono font-bold whitespace-nowrap">۱۴ عدد</td>
                  <td class="py-3 px-3 font-mono text-slate-400 whitespace-nowrap">۶ عدد</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[11px] font-bold">موجودی امن ✓</span></td>
                  <td class="py-3 px-3 whitespace-nowrap"><button class="text-[#d23284] hover:underline font-semibold">ویرایش</button></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
    '''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ inventory.html rebuilt successfully!")

def rebuild_inventory_advanced():
    path = os.path.join(FRONTEND_DIR, 'inventory-advanced.html')
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    header = get_header(content)
    footer = get_footer(content)

    sidebar = get_sidebar('inventory-advanced.html')

    body = f'''
    <div class="flex flex-col lg:flex-row gap-8 items-start w-full">
      {sidebar}

      <!-- Left Main Workspace -->
      <div class="flex-1 min-w-0 space-y-6 text-right w-full">
        <!-- 1. Top Bar -->
        <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-wrap items-center justify-between gap-4">
          <div class="space-y-1">
            <h1 class="text-xl sm:text-2xl font-bold text-slate-800">
              پایش میلی‌گرمی و فرمولاسیون تخصصی مواد مصرفی 🔬
            </h1>
            <p class="text-xs text-slate-500">
              ثبت نسبت‌های ترکیب کراتین، بوتاکس و پلکس با ترازوی دیجیتال جهت حذف پرت و تضمین کیفیت احیا.
            </p>
          </div>

          <div class="flex items-center gap-2">
            <button class="btn btn-outline h-9 px-3 rounded-xl text-xs font-semibold text-slate-700 border-slate-200 hover:bg-slate-50 flex items-center gap-1.5 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">qr_code_scanner</span>
              <span>اسکن بارکد متریال</span>
            </button>
            <button class="btn btn-primary h-9 px-4 rounded-xl text-xs font-semibold shadow-xs flex items-center gap-1.5 whitespace-nowrap">
              <span class="material-symbols-outlined text-[16px]">scale</span>
              <span>ثبت توزین کاسه رنگ/کراتین</span>
            </button>
          </div>
        </div>

        <!-- 2. KPI Cards Row -->
        <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4">
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">مصرف امروز متریال کراتین:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-slate-900 price-val">۱,۸۵۰</span>
              <span class="text-xs text-slate-500">گرم</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">نرخ پرت و ضایعات متریال:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-emerald-600 price-val">۰.۸٪</span>
              <span class="text-xs text-slate-500">(استاندارد: زیر ۲٪)</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">فرمول‌های ثبت‌شده در شیفت:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-[#d23284] price-val">۱۸</span>
              <span class="text-xs text-slate-500">ترکیب توزین شده</span>
            </div>
          </div>
          <div class="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm flex flex-col justify-between space-y-2">
            <span class="text-xs text-slate-500">صرفه‌جویی ناشی از کنترل وزن:</span>
            <div class="flex items-baseline gap-1">
              <span class="text-2xl font-bold text-slate-900 price-val">۴,۲۰۰,۰۰۰</span>
              <span class="text-xs text-slate-500">تومان در هفته</span>
            </div>
          </div>
        </div>

        <!-- 3. Formulation Mixing Logs Table -->
        <div class="bg-white p-6 rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-100">
            <h2 class="text-sm font-bold text-slate-800">لاگ توزین دقیق مواد مصرفی کلاینت‌های امروز</h2>
            <span class="text-xs text-slate-400">ترازوی هوشمند کابین متریال</span>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-right border-collapse min-w-[700px] text-xs">
              <thead>
                <tr class="border-b border-slate-200 text-slate-700 font-bold">
                  <th class="py-3 px-3 whitespace-nowrap">ساعت</th>
                  <th class="py-3 px-3 whitespace-nowrap">آرتیست</th>
                  <th class="py-3 px-3 whitespace-nowrap">نام کلاینت</th>
                  <th class="py-3 px-3 whitespace-nowrap">فرمول و نسبت ترکیب</th>
                  <th class="py-3 px-3 whitespace-nowrap">وزن خالص مصرفی</th>
                  <th class="py-3 px-3 whitespace-nowrap">باقی‌مانده در کاسه</th>
                  <th class="py-3 px-3 whitespace-nowrap">امتیاز بهره‌وری</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 text-slate-600">
                <tr>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۰:۱۵</td>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">نگار رادفر</td>
                  <td class="py-3 px-3 whitespace-nowrap">سحر رادمنش</td>
                  <td class="py-3 px-3 whitespace-nowrap">۷۰g نانوکراتین + ۱۵g پلکس No.1 + ۱۰g بوتاکس</td>
                  <td class="py-3 px-3 font-mono font-bold whitespace-nowrap">۹۵ گرم</td>
                  <td class="py-3 px-3 font-mono text-emerald-600 whitespace-nowrap">۲ گرم (عالی)</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[11px] font-bold">۹۸٪ بهره‌وری</span></td>
                </tr>
                <tr>
                  <td class="py-3 px-3 font-mono whitespace-nowrap">۱۳:۴۰</td>
                  <td class="py-3 px-3 font-bold text-slate-800 whitespace-nowrap">مهسا تهرانی</td>
                  <td class="py-3 px-3 whitespace-nowrap">دکتر بهناز صبوری</td>
                  <td class="py-3 px-3 whitespace-nowrap">۶۰g بوتاکس کلاژن + ۲۰g سرم هیالورونیک</td>
                  <td class="py-3 px-3 font-mono font-bold whitespace-nowrap">۸۰ گرم</td>
                  <td class="py-3 px-3 font-mono text-emerald-600 whitespace-nowrap">۱ گرم (عالی)</td>
                  <td class="py-3 px-3 whitespace-nowrap"><span class="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 text-[11px] font-bold">۹۹٪ بهره‌وری</span></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
    '''
    new_html = header + body + footer
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print("✓ inventory-advanced.html rebuilt successfully!")

if __name__ == '__main__':
    rebuild_admin_reception()
    rebuild_admin_calendar()
    rebuild_pos_cashier()
    rebuild_client_crm()
    rebuild_staff_shifts()
    rebuild_staff_portal()
    rebuild_staff_commission()
    rebuild_inventory()
    rebuild_inventory_advanced()
