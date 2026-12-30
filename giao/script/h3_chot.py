"""Chot khung xuong 3D: trai/phai, chieu guong, lam sach -> x3.npz + so do (chay trong anims/giao/tmp/slash)"""
import numpy as np,sys
sys.path.insert(0,'../../../anims/giao/script'); from h2_3d import *
c_=np.load('cam.npz'); par,o=c_['par'],c_['o']; T=np.arange(78,211); n=len(T)
def giai(ys,ps):
    P,Sx=zip(*(lay(v,T+of) for v,of in((0,0),(1,o[0]),(2,o[1])))); E,X=tinh(P,Sx,ys,ps,(1,par[3],par[6])); x=np.stack([a[0] for a in X]); r=np.stack([a[1] for a in X])
    x=np.concatenate([x,x[:,:,SJ]]); r=np.concatenate([r,r[:,:,SJ]]); E=np.concatenate([E,E])    # 4 kieu dau: goc 1 dung nhan may; 4 kieu sau: goc 1 dao
    dao=np.array([bin(h).count('1') for h in range(4)]+[3-bin(h).count('1') for h in range(4)]); U=E/14+dao[:,None]*.35; C=U[:,0].copy(); bk=np.zeros((n,8),int)
    for i in range(1,n):
        p=np.minimum(np.linalg.norm(x[:,None,i]-x[None,:,i-1],axis=-1)/70,3).mean(-1)*2.2; t_=C[None]+p; bk[i]=t_.argmin(1); C=U[:,i]+t_.min(1)
    q=[int(C.argmin())]
    for i in range(n-1,0,-1): q.append(int(bk[i][q[-1]]))
    q=np.array(q[::-1]); return x[q,np.arange(n)],r[q,np.arange(n)],q
j=J.index
def huong(x): d=x[:,j(11)]-x[:,j(12)]+.6*(x[:,j(5)]-x[:,j(6)]); return np.stack([d[:,1],-d[:,0]],1)   # vuong goc ben trai: huong mat (nhin tu tren)
kq=[]
for ten,g in(('thuan',1),('guong',-1)):
    x,r,q=giai((0,g*par[0],g*par[1]),(par[2],par[4],par[5])); fw=huong(x); fw/=np.linalg.norm(fw,axis=1,keepdims=True)+1e-6; mui=((x[:,j(20)]-x[:,j(15)])+(x[:,j(21)]-x[:,j(16)]))[:,:2]; d=(mui*fw).sum(1); gap=[]
    for a,b_,c in((11,13,15),(12,14,16)): u,w=x[:,j(b_)]-x[:,j(a)],x[:,j(c)]-x[:,j(b_)]; gap.append(((u-w)[:,:2]*fw).sum(1))
    print(ten,'sai so px',round(float(np.median(r)),1),'| mui chan huong ve truoc',round(float((d>0).mean()),2),round(float(np.median(d)),1),'| goi gap ve truoc',round(float((np.mean(gap,0)>0).mean()),2),round(float(np.median(gap)),1),'| dao',np.bincount(q,minlength=8)); kq.append((float(np.median(gap))+float(np.median(d)),x,r,q,g))
_,x,r,q,g=max(kq,key=lambda z:z[0]); m=np.median(r,(1,2))
print('khung sai so lon',[(int(t),int(e)) for t,e in zip(T,m) if e>28]); print('kieu dao theo khung',''.join(map(str,q)))
L=lambda a,b_:np.linalg.norm(x[:,j(a)]-x[:,j(b_)],axis=1)
for t,a,b_ in(('dui T',11,13),('dui P',12,14),('cang T',13,15),('cang P',14,16),('canh tay T',5,7),('canh tay P',6,8),('cang tay T',7,9),('cang tay P',8,10),('lung',18,11)): l=L(a,b_); print(t,int(np.median(l)),'+-',int(np.percentile(abs(l-np.median(l)),75)),end=' | ')
fw=huong(x); y=np.degrees(np.unwrap(np.arctan2(fw[:,1],fw[:,0]))); print('\nhuong than',[(int(t),int(a)) for t,a in list(zip(T,y))[::4]]); np.savez('x3.npz',x=x,r=r,q=q,g=g,T=T,yaw=y)
