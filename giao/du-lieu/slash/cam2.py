import numpy as np,sys
sys.path.insert(0,'../../script'); from h2_3d import *
c_=np.load('cam.npz'); par,o=c_['par'],c_['o']; z=np.load('x3.npz'); q=z['q']; T=z['T']; sc=(1,par[3],par[6]); ys=(0,par[0],par[1]); ps=(par[2],par[4],par[5]); A=[sc[v]*cam(ys[v],ps[v]) for v in range(3)]
# khung that: chot trai/phai theo da so
RK=[]
for v in range(3):
    F,k,s=R[v]; sw=np.zeros(len(F)); 
    for i,t in enumerate(T):
        a=int(np.clip(np.searchsorted(F,t+(0,o[0],o[1])[v]+.01,side='right')-1,0,len(F)-1)); lat=q[i]>=4; h=q[i]%4; sw[a]+=1 if [lat,bool(h&1)^lat,bool(h&2)^lat][v] else -1
    k=k.copy(); s=s.copy(); m=sw>0; k[m]=k[m][:,SJ]; s[m]=s[m][:,SJ]; RK.append((F,k,s))
# SUA_: goc ben, khung 90-91 nham trai/phai (nhin tay)
_F,_k,_s=RK[1]; _a=int(np.searchsorted(_F,90+o[0]+.01,side='right')-1); _k[_a]=_k[_a][SJ]; _s[_a]=_s[_a][SJ]
def noi(v,t):
    F,k,s=RK[v]; t=np.asarray(t,float); a=np.clip(np.searchsorted(F,t,side='right')-1,0,len(F)-2); u=np.clip((t-F[a])/(F[a+1]-F[a]),0,1)[:,None]; return k[a]*(1-u[...,None])+k[a+1]*u[...,None],s[a]*(1-u)+s[a+1]*u
def tg(of,tam=True):
    y=[];w=[]
    for v in range(3):
        k,s=noi(v,T+of[v]); k=k*[1,-1]; y.append(k-k[:,ih].mean(1,keepdims=True)); w.append(s)
    y=np.concatenate(y,-1); ww=np.repeat(np.stack(w,-1),2,-1).clip(.05,1); AA=np.concatenate(A); x=np.linalg.solve(np.einsum('tjk,ka,kb->tjab',ww,AA,AA)+np.eye(3)*.01,np.einsum('tjk,ka,tjk->tja',ww,AA,y)[...,None])[...,0]; r=np.sqrt((((x@AA.T-y)**2).reshape(*y.shape[:2],3,2)).sum(-1)); return x,r
if __name__=='__main__':
    kq=sorted((np.median(tg((0,a,b))[1],(1,2)).mean(),a,b) for a in np.arange(132,137.1,.5) for b in np.arange(265,271.1,.5)); print('do lech gio',[(round(float(e),1),float(a),float(b)) for e,a,b in kq[:4]]); of=(0,kq[0][1],kq[0][2]); x,r=tg(of); m=np.median(r,(1,2)); print('sai so trung binh',m.mean().round(1),'khung >34:',[(int(t),int(e)) for t,e in zip(T,m) if e>34])
    H=np.stack([noi(v,T+of[v])[0][:,ih].mean(1)*[1,-1] for v in range(3)],1).reshape(len(T),6); AA=np.concatenate(A); b=H.mean(0)
    for _ in range(200): X=np.linalg.lstsq(AA,(H-b).T,rcond=None)[0].T; b=(H-X@AA.T).mean(0)
    e=(H-b-X@AA.T).reshape(-1,3,2); print('may dung yen? sai so hong px',np.sqrt((e**2).sum(-1)).mean(0).round(1)); print([(int(t),*map(int,p)) for t,p in list(zip(T,X))[::5]])
    np.savez('noi.npz',of=of)
