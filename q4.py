import os
import sys
import shutil
from datetime import datetime

if len(sys.argv) != 3:
    print("Usage: python backup.py <source_dir> <destination_dir>")
    sys.exit(1)

src = sys.argv[1]
dst = sys.argv[2]

if not os.path.isdir(src):
    print("Error: source directory not found")
    sys.exit(1)

if not os.path.exists(dst):
    os.makedirs(dst)

for name in os.listdir(src):
    src_path = os.path.join(src, name)

    if not os.path.isfile(src_path):
        continue

    dst_path = os.path.join(dst, name)

    if os.path.exists(dst_path):
        t = datetime.now().strftime("%Y%m%d_%H%M%S")
        base, ext = os.path.splitext(name)
        dst_path = os.path.join(dst, f"{base}_{t}{ext}")

    shutil.copy(src_path, dst_path)
    print(f"Copied {src_path} -> {dst_path}")
