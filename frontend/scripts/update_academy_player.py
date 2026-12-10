import re
import os

path = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend\academy-player.html"
with open(path, 'r', encoding='utf-8') as f:
    c = f.read()

old_tabs = re.compile(r'<div class="flex items-center gap-2 border-b border-slate-100 pb-3 overflow-x-auto scrollbar-none">\s*<button.*?id="tab-btn-notes".*?</div>', re.DOTALL)
new_tabs = '''<div class="flex items-center gap-2 border-b border-slate-100 pb-3 overflow-x-auto scrollbar-none">
            <button type="button" class="tab-btn active px-4 py-2 rounded-xl text-xs font-semibold bg-[#d23284] text-white hover:bg-[#b0246b] shadow-xs whitespace-nowrap transition-all" id="tab-btn-notes" onclick="switchCourseTab('notes')">
              جزوه و یادداشت‌های جلسه
            </button>
            <button type="button" class="tab-btn px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] whitespace-nowrap transition-all" id="tab-btn-qa" onclick="switchCourseTab('qa')">
              پرسش و پاسخ با استاد (۱۴)
            </button>
            <button type="button" class="tab-btn px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] whitespace-nowrap transition-all" id="tab-btn-assignment" onclick="switchCourseTab('assignment')">
              ارسال تمرین عملی روی مدل
            </button>
          </div>'''
c = old_tabs.sub(new_tabs, c, count=1)

old_script = re.compile(r'function switchCourseTab\(tabKey\)\s*\{.*?\}', re.DOTALL)
new_script = '''function switchCourseTab(tabKey) {
    const tabs = ['notes', 'qa', 'assignment'];
    const activeClasses = ['active', 'bg-[#d23284]', 'text-white', 'hover:bg-[#b0246b]', 'shadow-xs', 'font-semibold'];
    const inactiveClasses = ['bg-white', 'border', 'border-slate-200', 'text-slate-700', 'hover:bg-[#fff5f8]', 'hover:border-[#d23284]', 'hover:text-[#d23284]', 'font-medium'];

    tabs.forEach(key => {
      const btn = document.getElementById('tab-btn-' + key);
      const content = document.getElementById('tab-content-' + key);
      if (btn) {
        if (key === tabKey) {
          btn.classList.remove(...inactiveClasses);
          btn.classList.add(...activeClasses);
        } else {
          btn.classList.remove(...activeClasses);
          btn.classList.add(...inactiveClasses);
        }
      }
      if (content) {
        if (key === tabKey) {
          content.classList.remove('hidden');
          content.classList.add('flex');
        } else {
          content.classList.add('hidden');
          content.classList.remove('flex');
        }
      }
    });
  }'''
c = old_script.sub(new_script, c, count=1)

with open(path, 'w', encoding='utf-8') as f:
    f.write(c)
print('Updated academy-player.html successfully')
