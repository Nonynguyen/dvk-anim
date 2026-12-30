"""t1_vai.py: mo phong vay, ao choang, xich tren xuong roi ghi vao cac action. blender -b Danh.blend -P t1_vai.py -- ra.blend
Moi dai la mot chuoi diem (dau cac xuong + ngon). PBD: giu do dai doc/ngang, va cham chan + than + san, luc can gio. Than, tay, chan, giao KHONG doi."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,math,os,time,numpy as np
from mathutils import Matrix as Mx, Vector as V, Quaternion as Q
T_0=time.time(); RA=sys.argv[-1]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; PB=arm.pose.bones; RB=arm.data.bones; A_=lambda v:np.array([float(x) for x in v]); GAP={'vay':.8,'choang':.6,'xich':.3}; NGN={'vay':.8,'choang':.5}; exec(os.environ.get('TSV0',''))
# ---- chuoi
def noi_tiep(b):
    L=[b]
    while True:
        c=[x for x in RB[L[-1]].children if x.name[:-3]==L[-1][:-3]]
        if not c: return L
        L.append(c[0].name)
VAY=['fl','l','bl','b','br','r','fr']; CH=[('skirt_%s_01'%x,'vay') for x in VAY]+[(x+'_01','choang') for x in('cape_f','cape','cape_b')]+[(b.name,'xich') for b in RB if b.name.startswith('chain') and b.name.endswith('_01') and not b.name.startswith('chain_cross')]
CHU=[]; P0=[]; 
for g,l in CH:
    L=noi_tiep(g); i0=len(P0); P0+=[A_(RB[x].head_local) for x in L]+[A_(RB[L[-1]].tail_local)]; CHU.append(dict(b=L,l=l,i=list(range(i0,len(P0))),cha=RB[g].parent.name))
P0=np.array(P0); N=len(P0); IM=np.ones(N); LOP=np.empty(N,int); MUC=np.zeros(N,int)
for c in CHU:
    for k,i in enumerate(c['i']): LOP[i]=('vay','choang','xich').index(c['l']); MUC[i]=k
    IM[c['i'][0]]=0
E=[]                                                             # (i,j,dai,cung nen,cung gian)
for c in CHU:
    for a,b in zip(c['i'][:-1],c['i'][1:]): E.append((a,b,1.,1.))
    for a,b in zip(c['i'][:-2],c['i'][2:]): E.append((a,b,GAP[c['l']],0.))      # chong gap
def ngang(x,y,nen):
    n=min(len(x),len(y))
    for k in range(n):
        E.append((x[k],y[k],nen,.9))
        if k+1<n: E.append((x[k],y[k+1],.03,.5)); E.append((x[k+1],y[k],.03,.5))
cv=[c['i'] for c in CHU if c['l']=='vay']; cc=[c['i'] for c in CHU if c['l']=='choang']; DOI=[(a,b) for a,b in zip(cv[:-1],cv[1:])]+[(a,b) for a,b in zip(cc[:-1],cc[1:])]
for a,b in DOI: ngang(a,b,NGN['vay' if a in cv else 'choang'])
TEN_={c['b'][0]:c for c in CHU}
if 'chain_back_l_01' in TEN_ and 'chain_back_r_01' in TEN_: E.append((TEN_['chain_back_l_01']['i'][-1],TEN_['chain_back_r_01']['i'][-1],.5,1.))
EI=np.array([e[0] for e in E]); EJ=np.array([e[1] for e in E]); EL=np.linalg.norm(P0[EI]-P0[EJ],axis=1); EN=np.array([e[2] for e in E]); EG=np.array([e[3] for e in E])
# to mau canh de giai Gauss-Seidel theo nhom khong dung chung diem
MAU=[]; con=list(range(len(E)))
while con:
    d=set(); g=[]; r=[]
    for e in con: (r if EI[e] in d or EJ[e] in d else g).append(e); (d.update((EI[e],EJ[e])) if g and g[-1]==e else None)
    MAU.append(np.array(g)); con=r
# diem do va cham: nut + giua canh doc + giua canh ngang + tam o
SA=[(i,)*4 for i in range(N) if IM[i]]
for c in CHU:
    if c['l']!='xich': SA+=[(a,b,a,b) for a,b in zip(c['i'][:-1],c['i'][1:])]
for x,y in DOI:
    for k in range(1,min(len(x),len(y))): SA+=[(x[k],y[k],x[k],y[k]),(x[k],y[k],x[k-1],y[k-1]),(x[k],x[k],x[k],y[k]),(x[k],y[k],y[k],y[k])]
SA=np.array(SA); SL=LOP[SA[:,0]]
# ---- vat can: vien nang (xuong a, xuong b, r a, r b, lop bo qua)
VC=[('thigh_l','calf_l',.105,.085,()),('thigh_r','calf_r',.105,.085,()),('calf_l','foot_l',.085,.065,()),('calf_r','foot_r',.085,.065,()),('foot_l','ball_l',.06,.05,()),('foot_r','ball_r',.06,.05,()),('pelvis','spine_01',.155,.135,()),('spine_01','chest',.13,.135,()),('chest','neck',.135,.06,()),('upperarm_r','lowerarm_r',.06,.06,(0,2)),('upperarm_l','lowerarm_l',.055,.045,(0,2))]
GR_=5.; CAN=(4.,4.,12.); GDANG=.008; XICH=.15; SB=12; LAP=4; DAY=.04; HTREN=(.04,.012,0.); NEN=(.025,.035,-.02)
exec(os.environ.get('TSV',''))
SK=bpy.data.objects['SK_NuHiepSi']; ME=SK.data; GN={g.index:g.name for g in SK.vertex_groups}; PV=np.array([v.co for v in ME.vertices]); DM=[GN[max(v.groups,key=lambda q:q.weight).group] for v in ME.vertices]
KHUC=[]                                                          # (xuong, diem dau, diem cuoi, cac nhom, lop bo qua)
for x in 'lr': KHUC+=[('thigh_'+x,'calf_'+x,('thigh_','thigh_twist_01_','thigh_half_'),()),('calf_'+x,'foot_'+x,('calf_','calf_half_','calf_twist_01_'),()),('foot_'+x,'ball_'+x,('foot_','ball_'),()),('upperarm_'+x,'lowerarm_'+x,('upperarm_','upperarm_twist_01_','upperarm_half_'),()),('lowerarm_'+x,'hand_'+x,('lowerarm_','lowerarm_twist_01_','lowerarm_half_'),()),('hand_'+x,'middle_02_'+x,('hand_','index_01_','index_02_','middle_01_','middle_02_','ring_01_','ring_02_','pinky_01_','pinky_02_','thumb_01_','thumb_02_','thumb_03_'),())]
KHUC=[(a,b,tuple(g+a[-1] for g in G),bo) for a,b,G,bo in KHUC]+[('pelvis','spine_01',('pelvis',),()),('spine_01','spine_02',('spine_01',),()),('spine_02','chest',('spine_02',),()),('chest','neck',('chest',),())]
NZ,NT=12,24
def bang(a,b,G):
    I=np.array([i for i,n in enumerate(DM) if n in G and n in GN.values()]); p,q=A_(RB[a].head_local),A_(RB[b].head_local); w=q-p; L=np.linalg.norm(w); w/=L; e=np.array([1.,0,0]) if abs(w[0])<.8 else np.array([0,1.,0]); e=e-w*(e@w); e/=np.linalg.norm(e); f=np.cross(w,e); D=PV[I]-p; z=D@w; x,y=D@e,D@f; r=np.hypot(x,y); z0,z1=np.percentile(z,1),np.percentile(z,99); T=np.zeros((NZ,NT)); iz=np.clip(((z-z0)/(z1-z0)*NZ).astype(int),0,NZ-1); it=(np.arctan2(y,x)/(2*np.pi)*NT).astype(int)%NT
    for i,j,k in zip(iz,it,r): T[i,j]=max(T[i,j],k)
    for _ in range(12):                                          # lap o trong
        o=T==0
        if not o.any(): break
        N_=np.stack([np.roll(T,1,1),np.roll(T,-1,1),np.vstack([T[:1],T[:-1]]),np.vstack([T[1:],T[-1:]])]); c=(N_>0).sum(0); T=np.where(o&(c>0),N_.sum(0)/np.maximum(1,c),T)
    return dict(a=a,p=p,M=np.stack([e,f,w],1),z0=z0,z1=z1,T=np.minimum(T,np.percentile(r,97)))
BA=[bang(a,b,G) for a,b,G,_ in KHUC]; LE_=.02; QUA=2.
def sau(H,b,Mt):                                                 # H: diem the gioi, Mt: ma tran bien dang cua xuong -> do sau, huong day
    Rm=Mt[:3,:3]; h=(H-Mt[:3,3])@Rm-b['p']; q=h@b['M']; z=(q[:,2]-b['z0'])/(b['z1']-b['z0']); ok=(z>-.04)&(z<1.04); zz=np.clip(z*NZ-.5,0,NZ-1.001); i=zz.astype(int); u=zz-i; t=np.arctan2(q[:,1],q[:,0])/(2*np.pi)*NT-.5; j=np.floor(t).astype(int); v=t-j; T=b['T']; R=(T[i,j%NT]*(1-v)+T[i,(j+1)%NT]*v)*(1-u)+(T[i+1,j%NT]*(1-v)+T[i+1,(j+1)%NT]*v)*u; r=np.hypot(q[:,0],q[:,1]); d=np.where(ok,R-r,-1.); n=np.stack([q[:,0],q[:,1],0*r],1)/np.maximum(r,1e-6)[:,None]; return d,(n@b['M'].T)@Rm.T
# dinh vai de va cham: trong so, xuong
XV=[b for c in CHU if c['l']!='xich' for b in c['b']]; VX={b:k for k,b in enumerate(XV)}; MV={v for t in ME.polygons if ME.materials[t.material_index].name in('Cloth','ArmorLower') for v in t.vertices}
IV=np.array([i for i,n in enumerate(DM) if n in VX and i in MV]); IV=IV[::max(1,len(IV)//1500)]; XK=sorted({GN[g.group] for i in IV for g in ME.vertices[i].groups if GN[g.group] not in VX and GN[g.group] in RB}); TX_=XV+XK; TI={b:k for k,b in enumerate(TX_)}; WV=np.zeros((len(IV),len(TX_)))
for r,i in enumerate(IV):
    for g in ME.vertices[i].groups:
        if GN[g.group] in TI: WV[r,TI[GN[g.group]]]+=g.weight
WV/=WV.sum(1,keepdims=True); HV=np.hstack([PV[IV],np.ones((len(IV),1))]); LV=np.array([0 if DM[i].startswith('skirt') else 1 for i in IV])
WN=np.zeros((len(IV),N))                                         # dinh -> diem chuoi
for c in CHU:
    if c['l']=='xich': continue
    for k,b in enumerate(c['b']): i,j=c['i'][k],c['i'][k+1]; d=P0[j]-P0[i]; u=np.clip((PV[IV]-P0[i])@d/(d@d),0,1); w=WV[:,TI[b]]; WN[:,i]+=w*(1-u); WN[:,j]+=w*u
WN*=IM; D0V=np.stack([np.maximum(0,sau(PV[IV],b,np.eye(4))[0]+LE_) for b in BA],1)      # do sau san co o dang nghi: cho phep
def da(X,o,PHI):                                                 # vi tri dinh vai tu diem chuoi
    M=[]; D={}; xuong(X,o,PHI,D); M=np.stack([D[b] if b in D else o['B'][b] for b in TX_]); Y=np.einsum('vb,bij,vj->vi',WV,M,HV,optimize=True); return Y[:,:3]
def day_vai(X,o,PHI,k=1.):                                       # day diem chuoi de dinh vai ra khoi tay chan than va san
    Y=da(X,o,PHI); P=np.zeros_like(Y); s=0
    for m,b in enumerate(BA):
        d,n=sau(Y+P,b,o['B'][b['a']]); d=np.maximum(0,d+LE_-D0V[:,m]); d=np.minimum(d,.10); P+=n*d[:,None]; s+=(d>.012).sum()
    z=Y[:,2]+P[:,2]; P[:,2]+=np.maximum(0,.006-z); a=np.linalg.norm(P,axis=1); w=WN*np.minimum(1,a/.02)[:,None]; S_=w.sum(0); d=(w.T@P)/np.maximum(S_,.4)[:,None]; mx=np.linalg.norm(d,axis=1,keepdims=True); d*=np.minimum(1,.05/np.maximum(mx,1e-9)); return X+d*k*QUA*IM[:,None],s
def dai(X):                                                      # giu dung do dai doc chuoi, tu goc ra
    X=X.copy()
    for c in CHU:
        for i,j in zip(c['i'][:-1],c['i'][1:]): d=X[j]-X[i]; X[j]=X[i]+d/max(1e-9,np.linalg.norm(d))*np.linalg.norm(P0[j]-P0[i])
    return X
LK=np.zeros((N,N))
for c in CHU:
    if c['l']!='xich':
        for a,b in zip(c['i'][1:-1],c['i'][2:]): LK[a,b]=LK[b,a]=1.
for a,b in DOI:
    m_=a is cv[0] or b is cv[-1]                                 # hai vat truoc: gan nhu tu do voi tam vay sau
    for k in range(1,min(len(a),len(b))): LK[a[k],b[k]]=LK[b[k],a[k]]=.15 if m_ else 1.5
LS=LK.sum(1,keepdims=True); LK=np.where(LS>0,LK/np.maximum(LS,1e-9),np.eye(N))
PT=P0.copy()                                                     # dang nghi co duoi vay DUOI THANG (khong be ngang nhu luc trai san)
for c in CHU:
    if c['l']!='xich':
        k=c['i']
        for a in range(3,len(k)-1): d=PT[k[a]]-PT[k[a-1]]; PT[k[a+1]]=PT[k[a]]+d/np.linalg.norm(d)*np.linalg.norm(P0[k[a+1]]-P0[k[a]])
def gan_t(o):
    X=np.empty((N,3))
    for c in CHU: m=o['M'][c['cha']]@R0i[c['cha']]; i=c['i']; X[i]=PT[i]@m[:3,:3].T+m[:3,3]
    return X
GIU=.9
def tam(X,g,k,n=2):
    U=X-g
    for _ in range(n): U=U+(LK@U-U)*k*IM[:,None]; U=U-(LK@U-U)*k*GIU*IM[:,None]      # Taubin: xoa nep vun, giu do bung lon
    return g+U
def thu_gian(S,O,vong,sg,cuoi=None):                             # lam muot ca quy dao roi day khoi than, lap lai. Hai dau giu nguyen
    X=np.array([x for x,_ in S]); n=len(X); C=np.array([o['pv'][:3,3] for o in O])[:,None]; r=int(3*sg+1); ghim=np.array([gan_t(o) for o in O]); d0,d1=X[0].copy(),(X[-1].copy() if cuoi is None else cuoi); X[-1]=d1
    e=np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/3.,0,1)[:,None,None]
    for v in range(vong):
        cuoi_=v==vong-1; sv=sg*(1-v/vong); r=int(3*sv+1); w=np.exp(-.5*(np.arange(-r,r+1)/sv)**2); w/=w.sum()       # muot giam dan, vong cuoi nhe nhat
        Y=X-C; Y=np.pad(Y,((r,r),(0,0),(0,0)),'edge'); Y=sum(w[k]*Y[k:k+n] for k in range(2*r+1))+C; X=X*(1-e)+Y*e; X[:,IM==0]=ghim[:,IM==0]; P={}; T_=0
        for i in range(1,n-1):
            x=dai(tam(X[i],ghim[i],TAM*(1-.6*v/vong)*float(e[i,0,0])))
            goc=x.copy()
            for q in range(DAYC if cuoi_ else 2):
                x,s=day_vai(x,O[i],dict(P))
                if q<(DAYC-3 if cuoi_ else 2): x=x+(tam(x,ghim[i],.25,1)-x)*(.5 if cuoi_ else 1.)
                x=ben(x,O[i]['SP'],.05,3); lx=x-goc; ln=np.linalg.norm(lx,axis=1,keepdims=True); x=dai(goc+lx*np.minimum(1,XA_[:,None]/np.maximum(ln,1e-9)))
                if cuoi_ and s==0: break
            xuong(x,O[i],P); T_+=s; X[i]=x
        X[0],X[-1]=d0,d1
    print('CK thu gian',n,'khung, dinh con an (vong cuoi) tb %.1f / %d'%(T_/n,len(IV))); return [(x,0) for x in X]
XA_=np.full(N,.22)
for c in CHU:
    if c['b'][0] in('skirt_fl_01','skirt_fr_01'): XA_[c['i']]=.07
QM=2; TAM=.35; DAYC=9; MUOT=2.8; VONG=4; exec(os.environ.get('TSV2',''))
XB=sorted({b['a'] for b in BA}|set(XK)); BI={b:np.linalg.inv(np.array(RB[b].matrix_local)) for b in XB}
def doc(n):
    a=bpy.data.actions[n]; arm.animation_data_create(); arm.animation_data.action=a; arm.animation_data.action_slot=a.slots[0]; f1=int(a.frame_range[1]); O=[]
    for f in range(f1+1):
        sc.frame_set(f); O.append(dict(M={c['cha']:np.array(PB[c['cha']].matrix) for c in CHU},J={b:A_(PB[b].head) for q in VC for b in q[:2]},pv=np.array(PB['pelvis'].matrix),B={b:np.array(PB[b].matrix)@BI[b] for b in XB})); O[-1]['SP']=cau(O[-1])
    return O
R0i={c['cha']:np.linalg.inv(np.array(RB[c['cha']].matrix_local)) for c in CHU}
PVi=np.linalg.inv(np.array(RB['pelvis'].matrix_local))
def gan(o):                                                      # vi tri nghi cua moi diem theo xuong cha
    X=np.empty((N,3))
    for c in CHU: m=o['M'][c['cha']]@R0i[c['cha']]; i=c['i']; X[i]=P0[i]@m[:3,:3].T+m[:3,3]
    return X
def day(X,o0,o1,u):
    H=X[SA].mean(1); dx=np.zeros_like(X); w=np.zeros(N)
    D=np.zeros_like(H); 
    for a,b,ra,rb,bo in VC:
        p,q=(o0['J'][x]*(1-u)+o1['J'][x]*u for x in(a,b)); d=q-p; t=np.clip(((H+D-p)@d)/max(1e-9,d@d),0,1); c=p+t[:,None]*d; v=H+D-c; L=np.linalg.norm(v,axis=1); r=ra+(rb-ra)*t+np.array(NEN)[SL]; s=(L<r)&(L>1e-6)
        for l in bo: s&=SL!=l
        D[s]+=v[s]/L[s,None]*(r[s]-L[s])[:,None]
    z=H[:,2]+D[:,2]; s=z<DAY; D[s,2]+=DAY-z[s]
    k=np.einsum('ij,ij->i',D,D)>1e-14
    if k.any():
        for c in range(4): np.add.at(dx,SA[k,c],D[k]); np.add.at(w,SA[k,c],1.)
        dx=dx/np.maximum(1,w)[:,None]*1.15*IM[:,None]
    return X+dx,s
# ---- quan he trong/ngoai: chan o MAT TRONG vay, khan vai o MAT NGOAI vay
def luoi(cot,k0):                                                # luoi mau tren tam vai: trong so vi tri, hai tiep tuyen, dau phap tuyen ra ngoai
    g,uu_,vv_=[],[],[]; m=min(map(len,cot))
    for a in range(len(cot)-1):
        for k in range(k0,m-1):
            for x in(1/6,.5,5/6):
                for y in(1/6,.5,5/6):
                    w,u,v=np.zeros(N),np.zeros(N),np.zeros(N)
                    for i,ww,uu,vv in zip((cot[a][k],cot[a+1][k],cot[a][k+1],cot[a+1][k+1]),((1-x)*(1-y),x*(1-y),(1-x)*y,x*y),(-(1-y),1-y,-y,y),(-(1-x),-x,1-x,x)): w[i]+=ww; u[i]+=uu; v[i]+=vv
                    g.append(w); uu_.append(u); vv_.append(v)
    g,u,v=map(np.array,(g,uu_,vv_)); n=np.cross(u@P0,v@P0); r=g@P0-A_(RB['pelvis'].head_local); r[:,2]=0; return g,u,v,float(np.sign((n*r).sum())),(g**2).sum(1)
LV_=luoi(cv[1:6],0); LC_=luoi(cc,1); GS=LV_[0]; GQ=LV_[4]
_c=[]
for c in cc:
    for a,b in zip(c[2:-1],c[3:]):
        for t in(0.,.5): w=np.zeros(N); w[a]+=1-t; w[b]+=t; _c.append(w)
    w=np.zeros(N); w[c[-1]]=1; _c.append(w)
for a,b in zip(cc[:-1],cc[1:]):
    for k in range(2,min(len(a),len(b))): w=np.zeros(N); w[a[k]]=w[b[k]]=.5; _c.append(w)
GC=np.array(_c); GCQ=(GC**2).sum(1)
NH=np.array([(x[k],y[k]) for x,y in DOI for k in range(1,min(len(x),len(y)))]); NL=np.linalg.norm(P0[NH[:,0]]-P0[NH[:,1]],axis=1)
def gan_giao(X,H,L_=None):                                               # diem mat vay gan nhat, phap tuyen ra ngoai, do cao so voi mat
    g,gu,gw,dau,_=L_ or LV_; S=g@X; n=np.cross(gu@X,gw@X); n*=(dau/np.maximum(1e-9,np.linalg.norm(n,axis=1)))[:,None]; D=H[:,None]-S[None]; k=np.einsum('ijk,ijk->ij',D,D).argmin(1); d=D[np.arange(len(H)),k]; nn=n[k]; h=(d*nn).sum(1); t=np.linalg.norm(d-nn*h[:,None],axis=1); return k,nn,h,t,S[k]
def ben(X,SP,tran,lan=1):                                        # SP: (tam cau, ban kinh, la ban chan) cua chan
    for _ in range(lan):
        for L_ in(LV_,LC_):
            c,r,bc=SP; k,n,h,t,S=gan_giao(X,c,L_); e=r+h; ok=(e>0)&(h<.28)&(t<.085)&~((n[:,2]>.6)&(S[:,2]<.14)&(bc>0))
            if L_ is LC_: ok&=~((c[:,2]<THAP)|((bc>0)&(THAP>0)))         # chan quy sat san: khong keo khan boc quanh ong chan
            if ok.any(): a=np.minimum(e[ok],tran); W=L_[0][k[ok]]; w=W/L_[4][k[ok]][:,None]; m=np.maximum(1,(W>.02).sum(0)); X=X+(w.T@(n[ok]*a[:,None])/m[:,None])*IM[:,None]
        c=GC@X; k,n,h,t,S=gan_giao(X,c); e=KHE-h; ok=(e>0)&(h>-.28)&(t<.085)
        if ok.any():
            a=np.minimum(e[ok],tran); P=n[ok]*a[:,None]; W=GC[ok]; w=W/GCQ[ok][:,None]; X=X+(w.T@P*.8/np.maximum(1,(W>.02).sum(0))[:,None])*IM[:,None]; W=GS[k[ok]]; w=W/GQ[k[ok]][:,None]; X=X-(w.T@P*.2/np.maximum(1,(W>.02).sum(0))[:,None])*IM[:,None]
        a,b=NH[:,0],NH[:,1]; d=X[b]-X[a]; L=np.linalg.norm(d,axis=1); e=np.maximum(0,L-GIAN*NL); ok=e>0
        if ok.any(): u=d/np.maximum(L,1e-9)[:,None]*np.minimum(e,tran)[:,None]*.5; dx=np.zeros_like(X); np.add.at(dx,a,u); np.add.at(dx,b,-u); X=X+dx*.7*IM[:,None]
    return X
THAP=0.; KHE=.035; GIAN=1.12
_f={x:min((i for i,n in enumerate(DM) if n=='foot_'+x and PV[i][2]<.03),key=lambda i:-abs(PV[i][1]-RB['ball_'+x].head_local[1])) for x in 'lr'}
def cau(o):
    C=[]
    for x in 'lr':
        J=lambda b:o['J'].get(b); th_,cf,ft,bl=J('thigh_'+x),J('calf_'+x),J('foot_'+x),J('ball_'+x)
        for a,b,ra,rb,ts,f in((th_,cf,.095,.075,(.4,.55,.7,.85),0),(cf,ft,.075,.055,(0,.17,.34,.5,.67,.84),0),(ft,bl,.05,.04,(0,.5,1.,1.5),1)):
            for t in ts: C.append((*(a+(b-a)*t),ra+(rb-ra)*min(1,t)+.012,f))
        m=o['B']['foot_'+x]; C.append((*(m[:3,:3]@PV[_f[x]]+m[:3,3]),.03,1))
    C=np.array(C); return C[:,:3],C[:,3],C[:,4]
# ---- khong khi: vai can gio theo PHAP TUYEN (phong len, roi cham), truot de theo mat vai; song luon chay doc ta khi vai di nhanh
KL,KR,KU,KD=(np.arange(N) for _ in range(4)); KL,KR,KU,KD=KL.copy(),KR.copy(),KU.copy(),KD.copy(); PHA=np.zeros(N)
for a,b in DOI:
    for k in range(min(len(a),len(b))): KR[a[k]]=b[k]; KL[b[k]]=a[k]
for q,c in enumerate(CHU):
    for a,b in zip(c['i'][:-1],c['i'][1:]): KD[a]=b; KU[b]=a
    PHA[c['i']]=q*.55
VAI_=(LOP!=2)&(IM>0); TG=[0.]
CN=0.; SONG=0.; TAN=3.5; KG=0.; NANG=0.; CG=0.; exec(os.environ.get('TSV3',''))
def luong_gio(O):                                                # gio nguoc huong di chuyen cua hong + luc nang, muot theo thoi gian
    p=np.array([o['pv'][:3,3] for o in O]); r=12; w=np.exp(-.5*(np.arange(-r,r+1)/4.)**2); w/=w.sum(); f=lambda a:np.stack([np.convolve(np.pad(a[:,k],r,'edge'),w,'valid') for k in range(3)],1)
    v=f(np.gradient(p,axis=0)*60); sp=np.linalg.norm(v,axis=1); W=-KG*v; W[:,2]+=NANG*np.minimum(sp,5.); W=f(W)
    for o,x in zip(O,W): o['W']=x
def gio(Y,V_,h):
    n=np.cross(Y[KR]-Y[KL],Y[KD]-Y[KU]); n/=np.maximum(1e-9,np.linalg.norm(n,axis=1))[:,None]; vn=(V_*n).sum(1); sp=np.linalg.norm(V_,axis=1); cao=np.clip((Y[:,2]-.10)/.15,0,1)
    a=SONG*np.minimum(sp,4.)*np.sin(2*np.pi*TAN*TG[0]-1.15*MUC+PHA)*np.minimum(1,MUC/4)*cao
    return V_+n*((-vn*(1-np.exp(-CN*h))+a*h)*VAI_)[:,None]
def buoc(X,V_,o0,o1,G=None,kG=0.):
    h=1/60/SB; g0,g1=gan(o0),gan(o1); ghim=IM==0
    for k in range(SB):
        u=(k+1)/SB; T=g0*(1-u)+g1*u; V_=V_*np.exp(-np.array(CAN)[LOP]*h)[:,None]; V_[:,2]-=np.where(LOP==2,9.8,GR_)*h; TG[0]+=h; V_=gio(X,V_,h) if CN+SONG>0 else V_; V_=V_+((o0['W']*(1-u)+o1['W']*u)*(np.minimum(1,MUC/3)*VAI_)[:,None])*(1-math.exp(-CG*h)); sp=np.linalg.norm(V_,axis=1,keepdims=True); V_*=np.minimum(1,14/np.maximum(sp,1e-6)); Y=X+V_*h; Y[ghim]=T[ghim]
        hd=np.array(HTREN)[LOP]*np.array([1,1,.35,.10,0,0,0,0])[np.minimum(MUC,7)]; dz=max(0,min(1,((o1['pv']@PVi)[2,2]-.85)/.13)); hd=np.where(LOP==2,XICH,np.maximum(hd,GDANG*dz)); Y+=(T-Y)*(hd*IM)[:,None]
        if G is not None: Y+=(G-Y)*((1-(1-kG)**(1/SB))*IM)[:,None]
        for q in range(LAP):
            for m in MAU:
                a,b=EI[m],EJ[m]; d=Y[b]-Y[a]; L=np.maximum(1e-7,np.linalg.norm(d,axis=1)); e=L-EL[m]; s=np.where(e<0,EN[m],EG[m]); W=IM[a]+IM[b]; c=(e*s/np.maximum(W,1e-9)/L)[:,None]*d*(W>0)[:,None]; Y[a]+=c*IM[a][:,None]; Y[b]-=c*IM[b][:,None]
            Y,_=day(Y,o0,o1,u)
        s0,s1=o0['SP'],o1['SP']; Y=ben(Y,(s0[0]*(1-u)+s1[0]*u,s1[1],s1[2]),.004)
        V_=(Y-X)/h; san=Y[:,2]<DAY+.012; V_[san]*=np.array([.90,.90,1.]); X=Y
    return X,V_
# ---- diem -> huong xuong
KE={}
for a,b in DOI:
    for k in range(min(len(a),len(b))): KE.setdefault(a[k],[None,None])[1]=b[k]; KE.setdefault(b[k],[None,None])[0]=a[k]
def khung_(d,t): d=d/np.linalg.norm(d); t=t-d*(t@d); n=np.linalg.norm(t); t=t/n if n>1e-4 else None; return None if t is None else np.stack([d,t,np.cross(d,t)],1)
def tiep(P,i,j): 
    q=[]
    for k in(i,j): a,b=KE.get(k,(None,None)); q.append((P[b] if b is not None else P[k])-(P[a] if a is not None else P[k]))
    return q[0]+q[1]
def xuong(X,o,PHI,D=None):                                                  # -> quaternion cuc bo tung xuong
    R={}
    for c in CHU:
        Mc=o['M'][c['cha']][:3,:3]; Rc=np.array(RB[c['cha']].matrix_local)[:3,:3]; Dg=Mc@Rc.T
        for k,b in enumerate(c['b']):
            i,j=c['i'][k],c['i'][k+1]; d0,d1=P0[j]-P0[i],X[j]-X[i]; q=Q([1,0,0],0) if False else V((Dg@d0).tolist()).rotation_difference(V(d1.tolist())); Dn=np.array(q.to_matrix())@Dg
            if i in KE:
                t1=tiep(X,i,j); wf=max(0,min(1,(.16-.5*(X[i][2]+X[j][2]))/.10)); t1=t1*np.array([1,1,1-wf]); f0=khung_(d0,tiep(P0,i,j)); f1=khung_(d1,t1); u=d1/max(1e-9,np.linalg.norm(d1)); dich=0.
                if f0 is not None and f1 is not None: x=Dn@f0[:,1]; y=f1[:,1]; dich=math.degrees(math.atan2(u@np.cross(x,y),x@y)); 
                cu=PHI.get(b,0.); dich=max(-95,min(95,dich)) if abs(dich)<150 else cu; cu+=max(-14,min(14,(dich-cu)*.40)); PHI[b]=cu; Dn=np.array(Mx.Rotation(math.radians(cu),3,V(u.tolist())))@Dn
            Lc=Mx((Rc.T@np.array(RB[b].matrix_local)[:3,:3]).tolist()); R[b]=(Lc.inverted()@Mx((Mc.T@(Dn@np.array(RB[b].matrix_local)[:3,:3])).tolist())).to_quaternion(); Mc=Dn@np.array(RB[b].matrix_local)[:3,:3]; Rc=np.array(RB[b].matrix_local)[:3,:3]; Dg=Dn
            if D is not None: m_=np.eye(4); m_[:3,:3]=Dn; m_[:3,3]=X[i]-Dn@P0[i]; D[b]=m_
    return R
def theo(G,oG,o): m=o['pv']@np.linalg.inv(oG['pv']); return G@m[:3,:3].T+m[:3,3]
def day_xuong(S,O,P):                                          # ca doan -> xuong, lam muot nhe theo thoi gian
    P=dict(P); L=[]
    for (x,_),o in zip(S,O): L.append(xuong(x,o,P)); LUU.append(dict(P))
    for _ in range(QM):
        R=[dict(q) for q in L]
        for i in range(1,len(L)-1):
            for b in L[i]: a,m,c=L[i-1][b],L[i][b],L[i+1][b]; a=a if a.dot(m)>0 else -a; c=c if c.dot(m)>0 else -c; R[i][b]=(a*.25+m*.5+c*.25).normalized()
        L=R
    return L
LUU=[]
# ---- dang dan "dai lua": huong moi doan = huong than + trong luc - van toc goc, lay TRE dan theo khoang cach toi goc -> cong luon, dong deu ca tam
KDAN=.45; KAP=.4; TRE=2.2; NHA=.55; NHE=.55; LUON=.2; VAO=6.; NHIP=1.5; XOAY=5.; XV=1; exec(os.environ.get('TSV4',''))
def dan(O):
    m=len(O); t=np.arange(m); r=12; w=np.exp(-.5*(np.arange(-r,r+1)/2.6)**2); w/=w.sum(); f=lambda a:np.apply_along_axis(lambda q:np.convolve(np.pad(q,r,'edge'),w,'valid'),0,a)
    goc=np.array([gan_t(o) for o in O]); G=goc.copy(); cl=[c for c in CHU if c['l']!='xich']
    RT={c['cha']:np.array([(o['M'][c['cha']]@R0i[c['cha']])[:3,:3] for o in O]) for c in cl}
    pv=np.array([o['pv'][:3,3] for o in O]); vp=f(np.gradient(pv,axis=0)*60)
    for q,c in enumerate(cl):
        vr=.5*vp+.5*f(np.gradient(goc[:,c['i'][0]],axis=0)*60); sp=np.linalg.norm(vr,axis=1); X=goc[:,c['i'][0]].copy(); nk=len(c['i'])-1; tam_=np.mean([PT[z['i'][0]] for z in cl if z['l']==c['l']],0)
        for k,(i,j) in enumerate(zip(c['i'][:-1],c['i'][1:])):
            u=(k+1)/nk; tt=np.clip(t-TRE*k,0,m-1); a0=tt.astype(int); a1=np.minimum(a0+1,m-1); fr=(tt-a0)[:,None]; lay=lambda A:A[a0]*(1-fr)+A[a1]*fr
            e=PT[j]-PT[i]; L=np.linalg.norm(e); E_=lay((RT[c['cha']]@(e/L))); v=lay(vr); s_=np.minimum(lay(sp[:,None]),5.)
            ng=PT[c['i'][0]]-A_(RB['pelvis'].head_local); ng[2]=0; ng/=max(1e-6,np.linalg.norm(ng)); N_=lay(RT[c['cha']]@ng)
            Bx=RT['pelvis'][np.round(tt).astype(int)]; xuo=-Bx[:,:,2]; sau_=Bx[:,:,1]; dg=np.clip((Bx[:,2,2]-.15)/.6,0,1)[:,None]          # truc 'xuong chan', truc 'sau lung', do dung thang
            d=E_*(1-NHA*u*dg)+np.array([0,0,-1.])*NHE*u*dg-v*KAP*(.35+.65*u)+N_*(LUON*u*s_*np.sin(2*np.pi*NHIP*t/60*1.6-1.0*k+.35*q)[:,None])
            d/=np.maximum(1e-6,np.linalg.norm(d,axis=1))[:,None]; q_=(d*xuo).sum(1)[:,None]; d=d+xuo*np.maximum(0,(.45*(1-dg)-.30*dg)-q_)      # khong phu len than/dau
            if c['b'][0] not in('skirt_fl_01','skirt_fr_01'): q_=(d*sau_).sum(1)[:,None]; d=d+sau_*np.maximum(0,.22*u-q_)                      # luon o phia sau lung
            d=f(d); d/=np.maximum(1e-6,np.linalg.norm(d,axis=1))[:,None]; X=X+d*L; X[:,2]=np.maximum(X[:,2],DAY); G[:,j]=X
    global TOC,NOI; NOI=np.ones(m); TOC=f(np.linalg.norm(vp,axis=1)[:,None])[:,0]
    # than xoay nhanh: noi luc dan, de vai tu do vong quanh nguoi thay vi bi keo xuyen qua chan
    if XOAY>0:
        B_=np.array([o['M']['pelvis'] for o in O])[:,:3,:3]; W_=np.einsum('nij,nkj->nik',B_[1:],B_[:-1]); w_=.5*np.stack([W_[:,2,1]-W_[:,1,2],W_[:,0,2]-W_[:,2,0],W_[:,1,0]-W_[:,0,1]],1); om=np.linalg.norm(w_,axis=1)*60; om=f(np.append(om,om[-1:])[:,None])[:,0]; print('XOAY dinh',[(int(i),round(float(om[i]),1)) for i in np.argsort(-om)[:4]]); dg_=f(np.clip((B_[:,2,2]-.1)/.3,0,1)[:,None])[:,0]; NOI=1/(1+dg_*(om/XOAY)**2)      # luc lon nguoc thi khong noi
    return G
MD=np.array([0.,.5,.8,1.,1.,1.,1.,1.])[np.minimum(MUC,7)]
for c in CHU:
    if c['b'][0] in('skirt_fl_01','skirt_fr_01'): MD[c['i']]*=.4
KH=np.zeros(len(MD))
for c in CHU:
    if XV or c['b'][0].startswith('cape'): KH[c['i']]=1
def chay(O,X,V_,G=None,oG=None,n=18):
    S=[(X,V_)]; D=dan(O)
    for i,(a,b) in enumerate(zip(O[:-1],O[1:])):
        k=max(0,1-(len(O)-2-i)/n) if G is not None else 0; g_=D[i+1]; kd=KDAN*min(1,(i+1)/VAO)*(.06+.94*min(1,TOC[i+1]/1.8)**1.5)*(1-KH*(1-NOI[i+1]))
        if k>0: q=k*k*(3-2*k); g_=g_*(1-q)+theo(G,oG,b)*q
        kk=np.where(LOP==2,.55*k*k,np.maximum(kd*MD,.55*k*k)); g_=np.where((LOP==2)[:,None],theo(G,oG,b) if k>0 else X,g_); X,V_=buoc(X,V_,a,b,g_,kk); S.append((X,V_))
    return S
def tron(L,dich,n,dau=False):                                    # hoa dan ve dang dich o cuoi (hay tu dich o dau)
    m=len(L)
    for i in range(m):
        k=(m-1-i) if not dau else i
        if k<n:
            u=1-k/n; u=u*u*(3-2*u)
            for b in L[i]: a,c=L[i][b],dich[b]; L[i][b]=a.slerp(c if a.dot(c)>0 else -c,u)
def san_cuoi(L,O):                                               # sau khi hoa dan: khong xuong vai nao duoc chui san
    for q,o in zip(L,O):
        for c in CHU:
            if c['l']=='xich': continue
            cha=RB[c['cha']].matrix_local; M=Mx(o['M'][c['cha']].tolist())
            for k,b in enumerate(c['b']):
                ml=RB[b].matrix_local; T=M@(cha.inverted()@ml)@q[b].to_matrix().to_4x4(); h=T.translation; tl=T@(ml.inverted()@V(P0[c['i'][k+1]].tolist())); d=tl-h; lo=DAY-.012-tl.z
                if lo>0:
                    n=d.copy(); n.z=max(-.98*d.length,min(.98*d.length,d.z+lo)); r=math.sqrt(max(1e-9,d.length**2-n.z**2)); xy=V((d.x,d.y,0)); xy=xy.normalized() if xy.length>1e-4 else V((1,0,0)); n=V((xy.x*r,xy.y*r,n.z)); g=d.rotation_difference(n).to_matrix(); T=Mx.Translation(h)@(g@T.to_3x3()).to_4x4(); q[b]=((M@(cha.inverted()@ml)).to_3x3().inverted()@T.to_3x3()).to_quaternion()
                M=T; cha=ml
GAI=40; exec(os.environ.get('TSV5',''))
def bo_gai(L,vong=12,ng=5.):                                    # bo cu hat 1-2 khung: goc lech so voi trung binh hai khung ben qua ng do thi keo ve
    ds=[b for c in CHU if c['l']!='xich' for b in c['b']]
    for _ in range(vong):
        R=[dict(q) for q in L]
        for i in range(1,len(L)-1):
            for b in ds:
                a,m,c=L[i-1][b],L[i][b],L[i+1][b]; a=a if a.dot(m)>0 else -a; c=c if c.dot(m)>0 else -c; t=((a+c)*.5).normalized(); g=math.degrees(2*math.acos(min(1,abs(t.dot(m)))))
                if g>ng: R[i][b]=m.slerp(t,min(.6,(g-ng)/g))
        for i in range(1,len(L)-1): L[i]=R[i]
def ghi(n,L):
    a=bpy.data.actions[n]; arm.animation_data.action=a; arm.animation_data.action_slot=a.slots[0]
    fc={}
    for x in a.layers[0].strips[0].channelbag(a.slots[0]).fcurves: fc[(x.data_path,x.array_index)]=x
    cb=a.layers[0].strips[0].channelbag(a.slots[0])
    for b in L[0]:
        PB[b].rotation_mode='QUATERNION'; y=[]; cu=None
        for q in L: r=q[b]; r=-r if cu is not None and r.dot(cu)<0 else r; cu=r[b] if False else r; y.append(list(r))
        y=np.array(y); dp='pose.bones["%s"].rotation_quaternion'%b
        for k in range(4):
            f=fc.get((dp,k)) or cb.fcurves.new(dp,index=k); 
            if len(f.keyframe_points)!=len(L): f.keyframe_points.clear(); f.keyframe_points.add(len(L))
            co=np.empty(len(L)*2); co[0::2]=np.arange(len(L)); co[1::2]=y[:,k]; f.keyframe_points.foreach_set('co',co); f.update()
O={n:doc(n) for n in('Chuoi','Ve1','Ve2','Ve3','Vao4')}; [luong_gio(q) for q in O.values()]; print('CK doc %.1f s, %d diem %d canh %d nhom %d mau'%(time.time()-T_0,N,len(E),len(MAU),len(SA)))
o=O['Chuoi'][0]; X=gan(o); V_=np.zeros_like(X)
_g=(GR_,CAN,GDANG,HTREN); GR_,CAN,GDANG,HTREN=7.,(3.,3.,12.),.02,(.10,.04,0.)
for k in range(150): X,V_=buoc(X,V_*.93,o,o)
GR_,CAN,GDANG,HTREN=_g
V_*=0; PH0={}
XN=X.copy()
for k in range(30):                                              # dang thu: day nhe tung chut, luon keo ve dang vai ru -> khong phong
    x,s_=day_vai(X,o,dict(PH0),.25); x=x+(tam(x,gan_t(o),.2,1)-x)*.5; X=dai(x+(XN-x)*.10*IM[:,None]); xuong(X,o,PH0)
print('CK dang thu con an',s_)
X0=X; PH0={}
for k in range(40): NGHI=xuong(X,o,PH0)
S=chay(O['Chuoi'],X,V_,X0,o,24); ST=S; S=thu_gian(S,O['Chuoi'],VONG,MUOT,theo(X0,o,O['Chuoi'][-1])); LC=day_xuong(S,O['Chuoi'],PH0); PH=list(LUU); print('CK Chuoi %.1f s'%(time.time()-T_0))
lech=lambda a,b:a@np.linalg.inv(b)
def tu(n,i0):                                                    # bat dau tu trang thai cua chuoi tai khung i0
    m=lech(O[n][0]['pv'],O['Chuoi'][i0]['pv']); x=S[i0][0]; v=ST[i0][1]; return x@m[:3,:3].T+m[:3,3],v@m[:3,:3].T
KQ={'Chuoi':LC}
for n,t in(('Ve1',104),('Ve2',119),('Ve3',142)): i=(t-78)*2; x,v=tu(n,i); s=thu_gian(chay(O[n],x,v,X0,o,20),O[n],VONG,MUOT,theo(X0,o,O[n][-1])); KQ[n]=day_xuong(s,O[n],PH[i]); KQ[n][0]=LC[i]; tron(KQ[n],NGHI,7)
m=lech(O['Vao4'][0]['pv'],O['Chuoi'][0]['pv']); s=thu_gian(chay(O['Vao4'],X0@m[:3,:3].T+m[:3,3],V_,S[128][0],O['Chuoi'][128],12),O['Vao4'],VONG,MUOT,theo(S[128][0],O['Chuoi'][128],O['Vao4'][-1])); KQ['Vao4']=day_xuong(s,O['Vao4'],PH0); KQ['Vao4'][0]=NGHI; tron(KQ['Vao4'],LC[128],7)
tron(LC,NGHI,8)
for n in('Chuoi','Ve1','Ve2','Ve3','Vao4'): san_cuoi([dict(q) for q in KQ[n][:0]]+KQ[n],O[n])
for k in range(3): KQ['Ve%d'%(k+1)][0]=LC[(104,119,142)[k]*2-156]
KQ['Vao4'][-1]=LC[128]; KQ['Vao4'][0]=LC[0]
for k in('Ve1','Ve2','Ve3'): KQ[k][-1]=LC[0]
LC[-1]=LC[0]
for n in('Chuoi','Ve1','Ve2','Ve3','Vao4'):
    q0,q1=KQ[n][0],KQ[n][-1]; bo_gai(KQ[n],GAI,3.5); san_cuoi(KQ[n],O[n]); bo_gai(KQ[n],10,3.5); KQ[n][0],KQ[n][-1]=q0,q1
for k in range(3): KQ['Ve%d'%(k+1)][0]=LC[(104,119,142)[k]*2-156]
KQ['Vao4'][-1]=LC[128]
for n,(a,b) in dict(Danh1=(78,104),Danh2=(104,119),Danh3=(119,142),Danh4=(142,183),Thu=(183,210)).items(): KQ[n]=LC[(a-78)*2:(b-78)*2+1]
for n,L in KQ.items(): ghi(n,L)
np.savez(DVK+'/anims/giao/tmp/h7/vai_%s.npz'%os.path.basename(RA)[:-6],X=np.array([x for x,_ in S]))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(RA),check_existing=False); print('CK xong %.1f s'%(time.time()-T_0))
