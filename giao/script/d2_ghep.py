"""Ghep cac phan, giu nhan trai/phai lien mach, do giao, nen thanh dc.npz. Bo cu vung cuoi clip (khung >= 323)."""
import numpy as np
D=[np.load(f'rt_{i}.npz') for i in range(3)]; f=np.concatenate([d['f'] for d in D]); o=f.argsort(); cat=lambda q:np.concatenate([d[q] for d in D])[o]; f=f[o]; K,S,g=cat('k'),cat('s'),cat('g'); m=f<=322; f,K,S,g=f[m],K[m],S[m],g[m]
k=np.zeros((len(f),26,2)); s=np.zeros((len(f),26)); LEG=[(11,12),(13,14),(15,16),(20,21),(22,23),(24,25)]
# phuong sai giua 4 cach nhin = do tin
med=np.median(K,1); sp=np.linalg.norm(K-med[:,None],axis=-1).max(1)
k=med; s=S.mean(1)
# mui giao: dau thap ben trai
for i in range(len(f)):
    if g[i,0]>g[i,2]: g[i,:4]=g[i,[2,3,0,1]]
np.savez('dc.npz',f=f,k=k,s=s,g=g,sp=sp)
J=[11,12,13,14,15,16]
print(len(f),'khung; tin cay',round(s[:,5:20].mean(),2)); print('lech nhin >25px o chan:',[(int(f[i]),int(sp[i,J].max())) for i in range(len(f)) if sp[i,J].max()>25])
v=np.linalg.norm(np.diff(k[:,[15,16]],axis=0),axis=-1).max(1)/np.diff(f); print('co chan nhay >45px/khung:',[(int(f[i+1]),int(v[i])) for i in range(len(v)) if v[i]>45])
print('giao dai',[ (int(a),int(np.hypot(r[2]-r[0],r[3]-r[1]))) for a,r in zip(f[::6],g[::6])])
print('co chan P-T x:'); print(' '.join(f'{a}:{int(d)}' for a,d in zip(f,k[:,16,0]-k[:,15,0])))
