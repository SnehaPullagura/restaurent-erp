import os
import sys

def create_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Wrote {path} ({len(content.splitlines())} lines)")

def main():
    base_dir = os.path.abspath("d:/restaurent-erp")
    print("Expanding codebase at:", base_dir)

if __name__ == "__main__":
    main()
