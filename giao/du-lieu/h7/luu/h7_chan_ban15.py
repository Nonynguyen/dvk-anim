"""h7_chan.py: giai ban chan. Voi moi khung tim (huong mui, xoay goi quanh truc hong-co chan, nhac got) sao cho co chan trong tam khop that,
gan dang cua clip, khop mui chan dung yen, va doi muot theo thoi gian (quy hoach dong). Chay trong khong gian ten cua h7_dung.py."""
YS=np.arange(-180,180,10.); SS=np.arange(-84,85,12.); PS=np.arange(-20,71,10.); LANM=18.; TH_CHAN={}
_nz=lambda a:a/np.maximum(1e-9,np.linalg.norm(a,axis=-1,keepdims=True))
def _khung(s):
    d0=np.array(list((hd('foot_'+s)-hd('calf_'+s)).normalized())); x0=np.array([1.,0,0]); x0=_nz(x0-d0*x0.dot(d0)); return np.stack([d0,x0,np.cross(d0,x0)],0)
def _ank(b,y,p):                                                 # nhu ank(), y p la mang; p<0: ti got, mui vech
    r=np.radians(np.maximum(0,p)); d=np.stack([np.sin(np.radians(y)),-np.cos(np.radians(y)),0*y],-1); h=np.radians(np.minimum(0,p))
    o=-d*(PB_*np.cos(r)-(GD-.02)*np.sin(r))[...,None]; o[...,0]+=b[0]; o[...,1]+=b[1]; o[...,2]=.02+(GD-.02)*np.cos(r)+PB_*np.sin(r)+(GD*(np.cos(h)-1)-.05*np.sin(h)); return o
def _goc(hp,an,e_,sw,y,p,K0):                                    # goc khop co chan; tra ve them huong goi, cho goi
    v=an-hp; L=np.linalg.norm(v,axis=-1,keepdims=True); u=v/np.maximum(L,1e-6); L_=np.minimum(L,LL*.998); e1=_nz(e_-u*(e_*u).sum(-1,keepdims=True)); e2=np.cross(u,e1); r=np.radians(sw)[...,None]; pg=e1*np.cos(r)+e2*np.sin(r)
    a=(l1*l1-l2*l2+L_*L_)/(2*L_); h=np.sqrt(np.maximum(1e-8,l1*l1-a*a)); kn=hp+u*a+pg*h; c=_nz(hp+u*L_-kn); l=_nz(-np.cross(u,pg)); l=_nz(l-c*(l*c).sum(-1,keepdims=True)); C=np.stack([c,l,np.cross(c,l)],-1)      # cot
    yr,pr=np.radians(y),np.radians(p); d=np.stack([np.sin(yr),-np.cos(yr),0*yr],-1); f=d*np.cos(pr)[...,None]; f[...,2]=-np.sin(pr); up=d*np.sin(pr)[...,None]; up[...,2]=np.cos(pr)
    dv=lambda w:np.einsum('...i,ij->...j',np.einsum('...ji,...j->...i',C,np.broadcast_to(w,C.shape[:-1])),K0)
    a_,b_=dv(f),dv(up); return np.degrees(np.arctan2(-a_[...,2],-a_[...,1])),np.degrees(np.arcsin(np.clip(a_[...,0],-1,1))),np.degrees(np.arcsin(np.clip(b_[...,0],-1,1))),L[...,0],kn,pg
_v=lambda x,a,b,s:(np.maximum(0,np.maximum(a-x,x-b))/s)**2
def chan_dep(ten,tt,FR,ghim):
    """FR[s][i]=dict(hp,an|b,dz,e,uon,wi,y,p,g); ghim[s]={i:(y,p,sw)}. Tra ve R[s][i]=(y,p,sw,lan)"""
    KQ_={}
    for s in SD:
        K0=_khung(s); n=len(tt); Y,S_,P_=np.meshgrid(YS,SS,PS,indexing='ij'); C=[]; W=[]
        for i,f in enumerate(FR[s]):
            hp=np.array(list(f['hp'])); e_=np.array(list(f['e'])); w=f['wi']; an=_ank(f['b'],Y,P_)+np.array([0,0,f['dz']]) if 'b' in f else np.broadcast_to(np.array(list(f['an'])),Y.shape+(3,)); pl,ab,iv,L,kn,_=_goc(hp,an,e_,S_,Y,P_,K0)
            dy=(Y-f['y']+180)%360-180; dy=np.minimum(np.abs(dy),90)
            c=(_v(pl,-20,45,12)+_v(ab,-12,12,12)+_v(iv,-15-LANM*.7,15+LANM*.7,12)+.10*(iv/20)**2+.06*(pl/25)**2)*w*w+(S_/34)**2*(.35+.9*f['uon'])+(.12*(dy/45)**2+.55*((P_-f['p'])/25)**2+.35*(P_<0))*w*w+.004*((P_-f['p'])/20)**2+(np.maximum(0,L-LL*.998)/.02)**2*w*w+(np.maximum(0,.07-kn[...,2])/.03)**2+(np.maximum(0,np.abs(S_)-60)/20)**2
            if i in ghim[s]: q=ghim[s][i]; c=c+400*((((Y-q[0]+180)%360-180)/20)**2+((P_-q[1])/20)**2+((S_-q[2])/20)**2)
            C.append(c); W.append(w)
        DL=[0.]; tr=None                                         # huong goi goc xoay bao nhieu quanh truc chan moi khung (de phat theo goc that)
        for f in FR[s]:
            a_=(_ank(f['b'],np.array(f['y']),np.array(f['p']))+np.array([0,0,f['dz']])) if 'b' in f else np.array(list(f['an'])); u=_nz(a_-np.array(list(f['hp']))); e=np.array(list(f['e'])); e=_nz(e-u*e.dot(u))
            if tr is not None: u0,e0=tr; e0=np.array(list(V([float(q) for q in u0]).rotation_difference(V([float(q) for q in u]))@V([float(q) for q in e0]))); DL.append(math.degrees(math.atan2(np.dot(u,np.cross(e0,e)),e0.dot(e))))
            tr=(u,e)
        AD=np.cumsum(DL)
        dY=np.abs((YS[:,None]-YS[None]+180)%360-180); dP=np.abs(PS[:,None]-PS[None]); J=C[0]; BT=[]
        for i in range(1,n):
            w=min(W[i],W[i-1]); dS=np.minimum(np.abs(SS[:,None]-SS[None]-DL[i]),75); ky=.01+.15*w; m1=J[:,None]+(ky*(dY/10)**2)[:,:,None,None]; a1=m1.argmin(0); J=m1.min(0)
            m2=J[:,:,None]+(.35*(dS/12)**2)[None,:,:,None]; a2=m2.argmin(1); J=m2.min(1); m3=J[:,:,:,None]+((.02+.30*w)*(dP/10)**2)[None,None]; a3=m3.argmin(2); J=m3.min(2)+C[i]; BT.append((a1,a2,a3))
        k=np.unravel_index(J.argmin(),J.shape); X=[k]
        for a1,a2,a3 in BT[::-1]: y,q,p=X[-1]; p0=a3[y,q,p]; q0=a2[y,q,p0]; y0=a1[y,q0,p0]; X.append((y0,q0,p0))
        X=X[::-1]; o=np.array([[YS[a],SS[b],PS[c]] for a,b,c in X]); o[:,0]=np.degrees(np.unwrap(np.radians(o[:,0]))); w=np.exp(-.5*(np.arange(-9,10)/1.8)**2); w/=w.sum()
        o[:,1]+=AD
        o=np.stack([np.convolve(np.pad(o[:,k],9,'edge'),w,'valid') for k in range(3)],1)
        o[:,1]-=AD
        for i,q in ghim[s].items():                              # dung khit o khung ghim
            e=np.array([(q[0]-o[i,0]+180)%360-180,q[2]-o[i,1],q[1]-o[i,2]]); o+=np.clip(1-np.abs(np.arange(n)-i)/9.,0,1)[:,None]**2*e
        R_=[]; xau=[]
        for i,f in enumerate(FR[s]):
            y,sw,p=o[i]; Ya,Sa,Pa=(np.array([q]) for q in(y,sw,p)); an=_ank(f['b'],Ya,Pa)+np.array([0,0,f['dz']]) if 'b' in f else np.array([list(f['an'])]); pl,ab,iv,L,kn,pg=_goc(np.array(list(f['hp'])),an,np.array(list(f['e'])),Sa,Ya,Pa,K0); iv=float(iv[0]); la=math.copysign(min(LANM,max(0,abs(iv)-13)*.75),iv)*(1-f['g'])*f['wi']; an=V([float(q) for q in an[0]])+V((0,0,.035*math.sin(rad(abs(la))) if 'b' in f else 0)); R_.append(dict(y=float(y),p=float(p),sw=float(sw),lan=la,an=an,pg=V([float(q) for q in pg[0]]))); 
            if f['wi']>.9: xau.append((round(max(abs(float(ab[0]))-20,abs(iv-la)-28,float(pl[0])-52,-28-float(pl[0]))),tt[i],'mui %.0f ngang %.0f lat %.0f'%(pl[0],ab[0],iv-la)))
        KQ_[s]=R_; print('CK chan',ten,s,'vuot tam khop:',[x for x in sorted(xau,key=lambda q:-q[0]) if x[0]>0][:5],len([x for x in xau if x[0]>0]),'/',len(xau))
    return KQ_
def goi_goc(o,s,g):                                              # huong goi goc: theo clip khi gap, theo hong khi duoi
    Fk=o['R']['pelvis']@V((0,-1,0)); fo=Rz(o['yf'][s])@V((0,-1,0)); b=Fk*.55+fo*.45*g+Fk*.45*(1-g)+o['R']['pelvis']@V(((-.12 if s=='r' else .12),0,0)); q,w=o['pole'].get(s,(b,0.)); return (b.normalized()*(1-w)+q.normalized()*w),w
CHO=[None]
def ap_chan(ten,tt,P,G,BB,ghim_=None,xong=None):
    """BB[s][i]=(b,dz) neu mui chan da dinh cho, None neu bay"""
    luu=[{k:dict(o[k]) for k in("yf","pit","an","pole")} for o in P]      # lan 1 de tinh do ha hong; lan 2 (sau khi ha hong) giai lai tu dang goc
    def lai(HA):
        for o,l in zip(P,luu):
            for k,v in l.items(): o[k]=dict(v)
        K=_ap(ten,tt,P,G,BB,ghim_,HA)
        if xong: xong(K)
    CHO[0]=lai
    return _ap(ten,tt,P,G,BB,ghim_,np.zeros(len(P)))
def _ap(ten,tt,P,G,BB,ghim_,HA):
    FR={s:[] for s in SD}
    for i,o in enumerate(P):
        hd_=V((0,0,-float(HA[i])))
        for s in SD: e,w=goi_goc(o,s,G[i]); f=dict(hp=o['hp']+o['HJ'][s]+hd_,e=e,uon=w,wi=max(0,min(1,o['wi'][s])),y=o['yf'][s],p=max(-20,min(70,o['pit'][s])),g=G[i],an=o['an'][s]+(hd_ if o['wi'][s]<.5 else V()),dz=0.); f.update(dict(b=BB[s][i][0],dz=BB[s][i][1]) if BB[s][i] else {}); FR[s].append(f)
    gh={s:{i:(P[i]['yf'][s],P[i]['pit'][s],0.) for i in range(len(P)) if G[i]>.97} for s in SD}
    if ghim_: [gh[s].update(ghim_[s]) for s in SD]
    K=chan_dep(ten,tt,FR,gh)
    for t_ in [float(x) for x in __import__('os').environ.get('SOI','').split(',') if x]:
        for s in SD:
            for i,t in enumerate(tt):
                if t==t_ and ten=='Chuoi': f=FR[s][i]; k=K[s][i]; print('CK chan soi',s,t,'wi %.2f uon %.2f y0 %.0f p0 %.0f b %s -> y %.0f p %.0f sw %.0f lan %.0f'%(f['wi'],f['uon'],f['y'],f['p'],'b' in f,k['y'],k['p'],k['sw'],k['lan']))
    for s in SD:
        for i,o in enumerate(P): k=K[s][i]; o['yf'][s]=k['y']; o['pit'][s]=k['p']; o['an'][s]=k['an']-(V((0,0,-float(HA[i]))) if o['wi'][s]<.5 else V()); o['pole'][s]=(k['pg'],1.); o.setdefault('lan',{})[s]=k['lan']; o.setdefault('sw',{})[s]=k['sw']
    return K
