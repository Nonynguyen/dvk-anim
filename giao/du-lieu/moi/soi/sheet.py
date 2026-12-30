import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]

import sys,os
from PIL import Image,ImageDraw,ImageFont
R=DVK+'/anims/giao/tmp/moi/';d,a,views,ks,out,n=sys.argv[1],float(sys.argv[2]),sys.argv[3].split('+'),sys.argv[4].split(','),sys.argv[5],int(sys.argv[6])
F=ImageFont.truetype('arial.ttf',18);o=[];W=int(sys.argv[7]) if len(sys.argv)>7 else 320
for t in ks:
    t=float(t);f=round((t-a)*2);c=[]
    p=R+f'f{int(t):04d}.jpg'
    if a: v=Image.open(p).convert('RGB').crop((0,0,1790,925)).resize((464,240)).crop((60,0,380,240)).resize((W,W*3//4));c.append(v)
    for w in views:
        r=Image.open(R+f'soi/r/{d}/{w}_{f:04d}.jpg');c.append(r.resize((W,W*r.height//r.width)))
    q=Image.new('RGB',(W,sum(x.height for x in c)));y=0
    for x in c:q.paste(x,(0,y));y+=x.height
    ImageDraw.Draw(q).text((5,3),f'{t:g} (k{f})',fill='red',font=F);o.append(q)
h=o[0].height;S=Image.new('RGB',(W*n,h*((len(o)+n-1)//n)))
for i,x in enumerate(o):S.paste(x,(W*(i%n),h*(i//n)))
S.save(R+'soi/'+out,quality=88)
