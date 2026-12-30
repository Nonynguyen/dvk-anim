"""Huong cay giao 3D tu 3 goc may (chay trong anims/giao/tmp/slash) -> giao.npz: d (don vi, ve phia luoi), p diem tren can gan co tay, diem so"""
import cv2,numpy as np,sys,time,os
sys.path[:0]=['../../../anims/giao/script','.']; from cam2 import *; from concurrent.futures import ThreadPoolExecutor as TX
t0=time.time(); of=np.load('noi.npz')['of']; x,r=tg(of); Fr=[RK[v][0] for v in range(3)]; AA=np.stack(A)
def anh(f):
    im=cv2.imread(f'f/f{f:04d}.jpg'); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(int); H,S_,Vv=h[...,0],h[...,1],h[...,2]
    trang=((S_<48)&(Vv>165))|((S_<53)&(Vv>172)); vang=(H>20)&(H<36)&(S_>105)&(Vv>130); toi=(Vv<52)|(((H<9)|(H>172))&(S_>140)&(Vv>120)); q=(trang|vang).astype('uint8'); q[:16]=0; q[1012:]=0
    dt=cv2.distanceTransform(1-q,cv2.DIST_L2,3).astype('f4'); dv=cv2.distanceTransform(1-vang.astype('uint8'),cv2.DIST_L2,3).astype('f4'); dk=cv2.distanceTransform(1-toi.astype('uint8'),cv2.DIST_L2,3).astype('f4'); return np.minimum(dt,40)[::2,::2],np.minimum(dv,60)[::2,::2],np.minimum(dk,40)[::2,::2]
al=sorted({int(f) for F in Fr for f in F})
if os.path.exists('an.npz'): z_=np.load('an.npz')['a']; AN={f:z_[i] for i,f in enumerate(al)}
else:
    with TX(6) as e: AN=dict(zip(al,e.map(lambda f:np.stack(anh(f)).astype('f2'),al)))
    np.savez('an.npz',a=np.stack([AN[f] for f in al]))
print('anh',round(time.time()-t0),'s')
def lay_(m,uv): u=np.clip((uv[...,0]/2).astype(int),0,m.shape[1]-1); v=np.clip((uv[...,1]/2).astype(int),0,m.shape[0]-1); return m[v,u]
fi=np.arccos(1-2*(np.arange(900)+.5)/900); th=np.pi*(1+5**.5)*np.arange(900); DIR=np.stack([np.cos(th)*np.sin(fi),np.sin(th)*np.sin(fi),np.cos(fi)],1)
def hop(i):                                                      # khung anh + goc hong (px) cua tung goc may
    o_=[]
    for v in range(3):
        F,k,s=RK[v]; a=int(np.clip(np.searchsorted(F,T[i]+of[v]+.25,side='right')-1,0,len(F)-1)); o_.append((AN[int(F[a])],k[a][ih].mean(0),k[a]))
    return o_
def cham(hh,P,D,g,Lk):                                           # P (...,3) diem nam, D (...,3), g = khoang tu tay toi cuc vang phia luoi; moi goc may duoc xe dich ngang (phoi canh)
    tot=0; sh=np.array([-36,-24,-12,0,12,24,36.])
    for v,(m,g0,_) in enumerate(hh):
        s=np.linspace(g-Lk,g,22); X=P[...,None,:]+D[...,None,:]*s[:,None]; uv=X@AA[v].T*[1,-1]+g0; n=(D@AA[v].T*[1,-1])[...,::-1]*[1,-1]; n=n/(np.linalg.norm(n,axis=-1,keepdims=True)+1e-6); U=uv[...,None,:,:]+n[...,None,None,:]*sh[:,None,None]
        l=np.minimum(lay_(m[0],U),25).mean(-1); e=.2*np.minimum(lay_(m[1],U[...,[0,-1],:]),40).mean(-1); tot=tot+(l+e+abs(sh)/30).min(-1)
    return tot/3
def do(i,Lk,G,k=14):
    hh=hop(i); P=x[i,J.index(10)]; P2=x[i,J.index(9)]; ra=[]
    for w,Pw in((0,P),(1,P2)):
        for g in G: c=cham(hh,np.broadcast_to(Pw,DIR.shape),DIR,g,Lk); [ra.append((float(c[a]),DIR[a],g,Pw,w)) for a in np.argsort(c)[:10]]
    ra.sort(key=lambda z:z[0]); kq=[]; rg=np.random.default_rng(i)
    for c,d,g,Pw,w in ra[:k]:
        P_,d_,g_,b=Pw.copy(),d.copy(),g,c
        for s in(1,.5,.25,.12):
            n_=260; Pn=P_+rg.normal(0,22*s,(n_,3)); Dn=d_+rg.normal(0,.13*s,(n_,3)); Dn/=np.linalg.norm(Dn,axis=1,keepdims=True); c_2=cham(hh,Pn,Dn,g_,Lk)+np.linalg.norm(Pn-Pw,axis=1)/60; a=c_2.argmin()
            if c_2[a]<b: P_,d_,b=Pn[a],Dn[a],c_2[a]
            for gg in(g_-20*s,g_+20*s):
                e=float(cham(hh,P_,d_,gg,Lk))+np.linalg.norm(P_-Pw)/60
                if e<b: b,g_=e,gg
        kq.append((b,*d_,*P_,g_,w))
    return np.array(kq)
GG=(120,220,320,420,520,620,720)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='dai':
        ok=[int(np.where(T==t)[0][0]) for t in(79,85,103,104,114,140,174,204,206)]
        for Lk in(660,700,740,780,820):
            with TX(6) as e: q=list(e.map(lambda i:do(i,Lk,GG,5)[:,0].min(),ok))
            print('dai',Lk,round(float(np.mean(q)),2),np.round(q,1))
    else:
        a,n_=int(sys.argv[1]),int(sys.argv[2]); q=[do(i,float(sys.argv[3]),GG,10) for i in range(a,len(T),n_)]; np.savez(f'gi_{a}.npz',q=np.array(q)); print(a,round(time.time()-t0),'s')
