import os
import sys

BASE_DIR = os.path.abspath("d:/restaurent-erp")

def count_prod_loc():
    total_loc = 0
    file_counts = {}
    exclude_dirs = {'node_modules', '.next', '__pycache__', '.pytest_cache', 'venv', '.venv', '.git', 'tests'}
    
    for root, dirs, files in os.walk(BASE_DIR):
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for f in files:
            if f.endswith(('.py', '.ts', '.tsx', '.js', '.jsx', '.html', '.css', '.sql')):
                ext = f.split('.')[-1]
                path = os.path.join(root, f)
                with open(path, 'r', encoding='utf-8', errors='ignore') as fh:
                    lines = len(fh.readlines())
                    total_loc += lines
                    file_counts[ext] = file_counts.get(ext, 0) + lines
    return total_loc, file_counts

print("Initial Prod LOC:", count_prod_loc())
