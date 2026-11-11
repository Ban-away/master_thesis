# -*- coding: utf-8 -*-
"""读取燃机控制信号.xlsx，核实通道规模与类型分布。"""
import openpyxl

XL = r"D:\Development\Projects\Local\燃机数据平台\参考文件\燃机控制信号.xlsx"

wb = openpyxl.load_workbook(XL, read_only=True, data_only=True)
print("sheets:", wb.sheetnames)
for name in wb.sheetnames:
    ws = wb[name]
    print(f"\n== {name}: {ws.max_row} 行 x {ws.max_column} 列 ==")
    for r, row in enumerate(ws.iter_rows(values_only=True), 1):
        vals = [str(v)[:28] if v is not None else "" for v in row]
        print(f"  {r}: " + " | ".join(vals))
        if r >= 12:
            print("  ... (截断)")
            break
wb.close()
