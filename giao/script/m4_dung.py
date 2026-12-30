"""3 don giao theo 'spear new.mp4' len nhan vat: Danh1, Danh2, Danh3 (don manh), Mua (ve the), noi: Ve1, Ve2, Vao3.
blender -b Knight_Rig.blend -P m4_dung.py. He hinh cua clip: x = phai hinh (huong danh, -Y), u = len, c = ve phia may (-X).
Goc quay nguoi: 0 = nhin sang phai hinh, -90 = nhin may, 180 = trai, tang = xoay sang trai minh. t = khung video (30 hinh/s), dung o 60 hinh/s."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
R=DVK+"/"; _s=open(R+'anims/giao/script/l2_dung.py',encoding='utf-8').read(); exec(_s[:_s.index("LOG={}")])
import sys,os
pv=lambda x,u,c=0.:V((-c,-x,u))
def pchip(d):
    x=np.array([a for a,_ in d],float); y=np.array([b for _,b in d],float)
    if len(x)==1: return lambda t:float(y[0])
    h=np.diff(x); e=np.diff(y)/h; m=np.zeros_like(y)
    for i in range(1,len(x)-1):
        if e[i-1]*e[i]>0: w1,w2=2*h[i]+h[i-1],h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/e[i-1]+w2/e[i])
    def f(t):
        t=min(max(t,x[0]),x[-1]); i=int(min(max(np.searchsorted(x,t)-1,0),len(h)-1)); u=(t-x[i])/h[i]; return float(y[i]*(1+2*u)*(1-u)**2+m[i]*h[i]*u*(1-u)**2+y[i+1]*u*u*(3-2*u)+m[i+1]*h[i]*u*u*(u-1))
    return f
def vk(d): fs=[pchip([(a,b[k]) for a,b in d]) for k in range(len(d[0][1]))]; return lambda t:tuple(f(t) for f in fs)
for _k in ('r','l','ur','vr','ul','vl','ng','z'): THU[_k]=Rz(-40)@THU[_k]
for _k in ('yh','yc','fr','fl'): THU[_k]-=40
Rg=lambda k:nga(THU['ng'],DOC[k],THU['yh'] if k=='pelvis' else THU['yc']); GR['l']=V((-GR['r'].x,*GR['r'].yz)); hmid=(hd('thigh_r')+hd('thigh_l'))/2-hd('pelvis'); GPH,GTI=56.3,19.5
GF={'r':(-.426,-.202),'l':(.489,-.175)}
PB_=.08                                                          # khoang co chan -> khop mui chan: truc xoay cua ban chan
def dat(bx,bc,yaw,fi):                                           # co chan khi khop mui chan dung yen o (bx,bc), got nhac fi do
    d=Rz(yaw)@V((0,-1,0)); f_=rad(max(0,fi)); return pv(bx,0,bc)-d*(PB_*math.cos(f_)-(GD-.02)*math.sin(f_))+V((0,0,.02+(GD-.02)*math.cos(f_)+PB_*math.sin(f_)))
bal=lambda x,c,y:(x+PB_*math.cos(rad(y)),c-PB_*math.sin(rad(y)))     # co chan bep o (x,c) huong y -> khop mui chan
xo=lambda x,c,y0,y1:(lambda b:(b[0]-PB_*math.cos(rad(y0)),b[1]+PB_*math.sin(rad(y0))))(bal(x,c,y1))   # cho dat o huong y0 de xoay toi y1 thi ve dung (x,c)
exec(open(R+'anims/giao/script/m4_bang.py',encoding='utf-8').read())      # bang dang: TL, CAT
def nam_(Z,e,s):
    fd=(tl('hand_'+s)-hd('hand_'+s)).normalized(); a0=V((0,-1,0)); a0=(a0-fd*fd.dot(a0)).normalized(); f1=(e-Z*e.dot(Z))
    f1=f1.normalized() if f1.length>1e-4 else V((0,0,-1)); Rn=Mx((a0,fd,a0.cross(fd))); H=Mx((Z,f1,Z.cross(f1))).transposed()@Rn; q=math.asin(max(-1,min(1,e.dot(Z)))); return Mx.Rotation(math.copysign(min(abs(q),rad(30)),q),3,f1.cross(Z))@H
def huong(tk,t):                                                 # huong luoi giao
    if 'az' in tk and t<=tk['az'][-1][0]: a,e=tk['faz'](t); a,e=rad(a),rad(e); return pv(math.cos(a)*math.cos(e),math.sin(e),-math.sin(a)*math.cos(e))
    p,q=tk['fph'](t); p,q=rad(p),rad(q); return pv(-math.sin(p)*math.cos(q),-math.cos(p)*math.cos(q),math.sin(q))
def san(P,gR,Z,ben,nga=0):                                             # giu hai dau giao tren san, xoay quanh BAN TAY: lech it thi giu huong ngang, lech nhieu moi nga ve phia 'ben'
    if P.z<.06: return Z
    lo,hi=(.045-P.z)/(ZT-gR),(.045-P.z)/(ZB-gR); q=min(max(Z.z,lo),hi)
    if abs(q-Z.z)<1e-5: return Z
    h0=math.sqrt(max(0,1-q*q)); ld=abs(math.degrees(math.asin(max(-1,min(1,Z.z)))-math.asin(max(-1,min(1,q))))); w=max(nga,sm((ld-14)/26)); h=V((Z.x,Z.y,0)); a=h.normalized()*h0 if h.length>1e-4 else V()
    xn=max(-h0,min(h0,Z.y)); b=V((-(ben if abs(Z.x)<.12 else math.copysign(1,-Z.x))*math.sqrt(max(0,h0*h0-xn*xn)),xn,0)); r=a.lerp(b,w); r=r.normalized()*h0 if r.length>1e-4 else b; return V((r.x,r.y,q)).normalized()
def lam(ten,a,b,tk,cat,moc=None):                                # cat = [(ten,t0,t1)]; moc = goc khuyu bat buoc o hai dau (de noi khit)
    n=int(round((b-a)*2))+1; tt=[a+i/2 for i in range(n)]
    F={k:(vk(tk[k]) if isinstance(tk[k][0][1],tuple) else pchip(tk[k])) for k in ('hong','yp','yc','cui','nghi','g','rh','lh','tR','wL','gL','own','xt','chong','yd')}; P=[]
    # ---- than + chan
    TRB={}
    for s in 'rl':
        L0=[]; b0=None
        for q in tk['tr'][s]:
            b0=b0 if L0 and L0[-1][2:4]==q[2:4] and abs(L0[-1][1]-q[0])<.01 else bal(q[2],q[3],q[4]); L0.append(q)
            TRB[(s,q[0])]=b0
    for t in tt:
        o={}; g=F['g'](t); yp,yc=F['yp'](t),F['yc'](t); cp,cc=F['cui'](t); sd=F['nghi'](t); RR={}
        ax=lambda y,p,s:Rz(y)@Mx.Rotation(rad(p),3,'X')@Mx.Rotation(rad(s),3,'Y')
        for k,w,m_ in (('pelvis',0,.35),('spine_01',.3,.6),('spine_02',.6,.85),('chest',1,1),('neck',.75,.8),('head',.35,.45)):
            y=yp+(yc-yp)*w if k not in('neck','head') else yc+(F['yd'](t)-yc)*(.5 if k=='neck' else 1); q=ax(y,cp+cc*w,sd*m_).to_quaternion(); q2=(Rg(k) if k!='head' else nga(THU['ng'],.3,THU['yc']+18)).to_quaternion(); q2=q2 if q.dot(q2)>0 else -q2; RR[k]=q.slerp(q2,g).to_matrix()
        x,z,c=F['hong'](t); hp=pv(x,z,c); o.update(R=RR,hp=hp,g=g,HJ={s:RR['pelvis']@(hd('thigh_'+s)-hd('pelvis')-hmid) for s in 'rl'},an={},wi={},yf={},pit={},pole={})
        for s in 'rl':
            T=tk['tr'][s]; hit=None; pre=nx=None
            for q in T:
                if q[0]<=t<=q[1]: hit=q
                elif q[1]<t: pre=q
                elif nx is None and q[0]>t: nx=q
            ev=lambda q,t_:(lambda u:(*TRB[(s,q[0])],q[4]+(q[5]-q[4])*sm(u),q[6]+(q[7]-q[6])*(u if q[7]>q[6] and q[1]-q[0]<9 else sm(min(1,u*(q[1]-q[0])/min(q[1]-q[0],4)))) ))((t_-q[0])/max(.01,q[1]-q[0]))
            air=tk.get('bay',{}).get(s)
            if hit: e=ev(hit,t); o['an'][s]=dat(*e); o['wi'][s]=1.; o['yf'][s]=e[2]; o['pit'][s]=e[3]
            else:
                e0=ev(pre,pre[1]) if pre else None; e1=ev(nx,nx[0]) if nx else None; e0=e0 or e1; e1=e1 or e0; u=(t-pre[1])/(nx[0]-pre[1]) if pre and nx else 0; w=sm(u); lg=((e1[0]-e0[0])**2+(e1[1]-e0[1])**2)**.5
                q=dat(*e0).lerp(dat(*e1),w); hh=(nx[8] if nx and len(nx)>8 else .05+.10*min(1,lg)); q.z+=hh*math.sin(math.pi*u)**.9 if 0<u<1 else 0; side=nx[9] if nx and len(nx)>9 else 0; q+=pv(0,0,side*math.sin(math.pi*u)**2); o['yf'][s]=e0[2]+(e1[2]-e0[2])*w; o['pit'][s]=e0[3]+(e1[3]-e0[3])*w+(22 if hh>.07 else 8)*math.sin(math.pi*u); o['wi'][s]=.9
                if air and air[0][0]<=t<=air[-1][0]:
                    fl,kn,ab=vk([(q_[0],q_[1:]) for q_ in air])(t); d1=RR['pelvis']@Mx.Rotation(rad(-fl),3,'X')@V(((-1 if s=='r' else 1)*math.sin(rad(ab)),0,-math.cos(rad(ab)))); d2=RR['pelvis']@Mx.Rotation(rad(-fl+kn),3,'X')@V(((-1 if s=='r' else 1)*math.sin(rad(ab*.6)),0,-math.cos(rad(ab*.6)))); K_=hp+o['HJ'][s]+d1*l1; wa=sm((t-air[0][0])/1.2)*sm((air[-1][0]-t)/1.5); o['an'][s]=q.lerp(K_+d2*l2,wa); o['wi'][s]=1-wa; o['pole'][s]=(d1-d2,wa); q=o['an'][s]
                o['an'][s]=q
        P.append(o)
    H_=np.zeros(n)                                               # ha hong cho chan voi toi dat
    for i,o in enumerate(P):
        for s in 'rl':
            if o['wi'][s]>.95: h=o['hp']+o['HJ'][s]; v=o['an'][s]-h; H_[i]=max(H_[i],(h.z-o['an'][s].z)-math.sqrt(max(.01,(.992*LL)**2-v.xy.length_squared)))
    q=np.pad(H_,8,'edge'); q=np.array([q[max(0,j-2):j+3].max() for j in range(len(q))]); w_=np.exp(-.5*(np.arange(-5,6)/1.6)**2); HA=np.convolve(q,w_/w_.sum(),'same')[8:-8]
    HA=HA*np.array([1-o['g'] if o['g']>.99 else 1 for o in P]); NA=np.zeros(n)
    if moc: HA=HA+sum((m_['ha']-HA[k_])*np.array([sm(1-abs(i-k_)/min(10,n-1)) for i in range(n)]) for k_,m_ in ((0,moc[0]),(n-1,moc[1])))
    T1=np.arange(-180,180,12.); TH=np.r_[T1,T1]; SG=np.r_[np.ones(len(T1)),-np.ones(len(T1))]; SI={s:np.ones(n) for s in 'rl'}; TW=None; DS={s:np.zeros(n) for s in 'rl'}; so=dict(van=[],gay=[],goi=[],mui=[],tayL=[],hut=[]); RAW={s:[None]*n for s in 'rl'}; QA={}; PL=[]; GG=[]; VEL=V(); last=None; KEY={}
    def than(i):
        o=P[i]; M={}; TG_=dict(o['R']); TG_['root']=Mx.Identity(3); pz=o['hp']+V((0,0,NA[i]-HA[i]))-o['R']['pelvis']@hmid
        for k in ('root','pelvis','spine_01','spine_02','chest','neck','head','clavicle_l','clavicle_r','upperarm_l','upperarm_r'): fk(M,k,TG_,pz)
        return M
    def toi(v): L_=v.length; m=.985*(la+lb); return v*(min(L_,m)/L_) if L_>1e-6 else v
    def dich_tay(i,M,s):                                         # co tay (mong muon, tu do) + huong khuyu uu tien
        t=tt[i]; o=P[i]; yc=F['yc'](t); r,u,f=F['rh' if s=='r' else 'lh'](t); sg=-1 if s=='r' else 1; S=M['upperarm_'+s].translation; Y=Rz(yc); d=Y@V((sg*r,-f,u))*(la+lb); 
        gw=o['g']; gu,gv=THU['u'+s]*la,THU['v'+s]*lb; W=S+toi(d.lerp(gu+gv,gw)); inv=max(0,-(o['R']['chest']@V((0,0,1))).z); pole=Y@V((sg*.75,.35,-.75+1.5*inv)); pg=gu-(gu+gv)*.5
        return S,W,(pole.normalized()*(1-gw)+pg.normalized()*gw)
    def khuyu(S,W,pole,th): v=(W-S).normalized(); E=ik(S,W,la,lb,pole); return S+Mx.Rotation(rad(th),3,v)@(E-S)
    def xoan(M,S,E,W,H,s):                                       # do van cang tay do ban tay H gay ra
        m=dict(M); b_=(W-S).cross(E-(S+W)/2); b_=b_.normalized() if b_.length>1e-7 else V((1,0,0)); xoay(m,'upperarm_'+s,E-m['upperarm_'+s].translation,b_); fk(m,'lowerarm_'+s); xoay(m,'lowerarm_'+s,W-m['lowerarm_'+s].translation,b_); X=(REST['lowerarm_'+s].inverted()@REST['hand_'+s]).to_3x3(); L_=m['lowerarm_'+s].to_3x3(); loc=(L_.inverted()@(H@REST['hand_'+s].to_3x3()))@X.inverted(); q=loc.to_quaternion(); return (math.degrees(2*math.atan2(q.y,q.w))+180)%360-180,L_,X,loc
    def ban_tay(M,S,E,W,Z,s,xt,i):                               # H; vong cuoi dung chuoi do van da lam muot (TW)
        H=nam_(Z*SI[s][i],(W-E).normalized(),s); tw,L_,X,loc=xoan(M,S,E,W,H,s); q=loc.to_quaternion(); tq=Q((0,1,0),rad(tw)); sw=q@tq.inverted(); sq=sw if sw.w>0 else -sw; t0=-15 if s=='r' else 15
        if TW is None: t2=min(95,max(-95,tw)); RAW[s][i]=(t2,list(sq),xt)
        else: t2=TW[s][0][i]; sq=Q(TW[s][1][i])
        sq=Q().slerp(sq,1-xt*.85); t2=t2*(1-xt)+t0*xt; loc2=(sq@Q((0,1,0),rad(t2))).to_matrix(); return (L_@loc2@X)@REST['hand_'+s].to_3x3().inverted(),t2,tw
    def dau_(M,*ps): c=M['head'].translation+M['head'].to_3x3()@V((0,.09,0)); return min((p-c).length for p in ps)
    def cot(M,p):                                                # khoang cach toi truc than
        a_,b__=M['pelvis'].translation,M['neck'].translation; d=b__-a_; return (p-a_-d*min(1,max(0,(p-a_).dot(d)/d.length_squared))).length
    def giai(i,M,tim=None):
        t=tt[i]; o=P[i]; Z=huong(tk,t); xt=F['xt'](t); ow=F['own'](t); wL=F['wL'](t); gR,gL=F['tR'](t),F['gL'](t); wc=F['chong'](t); ben=tk.get('ben',1); ben=ben(t) if callable(ben) else ben; A={}
        for s in 'rl': S,W,pl=dich_tay(i,M,s); A[s]=[S,W,pl]
        ch='r' if ow<.5 else 'l'; T_=pv(*tk['mui']) if 'mui' in tk else None
        def tay(s,W,Z,x): S,_,pl=A[s]; W=S+toi(W-S); E=khuyu(S,W,pl,DS[s][i]); H,t2,tw=ban_tay(M,S,E,W,Z,s,x,i); return S,E,W,H,t2
        def cam_o(s,p,Z,x):                                      # dat long ban tay vao diem p
            W=A[s][1]
            for _ in range(4): r=tay(s,W,Z,x); W=W+(p-(r[2]+r[3]@GR[s]))
            return tay(s,W,Z,x)
        for _ in range(5):
            c_=tay('r',A['r'][1],Z,xt); pr=c_[2]+c_[3]@GR['r']
            if wc>0: pr=pr.lerp(T_-Z*(ZT-gR),wc)
            O=pr-Z*gR
            if ow>0: l_=tay('l',A['l'][1],Z,xt); O=O.lerp(l_[2]+l_[3]@GR['l']-Z*gR,ow)
            Z2=Z.slerp(san(pr,gR,Z,ben,tk['nga'](t) if 'nga' in tk else 0),1-wc) if wc<.99 else Z
            if (Z2-Z).length<1e-4: break
            Z=Z2
        hr=1-ow if ow<=.02 or ow>=.98 else 1.; hl=max(wL,1. if ow>.02 else 0)
        if ow>.02 and ow<.98: hr=min(1,(1-ow)*3); hl=min(1,ow*3)
        res={}
        for s,h_,gg in (('r',hr,gR),('l',hl,gR if ow>.02 else gL)):
            W0=A[s][1]
            if h_>.001:
                ca=cam_o(s,O+Z*gg,Z,xt); W=W0.lerp(ca[2],sm(h_)); 
                if h_>=.999: res[s]=(*ca,h_); continue
                S,_,pl=A[s]; W=S+toi(W-S); E=khuyu(S,W,pl,DS[s][i]); H,t2,tw=ban_tay(M,S,E,W,Z,s,max(xt,1-sm(h_)),i); res[s]=(S,E,W,H,t2,h_)
            else: S,_,pl=A[s]; E=khuyu(S,W0,pl,DS[s][i]); H,t2,tw=ban_tay(M,S,E,W0,Z,s,1.,i); res[s]=(S,E,W0,H,t2,0.)
        return Z,O,res
    CO={s:np.zeros((n,len(TH))) for s in 'rl'}; ga=lambda y,sg:np.convolve(np.pad(y,12,'edge'),(lambda w:w/w.sum())(np.exp(-.5*(np.arange(-12,13)/sg)**2)),'valid')
    for lan in range(2):                                         # quy hoach dong: xoay khuyu de cang tay khong van, khong cham than
        for i in range(n):
            M=than(i); Z,O,res=giai(i,M); xt=F['xt'](tt[i])
            for s in 'rl':
                S,E,W,H,t2,h_=res[s]; pl=dich_tay(i,M,s)[2]; pr=[(O+Z*q_) for q_ in np.linspace(ZB,ZT,13)]
                for j,th in enumerate(TH):
                    Ej=khuyu(S,W,pl,th); kc=min(cot(M,Ej),cot(M,(Ej+W)/2)+.02); tw=xoan(M,S,Ej,W,nam_(Z*SG[j],(W-Ej).normalized(),s),s)[0] if h_>.3 and xt<.7 else 0
                    CO[s][i,j]=(max(0,abs(tw)-60)/12)**2*(1-xt)+(SG[j]<0)*(.25+1e4*(P[i]['g']>.5))+(th/75)**2+(max(0,.19-kc)/.03)**2+(max(0,.06-Ej.z)/.02)**2+(max(0,.17-dau_(M,Ej,Ej.lerp(W,.33),Ej.lerp(W,.66),(S+Ej)/2))/.03)**2+(P[i]['g']>.98)*(th/8)**2
        for s in 'rl':
            dth=(TH[:,None]-TH[None]+180)%360-180; ph=(dth/14.)**2*.7+(np.abs(dth)>100)*50+(SG[:,None]!=SG[None])*(9 if s=='r' else 3); CO[s][0]+=1e6*(moc is not None)*(SG!=(moc[0][s+'sg'] if moc else 1)); CO[s][-1]+=1e6*(moc is not None)*(SG!=(moc[1][s+'sg'] if moc else 1)); c_=CO[s][0].copy(); bk=np.zeros(CO[s].shape,int)
            for i in range(1,n): t_=c_[None]+ph; bk[i]=t_.argmin(1); c_=t_.min(1)+CO[s][i]
            j=int(c_.argmin()); a_=[j]
            for i in range(n-1,0,-1): j=int(bk[i][j]); a_.append(j)
            y=np.degrees(np.unwrap(np.radians(TH[np.array(a_[::-1])]))); DS[s]=ga(y,2.); SI[s]=SG[np.array(a_[::-1])]
            if moc:
                for k_,g_ in ((0,moc[0][s]),(n-1,moc[1][s])): e_=(g_-DS[s][k_]+180)%360-180; w_=np.array([sm(1-abs(i-k_)/min(12,n-1)) for i in range(n)]); DS[s]=DS[s]+e_*w_
        if lan==0:                                               # nang than neu goi/khuyu/dau thap hon san
            for i in range(n): M=than(i); lo=min([M[k].translation.z-r for k,r in(('head',.12),('chest',.14),('pelvis',.13))]); NA[i]=max(0,-lo)
            NA=ga(np.array([NA[max(0,i-2):i+3].max() for i in range(n)]),1.5)
    for i in range(n): giai(i,than(i))                           # do van + gap co tay tho, roi lam muot theo thoi gian
    TW_={}
    for s in 'rl':
        a_=np.array([x[0] for x in RAW[s]]); q=np.array([x[1] for x in RAW[s]]); y=ga(a_,2.4); q=np.stack([ga(q[:,k],1.8) for k in range(4)],1); q/=np.linalg.norm(q,axis=1,keepdims=True)
        if 1:
            for k_,m_ in ((0,moc[0] if moc else {s+'tw':a_[0],s+'sw':RAW[s][0][1]}),(n-1,moc[1] if moc else {s+'tw':a_[-1],s+'sw':RAW[s][-1][1]})): w_=np.array([sm(1-abs(i-k_)/min(12,n-1)) for i in range(n)]); y=y+(m_[s+'tw']-y[k_])*w_; q=q*(1-w_[:,None])+np.array(m_[s+'sw'])[None]*w_[:,None]
            q/=np.linalg.norm(q,axis=1,keepdims=True)
        TW_[s]=(y,q)
    TW=TW_
    # ---- ghi xuong
    BN={}
    for i,t in enumerate(tt):
        o=P[i]; RR=o['R']; M=than(i); Z,O,res=giai(i,M); dz=V((0,0,NA[i]-HA[i])); KN,HP,AN,bg,bn={},{},{},{},{}
        for s in 'rl':
            hp=o['hp']+dz+o['HJ'][s]; an=o['an'][s]+(dz if o['wi'][s]<.5 else V()); 
            if o['wi'][s]<1: an.z=max(an.z,GD*.9)
            Fk=RR['pelvis']@V((0,-1,0)); fo=Rz(o['yf'][s])@V((0,-1,0)); v=an-hp; pg=Fk*.55+fo*.45+RR['pelvis']@V(((-.12 if s=='r' else .12),0,0)); pg=pg-v*(pg.dot(v)/v.length_squared)
            if pg.length<.12: pg=V((0,0,1))-v*(v.z/v.length_squared)
            pg.normalize()
            if s in o['pole']: q,w=o['pole'][s]; q=q-v*(q.dot(v)/v.length_squared); pg=(pg*(1-w)+q.normalized()*w) if q.length>.05 else pg
            if v.length>LL*.998: an=hp+v*(LL*.998/v.length); so['hut'].append((round((v.length-LL)*100,1),t,s)) if o['wi'][s]==1 else None
            KN[s]=ik(hp,an,l1,l2,pg)
            if KN[s].z<.065:                                     # goi cham san: dua goi ra truoc cho khoi lun
                u=v.normalized(); c0=hp+u*((KN[s]-hp).dot(u)); r_=(KN[s]-c0); lo_=.065-c0.z; e2=V((0,0,1))-u*u.z; e2.normalize(); e1=u.cross(e2); R0=r_.length; q=max(-1,min(1,lo_/(R0*max(.05,e2.z)))); sgn=1 if r_.dot(e1)>=0 else -1; KN[s]=c0+(e2*q+e1*sgn*math.sqrt(1-q*q))*R0
            HP[s]=hp; AN[s]=an; b_=-(an-hp).cross(KN[s]-(hp+an)/2); bg[s]=b_ if b_.length>1e-5 else -(an-hp).cross(pg); so['goi'].append((round(180-math.degrees((hp-KN[s]).angle(an-KN[s]))),t))
        for s in 'lr':
            S,E,W,H,t2,h_=res[s]; b_=(W-S).cross(E-(S+W)/2); b_=b_.normalized()*min(1,b_.length/.02) if b_.length>1e-6 else V(); b0=BN.get(s); b_=b_+b0*.35 if b0 is not None else b_; bn[s]=b_.normalized() if b_.length>1e-6 else V((1,0,0)); BN[s]=bn[s]; so['van'].append((round(t2),t,s))
            if h_>=.999: so.setdefault('doi',[]).append((t,s,SI[s][i])) if i and SI[s][i]!=SI[s][i-1] else None; so['tayL'].append((round((W+H@GR[s]-O-Z*(F['gL'](t) if s=='l' and F['own'](t)<.02 else F['tR'](t))).length*100,1),t,s))
        c_=M['chest'].translation.copy(); VEL=VEL*.8+((c_-last)*60 if last else V())*.2; last=c_; Fw=RR['chest']@V((0,-1,0)); lon=max(0,min(1,.5-(RR['pelvis']@V((0,0,1))).z)); rs=max(0,min(1,(RR['pelvis']@V((0,-1,0))).z*-1.2))
        for k in ORD:
            if k in M and not k.startswith('upperarm'): continue
            if k not in M: fk(M,k)
            s=k[-1]; h=k.split('_')[0]; h_=res[s][5] if s in 'rl' and h in('index','middle','ring','pinky','thumb','hand') else 0
            if k in('upperarm_l','upperarm_r'): xoay(M,k,res[s][1]-M[k].translation,bn[s])
            elif k in('lowerarm_l','lowerarm_r'): xoay(M,k,res[s][2]-M[k].translation,bn[s])
            elif k in('hand_r','hand_l'): M[k]=Mx.Translation(M[k].translation)@(res[s][3]@REST[k].to_3x3()).to_4x4()
            elif h in('index','middle','ring','pinky'):
                xt=F['xt'](t); gr=GR[s]; fd=(tl('hand_'+s)-hd('hand_'+s)).normalized(); pn=gr-fd*gr.dot(fd); ax=fd.cross(pn).normalized(); mo=.32+(.68-.18*xt)*h_; cg={'01':48,'02':57,'03':36}[k.split('_')[1]]*mo; p=M[k]; aw=(M['hand_'+s].to_3x3()@REST['hand_'+s].to_3x3().inverted())@ax; M[k]=Mx.Translation(p.translation)@(Mx.Rotation(rad(cg),3,aw)@p.to_3x3()).to_4x4()
            elif h=='thumb' and h_>.5:
                H3=M['hand_'+s].to_3x3()@REST['hand_'+s].to_3x3().inverted(); d=M[k].to_3x3()@V((0,1,0)); g_=M['hand_'+s].translation+H3@GR[s]; Zt=H3@V((0,-1,0)); e_=g_+Zt*((M[k].translation-g_).dot(Zt)+.012); r=e_-M[k].translation; r=(r-Zt*r.dot(Zt)); w=(.15,.5,.75)[int(k.split('_')[1])-1]; aim(M,k,d*(1-w)+(r.normalized()*.8+Zt*.45*(1 if d.dot(Zt)>0 else -1))*w)
            elif k in('thigh_l','thigh_r'): xoay(M,k,KN[s]-M[k].translation,bg[s])
            elif k in('calf_l','calf_r'): xoay(M,k,AN[s]-M[k].translation,bg[s])
            elif k in('foot_l','foot_r'):
                wi=max(sm(o['wi'][s]*1.12),0); q1=(Rz(o['yf'][s])@Mx.Rotation(rad(o['pit'][s]),3,'X')@REST[k].to_3x3()).to_quaternion(); q2=(M[k].to_3x3()@REST[k].to_3x3().inverted()@Mx.Rotation(rad(28),3,'X')@REST[k].to_3x3()).to_quaternion(); q1=q1 if q1.dot(q2)>0 else -q1; M[k]=Mx.Translation(M[k].translation)@q2.slerp(q1,wi).to_matrix().to_4x4()
            elif k in('ball_l','ball_r'):
                pt=max(0,min(76,o['pit'][s]))*sm(o['wi'][s]*1.12)
                if pt>1: M[k]=Mx.Translation(M[k].translation)@(Mx.Rotation(rad(-pt),3,Rz(o['yf'][s])@V((1,0,0)))@M[k].to_3x3()).to_4x4()
            elif k.startswith('skirt_'):
                _,w,k_=k.split('_'); k_=int(k_); L_={'l':'l','fl':'l','bl':'l','r':'r','fr':'r','br':'r','b':None}[w]; dx={x:((KN[x]-HP[x]) if k_<=1 else (AN[x]-KN[x])).normalized() for x in 'lr'}; d=dx[L_] if L_ else (dx['l']+dx['r'])*.5; rst=RR['pelvis']@(REST[k].to_3x3()@V((0,1,0))); dn=RR['pelvis']@V((0,0,-1)); kq={'fl':.85,'fr':.85,'l':.6,'r':.6}.get(w,.45); kq=kq+(.8-kq)*lon*.8; dd=d*kq+(V((0,0,-1))*(1-lon*.75)+dn*lon*.5)*(1-kq)+(rst-dn*rst.dot(dn))*(.5-.25*lon)+VEL*-.035; vz=M[k].translation.z; ln=(tl(k)-hd(k)).length; dd.normalize(); KEY.setdefault(k,dd); KEY[k]=(KEY[k]*.65+dd*.35).normalized(); dd=KEY[k].copy()
                if vz+dd.z*ln<.02: dd.z=min(.95,max(-1,(.02-vz)/ln)); xy=V((dd.x,dd.y,0)); xy=xy.normalized() if xy.length>.01 else V((rst.x,rst.y,0)).normalized(); h0=math.sqrt(max(0,1-dd.z**2)); dd=V((xy.x*h0,xy.y*h0,dd.z))
                aim(M,k,dd)
            elif k.startswith('cape_') or k.startswith('chain_back'):
                k_=int(k[-2:]); base=M[k].to_3x3()@V((0,1,0)); dd=base*(.25+.9*lon)+V((0,0,-1))*(1-.55*lon)+VEL*-.07*(.6+.12*k_)-Fw*.10; vz=M[k].translation.z; ln=(tl(k)-hd(k)).length; dd.normalize(); KEY.setdefault(k,dd); KEY[k]=(KEY[k]*.7+dd*.3).normalized(); dd=KEY[k].copy()
                if vz+dd.z*ln<.03: dd.z=min(.9,max(-1,(.03-vz)/ln)); xy=V((dd.x,dd.y,0)); xy=xy.normalized() if xy.length>.01 else V((1,0,0)); h0=math.sqrt(max(0,1-dd.z**2)); dd=V((xy.x*h0,xy.y*h0,dd.z))
                aim(M,k,dd)
        for s in 'lr': t_,p='lowerarm_twist_01_'+s,'lowerarm_'+s; M[t_]=M[p]@Mx.Rotation(rad(res[s][4])*.6,4,'Y')@rel[t_]
        for k in ORD:
            bm=rel[k].inverted()@(M[B[k].parent.name].inverted()@M[k]) if B[k].parent else rel[k].inverted()@M[k]; q=bm.to_quaternion()
            if k in QA and q.dot(Q(QA[k][-1]))<0: q.negate()
            QA.setdefault(k,[]).append(list(q))
            if k=='pelvis': PL.append(bm.translation.copy())
        GG.append((O,Z.normalized())); so['mui'].append((round(min((O+Z*ZT).z,(O+Z*ZB).z)*100),t))
    for tn,t0,t1 in cat:
        act=bpy.data.actions.new(tn); act.use_fake_user=True; arm.animation_data.action=act; ar=bpy.data.actions.new('Giao_'+tn); ar.use_fake_user=True; rx.animation_data.action=ar; i0=int(round((t0-a)*2)); x0=qg=None
        for i in range(i0,int(round((t1-a)*2))+1):
            f=i-i0
            for k in ORD:
                bs[k].rotation_quaternion=QA[k][i]; bs[k].keyframe_insert('rotation_quaternion',frame=f)
                if k=='pelvis': bs[k].location=PL[i]; bs[k].keyframe_insert('location',frame=f)
            O,Z=GG[i]; x=x0 if x0 is not None else V((0,0,1)); x=(x-Z*x.dot(Z)).normalized(); x0=x; q=Mx((x,Z.cross(x),Z)).transposed().to_quaternion(); q=q if qg is None or q.dot(qg)>0 else -q; qg=q; rx.location=O; rx.rotation_quaternion=q; rx.keyframe_insert('location',frame=f); rx.keyframe_insert('rotation_quaternion',frame=f)
    v=sorted(so['van']); print('CK',ten,'%.2f s'%((n-1)/60),'| ha hong cm %.0f nang %.0f'%(HA.max()*100,NA.max()*100),'luc',tt[int(HA.argmax())],'| van tay',v[0],v[-1],'| goi',min(so['goi']),max(so['goi']),'| mui thap',min(so['mui']),'| tay roi can cm',sorted(so['tayL'])[-4:],'| doi chieu nam',so.get('doi'),'| chan hut',sorted(so['hut'])[-3:]); return lambda t:(lambda i:{'ha':float(HA[i]-NA[i]),**{s:float(DS[s][i]) for s in 'rl'},**{s+'sg':float(SI[s][i]) for s in 'rl'},**{s+'tw':float(TW[s][0][i]) for s in 'rl'},**{s+'sw':list(TW[s][1][i]) for s in 'rl'}})(int(round((t-a)*2)))
g_=lam('Chuoi',160,331,TL,[('Chuoi',160,331),('Danh1',160,187),('Danh2',187,233),('Danh3',233,270),('Mua',270,331)])
for tn,tk,D_,m0,m1 in (('Ve1',VE1,17,187,331),('Ve2',VE2,15,233,331),('Vao3',VAO3,8,160,233)): lam(tn,0,D_,tk,[(tn,0,D_)],(g_(m0),g_(m1)))
[setattr(m,'show_viewport',True) for m in sk.modifiers]
with bpy.data.libraries.load(KN_+"Knight_Full.blend") as (a,b): b.objects=["Toc"]
h=b.objects[0]; h.parent=None; h.modifiers.clear(); h.matrix_world=Mx.Identity(4); h.name="Toc_xem"; bpy.context.scene.collection.objects.link(h); h.data.transform(Mx.Scale(.01,4)); h.data.update(); md=h.modifiers.new("a",'ARMATURE'); md.object=arm; h.hide_render=h.hide_viewport=False
bi=[i for i,m in enumerate(sk.data.materials) if m.name=='Body']; bm_=bmesh.new(); bm_.from_mesh(sk.data); bmesh.ops.delete(bm_,geom=[f for f in bm_.faces if f.material_index in bi and .55<f.calc_center_median().z<1.07 and f.calc_center_median().y>.02],context='FACES'); bm_.to_mesh(sk.data); bm_.free()
sc=bpy.context.scene; sc.render.fps=60; sc.frame_start=0; bpy.ops.wm.save_as_mainfile(filepath=R+"anims/giao/tmp/moi/Danh.blend",copy=True); print('CK xong',round(time.time()-clk,1),'s')
