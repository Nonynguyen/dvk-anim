"""Di + chay cam giao len nhan vat. blender -b Knight_Rig.blend -P l2_dung.py. Huong di = -Y. Ban chan tru khoa cung theo dat.
Action: DiChay_xem (thu the > di > chay > dung), Di_lap va Chay_lap (tai cho, lap kin). Doc Knight_Rig cua du an kiem, KHONG ghi vao do."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, bmesh, math, json, numpy as np, time
from mathutils import Matrix as Mx, Vector as V, Quaternion as Q
R=DVK+"/"; KN_=DVK+"/models/nhan-vat/blender/"; rad=math.radians; clk=time.time()
arm=bpy.data.objects['Armature']; sk=bpy.data.objects['SK_NuHiepSi']
for ob in list(bpy.data.objects):
    if ob not in (arm,sk): bpy.data.objects.remove(ob)
B=arm.data.bones; REST={b.name:b.matrix_local.copy() for b in B}; ORD=[]
def di(b): ORD.append(b.name); [di(c) for c in b.children]
[di(b) for b in B if not b.parent]
rel={n:(REST[B[n].parent.name].inverted()@REST[n] if B[n].parent else REST[n]) for n in ORD}
hd=lambda n:REST[n].translation; tl=lambda n:V(B[n].tail_local); Rz=lambda a:Mx.Rotation(rad(a),3,'Z'); sm=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)))
l1,l2=(hd('calf_l')-hd('thigh_l')).length,(hd('foot_l')-hd('calf_l')).length; la,lb=(hd('lowerarm_l')-hd('upperarm_l')).length,(hd('hand_l')-hd('lowerarm_l')).length; GD=.125; LL=l1+l2
dr=lambda f,r,u:V((-r,-f,u))                                    # he nguoi: truoc, phai, len
GR={'r':hd('Sword_R')-hd('hand_r')}; ZB,ZT=-1.8485,1.0016; TG=-.70
Tb=np.load(R+'anims/giao/tmp/dichay/bang.npz'); L=lambda q,p:float(np.interp((p%1)*128,np.arange(129),np.r_[Tb[q],Tb[q][:1]]))
# ---------- dat chan
CK_={'di':dict(p=1.0667,r=(.02,.60),l=(.52,1.10)),'chay':dict(p=.7667,r=(.17,.41),l=(.67,.91))}
def goc_ban(g,u):                                                # goc ban chan luc tru: u 0..1; + ngua mui, - nhac got
    if g=='di': return 16*(1-sm(u/.14)) - 46*sm((u-.56)/.44)
    return 6*(1-sm(u/.15)) - 48*sm((u-.45)/.55)
def got(a):                                                      # co chan so voi moc dat, theo goc ban chan
    a=rad(a)
    if a>=0: return (-.06+.06*math.cos(a)-.125*math.sin(a), .06*math.sin(a)+.125*math.cos(a))
    a=-a; return (.08-.08*math.cos(a)+.105*math.sin(a), .02+.08*math.sin(a)+.105*math.cos(a))
def fkc(g,s,p): a,b=L(f'{g}_dui_{s}',p),L(f'{g}_ong_{s}',p); return l1*math.sin(a)+l2*math.sin(b), -(l1*math.cos(a)+l2*math.cos(b))
NG={}
for g in CK_:
    c=CK_[g]; v=[]
    for s in 'rl':
        a,b=c[s]; u0,u1=(.15,.75) if g=='di' else (.1,.85); x0=fkc(g,s,a+(b-a)*u0)[0]-got(goc_ban(g,u0))[0]; x1=fkc(g,s,a+(b-a)*u1)[0]-got(goc_ban(g,u1))[0]; v.append((x0-x1)/((b-a)*(u1-u0)*c['p']))
    print('CK V do tu goc chan',g,round(float(np.mean(v)),2)); c['V']={'di':1.24,'chay':4.5}[g]; c['x']={}
    for s in 'rl': a,b=c[s]; us=np.linspace(.1,.85,12); c['x'][s]=float(np.mean([fkc(g,s,a+(b-a)*u)[0]-got(goc_ban(g,u))[0]+c['V']*(u-.5)*(b-a)*c['p'] for u in us]))
    m=(c['x']['r']+c['x']['l'])/2; c['x']={s:(c['x'][s]-m)*.25+{'di':-.085,'chay':-.035}[g] for s in 'rl'}      # hai chan can nhau; tam lay lai cho hong khong bi keo thap
    print('CK',g,'V m/s %.2f'%c['V'],[round(x,2) for x in v],'buoc m %.2f'%(c['V']*c['p']/2),'tam chan tru',{s:round(x,2) for s,x in c['x'].items()})
hz={}                                                            # cao hong: goi chan tru gan duoi nhu mau (di ~10-20 do, chay ~25-40), nhun 2 nhip moi vong
def GOI(g,u): return (7+9*math.sin(math.pi*min(1,u/.45))+9*sm((u-.62)/.38)) if g=='di' else (22+16*math.sin(math.pi*min(1,u/.9)))
for g,bien,pd in (('di',.017,.31),('chay',.042,.29)):
    c=CK_[g]; ph_=np.arange(128)/128; b=-bien*np.cos(4*np.pi*(ph_-pd))*(-1 if g=='di' else 1); tr_=[]
    for s in 'rl':
        a,e=c[s]
        for u in np.linspace(0,1,40):
            p=a+(e-a)*u; f,h=got(goc_ban(g,u)); x=c['x'][s]-c['V']*(u-.5)*(e-a)*c['p']+f; k_=math.pi-rad(GOI(g,u)); L2=l1*l1+l2*l2-2*l1*l2*math.cos(k_); tr_.append((math.sqrt(max(.05,L2-x*x))+h-np.interp((p%1)*128,range(129),np.r_[b,b[:1]]),u,s))
    q=np.array([t[0] for t in tr_]); mn=float(np.percentile(q,4)) if g=='di' else float(np.percentile(q,20))-.016; hz[g]=b+mn; print('CK hong',g,'cao khop hong %.3f..%.3f'%(hz[g].min(),hz[g].max()),'tran thap nhat',[(round(t[0],3),round(t[1],2),t[2]) for t in sorted(tr_)[:3]])
DAY_X={'di':.094,'chay':.055}
# ---------- thu the: chep tu combo khung 0 (xoay ve huong di: than mo 50 do sang phai)
G50=Rz(-50); gt=lambda *v:G50@V(v)
THU=dict(hz=.816,yh=-50.,yc=-50.,ng=gt(.084,.01,.62).normalized(),r=gt(-.426,.202,0),l=gt(.489,.175,0),fr=-64.,fl=-36.,ur=gt(-.146,.203,-.132).normalized(),vr=gt(-.119,-.031,-.254).normalized(),ul=gt(.119,-.064,-.249).normalized(),vl=gt(.103,-.117,-.235).normalized(),z=gt(-.784,-.334,-.523).normalized())
# ---------- kich ban: danh sach khung (t, wg, ww, wr, pha, y goc)
FPS=60; dt=1/FPS
def kich_ban():
    Vd,Vc=CK_['di']['V'],CK_['chay']['V']; F=[]; ST={'r':[],'l':[]}; y=0.; t=0.
    T_dung=.5; P0=.63                                            # chan phai (chan sau) nhac truoc
    p=P0; w=0.; rn=0.; seq=[]
    for i in range(int(T_dung/dt)): F.append([1,0,0,p,y,0.])
    n1=0
    pend_run=P0+3.0+.0; end_run=None; stop=None
    while True:
        w=min(1,w+dt/.75)
        if p>=pend_run: rn=min(1,rn+dt/.45)
        r_=sm(rn); per=CK_['di']['p']*(1-r_)+CK_['chay']['p']*r_; p+=dt/per; v=(Vd*(1-r_)+Vc*r_)*sm(w); y+=v*dt; ws=sm(w); F.append([1-ws,ws*(1-r_),ws*r_,p,y,v])
        if rn>=1 and end_run is None: end_run=math.ceil(p)+5+.2   # dung khi chan phai vua nhac... chan trai cham la moc ham
        if end_run and p>=end_run: break
    return F
def mix3(w,a,b,c): return a*w[0]+b*w[1]+c*w[2]
def bang(p,w):                                                   # tu the tai pha p voi trong so (thu, di, chay)
    o={}; X=lambda q,k:w[0]*k+w[1]*L('di_'+q,p)+w[2]*L('chay_'+q,p)
    hzz=lambda g:float(np.interp((p%1)*128,range(129),np.r_[hz[g],hz[g][:1]])); o['hz']=mix3(w,THU['hz'],hzz('di'),hzz('chay'))
    vai=[THU['yc'],-22+(L('di_vai',p)+22)*.9,-9+(L('chay_vai',p)+6.8)*.62]; hong=[THU['yh'],-7+7*math.cos(2*math.pi*(p-.02)),0+10*math.cos(2*math.pi*(p-.06))]; o['yc']=mix3(w,*vai); o['yh']=mix3(w,*hong)
    s_=[THU['ng']]+[dr(math.sin(a),0,math.cos(a)) for a in (L('di_nghieng',p)+rad(2),L('chay_nghieng',p)*.86)]; o['ng']=mix3(w,*s_).normalized()
    b=[.30+.35*(-L('di_bap_r',p)-.59),.78+.4*(-L('chay_bap_r',p)-1.28)]; u=[THU['ur'],dr(-b[0]-.30,.30,-.84).normalized(),dr(-b[1]-.12,.50,-.52).normalized()]; k=[THU['vr'],dr(-.06-.6*(-L('di_cang_r',p)-.44),.36,-.92).normalized(),dr(-.60,.42,-.66).normalized()]; o['ur']=mix3(w,*u).normalized(); o['vr']=mix3(w,*k).normalized()
    q=[THU['ul']]; e=[THU['vl']]
    for g,mo,k1,k2 in (('di',.25,1.,.8),('chay',.40,.9,.62)):
        a,c=L(g+'_bap_l',p)*k1,L(g+'_cang_l',p); c=a+max(rad(14 if g=='di' else 48),min(rad(105),(c-a)*k2+rad(6 if g=='di' else 28))); q.append(dr(math.sin(a),-mo,-math.cos(a)).normalized()); e.append(dr(math.sin(c),-(.15 if g=='di' else .42-.62*sm((c+.2)/1.5)),-math.cos(c)).normalized())
    o['ul']=mix3(w,*q).normalized(); o['vl']=mix3(w,*e).normalized()
    o['z']=mix3(w,V((THU['z'].x,THU['z'].y,0)).normalized(),dr(-.05,1,0).normalized(),dr(-.225,.97,0).normalized()).normalized(); o['mz']=mix3(w,.075,.10,.30+.10*math.cos(2*math.pi*2*(p-.0)))
    o['ngh']=mix3(w,0,4.5*math.cos(2*math.pi*(p-.27)),5.5*math.cos(2*math.pi*(p-.28))); o['dua']=mix3(w,0,.022*math.cos(2*math.pi*(p-.31)),.014*math.cos(2*math.pi*(p-.28)))
    o['mat']=mix3(w,-22,-5,0); return o
def cat_chan(F):                                                 # khoang tru cua tung chan + vi tri dat ban chan trong the gioi
    n=len(F); out={}
    for s in 'rl':
        tr=[]
        for i,(wg,ww,wr,p,y,v) in enumerate(F):
            k=wr/max(1e-6,ww+wr); a=CK_['di'][s][0]*(1-k)+CK_['chay'][s][0]*k; b=CK_['di'][s][1]*(1-k)+CK_['chay'][s][1]*k; q=(p-a)%1; tr.append((q<b-a,q/(b-a),k))
        out[s]=tr
    return out
def dung(F,ten,lap=False,ket=False):
    n=len(F); tr=cat_chan(F); ke={}; P={}
    for s in 'rl':
        b=[x[0] for x in tr[s]]
        if not lap:
            i=0
            for i in range(n):                                   # dung yen dau: ca hai chan tru toi lan nhac dau
                if F[i][5]>0 : break
            j=i
            if s=='r': b[:j]=[True]*j; b[j]=False
            else:
                while not b[j]: j+=1
                b[:j]=[True]*j
        iv=[]; j=0
        while j<n:
            if b[j]:
                e=j
                while e+1<n and b[e+1]: e+=1
                iv.append([j,e]); j=e+1
            else: j+=1
        ke[s]=iv; P[s]=[]
        for a,e in iv:
            m=[i for i in range(a,e+1)]; q=np.array([tr[s][i][1] for i in m]); wg=F[a][0]
            if a==0 and not lap: P[s].append(V((THU[s].x,THU[s].y-F[0][4],0))); continue
            # du doan: goc + tam chan tru tai giua luc tru; khung bi cat (dau/cuoi vong lap) thi suy theo van toc
            i=m[int(np.argmin(abs(q-.5)))]; g=tr[s][i][2]; c0,c1=CK_['di'],CK_['chay']; x=(c0['x'][s]*(1-g)+c1['x'][s]*g); vv=c0['V']*(1-g)+c1['V']*g; per=(c0[s][1]-c0[s][0])*c0['p']*(1-g)+(c1[s][1]-c1[s][0])*c1['p']*g; lat=(DAY_X['di']*(1-g)+DAY_X['chay']*g)*(1 if s=='r' else -1)
            f=F[i][4]+x+ (tr[s][i][1]-.5)*-0 - vv*(tr[s][i][1]-.5)*per*0
            if abs(tr[s][i][1]-.5)>.02: f=F[i][4]+x-vv*(tr[s][i][1]-.5)*per
            P[s].append(dr(f,lat,0))
    if ket:                                                      # ham: chan phai dat lan cuoi, chan trai vuon dai toi, hong ve giua
        pass
    A={}; GC={}; YF={}
    for s in 'rl':
        A[s]=[None]*n; GC[s]=[0.]*n; YF[s]=[0.]*n; to=lambda g:(7 if s=='r' else -7)*-1
        yw=lambda i:F[i][0]*THU['f'+s]+(1-F[i][0])*(-6 if s=='r' else 6)
        for (a,e),p in zip(ke[s],P[s]):
            ya=yw(a if a else 0)
            for i in range(a,e+1):
                u=tr[s][i][1]; g=tr[s][i][2]; bn=(1-g)*goc_ban('di',u)+g*goc_ban('chay',u)
                if a==0 and not lap: d=e-i; bn=-38*sm(1-d/14.) if d<14 else 0
                if ket and e==n-1: bn=6*(1-sm((i-a)/6.))
                f,h=got(bn); r_=Rz(ya)@V((0,-f,0)) ; A[s][i]=V((p.x+r_.x,p.y+r_.y,h)); GC[s][i]=bn; YF[s][i]=ya
        iv=ke[s]; kh=[(iv[j][1],iv[j+1][0]) for j in range(len(iv)-1)]
        def hong_(i):
            wg,ww,wr,p,y,v=F[i]; q=lambda g:float(np.interp((p%1)*128,range(129),np.r_[hz[g],hz[g][:1]])); return y,wg*THU['hz']+ww*q('di')+wr*q('chay')
        def nguoc(i,P):                                          # vi tri co chan -> (goc dui, goc ong), mat phang doc
            y,z=hong_(i); f,h=-P.y-y,P.z-z; d=min(math.hypot(f,h),2*0+math.sqrt(l1*l1+l2*l2-2*l1*l2*math.cos(math.pi-rad(6)))); gk=math.pi-math.acos(max(-1,min(1,(l1*l1+l2*l2-d*d)/(2*l1*l2)))); al=math.asin(max(-1,min(1,l2*math.sin(gk)/d))); t=math.atan2(f,-h)+al; return np.array([t,t-gk])
        def xuoi(i,a): y,z=hong_(i); return -(y+l1*math.sin(a[0])+l2*math.sin(a[1])), z-l1*math.cos(a[0])-l2*math.cos(a[1])
        def mau(i):                                              # goc dui/ong theo video tai pha nay
            wg,ww,wr,p,y,v=F[i]; k=wr/max(1e-6,ww+wr); q=np.array([L(f'di_{n_}_{s}',p)*(1-k)+L(f'chay_{n_}_{s}',p)*k for n_ in ('dui','ong')]); return q*(1-wg)+(nguoc(i,V((0,THU[s].y-y,GD)))*wg if wg>0 else 0)
        for a,b in kh:                                           # chan vung: noi suy GOC KHOP theo video, sua sai so va van toc hai dau
            N_=b-a; ea=nguoc(a,A[s][a])-mau(a); eb=nguoc(b,A[s][b])-mau(b); da=ea-(nguoc(a-1,A[s][a-1])-mau(a-1)) if a and A[s][a-1] else ea*0; db=(nguoc(b+1,A[s][b+1])-mau(b+1))-eb if b+1<n and A[s][b+1] else eb*0
            kr=tr[s][a][2]; da,db=np.clip(da,-.12,.12)*(1-.4*kr),np.clip(db,-.16,.16)*(1-.15*kr); ra_=A[s][a]-V((A[s][a].x,*xuoi(a,nguoc(a,A[s][a])))); rb_=A[s][b]-V((A[s][b].x,*xuoi(b,nguoc(b,A[s][b]))))
            for i in range(a+1,b):
                u=(i-a)/N_; w=u*u*(3-2*u); wa,wb=1-sm(u/(.72-.2*kr)),sm((u-(.28+.27*kr))/(.72-.27*kr)); g_=mau(i)+(ea+da*(i-a)*(1-u)**3)*wa+(eb-db*(b-i)*u**3)*wb; gk=rad(8)+.5*((g_[0]-g_[1]-rad(8))+math.sqrt((g_[0]-g_[1]-rad(8))**2+.004)); g_[1]=g_[0]-gk
                Y_,Z_=xuoi(i,g_); X_=V((A[s][a].x*(1-w)+A[s][b].x*w,Y_,Z_))+ra_*wa+rb_*wb; wg=F[i][0]; zt=.125+(.035+.035*wg)*math.sin(math.pi*u); e_=X_.z-zt; X_.z=zt+.5*(e_+math.sqrt(e_*e_+4e-4*math.sin(math.pi*u))); A[s][i]=X_
                g=tr[s][i][2]; ga_,gb=GC[s][a],GC[s][b]; dn=-(8*(1-g)+34*g)*math.sin(math.pi*min(1,u*1.35))*(1 if u<.74 else 0); GC[s][i]=ga_*(1-sm(u*(1.65*(1-g)+1.25*g)))+gb*sm((u-.4)/.5)+dn*(1-wg*.6); ya,yb=YF[s][a],YF[s][b]; YF[s][i]=ya+(yb-ya)*w
        if lap:                                                  # hai dau chuoi: chep tu vong ben canh
            m_=n//3; q_=V((0,-(F[m_][4]-F[0][4]),0))
            for i in list(range(m_-1,-1,-1))+list(range(n)):
                if A[s][i] is None: j=i+m_ if i+m_<n and A[s][i+m_] is not None else i-m_; A[s][i]=A[s][j]+(q_ if j<i else -q_); GC[s][i]=GC[s][j]; YF[s][i]=YF[s][j]
        for a,b in kh:
            for _ in range(6):
                X0=[A[s][j].copy() for j in range(a,b+1)]
                for j in range(1,b-a):
                    k_=max(0,1-min(j,b-a-j)/5.)*.5
                    if k_: A[s][a+j]=X0[j]*(1-k_)+(X0[j-1]+X0[j+1])*.5*k_
        GCa=np.array(GC[s])
        for a,b in kh:                                           # lam muot goc ban chan trong luc vung, giu hai dau
            for _ in range(5):
                x=GCa.copy(); GCa[a+1:b]=.25*x[a:b-1]+.5*x[a+1:b]+.25*x[a+2:b+1]
        GC[s]=GCa
    return A,GC,YF,ke,P
# ---------- xuong
DOC={'pelvis':.55,'spine_01':.85,'spine_02':1.05,'chest':1.12,'neck':.75,'head':.30}
def nga(sp,k,yw): ax,a=V((0,0,1)).rotation_difference(sp).to_axis_angle(); return Mx.Rotation(a*k,3,ax)@Rz(yw)
def fk(M,n,TGm=None,pz=None):
    p=B[n].parent; M[n]=(M[p.name]@rel[n]) if p else rel[n].copy()
    if TGm and n in TGm: lo=M[n].translation if n!='pelvis' else pz; M[n]=Mx.Translation(lo)@(TGm[n]@REST[n].to_3x3()).to_4x4()
def ik(S,Tg,a,b,pole):
    v=Tg-S; q=min(v.length,(a+b)*.998); u=v.normalized(); c=(a*a+q*q-b*b)/(2*a*q); p=pole-u*pole.dot(u); p.normalize(); return S+u*(a*c)+p*(a*math.sqrt(max(0,1-c*c)))
def khg(d,h): y=V(d).normalized(); x=V(h)-y*V(h).dot(y); x.normalize(); return Mx((x,y,x.cross(y))).transposed()
def xoay(M,n,d,p): d0=tl(n)-hd(n); M[n]=Mx.Translation(M[n].translation)@(khg(d,p)@khg(d0,d0.cross(V((0,1,0)))).transposed()@REST[n].to_3x3()).to_4x4()
def aim(M,n,d): p=M[n]; r=p.to_3x3(); M[n]=Mx.Translation(p.translation)@((r@V((0,1,0))).rotation_difference(V(d).normalized()).to_matrix()@r).to_4x4()
def nam(Z,e):                                                    # ban tay om can: tu than cang tay e va truc giao Z
    s='r'; fd=(tl('hand_r')-hd('hand_r')).normalized(); a0=V((0,-1,0)); a0=(a0-fd*fd.dot(a0)).normalized(); f0=fd; f1=(e-Z*e.dot(Z)).normalized(); Rn=Mx((a0,f0,a0.cross(f0))); H=Mx((Z,f1,Z.cross(f1))).transposed()@Rn; q=math.asin(max(-1,min(1,e.dot(Z)))); return Mx.Rotation(math.copysign(min(abs(q),rad(40)),q),3,f1.cross(Z))@H
def tg_giao(W,o):                                                # huong giao sao cho mui o dung do cao
    h=V((o['z'].x,o['z'].y,0)).normalized(); sn=max(-.9,min(.2,(o['mz']-W.z)/(ZT-TG))); return (h*math.sqrt(1-sn*sn)+V((0,0,sn))).normalized()
bs=arm.pose.bones; arm.animation_data_clear()
for b in bs: b.rotation_mode='QUATERNION'; [b.constraints.remove(c) for c in list(b.constraints)]
with bpy.data.libraries.load(R+"models/giao/blender/Giao_285.blend") as (a,b): b.objects=["SM_GiaoVong"]
rx=b.objects[0]; bpy.context.scene.collection.objects.link(rx); rx.parent=None; rx.hide_set(False); rx.hide_viewport=rx.hide_render=False; rx.rotation_mode='QUATERNION'
[setattr(m,'show_viewport',False) for m in sk.modifiers]; arm.animation_data_create(); rx.animation_data_create()
LOG={}
def ghi(ten,F,lap=False,ket=None):
    """lap: F gom 3 vong, chi ghi vong giua, dua ve tai cho"""
    act=bpy.data.actions.new(ten); act.use_fake_user=True; arm.animation_data.action=act; ar=bpy.data.actions.new('Giao_'+ten); ar.use_fake_user=True; rx.animation_data.action=ar
    A,GC,YF,ke,PP=dung(F,ten,lap) if ket is None else ket; n=len(F); N0,N1=(n//3,2*n//3) if lap else (0,n-1); lq={}; qg=None; VEL=V(); last=None; so=dict(chan=[],tay=[],van=[],duoi=[],goi=[],mui=[],root=[]); KEY={}
    W3=[tuple(x[:3]) for x in F]; Os=[bang(x[3],x[:3]) for x in F]
    hm=(hd('thigh_r')+hd('thigh_l'))/2-hd('pelvis'); HA=np.zeros(n)
    for i in range(n):                                           # hong phai ha bao nhieu de chan khong duoi qua: tinh truoc, trai muot
        o=Os[i]; Rp=Mx.Rotation(rad(o['ngh']),3,'Y')@nga(o['ng'],DOC['pelvis'],o['yh']); pz=V((0,-F[i][4],o['hz']))-Rp@hm; pz.x=-(Rp@hm).x-o['dua']
        for s in 'rl': hp=pz+Rp@(hd('thigh_'+s)-hd('pelvis')); v=A[s][i]-hp; HA[i]=max(HA[i],(hp.z-A[s][i].z)-math.sqrt(max(.01,(.993*LL)**2-v.xy.length_squared)))
    q=np.pad(HA,12,'edge'); q=np.array([q[max(0,j-6):j+7].max() for j in range(len(q))]); w_=np.exp(-.5*(np.arange(-6,7)/3.)**2); HA=np.convolve(q,w_/w_.sum(),'same')[12:-12]
    for i in range(n):
        o=Os[i]; y=F[i][4]; M={}; yh,yc=o['yh'],o['yc']; Rp=Mx.Rotation(rad(o['ngh']),3,'Y')@nga(o['ng'],DOC['pelvis'],yh); hm=(hd('thigh_r')+hd('thigh_l'))/2-hd('pelvis'); pz=V((0,-y,o['hz']))-Rp@hm; pz.x=-(Rp@hm).x-o['dua']; pz.z-=HA[i]
        # khong cho chan duoi qua: ha hong neu can
        for _ in range(3):
            d_=0
            for s in 'rl':
                hp=pz+Rp@(hd('thigh_'+s)-hd('pelvis')); v=A[s][i]-hp; q=.996*LL
                if v.length>q: h2=v.xy.length_squared; d_=max(d_,(hp.z-A[s][i].z)-math.sqrt(max(.01,q*q-h2)))
            pz.z-=d_; so['duoi'].append(d_)
            if d_<1e-4: break
        mx={'pelvis':0,'spine_01':.35,'spine_02':.7}; TGm={k:nga(o['ng'],w,yh+(yc-yh)*mx.get(k,1)) for k,w in DOC.items()}; TGm['pelvis']=Rp; TGm['neck']=nga(o['ng'],DOC['neck'],yc*.55+o['mat']*.45); TGm['head']=nga(o['ng'],DOC['head'],o['mat']); TGm['root']=Mx.Identity(3)
        for k in ('root','pelvis','spine_01','spine_02','chest','neck','head','clavicle_l','clavicle_r'): fk(M,k,TGm,pz)
        # xuong don phai theo tay ra sau khi chay
        c=M['clavicle_r']; M['clavicle_r']=Mx.Translation(c.translation)@(Rz(-10*F[i][2])@Mx.Rotation(rad(8*F[i][2]),3,'Y')@c.to_3x3()).to_4x4()
        fk(M,'upperarm_l'); fk(M,'upperarm_r'); E,W={},{}
        for s in 'rl': S=M['upperarm_'+s].translation; E[s]=S+o['u'+s]*la; W[s]=E[s]+o['v'+s]*lb
        e=o['vr']; Z=tg_giao(W['r'],o); H=nam(Z,e); O=W['r']+H@GR['r']-Z*TG; Z=tg_giao(W['r']+H@GR['r'],o); H=nam(Z,e); O=W['r']+H@GR['r']-Z*TG
        KN,HP,bg={},{},{}
        for s in 'rl':
            hp=pz+Rp@(hd('thigh_'+s)-hd('pelvis')); an=A[s][i]; yk=YF[s][i]*.55+yh*.45; v_=an-hp; Fk=Rz(yk)@V((0,-1,0)); pole=Fk*(-v_.z)+V((0,0,1))*v_.dot(Fk)+Rz(yk)@V((-.03 if s=='r' else .03,0,0)); KN[s]=ik(hp,an,l1,l2,pole); HP[s]=hp; bg[s]=-(an-hp).cross(KN[s]-(hp+an)/2)
            if bg[s].length<1e-5: bg[s]=-(an-hp).cross(pole)
            so['goi'].append((i,s,180-math.degrees((hp-KN[s]).angle(an-KN[s]))))
        c=M['chest'].translation.copy(); VEL=VEL*.85+((c-last)*60 if last else V())*.15; last=c; Fw=Rz(yc)@V((0,-1,0)); bn={s:(W[s]-M['upperarm_'+s].translation).cross(E[s]-(M['upperarm_'+s].translation+W[s])/2) for s in 'lr'}
        for k in ORD:
            if k in M and not k.startswith('upperarm'): continue
            if k not in M: fk(M,k)
            s=k[-1]; h=k.split('_')[0]
            if k in ('upperarm_l','upperarm_r'): xoay(M,k,E[s]-M[k].translation,bn[s])
            elif k in ('lowerarm_l','lowerarm_r'): xoay(M,k,W[s]-M[k].translation,bn[s])
            elif k=='hand_r': M[k]=Mx.Translation(M[k].translation)@(H@REST[k].to_3x3()).to_4x4(); g=M[k].translation+H@GR['r']-O; so['tay'].append((g-Z*g.dot(Z)).length); so['van'].append(math.degrees((H@(tl(k)-hd(k))).angle(o['vr'])))
            elif h in ('index','middle','ring','pinky'):
                gr=GR['r'] if s=='r' else V((-GR['r'].x,*GR['r'].yz)); fd=(tl('hand_'+s)-hd('hand_'+s)).normalized(); pn=gr-fd*gr.dot(fd); ax=fd.cross(pn).normalized(); c_={'01':48,'02':57,'03':36}[k.split('_')[1]]*(1 if s=='r' else .32+.35*F[i][2]); p=M[k]; aw=(M['hand_'+s].to_3x3()@REST['hand_'+s].to_3x3().inverted())@ax; M[k]=Mx.Translation(p.translation)@(Mx.Rotation(rad(c_),3,aw)@p.to_3x3()).to_4x4()
            elif h=='thumb' and s=='r':
                H3=M['hand_r'].to_3x3()@REST['hand_r'].to_3x3().inverted(); d=M[k].to_3x3()@V((0,1,0)); g=M['hand_r'].translation+H3@GR['r']; c=g+Z*((M[k].translation-g).dot(Z)+.012); r=c-M[k].translation; r=(r-Z*r.dot(Z)); kk={'01':.15,'02':.5,'03':.75}.get(k.split('_')[1],0); aim(M,k,d*(1-kk)+(r.normalized()*.8+Z*.45*(1 if d.dot(Z)>0 else -1))*kk)
            elif k in ('thigh_l','thigh_r'): xoay(M,k,KN[s]-M[k].translation,bg[s])
            elif k in ('calf_l','calf_r'): xoay(M,k,A[s][i]-M[k].translation,bg[s])
            elif k in ('foot_l','foot_r'): M[k]=Mx.Translation(M[k].translation)@(Rz(YF[s][i]+(8 if s=='r' else -8)*0)@Mx.Rotation(rad(-GC[s][i]),3,'X')@REST[k].to_3x3()).to_4x4()
            elif k in ('ball_l','ball_r'):
                cg=max(0,min(1,(.22-A[s][i].z)/.03)) if GC[s][i]<0 else 0; M[k]=Mx.Translation(M[k].translation)@(Rz(YF[s][i])@Mx.Rotation(rad(-GC[s][i]*(1-cg)*(.6 if GC[s][i]<0 else 1)),3,'X')@REST[k].to_3x3()).to_4x4()
            elif k.startswith('skirt_'):
                _,w,k_=k.split('_'); k_=int(k_); L_={'l':'l','fl':'l','bl':'l','r':'r','fr':'r','br':'r','b':None}[w]; dx={x:((KN[x]-HP[x]) if k_<=1 else (A[x][i]-KN[x])).normalized() for x in 'lr'}; Fh=Rz(yh)@V((0,-1,0)); ls={x:(A[x][i]-pz).dot(Fh) for x in 'lr'}; wl=sm((ls['r']-ls['l'])/.5+.5)
                d=dx[L_] if L_ else dx['l']*wl+dx['r']*(1-wl)
                if w in ('bl','br','l','r'): q=d.dot(Fh); d=d-Fh*max(0,q)*(.8 if w[0]=='b' else .35)
                sau=min(1.,max(0.,-min(ls.values())-.05)/.35); rst=Rz(yh)@(REST[k].to_3x3()@V((0,1,0))); kk={'fl':.85,'fr':.85,'l':.6,'r':.6}.get(w,.45); kk=max(kk,.85*sau) if w=='b' or (w=='bl' and wl>.5) or (w=='br' and wl<=.5) else kk
                if w in('fl','fr'): q=d.dot(Fh); d=d if q>0 else (d-Fh*q*.8)
                lag=VEL*-.03; dd=d*kk+V((0,0,-1))*(1-kk)+V((rst.x,rst.y,0))*.5+lag*(1.2 if w[0]=='b' else .5); vz=M[k].translation.z; ln=(tl(k)-hd(k)).length; dd.normalize()
                if vz+dd.z*ln<.015: dd.z=max(-1,(.015-vz)/ln); xy=V((dd.x,dd.y,0)); xy=xy.normalized() if xy.length>.01 else V((rst.x,rst.y,0)).normalized(); h_=math.sqrt(max(0,1-dd.z**2)); dd=V((xy.x*h_,xy.y*h_,dd.z))
                KEY.setdefault(k,dd); KEY[k]=(KEY[k]*.72+dd*.28).normalized(); aim(M,k,KEY[k])
            elif k.startswith('cape_') or k.startswith('chain_back'):
                k_=int(k[-2:]); base=M[k].to_3x3()@V((0,1,0)); kc=F[i][2]; lag=VEL*-(.13*kc+.035*(1-kc)); song=V((0,0,.05*F[i][2]*math.sin(2*math.pi*(2*F[i][3]-.18*k_)))); aim(M,k,base*.25+V((0,0,-1))+lag*(.6+.16*k_)+song*k_-Fw*(.18*kc+.05*(1-kc)))
        for s in 'lr':
            t_,p='lowerarm_twist_01_'+s,'lowerarm_'+s; loc=(M[p].inverted()@M['hand_'+s]).to_quaternion().to_matrix()@(REST[p].inverted()@REST['hand_'+s]).to_quaternion().to_matrix().inverted(); q=loc.to_quaternion(); tw=2*math.atan2(q.y,q.w); tw=(tw+math.pi)%(2*math.pi)-math.pi; M[t_]=M[p]@Mx.Rotation(tw*.6,4,'Y')@rel[t_]
            if s=='r': so.setdefault('vat',[]).append(math.degrees(tw))
        so['mui'].append(min((O+Z*ZT).z,(O+Z*ZB).z)); so['root'].append([0,-y,0]); [so['chan'].append((i,s,*A[s][i],GC[s][i])) for s in 'rl']
        if N0<=i<=N1:
            fn=i-N0; dy=V((0,y,0)) if lap else V()
            for k in ORD:
                Mk=M[k] if not lap else M[k]; bm=rel[k].inverted()@(M[B[k].parent.name].inverted()@M[k]) if B[k].parent else rel[k].inverted()@M[k]
                if k=='pelvis' and lap: X_=M[k].copy(); X_.translation=X_.translation+dy; bm=rel[k].inverted()@(M['root'].inverted()@X_)
                q=bm.to_quaternion()
                if k in lq and q.dot(lq[k])<0: q.negate()
                lq[k]=q; bs[k].rotation_quaternion=q; bs[k].keyframe_insert('rotation_quaternion',frame=fn)
                if k=='pelvis': bs[k].location=bm.translation; bs[k].keyframe_insert('location',frame=fn)
            x=V((0,0,1)); x=(x-Z*x.dot(Z)).normalized(); q=Mx((x,Z.cross(x),Z)).transposed().to_quaternion(); q=q if qg is None or q.dot(qg)>0 else -q; qg=q; rx.location=O+dy; rx.rotation_quaternion=q; rx.keyframe_insert('location',frame=fn); rx.keyframe_insert('rotation_quaternion',frame=fn)
    so['ke']=ke; so['N']=(N0,N1); LOG[ten]=so; tr=[]
    for s in 'rl':
        c={x[0]:x for x in so['chan'] if x[1]==s}
        for (a,e) in ke[s]:
            for j in range(a,e):                                  # diem tua (got hoac mui ban chan) co dung yen khong
                def tua(z): f,h=got(z[5]); r_=Rz(YF[s][z[0]])@V((0,-f,0)); return V((z[2]-r_.x,z[3]-r_.y))
                tr.append((tua(c[j+1])-tua(c[j])).length*100)
    g=[x[2] for x in so['goi']]; gx={s:np.array([x[2] for x in so['goi'] if x[1]==s]) for s in 'rl'}; print('CK',ten,'khung',N1-N0+1,'| chan tru truot max cm %.3f'%max(tr or [0]),'| ha hong vi duoi chan max cm %.1f'%(max(so['duoi'])*100),'| goi gap %.0f..%.0f, nhay goi do/khung %.0f'%(min(g),max(g),max(abs(np.diff(gx[s])).max() for s in 'rl')),'| tay roi can cm %.2f, gap co tay max %.0f, vat cang tay %.0f..%.0f'%(max(so['tay'])*100,max(so['van']),min(so['vat']),max(so['vat'])),'| dau giao thap nhat cm %.1f'%(min(so['mui'])*100))
    return act,ar
def vong(g):
    c=CK_[g]; n=round(c['p']*FPS); return [[0,1.*(g=='di'),1.*(g=='chay'),i/n,c['V']*i*dt,c['V']] for i in range(3*n+1)],n
for g,t in (('di','Di_lap'),('chay','Chay_lap')): F,n=vong(g); c=CK_[g]; c['p']=n/FPS; ghi(t,F,True)
# ---------- doan xem: thu the > di > chay > ham ve thu the
F=kich_ban(); A,GC,YF,ke,PP=dung(F,'x'); n0=len(F)
# ham: chan phai dat lan cuoi (khoang tru cuoi cua phai), sau do chan trai vuon toi dung khoang cach thu the
j_=[k for k,(a_,e_) in enumerate(ke['r']) if any(l[0]>a_ for l in ke['l'])][-1]; i0=ke['r'][j_][0]; pr=PP['r'][j_]; DU=(A,GC,YF,ke,PP); F=F[:i0+1]; y0,v0,p0=F[-1][4],F[-1][5],F[-1][3]; y1=-(pr.y-THU['r'].y); TB=1.0
if y1-y0<.35: y1=y0+.35
Tst=max(.45,2.1*(y1-y0)/v0); m=int(Tst*FPS); tail=[]
w0=F[-1][:3]
for j in range(1,m+46):
    u=min(1,j/m); h=(2*u**3-3*u**2+1)*y0+(u**3-2*u**2+u)*Tst*v0+(-2*u**3+3*u**2)*y1; g=sm(j/(m*1.05)); F.append([w0[0]*(1-g)+g,w0[1]*(1-g),w0[2]*(1-g),p0+.55*(1-(1-u)**2),h,0])
n=len(F); off=V((0,-y1,0))
fr=off+V((THU['r'].x,THU['r'].y,0)); fl=off+V((THU['l'].x,THU['l'].y,0))
print('CK ham: tu v %.2f trong %.2fs, quang %.2fm; chan phai lech cho dung cm %.1f; chan trai dang'%(v0,Tst,y1-y0,(fr-pr).length*100),'cao %.2f'%A['l'][i0].z)
def tiep(s,dich,a,b,cao):                                         # chan s nhac tu khung a, dat o dich tai khung b
    A[s]=A[s][:i0+1]+[None]*(n-i0-1); GC[s]=np.r_[np.array(GC[s][:i0+1],float),np.zeros(n-i0-1)]; YF[s]=list(YF[s][:i0+1])+[0]*(n-i0-1); P0,g0,yf0=A[s][i0].copy() if A[s][i0] else None,GC[s][i0],YF[s][i0]; vo=(A[s][i0]-A[s][i0-1]) if a==i0 else V(); f,h=got(0); f1,h1=got(8)
    for i in range(i0+1,n):
        if i<=a: A[s][i]=P0.copy(); GC[s][i]=g0; YF[s][i]=yf0
        elif i<b: u=(i-a)/(b-a); w=u*u*(3-2*u); X=P0.lerp(V((dich.x,dich.y,h)),w)+vo*(b-a)*u*(1-u)**2; X.z=max(.125,X.z)+cao*math.sin(math.pi*u); A[s][i]=X; GC[s][i]=g0*(1-sm(u/.8)); YF[s][i]=yf0+(THU['f'+s]-yf0)*w
        else: A[s][i]=V((dich.x,dich.y,h)); GC[s][i]=0; YF[s][i]=THU['f'+s]
bl=i0+int(m*.62); tiep('l',fl,i0,bl,.05); tiep('r',fr,bl-2,bl+16,.05)
bl0=bl; ke['l']=[k for k in ke['l'] if k[1]<=i0]+[[bl,n-1]]; ke['r']=[k for k in ke['r'] if k[1]<=i0]+[[i0,bl-2],[bl+16,n-1]]; print('CK chan phai giu yen tu',i0,'toi',bl-2)
ghi('DiChay_xem',F,ket=(A,GC,YF,ke,PP)); Ftho=F
[setattr(m,'show_viewport',True) for m in sk.modifiers]
with bpy.data.libraries.load(KN_+"Knight_Full.blend") as (a,b): b.objects=["Toc"]
h=b.objects[0]; h.parent=None; h.modifiers.clear(); h.matrix_world=Mx.Identity(4); h.name="Toc_xem"; bpy.context.scene.collection.objects.link(h); h.data.transform(Mx.Scale(.01,4)); h.data.update(); md=h.modifiers.new("a",'ARMATURE'); md.object=arm; h.hide_render=h.hide_viewport=False
bi=[i for i,m in enumerate(sk.data.materials) if m.name=='Body']; bm_=bmesh.new(); bm_.from_mesh(sk.data); bmesh.ops.delete(bm_,geom=[f for f in bm_.faces if f.material_index in bi and .55<f.calc_center_median().z<1.07 and f.calc_center_median().y>.02],context='FACES'); bm_.to_mesh(sk.data); bm_.free()
sc=bpy.context.scene; sc.frame_start,sc.frame_end=0,len(F)-1; sc.render.fps=60
np.savez(R+'anims/giao/tmp/dichay/kich.npz',y=np.array([x[4] for x in F]),w=np.array([x[:3] for x in F]),p=np.array([x[3] for x in F])); json.dump({'V':{g:CK_[g]['V'] for g in CK_},'n':len(F),'ke':ke},open(R+'anims/giao/tmp/dichay/kich.json','w'))
bpy.ops.wm.save_as_mainfile(filepath=R+"anims/giao/tmp/dichay/DiChay1.blend",copy=True); print('CK xong',len(F),'khung',round(time.time()-clk,1),'s')
