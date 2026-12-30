import sys
from PIL import Image,ImageDraw
out,ts=sys.argv[1],sys.argv[2].split(','); T=sys.argv[3:]; n=len(ts); S=Image.new('RGB',(240*n,480*len(T))); d=ImageDraw.Draw(S)
for k,x in enumerate(T):
    for j,t in enumerate(ts):
        for i in(0,1): S.paste(Image.open(f'anims/giao/tmp/h7/r/cc_{x}_{t}_{i}.jpg').resize((240,240)),(240*j,480*k+240*i))
        d.text((240*j+4,480*k+4),x+' '+t,fill='yellow')
S.save(out)
