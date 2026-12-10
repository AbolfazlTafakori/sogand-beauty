import os
import glob
import re

frontend_dir = 'frontend'
html_files = glob.glob(os.path.join(frontend_dir, '*.html'))

print(f"Scanning {len(html_files)} HTML files for contrast & input legibility...")

input_fixes = 0
badge_fixes = 0
dark_fixes = 0

for path in html_files:
    fname = os.path.basename(path)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    orig = content

    # 1. Ensure inputs / textareas / selects have text-slate-900 and placeholder:text-slate-400
    # Replace any text-white or text-slate-100 or text-slate-200 inside inputs
    def fix_input_tag(match):
        global input_fixes
        tag = match.group(0)
        # If input has text-white or similar, change to text-slate-900
        if 'text-white' in tag and 'type="hidden"' not in tag and 'type="checkbox"' not in tag and 'type="radio"' not in tag and 'type="submit"' not in tag and 'type="button"' not in tag:
            tag = tag.replace('text-white', 'text-slate-900')
            input_fixes += 1
        # If input has placeholder without placeholder:text-slate-400 or placeholder:text-slate-500
        if 'placeholder=' in tag and 'placeholder:text-' not in tag:
            # inject placeholder:text-slate-400 into class if class exists
            if 'class="' in tag:
                tag = tag.replace('class="', 'class="placeholder:text-slate-400 ')
                input_fixes += 1
            elif "class='" in tag:
                tag = tag.replace("class='", "class='placeholder:text-slate-400 ")
                input_fixes += 1
        # ensure bg-white or transparent
        if 'bg-transparent' not in tag and 'bg-slate-100' not in tag and 'bg-slate-50' not in tag and 'bg-white' not in tag and 'type="hidden"' not in tag and 'type="checkbox"' not in tag:
            if 'class="' in tag:
                tag = tag.replace('class="', 'class="bg-white text-slate-900 ')
                input_fixes += 1
        return tag

    content = re.sub(r'<input[^>]+>', fix_input_tag, content)
    content = re.sub(r'<textarea[^>]+>', fix_input_tag, content)
    content = re.sub(r'<select[^>]+>', fix_input_tag, content)

    # 2. Standardize badge text contrast:
    # emerald-600 or emerald-700 on emerald-50 -> emerald-800
    content = re.sub(r'bg-emerald-50\s+text-emerald-[567]00', 'bg-emerald-50 text-emerald-800', content)
    content = re.sub(r'bg-amber-50\s+text-amber-[567]00', 'bg-amber-50 text-amber-800', content)
    content = re.sub(r'bg-rose-50\s+text-rose-[567]00', 'bg-rose-50 text-rose-800', content)

    # 3. Check dark badge/pills:
    # role-pill active state in admin-login.html:
    if fname == 'admin-login.html':
        content = content.replace('bg-white text-[#b10e6b] shadow-sm', 'bg-[#d23284] text-white shadow-sm')

    if content != orig:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated contrast in {fname}")

print(f"Audit completed. Input fixes: {input_fixes}")
