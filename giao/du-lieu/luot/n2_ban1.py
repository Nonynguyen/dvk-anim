"""4 cu ne cam giao: Ne_lui (lon lui), Ne_toi (lon toi), Ne_trai, Ne_phai (nhay ne). Theo spear-dash.mp4. Huong toi = -Y, may quay o phia -X (ben phai nguoi).
blender -b Knight_Rig.blend -P n2_dung.py. Dung lai phan dau cua l2_dung.py"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
R=DVK+"/"; _s=open(R+'anims/giao/script/l2_dung.py',encoding='utf-8').read(); exec(_s[:_s.index("LOG={}")])
D=np.load(R+'anims/giao/tmp/luot/dc.npz'); FV=D['f'].astype(float); K=D['k'].copy(); SWP=np.arange(26)
for a,b in((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14),(15,16),(20,21),(22,23),(24,25)): SWP[a],SWP[b]=b,a
for i,f in enumerate(FV):
    if f>=122: K[i]=K[i,SWP]                                     # nhan trai/phai bi dao sau cu lon thu hai
pv=lambda x,u,c:V((-c,-x,u))                                     # truc anh: phai, len, ve phia may
def pchip(xs,ys):
    x=np.array(xs,float); y=np.array(ys,float); h=np.diff(x); d=np.diff(y)/h; m=np.zeros_like(y)
    for i in range(1,len(x)-1):
        if d[i-1]*d[i]>0: w1,w2=2*h[i]+h[i-1],h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    def f(t):
        t=min(max(t,x[0]),x[-1]); i=int(min(max(np.searchsorted(x,t)-1,0),len(h)-1)); u=(t-x[i])/h[i]; return float(y[i]*(1+2*u)*(1-u)**2+m[i]*h[i]*u*(1-u)**2+y[i+1]*u*u*(3-2*u)+m[i+1]*h[i]*u*u*(u-1))
    return f
kk_=lambda d:pchip([a for a,_ in d],[b for _,b in d])
def muot(t,y,s): 
    def f(x): w=np.exp(-.5*((t-x)/s)**2)+1e-12; return float((w*y).sum()/w.sum())
    return f
def goc2(i,j,a,b,s=.75):                                         # goc chi trong anh: 0 = chuc xuong, + = sang phai anh
    m=(FV>=a-1)&(FV<=b+1); v=(K[:,j]-K[:,i])[m]; return muot(FV[m],np.unwrap(np.arctan2(v[:,0],v[:,1])),s)
hc=lambda a,c=0.:pv(math.sin(a)*math.sqrt(1-c*c),-math.cos(a)*math.sqrt(1-c*c),c)
GF={s:V((THU[s].x,THU[s].y,GD)) for s in 'rl'}; Rg=lambda k:nga(THU['ng'],DOC[k],THU['yh'] if k=='pelvis' else THU['yc']); zg=THU['z']
CURL={'pelvis':-.4,'spine_01':0.,'spine_02':.22,'chest':.5,'neck':.8,'head':1.05}
def quat(M_): return M_.to_quaternion()
def tron(A_,B_,w): a,b=quat(A_),quat(B_); b=b if a.dot(b)>0 else -b; return a.slerp(b,w).to_matrix()
CLIP={}
# khoa: th = goc than (do, + nga sang phai anh), ps = huong mat (0 toi, -90 ve may, -180 lui), cu = do cuon lung, z = cao khop hong, x = quang di, g = trong so the thu, tr = ban chan dat dat
CLIP['Ne_lui']=dict(t=(47,110),fk=(54,79.5),th=[(47,0),(50,-5),(52,-9),(54,-28),(56,-58),(60,-70),(65,-82),(67,-93),(68,-107),(70,-141),(72,-222),(74,-268),(76,-280),(78,-284),(81,-285),(85,-304),(88,-329),(91,-352),(95,-362),(110,-360)],
 ps=[(47,-50),(50,-75),(53,-125),(56,-155),(65,-180),(75,-180),(78,-95),(81,-18),(88,-22),(95,-35),(104,-50),(110,-50)],cu=[(47,0),(52,14),(56,-12),(63,-6),(66,15),(69,48),(72,78),(74,66),(76,48),(79,28),(83,26),(88,18),(95,2),(110,0)],
 z=[(47,.816),(50,.62),(52,.58),(54,.68),(56,.80),(60,.93),(64,.95),(67,.90),(70,.70),(72,.40),(74,.22),(76,.20),(78,.36),(81,.64),(85,.71),(88,.79),(92,.88),(96,.90),(103,.85),(110,.816)],
 x=[(47,0),(50,.03),(52,-.08),(54,-.33),(60,-1.15),(66,-1.85),(70,-2.25),(74,-2.62),(78,-2.92),(82,-3.0),(110,-3.0)],dich=(-3.0,0),
 g=[(47,1),(50,.35),(53,0),(97,0),(108,1),(110,1)],
 tr=dict(r=[(47,52,'dau'),(80,90,(-3.06,.13,-12)),(95,110,'cuoi')],l=[(47,52.8,'dau'),(80.5,95,(-2.96,-.13,0)),(101,110,'cuoi')]),
 giao=[(50,(-.80,-.42,.42)),(52,(-.86,-.28,.42)),(53,(-.80,.02,.6)),(54,(-.66,.24,.71)),(55.5,(-.38,.47,.80)),(58,(-.14,.50,.85)),(63,(-.20,.48,.85)),(65,(-.27,.42,.86)),(68,(-.40,.22,.89)),(70,(-.18,.03,.98)),(72,(.18,.0,.98)),(74,(.45,-.02,.89)),(76,(.50,.08,.86)),(78,(.34,.28,.90)),(81,(-.05,-.10,.99)),(85,(.03,-.30,.95)),(88,(.10,-.36,.93)),(89,(.34,-.33,.88)),(91,(.70,-.18,.69)),(93,(.86,.28,.42)),(95,(.72,.62,.32)),(98,(.66,.64,.40)),(101,(.52,.55,.65)),(103,(.22,.30,.93)),(105,(-.25,-.08,.96)),(107,(-.60,-.38,.70))])
CLIP['Ne_toi']=dict(t=(108,148),fk=(113.6,125.5),th=[(108,3),(111,8),(113,47),(115,82),(116,99),(117,127),(119,190),(122,266),(125,296),(127,315),(130,331),(133,344),(136,354),(141,361),(148,360)],
 ps=[(108,-50),(111,-28),(113,-4),(119,0),(121,-25),(123,-95),(125,-138),(128,-125),(132,-95),(137,-65),(143,-50),(148,-50)],cu=[(108,0),(111,12),(113,-4),(115,0),(117,38),(119,78),(121,66),(123,42),(126,34),(130,22),(136,5),(148,0)],
 z=[(108,.816),(110,.72),(111,.70),(113,.92),(115,1.10),(116,1.0),(117,.84),(119,.44),(121,.21),(122,.20),(124,.40),(126,.56),(128,.74),(131,.86),(136,.86),(142,.825),(148,.816)],
 x=[(108,0),(111,.05),(112,.16),(113,.42),(115,1.02),(117,1.52),(119,1.95),(122,2.48),(125,2.80),(128,2.95),(133,3.0),(148,3.0)],dich=(3.0,0),
 g=[(108,1),(110.5,.4),(112.5,0),(131,0),(142,1),(148,1)],
 tr=dict(r=[(108,110.8,'dau'),(126.5,148,'cuoi')],l=[(108,112.0,'dau'),(126,148,'cuoi')]),
 giao=[(110,(-.74,-.55,.38)),(111.5,(-.76,-.48,.44)),(113,(-.60,.20,.77)),(115,(-.32,-.10,.94)),(117,(-.36,-.05,.93)),(119,(-.50,.02,.86)),(122,(-.12,.14,.98)),(124,(-.25,.04,.97)),(126,(-.52,-.10,.85)),(128,(-.66,-.30,.69)),(131,(-.72,-.42,.55)),(134,(-.80,-.28,.52)),(138,(-.78,-.34,.50))])
CLIP['Ne_trai']=dict(t=(149,182),nhay=(156,165),x=[(149,0),(152,0),(155,.22),(157,.52),(160,.98),(163,1.45),(166,1.86),(169,1.98),(182,2.0)],truc=-1,dich=(0,-2.0),
 z=[(149,.816),(151,.70),(152.5,.64),(154,.76),(156,.90),(158,1.02),(160.5,1.08),(163,1.0),(165,.84),(168,.64),(171,.62),(175,.72),(179,.80),(182,.816)],th=[(149,0),(152,-7),(156,-4),(162,0),(168,-7),(176,-1),(182,0)],cu=[(149,0),(152,16),(157,2),(162,4),(168,18),(175,6),(182,0)],
 co=dict(r=[(156,(-.16,.80)),(160,(-.10,.79)),(163,(-.20,.76))],l=[(157,(.17,.78)),(160,(.08,.76)),(163,(.12,.80))]),nga=[(149,0),(152,-7),(156,9),(161,2),(166,-9),(172,-3),(182,0)],
 bay=dict(r=(155.2,166.4),l=(154.8,165.6)),giao=[],nang=[(149,0),(152,3),(156,-6),(160,-3),(164,5),(168,7),(174,3),(182,0)])
CLIP['Ne_phai']=dict(t=(181,212),nhay=(185,193),x=[(181,0),(184,0),(185,.18),(187,.62),(190,1.28),(193,1.82),(196,1.98),(212,2.0)],truc=1,dich=(0,2.0),
 z=[(181,.816),(183,.68),(184,.63),(185,.80),(187,1.06),(189,1.14),(191,1.06),(193,.86),(196,.63),(201,.60),(205,.68),(209,.79),(212,.816)],th=[(181,0),(184,-2),(188,2),(193,-4),(199,4),(203,4),(209,1),(212,0)],cu=[(181,0),(184,16),(187,0),(191,3),(196,13),(203,9),(209,2),(212,0)],
 co=dict(r=[(185,(-.14,.80)),(188,(-.08,.79)),(191,(-.10,.80))],l=[(186,(.17,.78)),(188,(.16,.62)),(190,(.24,.60)),(192,(.34,.76))]),nga=[(181,0),(184,7),(187,-9),(190,-3),(195,9),(203,4),(212,0)],
 bay=dict(r=(184.4,193.0),l=(184.6,193.0)),giao=[],nang=[(181,0),(184,3),(187,-7),(190,-5),(193,4),(197,7),(204,2),(212,0)])
RO=[('head',.105,.06),('chest',.13,.10),('spine_01',.12,0),('pelvis',.12,0)]
def san_giao(O,Z):                                               # khong cho mui/chuoi giao xuong duoi san
    h=V((Z.x,Z.y,0)); h=h.normalized() if h.length>1e-4 else pv(0,0,1); lo=(.05-O.z)/ZT; hi=(.05-O.z)/ZB; q=min(max(Z.z,max(-.97,lo)),min(.97,hi)) if O.z>.05 else 0; return (h*math.sqrt(1-q*q)+V((0,0,q))).normalized()
def van_tay(M,S,E_,W_,H):
    m={k:M[k] for k in M}; b_=(W_-S).cross(E_-(S+W_)/2); b_=b_.normalized() if b_.length>1e-7 else V((1,0,0)); xoay(m,'upperarm_r',E_-m['upperarm_r'].translation,b_); fk(m,'lowerarm_r'); xoay(m,'lowerarm_r',W_-m['lowerarm_r'].translation,b_)
    hm_=H@REST['hand_r'].to_3x3(); loc=(m['lowerarm_r'].to_3x3().inverted()@hm_)@(REST['lowerarm_r'].inverted()@REST['hand_r']).to_3x3().inverted(); q=loc.to_quaternion(); return (math.degrees(2*math.atan2(q.y,q.w))+180)%360-180
def quay_khuyu(S,E_,W_,g): ax=(W_-S).normalized(); return S+Mx.Rotation(rad(g),3,ax)@(E_-S)
def sau_giao(Z,e):                                             # nghieng giao ve phia may / ra xa, giu nguyen huong tren hinh
    if abs(e)<.01: return Z
    m=V((Z.x*0,Z.y,Z.z)); m=m.normalized() if m.length>.05 else V((0,0,1)); a=math.atan2(-Z.x,V((0,Z.y,Z.z)).length)+rad(e); a=min(1.35,max(-1.35,a)); return m*math.cos(a)+V((-1,0,0))*math.sin(a)
def cach(p,a,b): d=b-a; return (p-a-d*min(1,max(0,(p-a).dot(d)/d.length_squared))).length
LOG2=[]
def lam(ten):
    c=CLIP[ten]; a,b=c['t']; roll='fk' in c; n=int((b-a)*2)+1; tt=[a+i/2 for i in range(n)]; act=bpy.data.actions.new(ten); act.use_fake_user=True; arm.animation_data.action=act; ar=bpy.data.actions.new('Giao_'+ten); ar.use_fake_user=True; rx.animation_data.action=ar
    fz,fx,fth,fcu=kk_(c['z']),kk_(c['x']),kk_(c['th']),kk_(c['cu'])
    gk=[(a,zg)]+[(t,pv(*v).normalized()) for t,v in c['giao']]+[(b,zg)]
    def fg(t):
        j=max(i for i,(q,_) in enumerate(gk) if q<=t); j=min(j,len(gk)-2); u=(t-gk[j][0])/(gk[j+1][0]-gk[j][0]); return Q().slerp(gk[j][1].rotation_difference(gk[j+1][1]),u)@gk[j][1]
    ZS=np.array([list(fg(t)) for t in tt]); q=np.pad(ZS,((4,4),(0,0)),'edge'); w_=np.exp(-.5*(np.arange(-4,5)/1.5)**2); w_/=w_.sum(); ZS=np.stack([np.convolve(q[:,k],w_,'valid') for k in range(3)],1); ZS[0]=ZS[-1]=np.array(zg)
    if roll:
        fps,fgw=kk_(c['ps']),kk_(c['g']); DG={s:[goc2(*p,a,b) for p in q] for s,q in dict(r=((12,14),(14,16),(6,8),(8,10)),l=((11,13),(13,15),(5,7),(7,9))).items()}
    else: fna=kk_(c['nang']); Rn=lambda t:Mx.Rotation(rad(fna(t)),3,pv(0,0,1)); ZS=np.array([list(Rn(t)@zg) for t in tt]); fn=kk_(c['nga']); DG={'l':[goc2(5,7,a,b),goc2(7,9,a,b)]}; wt=lambda t:sm((t-a)/4.)*sm((b-t)/9.)
    dich=pv(c['dich'][0],0,c['dich'][1]); lq={}; qg=None; VEL=V(); last=None; KEY={}; P=[]; hm=(hd('thigh_r')+hd('thigh_l'))/2-hd('pelvis')
    for i,t in enumerate(tt):                                    # ---- tu the
        o={}; th,cu=fth(t),fcu(t)
        if roll: gw=fgw(t); Rb=Mx.Rotation(rad(th),3,'X')@Rz(fps(t)); RR={k:tron(Rb@Mx.Rotation(rad(cu*w),3,'X'),Rg(k),gw) for k,w in CURL.items()}; hp=pv(fx(t),fz(t),0)
        else:
            tr_=c['truc']; gw=1; RR={}; N_=Mx.Rotation(rad(th),3,'X')@Mx.Rotation(rad(fn(t)*-1),3,'Y')
            for k,w in CURL.items(): RR[k]=N_@Rg(k)@Mx.Rotation(rad(cu*w),3,'X')
            hp=pv(0,fz(t),tr_*fx(t))
        q=wt(t) if not roll else 0; RR['head']=tron(RR['head'],nga(THU['ng'],.3,-22),.65 if not roll else gw); o['R']=RR; o['hp']=hp
        HJ={s:hp+RR['pelvis']@(hd('thigh_'+s)-hd('pelvis')-hm) for s in 'rl'}; o['HJ']=HJ; o['an']={}; o['wi']={}; o['kn']={}; o['yf']={}; o['ld']={}
        for s in 'rl':
            if roll:
                sg=1 if s=='r' else -1; lat=RR['pelvis']@V((-sg,0,0)); d1=(hc(DG[s][0](t))+lat*.10).normalized(); d2=(hc(DG[s][1](t))+lat*.05).normalized(); K_=HJ[s]+d1*l1; A_=K_+d2*l2; tg=None; wi=0.; yf=THU['f'+s]; T=[(x0,x1,(GF[s].copy() if p=='dau' else GF[s]+dich if p=='cuoi' else pv(p[0],GD,p[1])),(THU['f'+s] if isinstance(p,str) else p[2])) for x0,x1,p in c['tr'][s]]
                for j,(x0,x1,p,yy) in enumerate(T):
                    if x0<=t<=x1: tg,wi,yf=p.copy(),1.,yy
                    elif j+1<len(T) and x1<t<T[j+1][0]:
                        y0,p2,y2=T[j+1][0],T[j+1][2],T[j+1][3]
                        if y0-x1<9: u=(t-x1)/(y0-x1); tg=p.lerp(p2,sm(u)); tg.z+=.09*math.sin(math.pi*u); wi=1.; yf=yy+(y2-yy)*sm(u)
                        elif t-x1<3.5: tg=p.copy(); wi=1-sm((t-x1)/3.5); yf=yy
                        elif y0-t<3.: tg=p2.copy(); wi=1-sm((y0-t)/3.); yf=y2
                AN=A_.lerp(tg,wi) if tg else A_; o['an'][s]=AN; o['wi'][s]=wi; o['kn'][s]=K_; o['yf'][s]=yf
            else:
                b0,b1=c['bay'][s]; o['yf'][s]=THU['f'+s]; o['kn'][s]=None; o['wi'][s]=1. if t<=b0 or t>=b1 else 1-min(1,(t-b0)/2,(b1-t)/2)
                if t<=b0: AN=GF[s].copy()
                elif t>=b1: AN=GF[s]+dich
                else:
                    ks=c['co'][s]; e0=GF[s]-V((0,-pv(0,0,0).y,0)); fa,fb=kk_([(b0,-GF[s].y)]+[(q_,v[0]) for q_,v in ks]+[(b1,-GF[s].y)]),kk_([(b0,fz(b0)-GD)]+[(q_,v[1]) for q_,v in ks]+[(b1,fz(b1)-GD)]); cf=kk_([(b0,-GF[s].x-c['truc']*fx(b0)),((b0+b1)/2,.03 if s=='r' else -.03),(b1,-GF[s].x+c['truc']*(2.0-fx(b1)))]); AN=pv(fa(t),max(GD,hp.z-fb(t)),c['truc']*fx(t)+cf(t))
                o['an'][s]=AN
        o['gw']=gw; P.append(o)
    HA=np.zeros(n); QA={}; PL=[]; GH=[]
    for i,o in enumerate(P):
        for s in 'rl':
            if o['wi'][s]>.6: v=o['an'][s]-o['HJ'][s]; HA[i]=max(HA[i],(o['HJ'][s].z-o['an'][s].z)-math.sqrt(max(.01,(.992*LL)**2-v.xy.length_squared)))
    q=np.pad(HA,8,'edge'); q=np.array([q[max(0,j-3):j+4].max() for j in range(len(q))]); w_=np.exp(-.5*(np.arange(-5,6)/2.)**2); HA=np.convolve(q,w_/w_.sum(),'same')[8:-8]
    NA=np.zeros(n); so=dict(goi=[],roi=[],lat=0,van=[],vat=[],ch=[],nang=0)
    DK=np.zeros(n); DE=np.zeros(n); g1,g2=np.meshgrid(np.arange(-150,151,15.),np.arange(-75,76,15.),indexing='ij'); GG,EE=g1.ravel(),g2.ravel(); CO=np.zeros((n,len(GG)))
    for luot in (0,1,2):
      lq={}; qg=None; last=None; VEL=V(); KEY={}
      for i,t in enumerate(tt):
        o=P[i]; M={}; dz=V((0,0,NA[i]-HA[i])); RR=o['R']; pz=o['hp']+dz-RR['pelvis']@hm; TGm=dict(RR); TGm['root']=Mx.Identity(3)
        for k in ('root','pelvis','spine_01','spine_02','chest','neck','head','clavicle_l','clavicle_r','upperarm_l','upperarm_r'): fk(M,k,TGm,pz)
        E,W={},{}; gw=o['gw']
        for s in 'rl':
            S=M['upperarm_'+s].translation; ug,vg_=THU['u'+s],THU['v'+s]; lat=RR['chest']@V((-1 if s=='r' else 1,0,0))
            if roll: u=(hc(DG[s][2](t))+lat*.28).normalized(); v=(hc(DG[s][3](t))+lat*.10).normalized(); u=(u*(1-gw)+ug*gw).normalized(); v=(v*(1-gw)+vg_*gw).normalized()
            elif s=='l': q=wt(t); u=(hc(DG['l'][0](t))*q+ug*(1-q)+pv(0,0,.22*q)).normalized(); v=(hc(DG['l'][1](t))*q+vg_*(1-q)+pv(0,0,.48*q)).normalized()
            else: u=Rn(t)@ug; v=Rn(t)@vg_
            E[s]=S+u*la; W[s]=E[s]+v*lb; m_=.10 if s=='r' else .05
            if s=='r' and (W[s]-S).length>.985*(la+lb): v_=W[s]-S; W[s]=S+v_*(.985*(la+lb)/v_.length); E[s]=ik(S,W[s],la,lb,(E[s]-(S+W[s])/2)+RR['chest']@V((0,.02,-.01)))
            if W[s].z<m_ or E[s].z<.06: pE=E[s]-(S+W[s])/2; W[s].z=max(m_,W[s].z); E[s]=ik(S,W[s],la,lb,pE+V((0,0,.05))); W[s]=E[s]+(W[s]-E[s]).normalized()*lb
        t0_,t1_=M['pelvis'].translation,M['neck'].translation; fw_=RR['chest']@V((0,-1,0))
        for s in ('rl' if roll else 'l'):
            def day(p,rr):
                d=t1_-t0_; u_=min(1,max(0,(p-t0_).dot(d)/d.length_squared)); c0=t0_+d*u_; v_=p-c0; lt=RR['chest']@V((-1 if s=='r' else 1,0,0)); v_=v_ if v_.length>.03 else fw_*.03+lt*.02; rr=rr+.085*max(0,v_.normalized().dot(fw_)); return p if v_.length>=rr else c0+v_.normalized()*(v_.length*.25+rr*.75)
            S=M['upperarm_'+s].translation; w1=day(W[s],.25); e1=day(E[s],.215)
            if (w1-W[s]).length+(e1-E[s]).length>1e-4: v_=w1-S; w1=S+v_*min(1,.985*(la+lb)/v_.length); E[s]=ik(S,w1,la,lb,e1-(S+w1)/2); W[s]=w1
        Z=sau_giao(V(ZS[i]).normalized(),DE[i]); H=None
        for _ in range(3): H=nam(Z,(W['r']-E['r']).normalized()); O=W['r']+H@GR['r']-Z*TG; Z=san_giao(O,Z)
        H=nam(Z,(W['r']-E['r']).normalized()); O=W['r']+H@GR['r']-Z*TG
        if luot==1:
            S=M['upperarm_r'].translation; ch0,ch1=M['spine_01'].translation,M['neck'].translation
            if not roll: continue
            Z0=V(ZS[i]).normalized(); hd_=M['head'].translation+RR['head']@V((0,-.02,.09)); pl=M['pelvis'].translation
            for j,(g_,e_) in enumerate(zip(GG,EE)):
                Ej=quay_khuyu(S,E['r'],W['r'],g_); fa_=(W['r']-Ej).normalized(); Zj=sau_giao(Z0,e_); Hj=nam(Zj,fa_); Oj=W['r']+Hj@GR['r']-Zj*TG; Zk=san_giao(Oj,Zj)
                if (Zk-Zj).length>1e-3: Zj=Zk; Hj=nam(Zj,fa_); Oj=W['r']+Hj@GR['r']-Zj*TG
                tw=van_tay(M,S,Ej,W['r'],Hj); kc=cach(Ej,ch0,ch1); be=math.degrees((Hj@(tl('hand_r')-hd('hand_r'))).angle(fa_)); gp=0
                for q_ in np.linspace(ZB,ZT,15): p_=Oj+Zj*q_; gp+=(max(0,.20-cach(p_,pl,ch1))/.05)**2+(max(0,.15-(p_-hd_).length)/.05)**2
                CO[i,j]=(max(0,abs(tw-15)-75)/15)**2+(g_/80)**2+(e_/45)**2+(max(0,.17-kc)/.03)**2+(max(0,.07-Ej.z)/.03)**2+(max(0,be-25)/12)**2+gp
            continue
        if luot==2 and abs(DK[i])>.01: E['r']=quay_khuyu(M['upperarm_r'].translation,E['r'],W['r'],DK[i]); H=nam(Z,(W['r']-E['r']).normalized()); O=W['r']+H@GR['r']-Z*TG
        KN,HP,bg,AN={},{},{},{}
        for s in 'rl':
            hp=o['HJ'][s]+dz; wi=o['wi'][s]; an=o['an'][s]+dz*(1-wi); an.z=max(an.z,GD+.05*(1-wi) if roll else GD) if wi<.99 else an.z; Fk=RR['pelvis']@V((0,-1,0)); fo=Rz(o['yf'][s])@V((0,-1,0)); v_=an-hp; pg=Fk*.5+fo*.5; pg=(pg-v_*(pg.dot(v_)/v_.length_squared)).normalized()
            if o['kn'][s] is not None: pk=(o['kn'][s]+dz)-(hp+an)/2; pk=pk-v_*(pk.dot(v_)/v_.length_squared); so['ch'].append((t,s,pk.normalized().dot((Fk-v_*(Fk.dot(v_)/v_.length_squared)).normalized()) if pk.length>.02 else 1)); pf=(Fk-v_*(Fk.dot(v_)/v_.length_squared)); pole=pg*wi+(pf.normalized()*.10+pk*(1 if pk.dot(pf)>0 else 0))*(1-wi)*4
            else: pole=pg
            KN[s]=ik(hp,an,l1,l2,pole); v=an-hp; an=hp+v*min(1,(LL*.998)/v.length); HP[s]=hp; AN[s]=an; bg[s]=-(an-hp).cross(KN[s]-(hp+an)/2); 
            if bg[s].length<1e-5: bg[s]=-(an-hp).cross(pole)
        if luot==0:                                              # diem thap nhat cua than so voi san
            lo=min([M[k].translation.z+(RR.get(k,Mx.Identity(3))@V((0,0,up))).z-r for k,r,up in RO]+[M['upperarm_'+s].translation.z-.075 for s in 'rl']+[KN[s].z-.06 for s in 'rl']+[E[s].z-.05 for s in 'rl']); NA[i]=max(0,-lo); continue
        for s in 'rl': so['goi'].append(180-math.degrees((HP[s]-KN[s]).angle(AN[s]-KN[s])))
        c_=M['chest'].translation.copy(); VEL=VEL*.8+((c_-last)*60 if last else V())*.2; last=c_; Fw=RR['chest']@V((0,-1,0)); bn={}
        for s in 'lr':
            S=M['upperarm_'+s].translation; b_=(W[s]-S).cross(E[s]-(S+W[s])/2); b0=BN.get(s); b_=b_.normalized()*min(1,b_.length/.02) if b_.length>1e-6 else V()
            if b0 is not None and i: b_=b_+b0*.35
            bn[s]=b_.normalized() if b_.length>1e-6 else V((1,0,0)); BN[s]=bn[s]
        lon=(1-gw) if roll else 0
        for k in ORD:
            if k in M and not k.startswith('upperarm'): continue
            if k not in M: fk(M,k)
            s=k[-1]; h=k.split('_')[0]
            if k in('upperarm_l','upperarm_r'): xoay(M,k,E[s]-M[k].translation,bn[s])
            elif k in('lowerarm_l','lowerarm_r'): xoay(M,k,W[s]-M[k].translation,bn[s])
            elif k=='hand_r': M[k]=Mx.Translation(M[k].translation)@(H@REST[k].to_3x3()).to_4x4(); so['van'].append(math.degrees((H@(tl(k)-hd(k))).angle(W['r']-E['r'])))
            elif h in('index','middle','ring','pinky'):
                gr=GR['r'] if s=='r' else V((-GR['r'].x,*GR['r'].yz)); fd=(tl('hand_'+s)-hd('hand_'+s)).normalized(); pn=gr-fd*gr.dot(fd); ax=fd.cross(pn).normalized(); cg={'01':48,'02':57,'03':36}[k.split('_')[1]]*(1 if s=='r' else .32+.35*lon); p=M[k]; aw=(M['hand_'+s].to_3x3()@REST['hand_'+s].to_3x3().inverted())@ax; M[k]=Mx.Translation(p.translation)@(Mx.Rotation(rad(cg),3,aw)@p.to_3x3()).to_4x4()
            elif h=='thumb' and s=='r':
                H3=M['hand_r'].to_3x3()@REST['hand_r'].to_3x3().inverted(); d=M[k].to_3x3()@V((0,1,0)); g=M['hand_r'].translation+H3@GR['r']; e_=g+Z*((M[k].translation-g).dot(Z)+.012); r=e_-M[k].translation; r=(r-Z*r.dot(Z)); w=(.15,.5,.75)[int(k.split('_')[1])-1]; aim(M,k,d*(1-w)+(r.normalized()*.8+Z*.45*(1 if d.dot(Z)>0 else -1))*w)
            elif k in('thigh_l','thigh_r'): xoay(M,k,KN[s]-M[k].translation,bg[s])
            elif k in('calf_l','calf_r'): xoay(M,k,AN[s]-M[k].translation,bg[s])
            elif k in('foot_l','foot_r'):
                wi=max(sm(o['wi'][s]),1-sm((AN[s].z-GD-.015)/.16)); q1=(Rz(o['yf'][s])@REST[k].to_3x3()).to_quaternion(); q2=(M[k].to_3x3()@REST[k].to_3x3().inverted()@Mx.Rotation(rad(22),3,'X')@REST[k].to_3x3()).to_quaternion(); q1=q1 if q1.dot(q2)>0 else -q1; M[k]=Mx.Translation(M[k].translation)@q2.slerp(q1,wi).to_matrix().to_4x4()
            elif k.startswith('skirt_'):
                _,w,k_=k.split('_'); k_=int(k_); L_={'l':'l','fl':'l','bl':'l','r':'r','fr':'r','br':'r','b':None}[w]; dx={x:((KN[x]-HP[x]) if k_<=1 else (AN[x]-KN[x])).normalized() for x in 'lr'}; d=dx[L_] if L_ else (dx['l']+dx['r'])*.5; rst=RR['pelvis']@(REST[k].to_3x3()@V((0,1,0))); dn=RR['pelvis']@V((0,0,-1)); kq={'fl':.85,'fr':.85,'l':.6,'r':.6}.get(w,.45); kq=kq+(.8-kq)*lon*.8; lag=VEL*-.035; g=V((0,0,-1))*(1-lon*.75); dd=d*kq+(g+dn*lon*.5)*(1-kq)+(rst-dn*rst.dot(dn))*(.5-.25*lon)+lag; vz=M[k].translation.z; ln=(tl(k)-hd(k)).length; dd.normalize(); KEY.setdefault(k,dd); KEY[k]=(KEY[k]*.65+dd*.35).normalized(); dd=KEY[k].copy()
                if vz+dd.z*ln<.02: dd.z=min(.95,max(-1,(.02-vz)/ln)); xy=V((dd.x,dd.y,0)); xy=xy.normalized() if xy.length>.01 else V((rst.x,rst.y,0)).normalized(); h_=math.sqrt(max(0,1-dd.z**2)); dd=V((xy.x*h_,xy.y*h_,dd.z))
                aim(M,k,dd)
            elif k.startswith('cape_') or k.startswith('chain_back'):
                k_=int(k[-2:]); base=M[k].to_3x3()@V((0,1,0)); dd=base*(.25+.9*lon)+V((0,0,-1))*(1-.55*lon)+VEL*-.07*(.6+.12*k_)-Fw*.10; vz=M[k].translation.z; ln=(tl(k)-hd(k)).length; dd.normalize(); KEY.setdefault(k,dd); KEY[k]=(KEY[k]*.7+dd*.3).normalized(); dd=KEY[k].copy()
                if vz+dd.z*ln<.03: dd.z=min(.9,max(-1,(.03-vz)/ln)); xy=V((dd.x,dd.y,0)); xy=xy.normalized() if xy.length>.01 else V((1,0,0)); h_=math.sqrt(max(0,1-dd.z**2)); dd=V((xy.x*h_,xy.y*h_,dd.z))
                aim(M,k,dd)
        for s in 'lr':
            t_,p='lowerarm_twist_01_'+s,'lowerarm_'+s; loc=(M[p].inverted()@M['hand_'+s]).to_quaternion().to_matrix()@(REST[p].inverted()@REST['hand_'+s]).to_quaternion().to_matrix().inverted(); q=loc.to_quaternion(); tw=2*math.atan2(q.y,q.w); tw=(tw+math.pi)%(2*math.pi)-math.pi; M[t_]=M[p]@Mx.Rotation(tw*.6,4,'Y')@rel[t_]
            if s=='r': so['vat'].append((round(math.degrees(tw)),t))
        GH.append((M['hand_r'].inverted()@Mx.Translation(O),(M['hand_r'].to_3x3().inverted()@Z).normalized()))
        for k in ORD:
            bm=rel[k].inverted()@(M[B[k].parent.name].inverted()@M[k]) if B[k].parent else rel[k].inverted()@M[k]; q=bm.to_quaternion()
            if k in lq and q.dot(lq[k])<0: q.negate()
            lq[k]=q; QA.setdefault(k,[]).append(list(q))
            if k=='pelvis': PL.append(bm.translation.copy())
      if luot==0: q=np.pad(NA,8,'edge'); q=np.array([q[max(0,j-2):j+3].max() for j in range(len(q))]); NA=np.convolve(q,w_/w_.sum(),'same')[8:-8]*(1-np.array([max(o['wi'].values()) for o in P])*.0); so['nang']=NA.max()
      if luot==1:
        QA={}; PL=[]; GH=[]
        c_=CO[0]+(np.abs(GG)+np.abs(EE))*1e3; bk=np.zeros(CO.shape,int); PH=((GG[:,None]-GG[None])/16.)**2*.6+((EE[:,None]-EE[None])/14.)**2*.6
        for i in range(1,n): t_=c_[None]+PH; bk[i]=t_.argmin(1); c_=t_.min(1)+CO[i]
        j=int((c_+(np.abs(GG)+np.abs(EE))*1e3).argmin()); a_=[j]
        for i in range(n-1,0,-1): j=int(bk[i][j]); a_.append(j)
        q=np.pad(GG[np.array(a_[::-1])],6,'edge'); w2=np.exp(-.5*(np.arange(-6,7)/2.2)**2); ed=np.array([min(1,i/6,(n-1-i)/6) for i in range(n)]); DK=np.convolve(q,w2/w2.sum(),'valid')*ed; DE=np.convolve(np.pad(EE[np.array(a_[::-1])],6,'edge'),w2/w2.sum(),'valid')*ed
    WI={s:np.array([o['wi'][s] for o in P]) for s in 'rl'}; ga=lambda a_,sg:np.stack([np.convolve(np.pad(a_[:,k],15,'edge'),(lambda w:w/w.sum())(np.exp(-.5*(np.arange(-15,16)/sg)**2)),'valid') for k in range(a_.shape[1])],1); no=lambda a_:a_/np.linalg.norm(a_,axis=1,keepdims=True)
    for lan in range(3):
        for s in 'rl':
            for nh,ten_,ng in ((('clavicle','upperarm','lowerarm','hand','lowerarm_twist_01'),'tay',22),(('thigh','calf','foot'),'chan',26)):
                ks=[k+'_'+s for k in nh if k+'_'+s in QA]; ac=np.zeros(n)
                for k in ks: q=np.array(QA[k]); v=2*np.degrees(np.arccos(np.clip(np.abs((q[1:]*q[:-1]).sum(1)),0,1))); ac[1:-1]=np.maximum(ac[1:-1],np.maximum(np.abs(np.diff(v)),0))
                w=np.clip((ac-ng*.5)/(ng*.5),0,1); w=np.array([w[max(0,i-4):i+5].max() for i in range(n)]); w=np.convolve(np.pad(w,4,'edge'),np.ones(9)/9,'valid'); w*=np.array([min(1,i/5,(n-1-i)/5) for i in range(n)])
                if ten_=='chan': w=w*(1-np.clip(WI[s]*1.5-.5,0,1))
                for k in ks: q=np.array(QA[k]); QA[k]=no(q*(1-w[:,None])+no(ga(q,2.6))*w[:,None])
    def tayP(i):
        k='hand_r'; ch=[]
        while k: ch.append(k); k=B[k].parent.name if B[k].parent else None
        m=Mx.Identity(4)
        for k in ch[::-1]: pr=m@rel[k]; L=Q(QA[k][i]).to_matrix().to_4x4(); L=Mx.Translation(PL[i])@L if k=='pelvis' else L; m=pr@L
        return pr,m
    so['nangmui']=0; x0=None; tong=np.zeros(n)
    for lan in range(8):                                         # nang mui/chuoi giao khoi san bang co tay, lap den khi sach
        dg=np.zeros(n)
        for i in range(n):
            _,m=tayP(i); O=(m@GH[i][0]).translation; Z=(m.to_3x3()@GH[i][1]).normalized(); gt_=m.translation
            for zz,dau in ((ZT,1),(ZB,-1)):
                p_=O+Z*zz; L_=(p_-gt_).length
                if p_.z<.03: h0=math.asin(max(-1,min(1,(p_.z-gt_.z)/L_))); h1=math.asin(max(-1,min(1,(.045-gt_.z)/L_))); x_=math.degrees(h1-h0)*dau; dg[i]=x_ if abs(x_)>abs(dg[i]) else dg[i]
        if np.abs(dg).max()<.05: break
        dg=ga(dg[:,None],1.3)[:,0]*1.6; dg[0]=dg[-1]=0; tong+=dg
        for i in range(n):
            if abs(dg[i])<.02: continue
            pr,m=tayP(i); Z=(m.to_3x3()@GH[i][1]).normalized(); ax=Z.cross(V((0,0,1))); ax.normalize(); m=Mx.Translation(m.translation)@(Mx.Rotation(rad(dg[i]),3,ax)@m.to_3x3()).to_4x4(); q=(pr.inverted()@m).to_quaternion(); QA['hand_r'][i]=list(q if i==0 or q.dot(Q(QA['hand_r'][i-1]))>0 else -q)
    so['nangmui']=np.abs(tong).max()
    for i in range(n):
        pr,m=tayP(i)
        for k in ORD:
            q=Q(QA[k][i]); bs[k].rotation_quaternion=q; bs[k].keyframe_insert('rotation_quaternion',frame=i)
            if k=='pelvis': bs[k].location=PL[i]; bs[k].keyframe_insert('location',frame=i)
        O=(m@GH[i][0]).translation; Z=(m.to_3x3()@GH[i][1]).normalized()
        if x0 is None: x=V((0,0,1)); x=(x-Z*x.dot(Z)).normalized(); x0=m.to_3x3().inverted()@x; qg=None
        x=m.to_3x3()@x0; x=(x-Z*x.dot(Z)).normalized(); q=Mx((x,Z.cross(x),Z)).transposed().to_quaternion(); q=q if qg is None or q.dot(qg)>0 else -q; qg=q; rx.location=O; rx.rotation_quaternion=q; rx.keyframe_insert('location',frame=i); rx.keyframe_insert('rotation_quaternion',frame=i); so.setdefault('tip',[]).append((round((min(O.z+Z.z*ZB,O.z+Z.z*ZT))*100),a+i/2))
    print('CK dau giao thap nhat cm',sorted(so['tip'])[:4],'khung duoi san',sum(x[0]<-1 for x in so['tip']),'be co tay them de nang mui %.0f'%so['nangmui']); bad=[(x[0],x[1]) for x in so['ch'] if x[2]<0]; so['vat'].sort(); print('CK',ten,'khung',n,'%.2f s'%((n-1)/60),'| goi %.0f..%.0f'%(min(so['goi']),max(so['goi'])),'| nang than khoi san max cm %.0f, ha hong max cm %.0f'%(so['nang']*100,HA.max()*100),'| co tay max %.0f'%max(so['van']),'vat cang',so['vat'][0],so['vat'][-1],'khung qua 110:',sum(abs(x[0]-15)>95 for x in so['vat']),'xoay khuyu max %.0f, nghieng giao max %.0f'%(np.abs(DK).max(),np.abs(DE).max()),[x for x in so['vat'] if abs(x[0]-15)>95][::3],'| goi nguoc chieu',len(bad),bad[:8])
BN={}; TEN=sys.argv[sys.argv.index('--')+1:] if '--' in (sys:=__import__('sys')).argv else list(CLIP)
for ten in TEN: BN={}; lam(ten)
[setattr(m,'show_viewport',True) for m in sk.modifiers]
with bpy.data.libraries.load(KN_+"Knight_Full.blend") as (a,b): b.objects=["Toc"]
h=b.objects[0]; h.parent=None; h.modifiers.clear(); h.matrix_world=Mx.Identity(4); h.name="Toc_xem"; bpy.context.scene.collection.objects.link(h); h.data.transform(Mx.Scale(.01,4)); h.data.update(); md=h.modifiers.new("a",'ARMATURE'); md.object=arm; h.hide_render=h.hide_viewport=False
bi=[i for i,m in enumerate(sk.data.materials) if m.name=='Body']; bm_=bmesh.new(); bm_.from_mesh(sk.data); bmesh.ops.delete(bm_,geom=[f for f in bm_.faces if f.material_index in bi and .55<f.calc_center_median().z<1.07 and f.calc_center_median().y>.02],context='FACES'); bm_.to_mesh(sk.data); bm_.free()
sc=bpy.context.scene; sc.render.fps=60; sc.frame_start=0; bpy.ops.wm.save_as_mainfile(filepath=R+"anims/giao/tmp/luot/Ne1.blend",copy=True); print('CK xong',round(time.time()-clk,1),'s')
