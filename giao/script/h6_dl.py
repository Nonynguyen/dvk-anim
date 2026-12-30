"""Khung 3D -> du lieu dung (chay trong anims/giao/tmp/slash): goc xuong, tay, chan, hong the gioi, huong giao, bang cham dat -> dl.npz"""
import sys; sys.path[:0]=['.','../../../anims/giao/script']; from cam2 import *
PHI=53.5; LL=float(sys.argv[1]) if len(sys.argv)>1 else .86; of=np.load('noi.npz')['of']; x,r=tg(of); jn=J.index
# ---- huong luoi giao: goc doc tren hinh (do, 0 phai, 90 len) o goc truoc / ben / sau
N_=None; KG=[(78,-124,-105,-97),(80,N_,-116,-97),(82,-59,-90,-105),(84,-47,-70,-109),(86,-43,-59,-120),(88,-25,-123,-157),(90,165,175,180),(91,-173,N_,-8),(92.5,-150,-120,-8),(94,-156,-158,-42),(95.5,'v',(-.85,.5,-.05)),(96.5,'v',(-.75,.6,.12)),(97.3,166,148,N_),(98.5,150,21,30),(100,120,19,20),(102,-3,-4,N_),(104,1,N_,178),(104.8,45,156,160),(105.7,150,156,160),(107.3,-140,N_,-25),(108,-140,-65,-25),(109,-80,-12,-10),(110,-35,-12,-10),(111.5,28,85,156),(114,28,90,156),(116,42,78,140),(118,80,95,103),(120,120,N_,73),(120.9,'v',(.3,.7,.55)),(122.4,'v',(.75,-.2,-.6)),(124,'v',(-.3,-.95,-.05)),(126,N_,50,28),(128,126,92,55),(129.5,85,120,N_),(131,42,153,160),(132.7,15,15,N_),(134.2,'v',(-.35,-.93,0)),(135.7,-165,-167,N_),(137,'v',(-.4,.85,.25)),(138.3,43,115,151),(140,43,109,150),(142,50,132,150),(144,-163,-166,-30),(146,-138,-30,-25),(148,-90,-56,-50),(150,-57,-56,-125),(152,N_,-115,-140),(154,-91,N_,-137),(156,137,149,170),(158,118,124,82),(160,N_,69,54),(162,-50,-18,-40),(164,-90,-127,-135),(166,130,155,N_),(168,113,121,90),(169.3,-48,-20,-30),(172,-46,-16,-35),(181,-46,-16,-33),(182.5,-80,-15,-17),(184,-80,-9,-13),(186,-100,-6,-5),(188,N_,9,5),(190,-167,-162,0),(192,-173,146,135),(194,95,146,129),(195,60,75,125),(196,N_,75,62),(198,170,22,13),(200,-151,-133,-66),(202,-143,-133,-71),(210,-143,-133,-71)]
G0=[np.stack([a/np.linalg.norm(a) for a in cam(ys[v],ps[v])]) for v in range(3)]; m_=4000; fi=np.arccos(1-2*(np.arange(m_)+.5)/m_); th=np.pi*(1+5**.5)*np.arange(m_); DI=np.stack([np.cos(th)*np.sin(fi),np.sin(th)*np.sin(fi),np.cos(fi)],1)
tz,dz=[],[]
for k in KG:
    if k[1]=='v': tz.append(k[0]); dz.append(np.array(k[2])/np.linalg.norm(k[2])); continue
    e=np.zeros(m_); ew=[]
    for v in range(3):
        if k[1+v] is None: continue
        q=DI@G0[v].T; l=np.linalg.norm(q,axis=1); a=np.degrees(np.arctan2(q[:,1],q[:,0])); d=(a-k[1+v]+180)%360-180; d=np.where(l<.25,d*.5,d); e+=np.minimum(abs(d),60)**2; ew.append(d)
    if dz: an=np.degrees(np.arccos(np.clip(DI@dz[-1],-1,1))); e+=(np.maximum(an-20,0)*.12)**2*(3 if len(ew)<2 else 1)
    i=e.argmin(); tz.append(k[0]); dz.append(DI[i]); s=[int(q[i]) for q in ew]
    if max(map(abs,s))>14: print('giao lech',k[0],s)
dz=np.array(dz); print('goc giua cac moc',[(a,int(np.degrees(np.arccos(np.clip(u@w,-1,1))))) for a,u,w in zip(tz[1:],dz[:-1],dz[1:]) if u@w<.2])
np.set_printoptions(suppress=True); print('giao (truc A)',[(a,np.round(u,1).tolist()) for a,u in zip(tz,dz)])
# ---- he truc dung: xoay PHI, X phai / Y sau -> Blender (Y,-X,Z)
c,s=np.cos(np.radians(PHI)),np.sin(np.radians(PHI)); RO=np.array([[c,-s,0],[s,c,0],[0,0,1]]); BL=np.array([[0,1,0],[-1,0,0],[0,0,1.]]); W=BL@RO; x=x@W.T; dz=dz@W.T
f=lambda k:x[:,jn(k)]; no=lambda a:a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-9)
# mat: mui + hai tai
def them(js):
    y,w=[],[]
    for v in range(3):
        F,k0,s0=R[v]; m=np.array([int(np.where(f_all==q)[0][0]) for q in F]); k=K[m]; k8=R[v][1]; ch=np.array([np.abs(k[i][:,J]-k8[i]).sum((1,2)).argmin() for i in range(len(F))]); kk=k[np.arange(len(F)),ch]; ss=S[m][np.arange(len(F)),ch]; dao=np.abs(RK[v][1]-k8).sum((1,2))>1; kk=np.where(dao[:,None,None],kk[:,SW],kk)[:,js]; ss=np.where(dao[:,None],ss[:,SW],ss)[:,js]
        t=np.asarray(T+of[v],float); a=np.clip(np.searchsorted(F,t,side='right')-1,0,len(F)-2); u=np.clip((t-F[a])/(F[a+1]-F[a]),0,1)[:,None]; q=kk[a]*(1-u[...,None])+kk[a+1]*u[...,None]; h=noi(v,t)[0][:,ih].mean(1,keepdims=True); y.append((q-h)*[1,-1]); w.append(ss[a]*(1-u)+ss[a+1]*u)
    y=np.concatenate(y,-1); ww=np.repeat(np.stack(w,-1),2,-1).clip(.05,1)**2; AA=np.concatenate(A); return np.linalg.solve(np.einsum('tjk,ka,kb->tjab',ww,AA,AA)+np.eye(3)*.01,np.einsum('tjk,ka,tjk->tja',ww,AA,y)[...,None])[...,0]@W.T
f_all=np.sort(np.concatenate([d['f'] for d in D])); hx=them([0,3,4])
def khung(l,u): u=no(u); l=no(l-u*(l*u).sum(-1,keepdims=True)); return np.stack([l,np.cross(u,l),u],-1)       # cot = trai, sau, len
lung=f(18); hong=f(11)-f(12); vai=f(5)-f(6); Mp=khung(hong,lung); Mc=khung(no(vai)*.75+no(hong)*.25,lung); tai=hx[:,1]-hx[:,2]; mat=hx[:,0]-(hx[:,1]+hx[:,2])/2; ld=no(tai); bk=-no(mat); ud=np.cross(ld,bk); ud=no(no(ud)+no(f(17)-f(18))*.8); Mh=khung(ld,ud)
from math import exp
def qu(M):
    q=np.zeros((len(M),4)); 
    for i,m in enumerate(M):
        k=np.array([[m[0,0]-m[1,1]-m[2,2],0,0,0],[m[0,1]+m[1,0],m[1,1]-m[0,0]-m[2,2],0,0],[m[0,2]+m[2,0],m[1,2]+m[2,1],m[2,2]-m[0,0]-m[1,1],0],[m[2,1]-m[1,2],m[0,2]-m[2,0],m[1,0]-m[0,1],m.trace()]])/3; w,v=np.linalg.eigh(k); a=v[:,-1]; q[i]=[a[3],a[0],a[1],a[2]]
        if i and q[i]@q[i-1]<0: q[i]*=-1
    return q
sai=np.median(r,(1,2)); tin=1/(1+(sai/26)**4); TT=np.arange(78,210.01,.5)
def muot(y,sg=.75):                                              # len 60 hinh/s, lam muot co trong so tin cay
    w=np.exp(-.5*((TT[:,None]-T[None])/sg)**2)*(.15+tin); w/=w.sum(1,keepdims=True); return np.tensordot(w,y,1)
o_={}; ang=[]
for n,M in(('pelvis',Mp),('chest',Mc),('head',Mh)):
    q=qu(M); 
    for _ in range(1 if n!='head' else 2):                       # bo khung vang: lech qua xa trung vi hai ben
        for i in range(1,len(q)-1):
            m=no(q[i-1]+q[i+1]*np.sign(q[i-1]@q[i+1])); a=2*np.degrees(np.arccos(min(1,abs(m@q[i])))); 
            if a>38: q[i]=m*np.sign(m@q[i]); ang.append((n[0],int(T[i])))
    for i in range(1,len(q)):
        if q[i]@q[i-1]<0: q[i]*=-1
    o_['q_'+n]=no(muot(q,.75 if n!='head' else 1.1))
print('khung vang goc than',ang)
for s_,a in(('r',(6,8,10,12,14,16,21)),('l',(5,7,9,11,13,15,20))): 
    o_['bt_'+s_]=no(muot(no(f(a[1])-f(a[0])))); o_['ct_'+s_]=no(muot(no(f(a[2])-f(a[1])))); o_['du_'+s_]=no(muot(no(f(a[4])-f(a[3])))); o_['on_'+s_]=no(muot(no(f(a[5])-f(a[4])))); o_['bc_'+s_]=no(muot(no(f(a[6])-f(a[5]))))
for s_,a in(('r',(12,16)),('l',(11,15))): o_['ak_'+s_]=muot((f(a[1])-f(a[0]))*.86/355)
# ---- hong: cao theo hinh, ngang theo chan tru
H=np.stack([noi(v,T+of[v])[0][:,ih].mean(1)*[1,-1] for v in range(3)],1).reshape(len(T),6); AA=np.concatenate(A); b=H.mean(0)
for _ in range(200): X=np.linalg.lstsq(AA,(H-b).T,rcond=None)[0].T; b=(H-X@AA.T).mean(0)
o_['zh']=muot(X[:,2],.7); np.savez('dl.npz',TT=TT,tz=np.array(tz,float),dz=dz,sai=sai,**o_); yw=lambda q:np.degrees(np.arctan2(2*(q[1]*q[2]+q[0]*q[3]),1-2*(q[2]**2+q[3]**2)))
print('huong hong',[(int(t),int(yw(q))) for t,q in list(zip(TT,o_['q_pelvis']))[::8]]); print('giao tai bo dat, thu the',np.round(dz[tz.index(172)],2),np.round(dz[-1],2),'THU -.784@-40 ...')
