import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
from PIL import Image,ImageDraw
import json,numpy as np,os
R=DVK+'/'
D=json.load(open(R+'anims/giao/tmp/vid/d.json',encoding='utf-8')); fs=[f for f in D['f'] if f<=134]
KT=np.array([(-10,20),(0,22),(23,45),(39,61),(42,61.7),(46,66),(51,70.5),(54,75),(55,77),(59,77.12),(62,80),(68,97),(87,122),(98,132)],float)
src=lambda f:R+f'anims/giao/web/f/{f}.jpg'
q=Image.open(R+'anims/giao/tmp/vid/f_020.jpg').size; print('vid size',q)
o=np.load('out.npz')
fr=sorted(list(range(0,217,8))+[23,55,59,62,130,134,140,166,173,174,175,196])
for s,j in (('r',5),('l',4)):
    fl=[f for f in fr if o[s+'dist'][f]<=6]
    for pg in range(0,len(fl),10):
        S=fl[pg:pg+10]; im=Image.new('RGB',(len(S)*200,600+20)); d=ImageDraw.Draw(im)
        for i,n in enumerate(S):
            f=np.interp(n/2-10,KT[:,0],KT[:,1]); idx=max(k for k,x in enumerate(fs) if x<=f+1e-6); v=Image.open(src(fs[idx])); x,y=np.array(D['k'][idx][j])/2
            im.paste(v.crop((int(x-55),int(y-55),int(x+55),int(y+55))).resize((200,200),3),(i*200,20))
            for k in (0,1): im.paste(Image.open(f'r/{s}{k}_{n:03d}.jpg').resize((200,200),3),(i*200,220+200*k))
            d.text((i*200+4,4),f'{s} f{n} vid{fs[idx]} sup{int(o[s+"sup"][n])}',fill='yellow')
        im.save(f'sheet_{s}_{pg//10}.jpg',quality=92); print(s,pg,S)
