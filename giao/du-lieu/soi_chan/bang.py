import numpy as np,sys
X=np.load((sys.argv[1] if len(sys.argv)>1 else 'do')+'.npz')
KT=np.array([(-10,20),(0,22),(23,45),(39,61),(42,61.7),(46,66),(51,70.5),(54,75),(55,77),(59,77.12),(62,80),(68,97),(87,122),(98,132)],float);TG=np.arange(-10,98.01,.5);FT=np.interp(TG,KT[:,0],KT[:,1])
e=(TG[:,None]-TG[None])/.6;w=np.exp(-.5*e*e);f=(w/w.sum(1,keepdims=True))@FT;k=np.clip(abs(TG-57)-2.5,0,1);FT=np.maximum.accumulate(f*k+FT*(1-k))
f=X['f'].astype(int);D=[k for k in X if k.startswith('D_')]
def yaw(i):pass
print('f vid | depth | bvh | flexL R | abdL R | kneeL R | signL R | ktwL R | htwL R| toecL R | ankles | fminL R | contact | leanpel lean')
sx=lambda k:X[k]
for i in list(range(0,100,6))+list(range(100,141,2))+list(range(144,217,8)):
    d=max(D,key=lambda k:X[k][i])
    print(f[i],round(FT[i],1),'|',d[2:],round(X[d][i],1),'|',int(X['bvh'][i]),'|',*[' '.join(f"{X[k+'_'+s][i]:.0f}" for s in 'lr')+' |' for k in ('hipflex','hipabd','knee','kneesigned','kneetwist','hiptwist','toe_calf')],round(X['ankles'][i]),'|',*[f"{X['footmin_'+s][i]:.0f}" for s in 'lr'],'|',*[int(X['contact_'+s][i]) for s in 'lr'],'|',round(X['leanpel'][i]),round(X['lean'][i]),'pz',round(X['pelz'][i],2))
