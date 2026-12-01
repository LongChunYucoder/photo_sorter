import sys
from pathlib import Path

total = 0
main_byte = 0
max_name = ""
max_byte = 0

folder = Path(sys.argv[1])
files = sorted(folder.glob("*.jpg"))

for f in files:
    byte=f.stat().st_size
    total +=1
    main_byte +=byte
    if byte > max_byte:
        max_byte = byte
        max_name = f.name

print (f"共 {total} 张照片")
print (f"总大小：{main_byte/1024/1024:.1f}MB")
print (f"最大：{max_name}({max_byte/1024/1024:.1f}MB)")
