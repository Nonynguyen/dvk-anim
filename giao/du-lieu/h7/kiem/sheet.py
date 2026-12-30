import sys
from PIL import Image,ImageDraw
out,fr,cols=sys.argv[1],sys.argv[2].split(','),sys.argv[3].split(',')  # cols patterns new/A_%04d
w=int(sys.argv[4]);n=int(sys.argv[5]);ims=[]
rows=[fr[i:i+n] for i in range(0,len(fr),n)];h=None;S=None;y=0
for r in rows:
  for p in cols:
    for j,f in enumerate(r):
      a=Image.open(p%int(f)+'.jpg');hh=int(a.height*w/a.width)
      if S is None:S=Image.new('RGB',(w*n,hh*len(rows)*len(cols)))
      S.paste(a.resize((w,hh)),(w*j,y));ImageDraw.Draw(S).text((w*j+4,y+3),p.split('/')[0]+' '+f,fill='yellow')
    y+=hh
S.save(out,quality=88)
