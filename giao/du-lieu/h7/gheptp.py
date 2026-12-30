import sys
from PIL import Image,ImageDraw
out,ts,vw=sys.argv[1],[int(x) for x in sys.argv[2].split(',')],sys.argv[3].split(','); D=sys.argv[4:]; w,h=320,240; n=6; rows=[(ts[i:i+n]) for i in range(0,len(ts),n)]; S=Image.new('RGB',(w*n,h*len(D)*len(vw)*len(rows))); d=ImageDraw.Draw(S); y=0
for r in rows:
    for v in vw:
        for x in D:
            for j,t in enumerate(r): S.paste(Image.open(f'anims/giao/tmp/h7/r/{x}/{v}_{t:04d}.jpg').resize((w,h)),(w*j,y)); d.text((w*j+4,y+4),f'{x} {v} t{78+t/2:g}',fill='yellow')
            y+=h
S.save(out)
