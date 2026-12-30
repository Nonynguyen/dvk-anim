import sys,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as X
A,B='models/giao/textures/',(sys.argv[1] if len(sys.argv)>1 else 'anims/giao/tmp/xuat_sp')+'/'
ok=np.load('anims/giao/tmp/trong.npy'); g=lambda f:np.asarray(Image.open(f).convert('RGB'),np.int16)
with X(6) as e: r=dict(zip([(d,k) for d in (A,B) for k in ('BC','N','ORM')],e.map(g,[d+f'T_Giao_{k}.png' for d in (A,B) for k in ('BC','N','ORM')])))
for k in ('BC','N','ORM'):
    d=np.abs(r[A,k]-r[B,k])[ok]
    for c,n in enumerate({'BC':'RGB','N':'XYZ','ORM':['AO','Nham','KimLoai']}[k]): print(k,n,'lech TB %.2f p95 %d p99 %d max %d'%(d[:,c].mean(),*np.percentile(d[:,c],[95,99]),d[:,c].max()),'| >12: %.2f%%'%((d[:,c]>12).mean()*100))
a=[Image.fromarray(r[d,k].astype(np.uint8)).resize((900,900),Image.LANCZOS) for k in ('BC','ORM') for d in (A,B)]
o=Image.new('RGB',(1808,1808)); [o.paste(i,((j%2)*908,(j//2)*908)) for j,i in enumerate(a)]; o.save('anims/giao/tmp/s_sp.png')
