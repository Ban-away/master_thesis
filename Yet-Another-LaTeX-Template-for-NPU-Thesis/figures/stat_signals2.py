# -*- coding: utf-8 -*-
"""只对模拟量通道按物理类型分类，核对论文中“温度约四十、压力约二十五”等表述。"""
import re

import openpyxl

XL = r"D:\Development\Projects\Local\燃机数据平台\参考文件\燃机控制信号.xlsx"

wb = openpyxl.load_workbook(XL, read_only=True, data_only=True)
ws = wb["Sheet1"]
rows = list(ws.iter_rows(values_only=True))
data = [r for r in rows[1:] if r[0]]
ana = [r for r in data if str(r[2]).strip() == "模拟量"]
print("模拟量通道数:", len(ana))

PATS = {
    "温度": r"温度|温$|总温|回油温|进风|出风",
    "压力": r"压力|压差|压$",
    "转速": r"转速|Np|Ng|Ngr|Nc|Nf",
    "振动": r"振动",
    "电功率": r"功率|有功|电流|电压|频率|功率因数",
    "流量": r"流量",
    "位移": r"位移",
    "阀/给定/控制": r"给定|开度|指令|控制|反馈|电流给定",
}
groups = {k: [] for k in PATS}
other = []
for r in ana:
    name = str(r[0])
    hit = False
    for k, p in PATS.items():
        if re.search(p, name):
            groups[k].append(name)
            hit = True
            break
    if not hit:
        other.append(name)

for k in PATS:
    print(f"\n{k}: {len(groups[k])} 路")
    print("   " + "、".join(groups[k][:14]) + ("…" if len(groups[k]) > 14 else ""))

print(f"\n未归类: {len(other)} 路")
print("   " + "、".join(other[:20]))
wb.close()
