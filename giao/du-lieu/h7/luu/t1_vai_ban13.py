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
GR_=9.8; CAN=(3.5,4.5,12.); GDANG=.03; XICH=.15; SB=12; LAP=4; DAY=.04; HTREN=(.14,.05,0.); NEN=(.025,.035,-.02)
exec(os.environ.get('TSV',''))
def doc(n):
    a=bpy.data.actions[n]; arm.animation_data_create(); arm.animation_data.action=a; arm.animation_data.action_slot=a.slots[0]; f1=int(a.frame_range[1]); O=[]
    for f in range(f1+1):
        sc.frame_set(f); O.append(dict(M={c['cha']:np.array(PB[c['cha']].matrix) for c in CHU},J={b:A_(PB[b].head) for q in VC for b in q[:2]},pv=np.array(PB['pelvis'].matrix)))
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
def buoc(X,V_,o0,o1,G=None,kG=0.):
    h=1/60/SB; g0,g1=gan(o0),gan(o1); ghim=IM==0
    for k in range(SB):
        u=(k+1)/SB; T=g0*(1-u)+g1*u; V_=V_*np.exp(-np.array(CAN)[LOP]*h)[:,None]; V_[:,2]-=GR_*h; sp=np.linalg.norm(V_,axis=1,keepdims=True); V_*=np.minimum(1,14/np.maximum(sp,1e-6)); Y=X+V_*h; Y[ghim]=T[ghim]
        hd=np.array(HTREN)[LOP]*np.array([1,1,.35,.10,0,0,0,0])[np.minimum(MUC,7)]; dz=max(0,min(1,((o1['pv']@PVi)[2,2]-.85)/.13)); hd=np.where(LOP==2,XICH,np.maximum(hd,GDANG*dz)); Y+=(T-Y)*(hd*IM)[:,None]
        if G is not None and kG>0: Y+=(G-Y)*(1-(1-kG)**(1/SB))*IM[:,None]
        for q in range(LAP):
            for m in MAU:
                a,b=EI[m],EJ[m]; d=Y[b]-Y[a]; L=np.maximum(1e-7,np.linalg.norm(d,axis=1)); e=L-EL[m]; s=np.where(e<0,EN[m],EG[m]); W=IM[a]+IM[b]; c=(e*s/np.maximum(W,1e-9)/L)[:,None]*d*(W>0)[:,None]; Y[a]+=c*IM[a][:,None]; Y[b]-=c*IM[b][:,None]
            Y,_=day(Y,o0,o1,u)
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
def xuong(X,o,PHI):                                                  # -> quaternion cuc bo tung xuong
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
    return R
def theo(G,oG,o): m=o['pv']@np.linalg.inv(oG['pv']); return G@m[:3,:3].T+m[:3,3]
def day_xuong(S,O,P):                                          # ca doan -> xuong, lam muot nhe theo thoi gian
    P=dict(P); L=[]
    for (x,_),o in zip(S,O): L.append(xuong(x,o,P)); LUU.append(dict(P))
    R=[dict(q) for q in L]
    for i in range(1,len(L)-1):
        for b in L[i]: a,m,c=L[i-1][b],L[i][b],L[i+1][b]; a=a if a.dot(m)>0 else -a; c=c if c.dot(m)>0 else -c; R[i][b]=(a*.25+m*.5+c*.25).normalized()
    return R
LUU=[]
def chay(O,X,V_,G=None,oG=None,n=18):
    S=[(X,V_)]
    for i,(a,b) in enumerate(zip(O[:-1],O[1:])):
        k=max(0,1-(len(O)-2-i)/n) if G is not None else 0; X,V_=buoc(X,V_,a,b,theo(G,oG,b) if k>0 else None,.55*k*k); S.append((X,V_))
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
O={n:doc(n) for n in('Chuoi','Ve1','Ve2','Ve3','Vao4')}; print('CK doc %.1f s, %d diem %d canh %d nhom %d mau'%(time.time()-T_0,N,len(E),len(MAU),len(SA)))
o=O['Chuoi'][0]; X=gan(o); V_=np.zeros_like(X)
for k in range(150): X,V_=buoc(X,V_*.93,o,o)
V_*=0; X0=X; PH0={}
for k in range(40): NGHI=xuong(X,o,PH0)
S=chay(O['Chuoi'],X,V_,X0,o,24); LC=day_xuong(S,O['Chuoi'],PH0); PH=list(LUU); print('CK Chuoi %.1f s'%(time.time()-T_0))
lech=lambda a,b:a@np.linalg.inv(b)
def tu(n,i0):                                                    # bat dau tu trang thai cua chuoi tai khung i0
    m=lech(O[n][0]['pv'],O['Chuoi'][i0]['pv']); x,v=S[i0]; return x@m[:3,:3].T+m[:3,3],v@m[:3,:3].T
KQ={'Chuoi':LC}
for n,t in(('Ve1',104),('Ve2',119),('Ve3',142)): i=(t-78)*2; x,v=tu(n,i); s=chay(O[n],x,v,X0,o,20); KQ[n]=day_xuong(s,O[n],PH[i]); KQ[n][0]=LC[i]; tron(KQ[n],NGHI,7)
m=lech(O['Vao4'][0]['pv'],O['Chuoi'][0]['pv']); s=chay(O['Vao4'],X0@m[:3,:3].T+m[:3,3],V_,S[128][0],O['Chuoi'][128],12); KQ['Vao4']=day_xuong(s,O['Vao4'],PH0); KQ['Vao4'][0]=NGHI; tron(KQ['Vao4'],LC[128],5)
tron(LC,NGHI,8)
for n in('Chuoi','Ve1','Ve2','Ve3','Vao4'): san_cuoi([dict(q) for q in KQ[n][:0]]+KQ[n],O[n])
for k in range(3): KQ['Ve%d'%(k+1)][0]=LC[(104,119,142)[k]*2-156]
KQ['Vao4'][-1]=LC[128]; KQ['Vao4'][0]=LC[0]
for k in('Ve1','Ve2','Ve3'): KQ[k][-1]=LC[0]
LC[-1]=LC[0]
for n,(a,b) in dict(Danh1=(78,104),Danh2=(104,119),Danh3=(119,142),Danh4=(142,183),Thu=(183,210)).items(): KQ[n]=LC[(a-78)*2:(b-78)*2+1]
for n,L in KQ.items(): ghi(n,L)
np.savez(DVK+'/anims/giao/tmp/h7/vai_%s.npz'%os.path.basename(RA)[:-6],X=np.array([x for x,_ in S]))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(RA),check_existing=False); print('CK xong %.1f s'%(time.time()-T_0))
