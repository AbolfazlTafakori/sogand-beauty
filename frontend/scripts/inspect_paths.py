import os
import re
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

raw_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend\raw_designs"
manifest_path = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend\manifest.json"

with open(manifest_path, "r", encoding="utf-8") as f:
    manifest = json.load(f)

all_paths = set()
for m in manifest:
    filepath = os.path.join(raw_dir, m["filename"])
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as hf:
            content = hf.read()
            paths = set(re.findall(r'data-path="([^"]+)"', content))
            all_paths.update(paths)
            print(f"{m['filename']}: {m['title']} | paths: {paths}")

print("\nALL UNIQUE DATA-PATHS:")
for p in sorted(all_paths):
    print(" -", p)
