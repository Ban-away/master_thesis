# -*- coding: utf-8 -*-
"""读取 D 盘 Zotero 主库，导出全部文献条目（标题/年份/类型/DOI/来源）与集合分类。"""
import sqlite3, shutil, os, io, tempfile

SRC = r"D:\weixw\Documents\Zotero\zotero.sqlite"
TMP = os.path.join(tempfile.gettempdir(), "zotero_d.sqlite")
shutil.copyfile(SRC, TMP)
con = sqlite3.connect(f"file:{TMP.replace(chr(92), '/')}?mode=ro", uri=True)
cur = con.cursor()

print("items总行数:", cur.execute("SELECT COUNT(*) FROM items").fetchone()[0])
print("deleted:", cur.execute("SELECT COUNT(*) FROM deletedItems").fetchone()[0])

fields = dict(cur.execute("SELECT fieldName, fieldID FROM fieldsCombined").fetchall())
q = """SELECT idv.value FROM itemData id JOIN itemDataValues idv ON id.valueID=idv.valueID
       WHERE id.itemID=? AND id.fieldID=?"""

rows = cur.execute("""
SELECT i.itemID, it.typeName, i.key FROM items i
JOIN itemTypesCombined it ON i.itemTypeID=it.itemTypeID
WHERE i.itemID NOT IN (SELECT itemID FROM deletedItems)
""").fetchall()

recs = []
for itemID, tname, key in rows:
    if tname in ("attachment", "note", "annotation"):
        continue
    rec = {"type": tname, "key": key, "id": itemID}
    for f in ("title", "date", "DOI", "publicationTitle", "conferenceName", "volume", "pages", "publisher", "university", "url"):
        if f in fields:
            r = cur.execute(q, (itemID, fields[f])).fetchone()
            if r and r[0]:
                rec[f] = r[0].strip()
    # 作者
    au = cur.execute("""SELECT c.lastName, c.firstName FROM itemCreators ic
        JOIN creators c ON ic.creatorID=c.creatorID WHERE ic.itemID=?
        ORDER BY ic.orderIndex""", (itemID,)).fetchall()
    rec["authors"] = au
    if rec.get("title"):
        recs.append(rec)

print("有效条目:", len(recs))
types_cnt = {}
for r in recs:
    types_cnt[r["type"]] = types_cnt.get(r["type"], 0) + 1
print("类型分布:", sorted(types_cnt.items(), key=lambda x: -x[1]))

# 集合（分类）
cols = cur.execute("SELECT collectionID, collectionName, parentCollectionID FROM collections").fetchall()
print("\n分类集合数:", len(cols))
for cid, name, parent in cols[:40]:
    cnt = cur.execute("SELECT COUNT(*) FROM collectionItems WHERE collectionID=?", (cid,)).fetchone()[0]
    print(f"  [{cid}] {name} ({cnt} 条)")

out = io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\zotero_dump.txt", "w", encoding="utf-8")
for i, r in enumerate(sorted(recs, key=lambda x: (x.get("date") or "")[:4]), 1):
    src = r.get("publicationTitle") or r.get("conferenceName") or r.get("publisher") or r.get("university") or ""
    out.write(f"{i:04d} | {r['type']:16s} | {(r.get('date') or '')[:4]} | {r.get('DOI','')[:34]:34s} | {r.get('title','')[:96]} | {src[:40]}\n")
out.close()
con.close()
print("\n已写 zotero_dump.txt")
