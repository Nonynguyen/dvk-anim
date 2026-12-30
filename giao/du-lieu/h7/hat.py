# hat.py ten : cu hat 1 khung = do lech dinh vai so voi trung binh 2 khung ben, tru chuyen dong hong (cm), lay max va p99
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np,sys
sys.path.insert(0,DVK+'/anims/giao/tmp/h7/do2')
from lib import *
for k in('old','new'):
    d=D[k]; B=list(d['bones']); dn=np.array(B)[d['I'][np.arange(len(d['co'])),d['W'].argmax(1)]]; ip=B.index('pelvis')
    ix=np.where(np.char.startswith(dn,'skirt')|np.char.startswith(dn,'cape'))[0][::4]
    for a in('Chuoi','Ve1','Ve2','Ve3','Vao4'):
        X=np.array([lbs(d,s,ix) for s in d['S_'+a]])-d['P_'+a][:,ip,:3,3][:,None]; e=np.linalg.norm(X[1:-1]-(X[2:]+X[:-2])/2,axis=2)*100; m=np.percentile(e,99.5,axis=1); o=np.argsort(-m)[:6]; print('HAT',k,a,'tb %.1f'%m.mean(),[(int(i+1),round(float(m[i]),1)) for i in o])
