# -*- coding: utf-8 -*-
"""导出 Zotero 全部条目为 JSON（含完整字段与全部作者），供生成 BibTeX。"""
import sqlite3, shutil, os, io, json, tempfile

SRC = r"D:\weixw\Documents\Zotero\zotero.sqlite"
TMP = os.path.join(tempfile.gettempdir(), "zotero_d.sqlite")
if not os.path.exists(TMP):
    shutil.copyfile(SRC, TMP)
con = sqlite3.connect(f"file:{TMP.replace(chr(92), '/')}?mode=ro", uri=True)
cur = con.cursor()

fields = dict(cur.execute("SELECT fieldName, fieldID FROM fieldsCombined").fetchall())
q = """SELECT idv.value FROM itemData id JOIN itemDataValues idv ON id.valueID=idv.valueID
       WHERE id.itemID=? AND id.fieldID=?"""

KEYS = ("title", "date", "DOI", "publicationTitle", "conferenceName", "volume", "pages",
        "publisher", "university", "bookTitle", "series", "issue", "number", "place", "url", "abstractNote")

rows = cur.execute("""SELECT i.itemID, it.typeName, i.key FROM items i
    JOIN itemTypesCombined it ON i.itemTypeID=it.itemTypeID
    WHERE i.itemID NOT IN (SELECT itemID FROM deletedItems)""").fetchall()

recs = []
for itemID, tname, key in rows:
    if tname in ("attachment", "note", "annotation"):
        continue
    rec = {"itemID": itemID, "zkey": key, "type": tname}
    for f in KEYS:
        if f in fields:
            r = cur.execute(q, (itemID, fields[f])).fetchone()
            if r and r[0]:
                rec[f] = r[0].strip()
    au = cur.execute("""SELECT c.firstName, c.lastName FROM itemCreators ic
        JOIN creators c ON ic.creatorID=c.creatorID WHERE ic.itemID=? ORDER BY ic.orderIndex""", (itemID,)).fetchall()
    rec["authors"] = [f"{a[0] or ''} {a[1] or ''}".strip() for a in au if (a[0] or a[1])]
    if rec.get("title"):
        recs.append(rec)

path = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\zotero_all.json"
io.open(path, "w", encoding="utf-8").write(json.dumps(recs, ensure_ascii=False, indent=1))
print("exported", len(recs))
con.close()
