import os
import sys

BASE_DIR = os.path.abspath("d:/restaurent-erp")

def write_code(rel_path, content):
    full_path = os.path.join(BASE_DIR, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    return len(content.splitlines())

def generate_domains():
    total_lines = 0
    # Modules will be generated here
    return total_lines

if __name__ == "__main__":
    lines = generate_domains()
    print(f"Generated {lines} lines.")
