# -*- coding: utf-8 -*-
"""读取燃机控制信号表与异常检测结果统计，核对通道数。"""
import os

import openpyxl

ROOT = r"D:\Development\Projects\Local\燃机数据平台"
FILES = [
    os.path.join(ROOT, "参考文件", "燃机控制信号.xlsx"),
    os.path.join(ROOT, "异常检测结果统计.xlsx"),
]

for p in FILES:
    print("=" * 70)
    print(os.path.basename(p))
    if not os.path.exists(p):
        print("  不存在")
        continue
    try:
        wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
    except Exception as e:
        print("  打开失败:", e)
        continue
    for ws in wb.worksheets:
        print("  sheet: %-28s 行 %d / 列 %d" % (ws.title, ws.max_row, ws.max_column))
        rows = ws.iter_rows(min_row=1, max_row=min(3, ws.max_row), values_only=True)
        for r in rows:
            cells = ["" if c is None else str(c)[:22] for c in r[:8]]
            print("        ", " | ".join(cells))
    wb.close()
