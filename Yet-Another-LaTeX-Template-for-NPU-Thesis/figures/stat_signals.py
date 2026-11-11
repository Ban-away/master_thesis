# -*- coding: utf-8 -*-
"""统计控制信号表的规模与分类，用于核对论文中的通道口径。"""
from collections import Counter

import openpyxl

XL = r"D:\Development\Projects\Local\燃机数据平台\参考文件\燃机控制信号.xlsx"

wb = openpyxl.load_workbook(XL, read_only=True, data_only=True)
ws = wb["Sheet1"]

rows = list(ws.iter_rows(values_only=True))
header, data = rows[0], [r for r in rows[1:] if r[0]]
print("表头:", [str(h) for h in header])
print("有效信号行数:", len(data))

for idx, title in [(2, "类型"), (4, "数据类型"), (6, "第7列"), (7, "第8列"), (8, "重要分级")]:
    c = Counter(str(r[idx]).strip() if r[idx] is not None else "(空)" for r in data)
    print(f"\n{title}:")
    for k, v in c.most_common(12):
        print(f"   {k}: {v}")

# 关键字扫描
import re
kw = ["温度", "压力", "转速", "振动", "功率", "电流", "电压", "流量", "阀", "位移"]
print("\n按名称关键字（含任一即计）:")
for k in kw:
    n = sum(1 for r in data if k in str(r[0]))
    print(f"   {k}: {n}")

# 是否出现 531 这类合计行
for r in data[-6:]:
    print("末行:", [str(x)[:20] if x is not None else "" for x in r])
wb.close()
