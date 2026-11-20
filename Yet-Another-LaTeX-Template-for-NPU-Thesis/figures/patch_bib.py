# -*- coding: utf-8 -*-
# 参考文献修正：按GB/T 7714补充电子文献引用日期与发表日期，更正Chronos作者、
# Moirai条目著录（arXiv:2402.02592实为Woo等），数据集条目改用@dataset（[DS/OL]）。
import io
import re
import shutil
import sys

BIB = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\reference.bib"
URLDATE = "2026-11-20"

REPLACEMENTS = [
    # Chronos：更正作者（原第3作者Gasthaus有误，据arXiv元数据为Turkmen），补发表/引用日期
    ("""@misc{ansari2024chronos,
  author       = {Ansari, Abdul Fatir and Stella, Lorenzo and Gasthaus, Jan and Campbell, Daan and Grilc, Milan and Margenic, Andres and Rangapuram, Syama Sundar and others},
  title        = {{Chronos}: Learning the language of time series},
  note       = {arXiv:2403.07815},
  year         = {2024},
  url        = {https://arxiv.org/abs/2403.07815}
}""",
     """@misc{ansari2024chronos,
  author       = {Ansari, Abdul Fatir and Stella, Lorenzo and Turkmen, Caner and Zhang, Xiyuan and Mercado, Pedro and Shen, Huibin and Shchur, Oleksandr and Rangapuram, Syama Sundar and Pineda Arango, Sebastian and Kapoor, Shubham and Zschiegner, Jasper and Maddix, Danielle C. and Wang, Hao and Mahoney, Michael W. and Torkkola, Kari and Wilson, Andrew Gordon and Bohlke-Schneider, Michael and Wang, Yuyang},
  title        = {{Chronos}: Learning the language of time series},
  note         = {arXiv:2403.07815},
  year         = {2024},
  date         = {2024-03-12},
  urldate      = {2026-11-20},
  url          = {https://arxiv.org/abs/2403.07815}
}"""),
    # Chronos-2：补发表/引用日期
    ("""@misc{ansari2025chronos2,
  author       = {Ansari, Abdul Fatir and Shchur, Oleksandr and K{\\"u}ken, Jaris and Auer, Andreas and Han, Boran and Mercado, Pedro and Rangapuram, Syama Sundar and others},
  title        = {{Chronos-2}: From univariate to universal forecasting},
  note       = {arXiv:2510.15821},
  year         = {2025},
  url        = {https://arxiv.org/abs/2510.15821}
}""",
     """@misc{ansari2025chronos2,
  author       = {Ansari, Abdul Fatir and Shchur, Oleksandr and K{\\"u}ken, Jaris and Auer, Andreas and Han, Boran and Mercado, Pedro and Rangapuram, Syama Sundar and others},
  title        = {{Chronos-2}: From univariate to universal forecasting},
  note         = {arXiv:2510.15821},
  year         = {2025},
  date         = {2025-10-17},
  urldate      = {2026-11-20},
  url          = {https://arxiv.org/abs/2510.15821}
}"""),
    # Moirai：arXiv:2402.02592 实为 Woo 等《Unified Training of Universal Time Series
    # Forecasting Transformers》，原条目题名/作者与该ID不符，据arXiv元数据更正
    ("""@misc{rasul2024moirai,
  author       = {Rasul, Kashif and Ashok, Arjun and Joseph, Andrew Robert and Choi, Hoyong and Xin, Yong and Choi, Junegunn and Heng, Yinheng and Aittala, Tero and others},
  title        = {{Moirai}: A time series foundation model for universal forecasting},
  note       = {arXiv:2402.02592},
  year         = {2024},
  url        = {https://arxiv.org/abs/2402.02592}
}""",
     """@misc{woo2024moirai,
  author       = {Woo, Gerald and Liu, Chenghao and Kumar, Akshat and Xiong, Caiming and Savarese, Silvio and Sahoo, Doyen},
  title        = {Unified Training of Universal Time Series Forecasting Transformers},
  note         = {arXiv:2402.02592},
  year         = {2024},
  date         = {2024-02-04},
  urldate      = {2026-11-20},
  url          = {https://arxiv.org/abs/2402.02592}
}"""),
    # UCI微燃机数据集：改用@dataset（[DS/OL]），补机构作者、URL与引用日期
    ("""@misc{uci_mgt_2024,
  title        = {Micro Gas Turbine Electrical Energy Prediction},
  howpublished = {UCI Machine Learning Repository},
  year         = {2024},
  doi          = {10.24432/C5G89M}
}""",
     """@dataset{uci_mgt_2024,
  author       = {{UCI Machine Learning Repository}},
  title        = {Micro Gas Turbine Electrical Energy Prediction},
  year         = {2024},
  urldate      = {2026-11-20},
  url          = {https://archive.ics.uci.edu/dataset/994/micro+gas+turbine+electrical+energy+prediction},
  doi          = {10.24432/C5G89M}
}"""),
    # IMAD-DS数据集：改用@dataset（[DS/OL]），补URL与引用日期
    ("""@misc{augusti2024imad,
  author    = {Augusti, Filippo and Albertini, Davide and Esmer, Kudret and Sannino, Roberto and Bernardini, Alberto},
  title     = {{{IMAD-DS}: A Dataset for Industrial Multi-Sensor Anomaly Detection Under Domain Shift Conditions}},
  year      = {2024},
  doi       = {10.5281/zenodo.12665499}
}""",
     """@dataset{augusti2024imad,
  author    = {Augusti, Filippo and Albertini, Davide and Esmer, Kudret and Sannino, Roberto and Bernardini, Alberto},
  title     = {{{IMAD-DS}: A Dataset for Industrial Multi-Sensor Anomaly Detection Under Domain Shift Conditions}},
  year      = {2024},
  urldate   = {2026-11-20},
  url       = {https://doi.org/10.5281/zenodo.12665499},
  doi       = {10.5281/zenodo.12665499}
}"""),
]

# 其余含url的条目：统一补引用日期（GB/T 7714电子资源必备）
URLDATE_KEYS = [
    "malhotra2016", "boniol2024", "themis2025", "ulyanov2016",
    "kottapalli2025foundation", "yan2019combustor", "wadinger2024changepoint",
    "alamir2024model", "lee2023soft", "krasnikov2026unsupervised",
    "angelopoulos2023conformal",
]

with io.open(BIB, encoding="utf-8", newline="") as f:
    s = f.read()

bad = [(i, s.count(o)) for i, (o, n) in enumerate(REPLACEMENTS, 1) if s.count(o) != 1]
if bad:
    print("整条替换锚点异常，终止:", bad)
    sys.exit(1)

shutil.copyfile(BIB, BIB + ".bak_format_b3")
for o, n in REPLACEMENTS:
    s = s.replace(o, n)

for key in URLDATE_KEYS:
    pat = re.compile(r"(@\w+\{" + re.escape(key) + r",.*?\n\})", re.S)
    m = pat.search(s)
    if not m:
        print("条目未找到，终止:", key)
        sys.exit(1)
    entry = m.group(1)
    if "urldate" in entry:
        print("已有urldate，跳过:", key)
        continue
    new_entry, n = re.subn(r"url\s*=\s*\{[^}]+\},?",
                           lambda mm: mm.group(0).rstrip(",") + ",\n  urldate      = {" + URLDATE + "},",
                           entry, count=1)
    if n != 1:
        print("url字段异常，终止:", key)
        sys.exit(1)
    s = s.replace(entry, new_entry)

with io.open(BIB, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("OK：bib整条更正 %d 条 + 引用日期 %d 条完成" % (len(REPLACEMENTS), len(URLDATE_KEYS)))
