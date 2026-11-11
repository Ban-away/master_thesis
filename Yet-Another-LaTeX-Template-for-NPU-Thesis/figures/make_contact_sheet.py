from PIL import Image
import os, glob

d = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\图表\14_高级统计图表"
files = sorted(glob.glob(os.path.join(d, "fig5*.png")) + glob.glob(os.path.join(d, "fig6*.png")))
TW = 640
thumbs = []
for f in files:
    im = Image.open(f).convert("RGB")
    w, h = im.size
    nh = int(h * TW / w)
    thumbs.append(im.resize((TW, nh), Image.LANCZOS))
    print(f"{os.path.basename(f):46s} {w}x{h}")
cols, rows = 3, 4
cw = TW
ch = max(t.size[1] for t in thumbs) + 8
sheet = Image.new("RGB", (cols * (cw + 8) + 8, rows * ch + 8), "white")
for i, t in enumerate(thumbs):
    r, c = divmod(i, cols)
    sheet.paste(t, (8 + c * (cw + 8), 8 + r * ch))
out = r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\_contact_sheet.png"
sheet.save(out)
print("sheet", sheet.size, out)
