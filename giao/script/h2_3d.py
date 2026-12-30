"""Ghep 3 goc may cua clip spear slash new thanh khung xuong 3D (chay trong anims/giao/tmp/slash): tim goc may, do lech gio, trai/phai -> x3.npz"""
import numpy as np,time
t0=time.time(); D=[np.load(f'rt_{i}.npz') for i in range(3)]; c=lambda q:np.concatenate([d[q] for d in D]); f=c('f'); o=f.argsort(); f=f[o]; K,S=c('k')[o],c('s')[o]
SW=np.arange(26)
for a,b in((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14),(15,16),(20,21),(22,23),(24,25)): SW[a],SW[b]=b,a
J=[17,18,5,6,7,8,9,10,11,12,13,14,15,16,20,21]; SJ=[J.index(SW[j]) for j in J]; W0=np.array([.6,1,1,1,1,1,.8,.8,1,1,1,1,1,1,.5,.5]); V=[(78,212),(212,347),(347,482)]
def chon(a,b):                                                   # mot goc may: chon huong xoay anh cho lien mach (chua chot trai/phai)
    m=(f>=a)&(f<b); F,k,s=f[m],K[m][:,:,J],S[m][:,:,J]; n=len(F); U=-5*s.mean(2); U[:,0]-=.25; C=U[0].copy(); bk=np.zeros((n,8),int)
    for i in range(1,n):
        d=np.linalg.norm(k[i][:,None]-k[i-1][None],axis=-1); d2=np.linalg.norm(k[i][:,None][:,:,SJ]-k[i-1][None],axis=-1); p=np.minimum(np.minimum(d/80,3).mean(-1),np.minimum(d2/80,3).mean(-1))*.7; T=C[None]+p; bk[i]=T.argmin(1); C=U[i]+T.min(1)
    q=[int(C.argmin())]
    for i in range(n-1,0,-1): q.append(int(bk[i][q[-1]]))
    q=q[::-1]; return F,k[np.arange(n),q],s[np.arange(n),q]
R=[chon(*v) for v in V]; ih=[J.index(11),J.index(12)]
def lay(v,T):                                                    # vi tri 2D (goc hong = 0, truc y len) tai cac thoi diem T
    F,k,s=R[v]; i=np.clip(np.searchsorted(F,T+.01,side='right')-1,0,len(F)-1); p=k[i]; p=p-p[:,ih].mean(1,keepdims=True); p=p*[1,-1]; return p,s[i]
def cam(y,p): y,p=np.radians(y),np.radians(p); return np.array([[np.cos(y),np.sin(y),0],[-np.sin(p)*np.sin(y),np.sin(p)*np.cos(y),np.cos(p)]])
def tinh(P,Sx,ys,ps,sc):                                         # tam giac hoa affine cho moi kieu doi trai/phai cua goc 2,3
    A=np.concatenate([sc[v]*cam(ys[v],ps[v]) for v in range(3)]); best=None; E=[];X=[]
    for h in range(4):
        q=[P[0],P[1][:,SJ] if h&1 else P[1],P[2][:,SJ] if h&2 else P[2]]; w=[Sx[0],Sx[1][:,SJ] if h&1 else Sx[1],Sx[2][:,SJ] if h&2 else Sx[2]]; y=np.concatenate(q,-1); ww=np.repeat(np.stack(w,-1),2,-1).clip(.05,1); AtA=np.einsum('tjk,ka,kb->tjab',ww,A,A); Aty=np.einsum('tjk,ka,tjk->tja',ww,A,y); x=np.linalg.solve(AtA+np.eye(3)*.01,Aty[...,None])[...,0]; r=np.sqrt((((x@A.T-y)**2).reshape(*y.shape[:2],3,2)).sum(-1)); E.append((np.minimum(r,120)*W0[None,:,None]).mean((1,2))); X.append((x,r,h))
    E=np.array(E); return E,X
def diem(par,T,o1,o2):
    P,Sx=zip(*(lay(v,T+of) for v,of in((0,0),(1,o1),(2,o2)))); E,_=tinh(P,Sx,(0,par[0],par[1]),(par[2],)*3 if len(par)<6 else (par[2],par[4],par[5]),(1,par[3],par[6] if len(par)>6 else par[3])); return np.sort(E.min(0))[:int(len(T)*.8)].mean()
T=np.arange(79,211)
if __name__=='__main__':
    G=[(diem((a,b,p,1.),T[::3],135,270),a,b,p) for a in range(-180,180,15) for b in range(-180,180,15) for p in(5,15)]; G.sort(); print('luoi goc may',[tuple(round(float(q),1) for q in g) for g in G[:8]],round(time.time()-t0),'s')
    kq=[]
    for g in G[:4]:
        par=np.array([g[1],g[2],g[3],1.,g[3],g[3],1.],float); o=[135,270]; b=diem(par,T,*o); st=np.array([8,8,5,.06,5,5,.06])
        for lap in range(40):
            tot=False
            for i in range(7):
                for d in(-1,1):
                    q=par.copy(); q[i]+=d*st[i]; e=diem(q,T,*o)
                    if e<b-1e-4: par,b,tot=q,e,True
            for i in(0,1):
                for d in(-1,1,-.5,.5):
                    oo=list(o); oo[i]+=d; e=diem(par,T,*oo)
                    if e<b-1e-4: o,b,tot=oo,e,True
            if not tot: st=st/2
            if st[0]<.2: break
        kq.append((b,par.tolist(),o)); print('toi uu',round(b,2),np.round(par,2).tolist(),o,round(time.time()-t0),'s')
    kq.sort(key=lambda z:z[0]); b,par,o=kq[0]; np.savez('cam.npz',par=par,o=o)
