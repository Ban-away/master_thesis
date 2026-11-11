# -*- coding: utf-8 -*-
"""按集合导出条目明细，供挑选入论文参考文献。"""
import sqlite3, shutil, os, io, tempfile

SRC = r"D:\weixw\Documents\Zotero\zotero.sqlite"
TMP = os.path.join(tempfile.gettempdir(), "zotero_d.sqlite")
if not os.path.exists(TMP):
    shutil.copyfile(SRC, TMP)
con = sqlite3.connect(f"file:{TMP.replace(chr(92), '/')}?mode=ro", uri=True)
cur = con.cursor()

fields = dict(cur.execute("SELECT fieldName, fieldID FROM fieldsCombined").fetchall())
q = """SELECT idv.value FROM itemData id JOIN itemDataValues idv ON id.valueID=idv.valueID
       WHERE id.itemID=? AND id.fieldID=?"""

WANT = {11: "毕业论文参考文献", 20: "时序大模型/基础模型", 21: "燃气轮机健康管理/故障诊断",
        22: "时序异常检测综述与基准", 13: "工况分段与条件建模", 15: "自监督表征与密度检测",
        17: "物理机理/数字孪生", 18: "工况/状态识别", 19: "多源异构异常检测", 12: "TSFM与共形预测",
        14: "跨测点图一致性"}

out = io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\zotero_by_collection.txt", "w", encoding="utf-8")

for cid, cname in WANT.items():
    items = cur.execute("""SELECT i.itemID, it.typeName FROM collectionItems ci
        JOIN items i ON ci.itemID=i.itemID JOIN itemTypesCombined it ON i.itemTypeID=it.itemTypeID
        WHERE ci.collectionID=? AND i.itemID NOT IN (SELECT itemID FROM deletedItems)""", (cid,)).fetchall()
    out.write(f"\n########## [{cid}] {cname}  ({len(items)} 条)\n")
    for itemID, tname in items:
        rec = {"type": tname}
        for f in ("title", "date", "DOI", "publicationTitle", "conferenceName", "volume", "pages", "publisher", "url"):
            if f in fields:
                r = cur.execute(q, (itemID, fields[f])).fetchone()
                if r and r[0]:
                    rec[f] = r[0].strip()
        au = cur.execute("""SELECT c.lastName FROM itemCreators ic JOIN creators c ON ic.creatorID=c.creatorID
            WHERE ic.itemID=? ORDER BY ic.orderIndex LIMIT 3""", (itemID,)).fetchall()
        authors = "; ".join(a[0] for a in au if a[0])
        title = rec.get("title", "(no title)")[:120]
        src = rec.get("publicationTitle") or rec.get("conferenceName") or rec.get("publisher") or ""
        out.write(f"  {itemID:5d} {tname[:14]:14s} {(rec.get('date') or '')[:4]:4s} v{rec.get('volume',''):6s} p{rec.get('pages','')[:12]:12s} "
                  f"DOI:{rec.get('DOI','')[:32]:32s} | {authors[:40]} | {title} | {src[:44]}\n")
out.close()
con.close()
print("done")
