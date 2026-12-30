# clip | hien tai, goc sau + goc truoc, cac khung lien tiep
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,numpy as np
from PIL import Image,ImageDraw
R=DVK+'/'; D=[np.load(R+f'anims/giao/tmp/slash/rt_{i}.npz')['f'] for i in range(3)]; fu=np.sort(np.concatenate(D)); V=[(78,212),(212,347),(347,482)]; of=np.load(R+'anims/giao/tmp/slash/noi.npz')['of']; FV=[fu[(fu>=a)&(fu<b)] for a,b in V]
def clip(t,v): i=int(np.clip(np.searchsorted(FV[v],t+of[v]+.25,side='right')-1,0,len(FV[v])-1)); return Image.open(R+f'anims/giao/tmp/slash/f/f{int(FV[v][i]):04d}.jpg').crop((400,130,1500,955)).resize((320,240))
out,ts,vs,src=sys.argv[1],[float(x) for x in sys.argv[2].split(',')],[int(c) for c in sys.argv[3]],sys.argv[4]; n=8; rows=[ts[i:i+n] for i in range(0,len(ts),n)]; S=Image.new('RGB',(240*n,360*len(rows)*len(vs))); d=ImageDraw.Draw(S); y=0
for r in rows:
    for v in vs:
        for j,t in enumerate(r):
            S.paste(clip(t,v).resize((240,180)),(240*j,y)); a=Image.open(R+src+f'/{"ABC"[v]}_{int((t-78)*2):04d}.jpg'); w,h=a.size; S.paste(a.crop((int(w*.16),int(h*.12),int(w*.84),int(h*.88))).resize((240,180)),(240*j,y+180)); d.text((240*j+4,y+3),f'{"ABC"[v]} {t:g}',fill='red')
        y+=360
S.save(out)
