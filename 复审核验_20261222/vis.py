from pathlib import Path
import pymupdf as fitz,re,sys,json
out=Path(__file__).parent
doc=fitz.open('yanputhesis-sample.pdf')
index=[];single=[];imgs=[]
aux=Path('yanputhesis-sample.aux').read_text(encoding="utf-8")
for l in aux.splitlines():
 m=re.match(r'\\newlabel\{([^}]+)\}\{\{(.*?)\}\{(\d+)\}\{(.*)\}\{(figure|table|equation|subfigure)[.].*',l)
 if m:index.append(m.groups())
print(len(index))
start=next(i for i,p in enumerate(doc) if p.get_text().strip().endswith('\n1') and '绪' in p.get_text())
print(start)
for i,page in enumerate(doc):
 if i<start:continue
 rects=[r['rect'] for r in page.get_drawings() if r['rect'].width>215 and r['rect'].height<=2 and 72<r['rect'].y0<780]
 for block in page.get_text('dict',flags=0)['blocks']:
  for line in block.get("lines",[]):
   val=''.join(sp['text'] for sp in line['spans']).strip()
   if re.fullmatch('[一-鿿][。），、]?',val):
    x,y,x1,y1=line["bbox"]
    if any(t.y1<y for t in rects) and any(t.y0>y1 for t in rects):single.append([i+1-start,round(x),round(y),val])
 for img in page.get_image_info():imgs.append([i+1-start,round(img['width']*72/(img['bbox'][2]-img['bbox'][0]))])
(out/'index.json').write_text(json.dumps([start,index,single,imgs],ensure_ascii=False),encoding='utf-8')
picks=list(range(0,len(doc)))
for j in range(0,len(picks),20):
 new=fitz.open()
 w,h=340,479
 grid=new.new_page(width=w*5,height=h*4)
 for ix,i in enumerate(picks[j:j+20]):
  x=ix%5*w;y=ix//5*h
  if doc[i].get_contents():grid.show_pdf_page(fitz.Rect(x,y,x+w,y+h),doc,i)
  grid.insert_text((x+4,y+12),str(i+1-start),fontsize=10,color=(1,0,0))
 grid.get_pixmap().save(out/f'grid{j}.png')
print(single)
