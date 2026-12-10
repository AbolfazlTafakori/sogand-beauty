import sys, os, re

sys.stdout.reconfigure(encoding='utf-8')

FRONTEND_DIR = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"

def get_header_and_footer(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Match from <!DOCTYPE up to opening <main ...>
    header_m = re.search(r'(<!DOCTYPE html>.*?<main[^>]*>)', content, re.DOTALL)
    # Match from closing </main> to </html>
    # Find last </main>
    idx = content.rfind('</main>')
    if idx == -1:
        raise ValueError(f"No </main> found in {filepath}")
    
    header = header_m.group(1) if header_m else ""
    footer = content[idx:]
    return header, footer

print("Helper ready")
