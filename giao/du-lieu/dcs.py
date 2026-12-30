import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
from PIL import Image,ImageDraw
import glob,sys,numpy as np
def vid(t,p,t0): 
    T=t0+t*p; f=round(T); f=f+22 if f>245 else f
    im=Image.open(DVK+f'/anims/giao/tmp/dichay/f{f:03d}.jpg'); z=np.load(DVK+'/anims/giao/tmp/dichay/lien.npz'); k=z['k'][round(T)-29]; x=int((k[11,0]+k[12,0])/2); a=im.crop((x-300,190,x+300,790)).resize((300,300)); ImageDraw.Draw(a).text((4,4),str(f),fill='red'); return a
O=DVK+'/anims/giao/tmp/dichay/r/'
for ten,d,p,t0,n in(('di','d',32,90,64),('chay','c',23,246,46)):
    A=sorted(glob.glob(O+f't_{d}m/*.jpg')); o=Image.new('RGB',(300*len(A),900))
    for i,a in enumerate(A):
        f=int(a[-8:-4]); o.paste(vid(f/n,p,t0),(300*i,0)); o.paste(Image.open(a).resize((300,300)),(300*i,300)); o.paste(Image.open(O+f't_{d}s/{f:04d}.jpg').resize((300,300)),(300*i,600))
    o.save(O+f'so_{ten}.jpg',quality=90)
A=sorted(glob.glob(O+'t_xm/*.jpg')); o=Image.new('RGB',(2100,600))
for i,a in enumerate(A): b=Image.open(a).resize((300,300)); ImageDraw.Draw(b).text((4,4),a[-8:-4],fill='yellow'); o.paste(b,(i%7*300,i//7*300))
o.save(O+'so_xem.jpg',quality=90)
