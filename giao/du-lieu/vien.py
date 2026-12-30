import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
from PIL import ImageFilter as IF
def mor(C,k,f): return np.asarray(Image.fromarray((C*255).astype(np.uint8)).filter(f(2*k+1)))>127
dil=lambda C,k: mor(C,k,IF.MaxFilter)
ero=lambda C,k: mor(C,k,IF.MinFilter)
sys.path.insert(0,'models/giao/script'); import giao_shape as s
t=Image.open('models/giao/ref/thang.png').convert('RGB'); W,H=t.size; a=np.asarray(t.filter(ImageFilter.GaussianBlur(2.5)),float).max(-1)
d=np.load('anims/giao/tmp/luoi3d.npz'); im=Image.new('L',(W,H)); dr=ImageDraw.Draw(im)
for f in d['F']: dr.polygon([(272+d['V'][v,0]/s.PX, s.CY-d['V'][v,2]/s.PX) for v in f],fill=255)
M=np.asarray(im)>0
bg=np.asarray(Image.fromarray(np.clip(a[::6,::6],0,255).astype(np.uint8)).filter(ImageFilter.MedianFilter(41)),float); bg=np.asarray(Image.fromarray(bg.astype(np.float32)).resize((W,H)))
for thr in (8,11,14):
    C=(a-np.minimum(bg,22))>thr; C=ero(dil(C,4),4); C=dil(ero(C,3),3); C&=dil(M,24)
    for nm,(y0,y1) in dict(toan=(0,H),luoi=(20,900),dau=(900,1340),tay=(1340,2030),than=(2030,3250),chan=(3250,H)).items():
        m,c=M[y0:y1],C[y0:y1]; print(thr,nm,'IoU %.3f thua %.1f%% thieu %.1f%%'%((m&c).sum()/(m|c).sum(),100*(m&~c).sum()/c.sum(),100*(c&~m).sum()/c.sum()))
