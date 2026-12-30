import sys; sys.path[:0]=['.','../../script']; from cam2 import *
of=np.load('noi.npz')['of']; x,r=tg(of); j=J.index; H=np.stack([noi(v,T+of[v])[0][:,ih].mean(1)*[1,-1] for v in range(3)],1).reshape(len(T),6); AA=np.concatenate(A); b=H.mean(0)
for _ in range(200): X=np.linalg.lstsq(AA,(H-b).T,rcond=None)[0].T; b=(H-X@AA.T).mean(0)
z=X[:,2]; f=lambda k:x[:,j(k)]
L=lambda a,b_:np.median(np.linalg.norm(f(a)-f(b_),axis=1)); print('px chan',L(12,14)+L(14,16),L(11,13)+L(13,15),'tay',L(6,8)+L(8,10),'vai',L(5,6),'hong',L(11,12),'lung',L(18,11))
g=min(np.percentile((z+f(k)[:,2])[(T>84)&(T<88)|(T>172)&(T<182)|(T>200)],20) for k in(20,21)); print('san',g)
for i,t in enumerate(T):
    if i%1==0: print(int(t),'hong %4d'%(z[i]-g),'| R mui %4d co %4d | L mui %4d co %4d'%(*(z[i]-g+f(k)[i,2] for k in(21,16,20,15)),),'| R-L (%4d,%4d)'%tuple((f(16)-f(15))[i,:2]),'yaw banchan R %4d L %4d'%tuple(np.degrees(np.arctan2(*(f(a)-f(c))[i,[1,0]])) for a,c in((21,16),(20,15))))
