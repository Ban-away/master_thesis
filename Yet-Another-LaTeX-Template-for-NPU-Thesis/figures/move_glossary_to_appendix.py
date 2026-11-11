# -*- coding: utf-8 -*-
"""把缩写表与符号表从前置部分移到文末附录位置。
保留 31 条 \nomenclature 定义，与输出相邻；删除前置区的输出命令。
"""
import io, os, shutil

TEX = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\yanputhesis-sample.tex"
BAK = TEX + ".bak_appendix"

shutil.copyfile(TEX, BAK)

with io.open(TEX, "r", encoding="utf-8") as f:
    lines = f.readlines()

# 1) 定位前置区块的起点与终点
i_start = next(i for i, l in enumerate(lines) if l.lstrip().startswith("\\glsaddall"))
i_end = next(i for i, l in enumerate(lines) if l.lstrip().startswith("\\printnomenclature"))

# 收集 nomenclature 定义行
nom_lines = [l for l in lines[i_start:i_end + 1] if l.lstrip().startswith("\\nomenclature")]
print("nomenclature 条数:", len(nom_lines))

# 2) 删除整块（含 \printnomenclature 行）
del lines[i_start:i_end + 1]
print("删除区间:", i_start + 1, "-", i_end + 1)

# 3) 构造附录块
block = []
block.append("\n")
block.append("%%=============================================================================%\n")
block.append("%% 附录：缩写表与符号表\n")
block.append("%%-----------------------------------------------------------------------------%\n")
block.append("\\appendix\n")
block.append("%%-----------------------------------------------------------------------------%\n")
block.append("%% 符号表条目\n")
block.append("%%-----------------------------------------------------------------------------%\n")
block.extend(nom_lines)
block.append("%%-----------------------------------------------------------------------------%\n")
block.append("\\glsaddall                                          % 将全部缩写条目加入索引\n")
block.append("\\printglossary[type=\\acronymtype,title=缩写表,nonumberlist]\n")
block.append("\\phantomsection\\addcontentsline{toc}{chapter}{缩写表}\n")
block.append("\\cleardoublepage\n")
block.append("\\markboth{符号表}{符号表}\n")
block.append("\\printnomenclature\n")
block.append("\\phantomsection\\addcontentsline{toc}{chapter}{符号表}\n")

# 4) 插入到 \backmatter 之前
i_bm = next(i for i, l in enumerate(lines) if l.lstrip().startswith("\\backmatter"))
lines[i_bm:i_bm] = block
print("插入位置(\\backmatter 原前行号):", i_bm + 1)

with io.open(TEX, "w", encoding="utf-8", newline="\n") as f:
    f.writelines(lines)

print("总行数:", len(lines))
