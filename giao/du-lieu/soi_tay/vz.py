import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
from PIL import Image,ImageDraw,ImageOps
import json,numpy as np
R=DVK+'/';D=json.load(open(R+'anims/giao/tmp/vid/d.json',encoding='utf-8')); F=D['f']
a=np.asarray(Image.open(R+'anims/giao/tmp/vid/f_020.jpg').convert('L').resize((999,560)),float); b=np.asarray(Image.open(R+'anims/giao/web/f/20.jpg').convert('L'),float)
off=min(range(0,43),key=lambda y:abs(a[y:y+518]-b).mean()); print('offset',off,abs(a[off:off+518]-b).mean())
pick=[18,24,28,31,34,41,44,50,53,56,60,62,66,70,76,78,81,84,87,91,95,99,102,105,109,111,114,119,122,128]
for j,s in ((5,'r'),(4,'l')):
    im=Image.new('RGB',(10*220,3*220)); d=ImageDraw.Draw(im)
    for i,f in enumerate(pick):
        x,y=D['k'][F.index(f)][j]; y+=2*off; v=Image.open(R+f'anims/giao/tmp/vid/f_{f:03d}.jpg').crop((int(x-80),int(y-80),int(x+80),int(y+80))).resize((220,220),3); v=ImageOps.autocontrast(v,cutoff=1); im.paste(v,(i%10*220,i//10*220)); d.text((i%10*220+4,i//10*220+3),f'{s} vid{f}',fill='red')
    im.save(f'video_tay_{s}.jpg',quality=93)
