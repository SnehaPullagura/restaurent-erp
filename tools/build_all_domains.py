import os
import sys

BASE_DIR = os.path.abspath("d:/restaurent-erp")

def write_code(rel_path, lines_list):
    full_path = os.path.join(BASE_DIR, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    content = "\n".join(lines_list)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Wrote {rel_path}: {len(lines_list)} lines")

print("Domain generator framework initialized.")
