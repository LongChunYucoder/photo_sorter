# step1_list.py —— D1：让 Python 替你数照片（只读，不改任何文件）
#
# 怎么跑（在 PowerShell 里，进到本文件所在目录）：
#   python step1_list.py "D:\myself\_raw\形象\照片\2026-11"
#
# 每一行都在干什么，读注释，然后合上文件用自己的话讲一遍。

import sys                        # sys 是"和运行环境打交道"的模块，我们要用它拿命令行参数
from pathlib import Path          # Path 是"路径"这个东西的类型，比字符串好用

folder = Path(sys.argv[1])        # argv[1] 是命令行里第一个参数；转成 Path 对象
files = sorted(folder.glob("*.jpg"))   # 找出文件夹里所有 .jpg，sorted 让顺序稳定

print(f"文件夹：{folder}")          # f"..." 是 f-string：花括号里可以放变量
print(f"共 {len(files)} 张照片")    # len() 数个数

total_kb = 0
for f in files[:5]:               # 只取前 5 个，避免刷屏
    kb = f.stat().st_size // 1024 # st_size 是字节数；// 是整除，转成 KB
    total_kb += kb
    print(f"  {f.name}  {kb} KB")  # f.name 是文件名，不含目录

print(f"（前 5 张合计 {total_kb} KB）")

# ---------------------------------------------------------------
# D1 你不许改代码，只做三件事：
#   1. 把上面的命令跑一遍，把输出贴给我
#   2. 用自己的话解释 `folder.glob("*.jpg")` 在做什么
#   3. 如果输出不是 29，告诉我实际数字和你看到的文件夹内容
# ---------------------------------------------------------------
