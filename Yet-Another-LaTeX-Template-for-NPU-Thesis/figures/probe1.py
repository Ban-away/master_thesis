# -*- coding: utf-8 -*-
import urllib.request, json, urllib.parse, io

out = io.open(r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\probe1.txt", "w", encoding="utf-8")
for d in ["10.1007/978-3-032-05435-7_17", "10.1145/3637528.3671451", "10.1016/j.inffus.2023.101819",
          "10.1145/3773966.3777914", "10.36227/techrxiv.176978429.90235801"]:
    try:
        u = "https://api.crossref.org/works/" + urllib.parse.quote(d, safe="/")
        m = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "check/1.0"}), timeout=25))["message"]
        line = f"{d} || {(m.get('title') or [''])[0][:70]} || {(m.get('container-title') or [''])[0][:60]} || v{m.get('volume')} pg{m.get('page')} | type={m.get('type')}"
    except Exception as e:
        line = f"{d} ERR {e}"
    out.write(line + "\n")
out.close()
print("ok")
