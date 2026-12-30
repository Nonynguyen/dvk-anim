# Nguon dang tu clip + bang cham dat, cam giao, noi
D_=np.load(R+'anims/giao/tmp/slash/dl.npz'); TT=D_['TT']; ZG=THU['z'].copy(); SD='rl'
ix=lambda t:int(round((min(max(t,78),210)-78)*2)); vq=lambda q:Q([float(a) for a in q]); vv=lambda q:V([float(a) for a in q])
def cau(a,b,u):                                                  # noi hai huong theo cung lon
    a,b=a.normalized(),b.normalized(); w=a.angle(b)
    if w<1e-4: return b.copy()
    if w>3.1: return a.lerp(b,u).normalized()
    return ((a*math.sin((1-u)*w)+b*math.sin(u*w))/math.sin(w)).normalized()
def duong(kz,sg=1.1):                                            # duong huong giao: cung lon tung doan, lam muot nhe -> ham theo t
    a0,a1=kz[0][0],kz[-1][0]; ts=np.arange(a0,a1+.01,.25); o=[]
    for t in ts:
        i=max(0,min(len(kz)-2,sum(1 for k in kz if k[0]<=t)-1)); u=(t-kz[i][0])/(kz[i+1][0]-kz[i][0]); o.append(list(cau(kz[i][1],kz[i+1][1],min(1,max(0,u)))))
    o=np.array(o); p=np.pad(o,((16,16),(0,0)),'edge'); w=np.exp(-.5*(np.arange(-16,17)/(sg*2))**2); w/=w.sum(); y=np.stack([np.convolve(p[:,k],w,'valid') for k in range(3)],1); e=np.minimum(1,np.minimum(ts-a0,a1-ts)/2.)[:,None]; y=y*e+o*(1-e)
    def f(t): x=min(max((t-a0)*4,0),len(ts)-1); i=min(int(x),len(ts)-2); return (vv(y[i])*(1-(x-i))+vv(y[i+1])*(x-i)).normalized()
    return f
def nang(t,d):                                                   # luc dung thap: luoi khong duoc chui san
    lo=-.40 if t<=90 or 104<t<123 or 143<t<149.6 else (-.5 if 149.6<t<151 else -1)
    if d.z>=lo: return d
    h=V((d.x,d.y,0)); h=h.normalized()*math.sqrt(1-lo*lo); return V((h.x,h.y,lo))
kz=[(float(t),nang(t,vv(d))) for t,d in zip(D_['tz'],D_['dz'])]; kz=[(78.,ZG),(79.6,V((.35,.85,-.42)).normalized()),(80.8,V((.87,.25,-.42)).normalized())]+[k for k in kz if 81.5<k[0]<200]+[(200.5,ZG),(211.,ZG)]; ZC=duong(kz)
TEN=('pelvis','chest','head')
def nguon(t):                                                    # dang cua clip tai t
    i=ix(t); return dict(q={k:vq(D_['q_'+k][i]) for k in TEN},v={n+'_'+s:vv(D_[n+'_'+s][i]) for n in('bt','ct','du','on','bc','ak') for s in SD})
QG={k:(Rg(k) if k!='head' else nga(THU['ng'],.3,THU['yc']+18)).to_quaternion() for k in('pelvis','spine_01','spine_02','chest','neck','head')}
def than_(e,g):                                                  # xoay tung dot than
    q=e['q']; qp,qc,qh=q['pelvis'],q['chest'].copy(),q['head'].copy(); qc=qc if qc.dot(qp)>0 else -qc; qh=qh if qh.dot(qc)>0 else -qh; O={}
    a=2*math.degrees(math.acos(min(1,abs(qh.dot(qc))))); qh=qc.slerp(qh,min(1,62/max(a,1)))                    # co khong van qua nguong
    for k,x in(('pelvis',qp),('spine_01',qp.slerp(qc,.33)),('spine_02',qp.slerp(qc,.66)),('chest',qc),('neck',qc.slerp(qh,.45)),('head',qh)):
        y=QG[k]; y=y if x.dot(y)>0 else -y; O[k]=x.slerp(y,g).to_matrix()
    return O
def yaw_(d,cu=None):
    y=math.degrees(math.atan2(d.x,-d.y)); return y if cu is None else y+360*round((cu-y)/360)
ank=lambda b,y,p:(lambda d,f_:V((b[0],b[1],0))-d*(PB_*math.cos(f_)-(GD-.02)*math.sin(f_))+V((0,0,.02+(GD-.02)*math.cos(f_)+PB_*math.sin(f_))))(Rz(y)@V((0,-1,0)),rad(max(0,p)))   # co chan khi mui o b (Blender xy)
def bong(A_,y,p): q=ank((0,0),y,p); return (A_.x-q.x,A_.y-q.y)
# cham dat: (chan, t0, t1, goc nhac got [(t,do)], huong [(t,yaw)] hay None = theo clip)
CD=[('r',77,87.4,[(78,0),(84,0),(87.4,40)]),('l',77,90.4,[(78,0),(80,10),(83,52),(88,50),(90.4,45)]),('r',95.4,108.6,[(95.4,30),(96.5,0),(98.5,10),(101,62),(108.6,66)]),('r',112.5,115.3,[(112.5,64),(115.3,66)]),('r',118,122.4,[(118,66),(119,60),(121,30),(122.4,58)]),('l',98.4,121.6,[(98.4,14),(99.6,0),(112,20),(118,30),(121.6,60)]),
    ('l',132.6,149.8,[(132.6,34),(134.5,10),(137,48),(142,48),(144,4),(147,0),(149.8,62)]),('r',134.6,143.3,[(134.6,20),(136,0),(142.5,0),(143.3,34)]),('l',167.2,188.5,[(167.2,40),(168.6,30),(170,34),(182,30),(188.5,58)]),('r',168.2,211,[(168.2,0),(211,0)]),('l',200,211,[(200,30),(202,0),(211,0)])]
BAY=[(90.4,95.4,(.45,0.),.62),(122.4,132.6,(1.0,0.),.55),(149.8,167.2,(1.35,0.),1.0)]      # (roi dat, dap, di toi (truoc, ra may), cao them)
LE=[('r',108.6,112.5),('r',115.3,118.),('r',143.3,147.6)]; HAH=pchip([(108,0.),(111,-.10),(118,-.12),(121,0.),(168.5,0.),(170.2,-.15),(181,-.13),(185,0.)])      # chan le tren san; ha hong
GIU=((-.42,-.62,-.66),(-.28,-.95,-.12))                         # tay phai luc giu the giang: khuyu ra ben phai, co tay truoc hong
MOC_TAY=[('l',[(103.8,None),(106.2,((.85,-.50,.0),(.25,-.85,.45))),(109.2,None)]),('l',[(118.8,None),(123.4,None)]),('l',[(131.6,None),(134.4,((.85,-.35,-.40),(.70,-.70,-.05))),(137,None)]),('l',[(159.5,None),(164,None)]),('l',[(182,((.70,-.45,-.55),(-.05,-.98,.10))),(186.5,((.72,-.50,-.45),(.15,-.95,.20))),(191,None)]),
 ('r',[(109,None),(111.4,((-.92,-.35,-.15),(-.70,-.70,.0))),(114,None)]),('r',[(168.6,None),(170.4,GIU),(184,GIU),(187,((-.65,-.65,-.30),(-.30,-.88,.40))),(190.6,None)])]
tb=lambda k:pchip(k); LECH=V((0,0,0))
def khuyu_muot(P,sg=3.):                                         # huong khuyu uu tien, lam muot trong he nguc
    n=len(P); w=np.exp(-.5*(np.arange(-10,11)/sg)**2); w/=w.sum()
    for s in SD:
        y=np.array([list(o['R']['chest'].transposed()@((o['bt'][s]-o['ct'][s])*1.2+o['R']['chest']@V(((-.40 if s=='r' else .40),.20,-.28)))) for o in P]); y=np.stack([np.convolve(np.pad(y[:,k],10,'edge'),w,'valid') for k in range(3)],1)
        for o,q in zip(P,y): o.setdefault('pl',{})[s]=o['R']['chest']@vv(q)
def P_chuoi(tt,F):
    n=len(tt); E=[nguon(t) for t in tt]; G=[F['g'](t) for t in tt]; P=[]; RG=np.zeros((n,3)); AR={s:[None]*n for s in SD}
    for i,e in enumerate(E):
        Rr=than_(e,G[i]); o=dict(R=Rr,g=G[i],HJ={s:Rr['pelvis']@(hd('thigh_'+s)-hd('pelvis')-hmid) for s in SD},bt={},ct={},an={},wi={},yf={},pit={},pole={}); 
        for s in SD: o['bt'][s]=e['v']['bt_'+s]; o['ct'][s]=e['v']['ct_'+s]; du,on=e['v']['du_'+s],e['v']['on_'+s]; q=(du*l1+on*l2)*.25+e['v']['ak_'+s]*.75; q=q*min(1,.995*LL/q.length); AR[s][i]=o['HJ'][s]+q; k=du-on; o['pole'][s]=(k if k.length>1e-3 else V((0,-1,0)),sm((k.length-.12)/.35)*(1-G[i]))
        P.append(o)
    for s,kh in MOC_TAY:                                         # tay roi can / khung mo: di qua cac moc trong he nguc (None = dang cua clip)
        kk=[]
        for t_,d in kh:
            k=min(range(n),key=lambda k:abs(tt[k]-t_)); lc=P[k]['R']['chest'].transposed(); kk.append((k,*( (lc@P[k]['bt'][s],lc@P[k]['ct'][s]) if d is None else (V(d[0]).normalized(),V(d[1]).normalized())))) 
        for (a,a1,a2),(b,b1,b2) in zip(kk[:-1],kk[1:]):
            for k in range(a,b+1): u=sm((k-a)/(b-a)); C_=P[k]['R']['chest']; P[k]['bt'][s]=C_@cau(a1,b1,u); P[k]['ct'][s]=C_@cau(a2,b2,u)
    khuyu_muot(P)
    ti=np.array(tt); YW={}
    for s in SD:                                                 # huong ban chan theo clip, noi lien, lam muot
        y=[yaw_(E[0]['v']['bc_'+s])]
        for e in E[1:]: y.append(yaw_(e['v']['bc_'+s],y[-1]))
        YW[s]=np.array(y)
    ga=lambda y,sg:np.convolve(np.pad(y,14,'edge'),(lambda w:w/w.sum())(np.exp(-.5*(np.arange(-14,15)/sg)**2)),'valid')
    CT=[]                                                        # cham dat da co vi tri
    for s,a,b,pt in CD:
        k=[i for i,t in enumerate(tt) if a<=t<=b]; y=YW[s][k].copy(); fp=tb(pt); th=THU['f'+s]
        y=np.degrees(np.unwrap(np.radians(y))); nh=np.array([max(0,min(1,(AR[s][i]-(P[i]['HJ'][s])).xy.length/.9)) for i in k])
        y=ga(y,5.); 
        if a<78: y=y+((th-y[0]+180)%360-180)*np.array([1-sm((tt[i]-79)/5) for i in k])
        if b>210: y=y+((th-y[-1]+180)%360-180)*np.array([sm((tt[i]-194)/5.5) if a<190 else 1 for i in k])
        CT.append(dict(s=s,a=a,b=b,i=k,y=dict(zip(k,y)),p={i:fp(tt[i]) for i in k},b0=None))
    HXY=np.zeros((n,2)); HZ=np.zeros(n); W_=np.zeros(n); D0=None
    for c in CT[:2]: c['b0']=bong(THU[c['s']] if False else {'r':pv(GF['r'][0],GD,GF['r'][1]),'l':pv(GF['l'][0],GD,GF['l'][1])}[c['s']],c['y'][c['i'][0]],0)
    def goc(c,i): q=ank(c['b0'],c['y'][i],c['p'][i]); r_=AR[c['s']][i]; return q-r_
    air={}
    for t0,t1,tr,h in BAY: air[(t0,t1)]=(tr,h)
    i=0; last=None; HP=[None]*n
    def tai(i,ds):                                               # hong tu cac chan dang tru
        tw=0; v=V(); 
        for c in ds: w=max(.02,min(1,(tt[i]-c['a']+.5)/3.,(c['b']+.5-tt[i])/3.)); v+=goc(c,i)*w; tw+=w
        return v/tw
    while i<n:
        t=tt[i]; ds=[c for c in CT if c['a']<=t<=c['b']]
        co=[c for c in ds if c['b0'] is not None]; moi=[c for c in ds if c['b0'] is None]
        if not ds:                                               # bay: tim luc dap
            b_=[b for b in BAY if b[0]-.6<=t<=b[1]][0]; j=i
            while not [c for c in CT if c['a']<=tt[j]<=c['b']]: j+=1
            h0=HP[i-1]; c=[c for c in CT if c['a']<=tt[j]<=c['b']][0]; he=h0+pv(b_[2][0],0,b_[2][1]); he.z=ank((0,0),0,c['p'][j]).z-AR[c['s']][j].z; v0=(HP[i-1]-HP[i-3])/2
            for m in range(i,j+1): u=(m-i+1)/(j-i+1); HP[m]=h0.lerp(he,u); HP[m].z=h0.z+(he.z-h0.z)*u+b_[3]*4*u*(1-u)
            A_=he+AR[c['s']][j]; c['b0']=bong(A_,c['y'][j],c['p'][j]); i=j+1; continue
        if moi:
            h=tai(i,co) if co else HP[i-1]
            for c in moi:
                if c['a']>195:                                   # chan trai cuoi: dung thu the so voi chan phai
                    r_=[x for x in CT if x['s']=='r'][-1]; e_=n-1; ar=ank(r_['b0'],r_['y'][e_],0); D0=V((ar.x-pv(GF['r'][0],0,GF['r'][1]).x,ar.y-pv(GF['r'][0],0,GF['r'][1]).y,0)); A_=D0+pv(GF['l'][0],0,GF['l'][1]); c['b0']=bong(A_,THU['fl'],0)
                else: A_=h+AR[c['s']][i]; c['b0']=bong(A_,c['y'][i],c['p'][i])
        HP[i]=tai(i,ds); HP[i].z+=HAH(t); i+=1
    D0=D0 or V(); hp=np.array([list(h) for h in HP]); dz=np.zeros(n)
    for k in range(3):                                           # lam muot, nhung luc bay giu nguyen duong cong
        hp[:,k]=ga(hp[:,k],2.6 if k<2 else 2.0)
    for i,t in enumerate(tt): P[i]['hp']=vv(hp[i]).lerp((D0 if t>150 else V())+V((0,0,.816)),G[i])
    for i,t in enumerate(tt):
        o=P[i]; g=G[i]
        for s in SD:
            cs=[c for c in CT if c['s']==s]; hit=[c for c in cs if c['a']<=t<=c['b']]
            if hit: c=hit[0]; o['an'][s]=ank(c['b0'],c['y'][i],c['p'][i]); o['wi'][s]=1.; o['yf'][s]=c['y'][i]; o['pit'][s]=c['p'][i]
            else:
                pr=[c for c in cs if c['b']<t][-1]; nx=[c for c in cs if c['a']>t][0]; i0,i1=pr['i'][-1],nx['i'][0]; u=(i-i0)/(i1-i0); e0=ank(pr['b0'],pr['y'][i0],pr['p'][i0])-(P[i0]['hp']+AR[s][i0]); e1=ank(nx['b0'],nx['y'][i1],nx['p'][i1])-(P[i1]['hp']+AR[s][i1]); d_=(i1-i0)/2.; a_=(t-tt[i0]); b_=(tt[i1]-t); w0=1-sm(a_/min(d_,5.)); w1=1-sm(b_/min(d_,5.)); q=o['hp']+AR[s][i]+e0*w0+e1*w1; q.z=max(q.z,GD+.09*math.sin(math.pi*u)); o['an'][s]=q; f=max(1-a_/2.5,1-b_/2.5,0); o['wi'][s]=.9*sm(f); o['yf'][s]=YW[s][i]+((pr['y'][i0]-YW[s][i0]) if a_<b_ else (nx['y'][i1]-YW[s][i1])); o['pit'][s]=(pr['p'][i0] if a_<b_ else nx['p'][i1])
                for s_,la_,lb_ in LE:
                    if s_==s and la_<=t<=lb_: k_=min(1,(t-la_)/1.5); pt=pr['p'][i0]*(1-k_)+66*k_; z_=ank((0,0),0,pt).z+.07*math.sin(math.pi*min(1,(t-la_)/(lb_-la_))); w=sm((lb_-t)/2.5) if lb_<nx['a']-.6 else 1; q.z=q.z*(1-w)+z_*w; o['wi'][s]=.94*w+.0 if w<1 else .94; o['yf'][s]=YW[s][i]; o['pit'][s]=pt
    for i,o in enumerate(P): o['src']=E[i]
    global KQ; KQ=dict(P=P,CT=CT,tt=list(tt),D=D0,hp=hp); return P
Z9=[(0,0.),(999,0.)]
TL=dict(g=[(78,1),(79.2,.45),(81,0),(195,0),(199.5,.55),(202.5,1),(211,1)],xt=Z9,chong=Z9,
 tR=[(78,-.70),(97,-.70),(101,-1.38),(105.5,-1.40),(108,-1.10),(112,-1.10),(117,-1.45),(133,-1.42),(142.5,-1.36),(146,-.78),(154,-.78),(159,-.95),(165,-1.02),(184,-1.0),(190,-.92),(196,-.80),(200.5,-.70),(211,-.70)],
 gL=[(78,-.35),(98,-.80),(105.5,-.85),(107,-1.45),(110.5,-1.45),(114,-1.30),(118,-1.0),(122,-.80),(134,-.88),(137,-1.45),(186,-1.50),(200,-.45),(211,-.35)],
 wL=[(78,0),(98.8,0),(101,1),(103.8,1),(105.4,0),(107.2,0),(109.2,1),(118.8,1),(120.2,0),(122.6,0),(124.4,1),(132.4,1),(134.4,0),(162,0),(165,1),(182.8,1),(185.6,0),(211,0)],
 wR=[(78,1),(110.6,1),(113.2,0),(115.2,0),(118,1),(211,1)],
 own=[(78,0),(109.2,0),(110.4,1),(118.3,1),(119.8,0),(211,0)],P=P_chuoi,z=ZC,ben=1)
g_=lam('Nhap',78,210,TL,[]); _g0=g_(78); _g0['ha']=0.; g_=lam('Chuoi',78,210,TL,[('Chuoi',78,210),('Danh1',78,104),('Danh2',104,119),('Danh3',119,142),('Danh4',142,183),('Thu',183,210)],(_g0,_g0))
# ---- noi: ve thu the / vao don manh. Dang noi giua hai dang; mot chan giu dat, chan kia buoc
def noi_dang(t0,Dd,tru,qua,ztay,yq=0,vao=False,via=None):        # tru = chan giu nguyen mui; qua = nhac chan buoc; via=[(u,huong giao)]; Dd = so khung video
    k=KQ; i0=k['tt'].index(t0); p0=k['P'][i0]; e0=p0['src']; hp0=vv(k['hp'][i0]); C0={s:[c for c in k['CT'] if c['s']==s and c['a']<=t0<=c['b']][0] for s in SD}; y0={s:C0[s]['y'][i0] for s in SD}; f0={s:C0[s]['p'][i0] for s in SD}; y1={s:THU['f'+s]+360*round((y0[s]-THU['f'+s])/360) for s in SD}
    b0={s:C0[s]['b0'] for s in SD}; at_=ank(b0[tru],y1[tru],0); D1=V((at_.x,at_.y,0))-(lambda q:V((q.x,q.y,0)))(pv(GF[tru][0],0,GF[tru][1])); k2='l' if tru=='r' else 'r'; A1=D1+pv(GF[k2][0],0,GF[k2][1]); b1={tru:b0[tru],k2:bong(A1,y1[k2],0)}
    def P_(tt,F):
        P=[]
        for t in tt:
            x=t/Dd; x=1-x if vao else x; u=sm(x); g=F['g'](t); q={}
            for n_ in TEN: a,b=e0['q'][n_],QG[n_]; q[n_]=a.slerp(b if a.dot(b)>0 else -b,u)
            Rr=than_(dict(q=q),0); 
            if x>=1: Rr={n_:QG[n_].to_matrix() for n_ in QG}
            o=dict(R=Rr,g=g,HJ={s:Rr['pelvis']@(hd('thigh_'+s)-hd('pelvis')-hmid) for s in SD},bt={},ct={},an={},wi={},yf={},pit={},pole={}); o['hp']=hp0.lerp(D1+V((0,0,.816)),u)
            for s in SD:
                m=ztay.get(s); 
                for n_,gg in(('bt','u'),('ct','v')):
                    a,b=e0['v'][n_+'_'+s],THU[gg+s].normalized(); o[n_][s]=(cau(a,b,u) if not m else (cau(a,V(m[n_]),sm(x/m['u'])) if x<m['u'] else cau(V(m[n_]),b,sm((x-m['u'])/(1-m['u'])))))
                a,b=x,0; 
                if s==tru: w=sm(x/.75); pi_=f0[s]*(1-sm(x/.6)); y=y0[s]+(y1[s]-y0[s])*w; o['an'][s]=ank(b0[s],y,pi_); o['wi'][s]=1.
                else:
                    w=sm((x-.12)/.62); y=y0[s]+(y1[s]-y0[s])*w; pi_=f0[s]*(1-sm((x-.05)/.6))+26*math.sin(math.pi*w); o['an'][s]=ank((b0[s][0]+(b1[s][0]-b0[s][0])*w,b0[s][1]+(b1[s][1]-b0[s][1])*w),y,pi_)+V((0,0,qua*math.sin(math.pi*w))); o['wi'][s]=1. if w in(0.,1.) else .94
                o['yf'][s]=y; o['pit'][s]=pi_; du,on=e0['v']['du_'+s],e0['v']['on_'+s]; kk=du-on; o['pole'][s]=(kk if kk.length>1e-3 else V((0,-1,0)),sm((kk.length-.12)/.35)*(1-sm(x/.5)))
            P.append(o)
        khuyu_muot(P); return P
    zz=[(0,ZC(t0))]+[(u*Dd,V(d).normalized()) for u,d in (via or [])]+[(Dd,ZG)]
    if vao: zz=[(Dd-a,d) for a,d in zz[::-1]]
    return P_,duong(zz,1.0),D1
def noi(ten,t0,Dd,tru,qua,via,vao=False,ztay={},bang={}):
    f,z,D1=noi_dang(t0,Dd,tru,qua,ztay,vao=vao,via=via); at=lambda q:pchip(TL[q])(t0); d=lambda a,b:[(0,a),(Dd*.7,b),(Dd,b)] if not vao else [(0,b),(Dd*.3,b),(Dd,a)]
    tk=dict(xt=Z9,chong=Z9,P=f,z=z,ben=-1,g=[(0,0.),(Dd*.5,0.),(Dd,1.)] if not vao else [(0,1.),(Dd*.5,0.),(Dd,0.)],tR=d(at('tR'),-.70),gL=d(at('gL'),at('gL')),wL=([(0,at('wL')),(Dd*.1,at('wL')),(Dd*.35,0),(Dd,0)] if at('wL')>.01 else Z9),wR=Z9,own=[(0,at('own')),(Dd*.18,at('own')),(Dd*.3,0),(Dd,0)] if at('own')>.01 else Z9); tk['wR']=[(0,1.),(Dd,1.)]; tk['bn']=LB[('Chuoi',ix(t0))] if not vao else {}; tk.update(bang)
    m=(g_(t0),g_(210)); m=m[::-1] if vao else m; lam(ten,0,Dd,tk,[(ten,0,Dd)],m); print('CK noi',ten,'dich goc',[round(v,2) for v in D1])
def thay_g_():                                                   # dau noi: goc trong bang duoc tinh bang nam_ cua chuoi
    pass
noi('Ve1',104,14,'l',.10,[(.3,(-.75,-.45,.5)),(.62,(-.75,.6,.1))],ztay=dict(r=dict(u=.5,bt=(-.35,.75,-.55),ct=(-.75,.3,.1))))
noi('Ve2',119,14,'r',.10,[(.4,(-.35,.55,.75)),(.7,(-.5,.85,.0))],ztay=dict(r=dict(u=.55,bt=(-.30,.80,-.50),ct=(-.65,.55,.25)),l=dict(u=.35,bt=(-.35,-.75,-.50),ct=(-.75,-.40,.20))))
noi('Ve3',142,14,'l',.10,[(.4,(-.1,.75,.65)),(.7,(-.35,.95,.0))],ztay=dict(r=dict(u=.55,bt=(-.25,.85,-.40),ct=(-.55,.70,.20))))
noi('Vao4',142,8,'l',.12,[(.4,(-.1,.75,.65)),(.7,(-.35,.95,.0))],vao=True,ztay=dict(r=dict(u=.55,bt=(-.25,.85,-.40),ct=(-.55,.70,.20))))
print('CK dich goc cuoi',[round(v,2) for v in KQ['D']]); json.dump(dict(D=list(KQ['D'])),open(R+'anims/giao/tmp/h7/kq.json','w'))
