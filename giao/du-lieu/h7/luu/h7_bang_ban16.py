# Nguon dang tu clip + bang cham dat, cam giao, noi
D_=np.load(R+'anims/giao/tmp/slash/dl.npz'); TT=D_['TT']; ZG=THU['z'].copy(); SD='rl'
ix=lambda t:int(round((min(max(t,78),210)-78)*2)); vq=lambda q:Q([float(a) for a in q]); vv=lambda q:V([float(a) for a in q])
def cau(a,b,u):                                                  # noi hai huong theo cung lon
    a,b=a.normalized(),b.normalized(); w=a.angle(b)
    if w<1e-4: return b.copy()
    if w>3.1: return a.lerp(b,u).normalized()
    return ((a*math.sin((1-u)*w)+b*math.sin(u*w))/math.sin(w)).normalized()
# ---- don 4, khung 159-165: ba goc cua clip lech nhau nen khung 3D xoay NGUOC ve; clip xoay tiep mot mach: nhin phai -> quay lung -> nhin trai -> quay ra truoc
D_={k:D_[k].copy() for k in D_.files}
def xoay_mach(t0=159.,t1=165.,giua=((160,118),(161,190),(162,245),(163,300),(164,340))):
    ph=math.radians(53.5); W3=Mx(((0,1,0),(-1,0,0),(0,0,1)))@Mx.Rotation(ph,3,'Z'); Wi=W3.transposed(); i0,i1=ix(t0),ix(t1)
    hb=lambda n:Wi@vq(D_['q_'+n][0]).to_matrix()
    def dung(u,h): d=V((math.sin(rad(h)),-math.cos(rad(h)),0)); f=(d-u*d.dot(u)).normalized(); b=-f; l=b.cross(u); return Mx((l,b,u)).transposed()
    def tim(m): u=m.col[2].normalized(); f=-m.col[1]; return max(range(0,360,1),key=lambda h:(-dung(u,h).col[1]).dot(f))
    G_={}
    for n in ('chest','pelvis','head'):
        a,b=(Wi@vq(D_['q_'+n][i]).to_matrix() for i in(i0,i1)); ha,hb_=tim(a),(tim(b)+180)%360+180; lech=lambda t:0.; e0,e1=0,0
        if n=='chest': print('CK xoay chest',ha,hb_)
        g=pchip([(t0,ha)]+[(t,h+((hb_-G_['chest'][1])*(t-t0)/(t1-t0) if n!='chest' else 0)) for t,h in giua]+[(t1,hb_)]); G_[n]=(ha,hb_)
        for i in range(i0+1,i1):
            t=78+i/2; w=sm((t-t0)/(t1-t0)); u=cau(a.col[2],b.col[2],w); dg=(Wi@vq(D_['q_chest_goc'][i]).to_matrix()).col[2] if 'q_chest_goc' in D_ else u; u=(u*.35+dg*.65).normalized(); h_=rad(g(t)); u=(u+V((math.sin(h_),-math.cos(h_),0))*(.42*math.exp(-((t-161.7)/.9)**2)*sm((t-t0)/1.5))).normalized(); q=(W3@dung(u,g(t))).to_quaternion(); D_['q_'+n][i]=[q.w,q.x,q.y,q.z]
    for s_ in SD:                                                # chan co trong he hong, khong cat nhau
        sg=-1 if s_=='r' else 1; P0,P1=(vq(D_['q_pelvis'][i]).to_matrix() for i in(i0,i1)); co=dict(du=V((sg*.22,-.72 if s_=='r' else -.45,-.70)).normalized(),on=V((sg*.10,.62 if s_=='r' else .72,-.75)).normalized())
        for i in range(i0+1,i1):
            t=78+i/2; P_=vq(D_['q_pelvis'][i]).to_matrix(); R_={}
            for k in('du','on'): a,b=P0.transposed()@vv(D_[k+'_'+s_][i0]),P1.transposed()@vv(D_[k+'_'+s_][i1]); R_[k]=P_@(cau(a,co[k],sm((t-t0)/2.5)) if t<161.5 else co[k] if t<162.5 else cau(co[k],b,sm((t-162.5)/2.5))); D_[k+'_'+s_][i]=list(R_[k])
            D_['ak_'+s_][i]=list(R_['du']*l1+R_['on']*l2); a=P_@V((0,-1,0)); D_['bc_'+s_][i]=[a.x,a.y,a.z]
TEN=('pelvis','chest','head'); D_['q_chest_goc']=D_['q_chest'].copy(); xoay_mach()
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
kz=[(float(t),nang(t,vv(d))) for t,d in zip(D_['tz'],D_['dz'])]; kz=[(78.,ZG),(79.6,V((.35,.85,-.42)).normalized()),(80.8,V((.87,.25,-.42)).normalized())]+[k for k in kz if 81.5<k[0]<200]+[(200.5,ZG),(211.,ZG)]
TEN=('pelvis','chest','head')
# ---- cu giang don 4: hong roi han xuong (z tuyet doi), chan truoc buoc xa, nguc gap theo, luoi cam sau vao nen
GAP=pchip([(78,0.),(163.5,0.),(166.,-10.),(167.4,-4.),(169.2,13.),(170.6,5.),(172.,8.),(180.,5.),(184.5,0.),(211,0.)])
GH=pchip([(167.,.90),(167.5,.80),(168.,.69),(168.5,.575),(169.,.455),(169.6,.405),(171.4,.462),(173.4,.425),(176.5,.436),(179.5,.462),(182.,.50),(184.,.575),(186.,.67),(188.5,.74),(192.,.80)]); GHw=pchip([(78,0.),(167.,0.),(168.,1.),(184.5,1.),(191.5,0.),(211,0.)])
CHW=pchip([(78,0.),(164.5,0.),(167.2,1.),(181.,1.),(188.5,0.),(211,0.)]); CHx=pchip([(78,0.),(183.,0.),(186.5,.17),(188.5,.17),(195.,0.),(211,0.)]); CHd=V((.683,.730,0)); CHR=dict(l=.03,r=-.03); CHP=(CHd*.75+V((0,0,.85))).normalized()
H3=pchip([(132.5,132.5),(133.5,133.5),(136.9,138.7),(140.5,139.7),(142.,140.8),(143.,141.6),(144.,142.4),(147.5,147.5),(148.5,148.5)])      # don 3: chem dut khoat, xong o 137 roi khoa the
HT=pchip([(78,78),(171,171),(180,178.6),(185.5,185.5),(211,211)])      # giu the giang: than gan nhu dung yen nhu clip
CAM=pchip([(78,0.),(168.3,0.),(169.,1.),(181.2,1.),(183.6,0.),(211,0.)]); CAMz=-.15; CAMh=V((-.46,-.888,0))      # luoi cam trong nen, huong co dinh
DUOI=lambda ten,t:(pchip([(78,0.),(132.,0.),(133.6,1.),(144.4,1.),(147.,0.),(211,0.)])(t) if ten in('Chuoi','Nhap') else max(0.,1-t/4.) if ten=='Ve3' else max(0.,(t-4.)/4.) if ten=='Vao4' else 0.)      # duoi het tay
XOE=lambda ten,t:sm(pchip([(78,0.),(134.6,0.),(136.8,1.),(142.4,1.),(145.,0.),(211,0.)])(t) if ten in('Chuoi','Nhap') else max(0.,1-t/4.) if ten=='Ve3' else max(0.,(t-4.)/4.) if ten=='Vao4' else 0.)      # ban tay trai dung len, long ban tay day ra
NHA,NHB=168.,1.                                                  # co tay trai xoay theo can luc giang: bat dau, dai
MON=pchip([(78,1.),(180.4,1.),(182.,.42),(184.,.6),(186.,1.),(211,1.)]); MONG=lambda ten,t,h_:MON(t) if ten in('Chuoi','Nhap') else 1.      # mo ngon truoc khi buong can
LUN=lambda ten,t:.88 if ten in('Chuoi','Nhap') and 163<t<186 else 1.      # ap ut, ut bot gap cho khoi lun vao can
def san_c(t,ten,P_,gR,Z,ben,ng):
    Z1=san(P_,gR,Z,ben,ng); w=CAM(t) if ten in('Chuoi','Nhap') else 0
    if w<.001: return Z1
    q=max(-.9,min(.9,(CAMz-P_.z)/(ZT-gR))); d=CAMh*math.sqrt(1-q*q)+V((0,0,q)); return cau(Z1,d,w)
def nguon_cung(t):                                               # dang cua clip tai t, lung cung
    g=GAP(t); x=HT(t) if 171<t<185.5 else H3(t) if 133.5<t<147.5 else t; e=nguon0(math.floor(x*2)/2)
    if x*2%1>1e-3:
        b=nguon0(math.floor(x*2)/2+.5); u=x*2%1
        for k in TEN: q=b['q'][k]; e['q'][k]=e['q'][k].slerp(q if q.dot(e['q'][k])>0 else -q,u)
        for k in e['v']: e['v'][k]=e['v'][k].lerp(b['v'][k],u)
    if abs(g)>.01:
        for k,x in(('chest',1.),('head',.55 if g>0 else .3)): e['q'][k]=e['q'][k]@Q((1,0,0),rad(g*x))
    return e
def nguon0(t):
    i=ix(t); return dict(q={k:vq(D_['q_'+k][i]) for k in TEN},v={n+'_'+s:vv(D_[n+'_'+s][i]) for n in('bt','ct','du','on','bc','ak') for s in SD})
# sua huong giao trong he nguc o cho clip nhoe hoac tay khong voi toi: (t, huong) ; None = giu huong cua clip
GZ=[[(78,None),(79.5,(-.55,-.16,-.82)),(82,(-.47,-.14,-.87)),(87,(-.44,-.18,-.88)),(90,None)],[(100.5,None),(102,(.80,-.55,-.22)),(103,(.88,-.45,-.12)),(104,None)],[(104,None),(105.7,(.05,.90,.43)),(107.8,(-.90,-.35,-.25)),(109.2,None)],[(119,None),(120,(.62,.70,.34)),(121,None)],
    [(151.4,None),(152.5,(-.74,-.14,-.65)),(155.2,(-.95,.05,-.08)),(157,(-.96,.08,.08)),(158.6,(-.80,.58,.10)),(159.6,(-.80,.56,.05)),(160.6,(-.68,.54,-.40)),(161.8,(-.12,.28,-.95)),(162.8,(.08,.72,-.69)),(164,(-.25,.95,-.18))],[(164,(-.25,.95,-.18)),(165,(-.46,.87,.12)),(166,(-.50,.75,.43)),(167,(-.40,.72,.57)),(168,None)],[(168,None),(169.1,(-.93,-.20,-.30)),(181,(-.93,-.20,-.30)),(184,None)]]
_kd=duong(kz)
for g_z in GZ:
    kz=[k for k in kz if not g_z[0][0]-.01<=k[0]<=g_z[-1][0]+.01]+[(t,_kd(t) if d is None else nang(t,(vq(D_['q_chest'][ix(t)]).to_matrix()@V(d)).normalized())) for t,d in g_z]
kz.sort(key=lambda k:k[0]); ZC_=duong(kz); ZC=lambda t:ZC_(H3(t) if 133.5<t<147.5 else t)
QG={k:(Rg(k) if k!='head' else nga(THU['ng'],.3,THU['yc']+18)).to_quaternion() for k in('pelvis','spine_01','spine_02','chest','neck','head')}
# ---- lung mem: hong dan, luc truyen len tung dot (lech nhip), ngoai ra nay nhe va cuon lung khi tiep dat. Hong va chan khong doi
CUON=pchip([(78,0.),(80.5,0.),(84.5,3.),(88,-6.),(92,-7.),(95.4,2.),(97.4,14.),(100,3.),(102.5,-7.),(105,-3.),(109,3.),(113,7.),(118,9.),(121.5,2.),(125,-7.),(130,-5.),(133.2,3.),(135.6,15.),(138.5,2.),(141.5,-3.),(144.5,0.),(146.5,-3.),(149.,-3.),(152.5,-7.),(157,-4.),(160,0.),(163,-3.),(165,-9.),(167.4,-7.),(169.6,11.),(171.4,3.),(173.5,7.),(177,4.5),(180.5,7.),(186,1.),(190,-3.),(196,0.),(211,0.)])      # + = gap truoc, do, cong them vao tong ba dot
GIUD=pchip([(78,1.),(80.,1.),(83.,0.),(106.,0.),(108.6,.9),(110.4,.9),(113.,0.),(121.5,0.),(123.5,.6),(124.5,.6),(127.,0.),(153.,0.),(155.2,.9),(157.8,.9),(159.5,.2),(161.8,.9),(163.4,.9),(165.6,0.),(211,0.)])      # luc giao sat nguoi: tra lung ve gan dang cu
def lung_mem(w=2*math.pi*4.2,ze=.48,tre=2.4):
    n=265; T=[78+i/2 for i in range(n)]; E=[nguon_cung(t)['q'] for t in T]; ex=lambda q:np.array((q if q.w>=0 else -q).to_exponential_map())
    r=np.array([ex(e['pelvis'].inverted()@e['chest']) for e in E]); h=np.array([ex(e['chest'].inverted()@e['head']) for e in E]); r[:,0]+=[rad(CUON(t)) for t in T]
    def lo_xo(r):                                                # bam theo co quan tinh, bu tre de giu dung nhip don
        y=r[0].copy(); v=y*0; o=[]; dt=1/240
        for i in range(n+6):
            a,b=r[min(i,n-1)],r[min(i+1,n-1)]
            o.append(y.copy())
            for k in range(4): v=v+(w*w*(a+(b-a)*k/4-y)-2*ze*w*v)*dt; y=y+v*dt
        o=np.array(o); x=np.arange(n)+2.3; j=x.astype(int); f=(x-j)[:,None]; return o[j]*(1-f)+o[j+1]*f
    y=r*.3+lo_xo(r)*.7; hy=h*.4+lo_xo(h)*.6
    def lay(y,d): x=np.clip(np.arange(n)+d,0,n-1); j=np.minimum(x.astype(int),n-2); f=(x-j)[:,None]; return y[j]*(1-f)+y[j+1]*f
    q_=lambda v:Q([float(a) for a in v]); A1,A2,A3,HH=lay(y,tre)*.36,y*.36,lay(y,-tre)*.28,lay(hy,-1.5); O=[]
    for i,e in enumerate(E):
        p_=e['pelvis']; a=p_@q_(A1[i]); b=a@q_(A2[i]); c=b@q_(A3[i]); o=dict(pelvis=p_,spine_01=a,spine_02=b,chest=c,head=c@q_(HH[i])); g=GIUD(T[i])
        if g>.001:
            C0=e['chest'] if e['chest'].dot(p_)>0 else -e['chest']; u_=dict(spine_01=p_.slerp(C0,.33),spine_02=p_.slerp(C0,.66),chest=C0,head=e['head'])
            for k,x in u_.items(): o[k]=o[k].slerp(x if x.dot(o[k])>0 else -x,g)
        O.append(o)
    dl=[2*math.degrees(math.acos(min(1,abs(O[i]['chest'].dot(E[i]['chest']))))) for i in range(n)]; print('CK Chuoi lung: nguc lech so voi cu tb %.1f max %.1f luc %.1f'%(sum(dl)/n,max(dl),T[int(np.argmax(dl))])); return O
_LUNG=None
# ---- cu giang: nguoi quay ve phia mui giao (vai phai dua ra truoc), mat nhin mui giao
HUW=pchip([(78,0.),(164.5,0.),(167.4,1.),(181.5,1.),(188.,0.),(211,0.)]); HUL=dict(pelvis=54.,chest=34.)      # so do con lech sang trai so voi huong mui
def huong_mui(t,q):
    w=HUW(t)
    if w<.001: return q
    az=lambda v:math.degrees(math.atan2(v.x,-v.y)); a0=az(CAMh); d={}
    for k in('pelvis','chest'): d[k]=((a0+HUL[k]-az(q[k].to_matrix()@V((0,-1,0)))+180)%360-180)*w
    for k,u in(('pelvis',0.),('spine_01',.33),('spine_02',.66),('chest',1.),('head',1.)): q[k]=Q((0,0,1),rad(d['pelvis']+(d['chest']-d['pelvis'])*u))@q[k]
    f=(CAMh.normalized()*1.9+V((0,0,-.95))).normalized(); l=(V((0,0,1)).cross(-f)).normalized()*-1; b=-f; u_=V((0,0,1)); u_=(u_-b*u_.dot(b)).normalized(); l=b.cross(u_); h=Mx((l,b,u_)).transposed().to_quaternion(); q['head']=q['head'].slerp(h if h.dot(q['head'])>0 else -h,w); return q
# ---- nhip phu: sau moi cu dung, luc chay tiep hong > nguc > dau > vai, moi khuc tre hon khuc truoc roi tat dan; khong bo phan nao dung im
NHIP=[(97.2,.45),(102.6,.35),(138.6,.75),(168.9,1.),(201.,.5)]
def nhip_(t,tre):
    y=0.
    for t0,a in NHIP:
        x=t-t0-tre
        if x>0: y+=a*math.exp(-x/6.5)*math.sin(2*math.pi*x/8.5)*sm(x/1.5)
    return y*(1-sm((t-205.)/4.5))
def nhip_than(t,q):
    n0,n1,n2=nhip_(t,0.),nhip_(t,1.3),nhip_(t,2.8)
    for k,(gx,gy,gz) in dict(pelvis=(2.*n0,1.5*n0,3.*n0),spine_01=(3.*n0,1.*n0,1.*n0),spine_02=(5.*n1,-.5*n1,-1.5*n1),chest=(7.*n1,-2.*n1,-4.*n1),head=(6.*n2,2.*n2,-3.*n2)).items(): q[k]=q[k]@Q((1,0,0),rad(gx))@Q((0,1,0),rad(gy))@Q((0,0,1),rad(gz))
    return q
def vai_(P,tt,G):                                                # xuong don di theo canh tay: gio cao thi nhac vai, vuon toi thi dua vai; tre nhe + nhip phu
    n=len(P); w=np.exp(-.5*(np.arange(-10,11)/2.6)**2); w/=w.sum()
    for s in SD:
        u=np.array([list(o['R']['chest'].transposed()@o['bt'][s]) for o in P]); nh=np.clip((u[:,2]+.60)*17,-3,22); to=np.clip((-u[:,1]-.25)*15,-9,13); y=np.stack([nh,to],1); y=np.stack([np.convolve(np.pad(y[:,k],10,'edge'),w,'valid') for k in range(2)],1); y=y[np.maximum(0,np.arange(n)-2)]
        for i,o in enumerate(P): z=1-G[i]; m=nhip_(tt[i],2.2); o.setdefault('vai',{})[s]=((y[i,0]-6.*m)*z,(y[i,1]+5.*m)*z)
    dat_vai(P)
def dat_vai(P):
    for o in P:
        for s in SD: sg=1 if s=='l' else -1; a,b=o['vai'][s]; o['R']['clavicle_'+s]=o['R']['chest']@(Q((0,1,0),rad(-sg*a))@Q((0,0,1),rad(-sg*b))).to_matrix()
def nguon(t):
    global _LUNG
    if _LUNG is None: _LUNG=lung_mem()
    e=nguon_cung(t); e['q']=nhip_than(t,huong_mui(t,{k:v.copy() for k,v in _LUNG[ix(t)].items()})); return e
def than_(e,g):                                                  # xoay tung dot than
    q=e['q']; qp,qc,qh=q['pelvis'],q['chest'].copy(),q['head'].copy(); qc=qc if qc.dot(qp)>0 else -qc; qh=qh if qh.dot(qc)>0 else -qh; O={}
    a=2*math.degrees(math.acos(min(1,abs(qh.dot(qc))))); qh=qc.slerp(qh,min(1,62/max(a,1)))                    # co khong van qua nguong
    for k,x in(('pelvis',qp),('spine_01',q.get('spine_01') or qp.slerp(qc,.33)),('spine_02',q.get('spine_02') or qp.slerp(qc,.66)),('chest',qc),('neck',qc.slerp(qh,.45)),('head',qh)):
        y=QG[k]; y=y if x.dot(y)>0 else -y; O[k]=x.slerp(y,g).to_matrix()
    return O
def yaw_(d,cu=None):
    y=math.degrees(math.atan2(d.x,-d.y)); return y if cu is None else y+360*round((cu-y)/360)
ank=lambda b,y,p:(lambda d,f_:V((b[0],b[1],0))-d*(PB_*math.cos(f_)-(GD-.02)*math.sin(f_))+V((0,0,.02+(GD-.02)*math.cos(f_)+PB_*math.sin(f_))))(Rz(y)@V((0,-1,0)),rad(max(0,p)))   # co chan khi mui o b (Blender xy)
def bong(A_,y,p): q=ank((0,0),y,p); return (A_.x-q.x,A_.y-q.y)
# cham dat: (chan, t0, t1, goc nhac got [(t,do)], huong [(t,yaw)] hay None = theo clip)
CD=[('r',77,87.4,[(78,0),(84,0),(87.4,40)]),('l',77,90.4,[(78,0),(80,10),(83,52),(88,50),(90.4,45)]),('r',95.4,108.6,[(95.4,30),(96.5,0),(98.5,10),(101,62),(108.6,66)]),('r',112.5,115.3,[(112.5,64),(115.3,66)]),('r',118,122.4,[(118,66),(119,60),(121,30),(122.4,58)]),('l',98.4,121.6,[(98.4,14),(99.6,0),(112,20),(118,30),(121.6,60)]),
    ('l',132.6,149.8,[(132.6,34),(134.5,10),(137,48),(142,48),(144,4),(147,0),(149.8,62)]),('r',134.6,143.3,[(134.6,20),(136,0),(142.5,0),(143.3,34)]),('l',167.2,188.5,[(167.2,40),(168.6,24),(170,30),(181,28),(188.5,58)]),('r',168.2,211,[(168.2,0),(211,0)]),('l',200,211,[(200,30),(202,0),(211,0)])]
BAY=[(90.4,95.4,(.45,0.),.62),(122.4,132.6,(1.0,0.),.55),(149.8,167.2,(1.35,0.),1.0)]      # (roi dat, dap, di toi (truoc, ra may), cao them)
LE=[('r',108.6,112.5),('r',115.3,118.),('r',143.3,147.6)]; HAH=pchip([(108,0.),(111,-.10),(118,-.12),(121,0.),(168.5,0.),(170.2,-.05),(181,-.05),(185,0.)])      # chan le tren san; ha hong
GIU=((-.12,-.90,-.42),(.10,-.93,-.35))                         # tay phai luc giu the giang: khuyu ra ben phai, co tay truoc hong
RO,LO=((-.80,-.30,.45),(.05,-.10,.98)),((.80,-.45,.40),(-.05,-.45,.88))    # hai tay nang giao tren dau (cuoi don 1)
NG=((-.30,-.72,-.62),(.25,-.95,.20)); NL=((.80,-.50,.20),(-.60,-.78,-.15)); LUNG=((-.60,.35,-.72),(-.60,.30,-.74)); GG4=((.01,-.89,-.45),(-.20,-.24,-.95)); GL=((.85,.10,-.45),(-.10,-.95,-.20))
LT=((.985,.12,.10),(.98,.10,.16)); RT=((-.955,.16,.25),(-.95,.13,.29))      # don 3: hai tay duoi thang
MOC_TAY=[('l',[(88.5,None),(91.5,((.75,.0,-.66),(.75,-.45,-.48))),(94,((.70,-.20,-.68),(.60,-.65,-.40))),(97,None)]),('l',[(99,None),(101.4,LO),(104.4,LO),(107.4,NL),(109.2,NL),(112.2,None)]),('l',[(118.8,None),(123.4,None)]),('l',[(131.6,None),(133.8,((.80,-.45,-.42),(.72,-.68,-.15))),(135.2,((.90,-.12,-.42),(.93,-.22,-.28))),(136.6,((.985,.10,.17),(.965,.06,.27))),(137.6,LT),(142.1,LT),(145.,None)]),('l',[(159.5,None),(161.5,((.55,-.78,-.30),(-.35,-.90,.20))),(164,((.35,-.75,.55),(-.45,-.60,.65))),(166,((.35,-.75,.55),(-.45,-.60,.65))),(167.,((.45,-.88,-.05),(-.45,-.88,.05))),(168.3,((.45,-.85,.35),(-.40,-.40,-.82))),(169.2,GG4),(185.,GG4),(186.5,((.72,-.50,-.45),(.15,-.95,.20))),(191,None)]),
 ('r',[(78,None),(80,LUNG),(85.5,LUNG),(90.5,None)]),('r',[(99.5,None),(101.6,RO),(104.2,RO),(107.4,NG),(109.6,NG),(112.6,((-.80,-.15,-.58),(-.60,-.62,-.50))),(115,None)]),('r',[(117,None),(119.8,((-.25,-.75,-.60),(.40,-.90,-.10))),(122.6,None)]),('r',[(130.5,None),(132.4,((-.60,-.55,-.58),(-.35,-.82,-.45))),(133.4,((-.58,-.68,-.45),(-.52,-.75,-.40))),(134.4,((-.66,-.72,-.22),(-.62,-.76,-.19))),(135.3,((-.90,-.42,-.02),(-.89,-.45,.02))),(136.2,((-.97,-.02,.22),(-.97,-.04,.25))),(137.2,RT),(142.1,RT),(144.4,((-.965,.06,-.24),(-.96,-.06,-.27))),(147.,None)]),
 ('r',[(150,None),(152.5,((-.50,.40,-.77),(-.60,.45,-.66))),(155.2,((-.65,.42,-.63),(-.72,.45,-.53))),(157,((-.65,.40,-.64),(-.75,.40,-.53))),(158.6,((-.78,.0,-.62),(-.60,-.40,-.69))),(160,((-.65,-.40,-.65),(-.30,-.80,-.52))),(161.5,((-.55,-.80,-.25),(.25,-.97,.0))),(163,((-.55,-.80,.20),(.80,-.38,.45))),(164,((-.72,-.50,.38),(.35,-.30,.88))),(165.4,((-.50,-.68,.50),(.52,-.28,.80))),(167.4,((-.50,-.82,.22),(.62,-.68,.38))),(169.4,GIU),(170.7,((-.12,-.93,-.35),(.10,-.965,-.24))),(174.5,GIU),(179.5,((-.12,-.88,-.46),(.10,-.85,-.52))),(184,((-.12,-.88,-.46),(.10,-.85,-.52))),(187,((-.65,-.65,-.30),(-.30,-.88,.40))),(190.6,None)])]
def muot_(P,sg=1.4):                                             # lam muot huong tay trong he nguc
    n=len(P); w=np.exp(-.5*(np.arange(-6,7)/sg)**2); w/=w.sum()
    for s in SD:
        for k in('bt','ct'):
            y=np.array([list(o['R']['chest'].transposed()@o[k][s]) for o in P]); y=np.stack([np.convolve(np.pad(y[:,c],6,'edge'),w,'valid') for c in range(3)],1); y[0]=list(P[0]['R']['chest'].transposed()@P[0][k][s]); y[-1]=list(P[-1]['R']['chest'].transposed()@P[-1][k][s])
            for o,q in zip(P,y): o[k][s]=(o['R']['chest']@vv(q)).normalized()
tb=lambda k:pchip(k); LECH=V((0,0,0))
def khuyu_muot(P,sg=3.):                                         # huong khuyu uu tien, lam muot trong he nguc
    n=len(P); w=np.exp(-.5*(np.arange(-10,11)/sg)**2); w/=w.sum()
    for s in SD:
        y=np.array([list(o['R']['chest'].transposed()@((o['bt'][s]-o['ct'][s])*1.2+o['R']['chest']@V(((-.40 if s=='r' else .40),.20,-.28)))) for o in P]); y=np.stack([np.convolve(np.pad(y[:,k],10,'edge'),w,'valid') for k in range(3)],1)
        for o,q in zip(P,y): o.setdefault('pl',{})[s]=o['R']['chest']@vv(q)
exec(open(R+'anims/giao/script/h7_chan.py',encoding='utf-8').read())
def P_chuoi(tt,F):
    n=len(tt); E=[nguon(t) for t in tt]; G=[F['g'](t) for t in tt]; P=[]; RG=np.zeros((n,3)); AR={s:[None]*n for s in SD}
    for i,e in enumerate(E):
        Rr=than_(e,G[i]); o=dict(R=Rr,g=G[i],HJ={s:Rr['pelvis']@(hd('thigh_'+s)-hd('pelvis')-hmid) for s in SD},bt={},ct={},an={},wi={},yf={},pit={},pole={}); 
        for s in SD: o['bt'][s]=e['v']['bt_'+s]; o['ct'][s]=e['v']['ct_'+s]; du,on=e['v']['du_'+s],e['v']['on_'+s]; q=(du*l1+on*l2)*.25+e['v']['ak_'+s]*.75; q=q*min(1,.995*LL/q.length); AR[s][i]=o['HJ'][s]+q+CHd*(CHR[s]*CHW(tt[i])); k=du-on; o['pole'][s]=(k if k.length>1e-3 else V((0,-1,0)),sm((k.length-.12)/.35)*(1-G[i]))
        w_=CHW(tt[i])
        if w_>.01: k0,w0=o['pole']['l']; o['pole']['l']=(k0,w0+(1-w0)*w_)      # goi chan tru theo dung clip
        P.append(o)
    for s,kh in MOC_TAY:                                         # tay roi can / khung mo: di qua cac moc trong he nguc (None = dang cua clip)
        kk=[]
        for t_,d in kh:
            k=min(range(n),key=lambda k:abs(tt[k]-t_)); lc=P[k]['R']['chest'].transposed(); kk.append((k,*( (lc@P[k]['bt'][s],lc@P[k]['ct'][s]) if d is None else (V(d[0]).normalized(),V(d[1]).normalized())))) 
        for (a,a1,a2),(b,b1,b2) in zip(kk[:-1],kk[1:]):
            for k in range(a,b+1): u=sm((k-a)/(b-a)); C_=P[k]['R']['chest']; P[k]['bt'][s]=C_@cau(a1,b1,u); P[k]['ct'][s]=C_@cau(a2,b2,u)
    muot_(P); khuyu_muot(P); vai_(P,tt,G)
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
            for m in range(i,j+1): u=(m-i+1)/(j-i+1); HP[m]=h0.lerp(he,u); ub=u**1.3 if b_[0]>149 else u; HP[m].z=h0.z+(he.z-h0.z)*ub+b_[3]*4*ub*(1-ub)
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
    for i,t in enumerate(tt): hp[i,2]+=(GH(t)-hp[i,2])*GHw(t); hp[i,0]+=CHd.x*CHx(t); hp[i,1]+=CHd.y*CHx(t)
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
    TC={s:[next((c for c in CT if c['s']==s and c['a']<=t<=c['b']),None) for t in tt] for s in SD}
    def xong(K):
        for s in SD:
            for i,c in enumerate(TC[s]):
                if c: c['y'][i]=K[s][i]['y']; c['p'][i]=K[s][i]['p']
    ap_chan('Chuoi',tt,P,G,{s:[(c['b0'],0.) if c else None for c in TC[s]] for s in SD},None,xong)
    for i,(t,o) in enumerate(zip(tt,P)):                         # ve thu the: nguoi con lun xuong roi tho ra, dung o khung cuoi thi het
        if t>200.5: x=(t-200.5)/(210-200.5); a=math.sin(math.pi*x)**2; a1=math.sin(math.pi*max(0,min(1,(x-.10)/.9)))**2; a2=math.sin(math.pi*max(0,min(1,(x-.2)/.8)))**2; o['hp'].z-=.016*a; o['hp'].x+=.006*a; C=o['R']; Lx=lambda d:Mx.Rotation(rad(d),3,'X'); C['spine_02']=C['spine_02']@Lx(1.5*a1); C['chest']=C['chest']@Lx(3.5*a1); C['neck']=C['neck']@Lx(1.*a2); C['head']=C['head']@Lx(-2.*a2); [C.__setitem__('clavicle_'+s,C['clavicle_'+s]@Lx(0)@Mx.Rotation(rad((-1 if s=='l' else 1)*-4.*a2),3,'Y')) for s in SD]
    global KQ; KQ=dict(P=P,CT=CT,tt=list(tt),D=D0,hp=hp); return P
Z9=[(0,0.),(999,0.)]
TL=dict(g=[(78,1),(79.2,.45),(81,0),(195,0),(199.5,.55),(202.5,1),(211,1)],xt=Z9,chong=Z9,
 tR=[(78,-.70),(97,-.70),(101,-1.38),(105.5,-1.40),(108,-1.10),(112,-1.10),(117,-1.45),(133,-1.42),(142.5,-1.36),(146,-.78),(154,-.78),(159,-.95),(165,-1.02),(184,-1.0),(190,-.92),(196,-.80),(200.5,-.70),(211,-.70)],
 gL=[(78,-.35),(98,-.90),(105.8,-.90),(106.4,-1.45),(110.5,-1.45),(114,-1.30),(118,-1.0),(122,-.95),(134,-.92),(137,-1.35),(160,-1.35),(163.5,-1.20),(167,-1.24),(168.8,-1.36),(171.6,-1.42),(183,-1.42),(187,-1.45),(200,-.45),(211,-.35)],
 wL=[(78,0),(98.8,0),(101.6,1),(104.2,1),(105.8,0),(106.2,0),(107.8,1),(118.8,1),(120.2,0),(122.2,0),(125.6,1),(132.4,1),(134.4,0),(161.8,0),(164,1),(181.2,1),(185.5,0),(211,0)],
 wR=[(78,1),(109,1),(110.4,0),(116,0),(119.8,1),(211,1)],
 own=[(78,0),(108.8,0),(110.8,1),(118.3,1),(119.8,0),(211,0)],P=P_chuoi,z=ZC,ben=1)
g_=lam('Nhap',78,210,TL,[]); _g0=g_(78); _g0['ha']=0.; g_=lam('Chuoi',78,210,TL,[('Chuoi',78,210),('Danh1',78,104),('Danh2',104,119),('Danh3',119,142),('Danh4',142,183),('Thu',183,210)],(_g0,_g0))
# ---- noi: ve thu the / vao don manh. Dang noi giua hai dang; mot chan giu dat, chan kia buoc
def noi_dang(t0,Dd,tru,qua,ztay,yq=0,vao=False,via=None):        # tru = chan giu nguyen mui; qua = nhac chan buoc; via=[(u,huong giao)]; Dd = so khung video
    k=KQ; i0=k['tt'].index(t0); p0=k['P'][i0]; e0=p0['src']; hp0=vv(k['hp'][i0]); C0={s:[c for c in k['CT'] if c['s']==s and c['a']<=t0<=c['b']][0] for s in SD}; y0={s:C0[s]['y'][i0] for s in SD}; f0={s:C0[s]['p'][i0] for s in SD}; y1={s:THU['f'+s]+360*round((y0[s]-THU['f'+s])/360) for s in SD}
    b0={s:C0[s]['b0'] for s in SD}; at_=ank(b0[tru],y1[tru],0); D1=V((at_.x,at_.y,0))-(lambda q:V((q.x,q.y,0)))(pv(GF[tru][0],0,GF[tru][1])); k2='l' if tru=='r' else 'r'; A1=D1+pv(GF[k2][0],0,GF[k2][1]); b1={tru:b0[tru],k2:bong(A1,y1[k2],0)}
    def P_(tt,F):
        P=[]; BB={s:[] for s in SD}
        for t in tt:
            x=t/Dd; x=1-x if vao else x; u=sm(x); g=F['g'](t); q={}
            for n_ in ('pelvis','spine_01','spine_02','chest','head'): a,b=e0['q'][n_],QG[n_]; q[n_]=a.slerp(b if a.dot(b)>0 else -b,u)
            Rr=than_(dict(q=q),0); 
            if x>=1: Rr={n_:QG[n_].to_matrix() for n_ in QG}
            o=dict(R=Rr,g=g,HJ={s:Rr['pelvis']@(hd('thigh_'+s)-hd('pelvis')-hmid) for s in SD},bt={},ct={},an={},wi={},yf={},pit={},pole={}); o['hp']=hp0.lerp(D1+V((0,0,.816)),u)
            for s in SD:
                m=ztay.get(s); 
                for n_,gg in(('bt','u'),('ct','v')):
                    a,b=p0[n_][s],THU[gg+s].normalized(); o[n_][s]=(tay_ng(Rr['chest'],a,b,m,0 if gg=='u' else 1,x) if isinstance(m,list) else cau(a,b,u) if not m else (cau(a,V(m[n_]),sm(x/m['u'])) if x<m['u'] else cau(V(m[n_]),b,sm((x-m['u'])/(1-m['u'])))))
                a,b=x,0; 
                if s==tru: w=sm(x/.75); pi_=f0[s]*(1-sm(x/.6)); y=y0[s]+(y1[s]-y0[s])*w; o['an'][s]=ank(b0[s],y,pi_); o['wi'][s]=1.; BB[s].append((b0[s],0.))
                else:
                    w=sm((x-.12)/.62); y=y0[s]+(y1[s]-y0[s])*w; pi_=f0[s]*(1-sm((x-.05)/.6))+26*math.sin(math.pi*w); o['an'][s]=ank((b0[s][0]+(b1[s][0]-b0[s][0])*w,b0[s][1]+(b1[s][1]-b0[s][1])*w),y,pi_)+V((0,0,qua*math.sin(math.pi*w))); o['wi'][s]=1. if w in(0.,1.) else .94; BB[s].append(((b0[s][0]+(b1[s][0]-b0[s][0])*w,b0[s][1]+(b1[s][1]-b0[s][1])*w),qua*math.sin(math.pi*w)))
                o['yf'][s]=y; o['pit'][s]=pi_; du,on=e0['v']['du_'+s],e0['v']['on_'+s]; kk=du-on; o['pole'][s]=(kk if kk.length>1e-3 else V((0,-1,0)),sm((kk.length-.12)/.35)*(1-sm(x/.5)))
            o['vai']={s:tuple(a*(1-u) for a in p0['vai'][s]) for s in SD}; P.append(o)
        dat_vai(P); khuyu_muot(P); j0=len(tt)-1 if vao else 0; lp={s:p0['pl'][s]-P[j0]['pl'][s] for s in SD}; [o['pl'].__setitem__(s,o['pl'][s]+lp[s]*sm(1-min(1,abs(j-j0)/9))) for j,o in enumerate(P) for s in SD]; ap_chan('noi %g'%t0,list(tt),P,[F['g'](t) for t in tt],BB,{s:{j0:(y0[s],p0['pit'][s],p0['sw'][s])} for s in SD}); return P
    def ng_(x):
        a,b=e0['q']['chest'],QG['chest']; return a.slerp(b if a.dot(b)>0 else -b,sm(x)).to_matrix()
    def tay_ng(C_,a,b,m,k,x):
        L=[(0.,ng_(0).transposed()@a)]+[(q[0],V(q[1+k]).normalized()) for q in m]+[(1.,ng_(1).transposed()@b)]; i=max(0,min(len(L)-2,sum(1 for q in L if q[0]<=x)-1)); return C_@cau(L[i][1],L[i+1][1],sm((x-L[i][0])/(L[i+1][0]-L[i][0])))
    zz=[(0,ZC(t0))]+[(q[0]*Dd,(ng_(q[0])@V(q[1])).normalized() if len(q)>2 else V(q[1]).normalized()) for q in (via or [])]+[(Dd,ZG)]
    if vao: zz=[(Dd-a,d) for a,d in zz[::-1]]
    return P_,duong(zz,1.0),D1
def noi(ten,t0,Dd,tru,qua,via,vao=False,ztay={},bang={}):
    f,z,D1=noi_dang(t0,Dd,tru,qua,ztay,vao=vao,via=via); at=lambda q:pchip(TL[q])(t0); d=lambda a,b:[(0,a),(Dd*.7,b),(Dd,b)] if not vao else [(0,b),(Dd*.3,b),(Dd,a)]
    tk=dict(xt=Z9,chong=Z9,P=f,z=z,ben=-1,g=[(0,0.),(Dd*.5,0.),(Dd,1.)] if not vao else [(0,1.),(Dd*.5,0.),(Dd,0.)],tR=d(at('tR'),-.70),gL=d(at('gL'),at('gL')),wL=([(0,at('wL')),(Dd*.1,at('wL')),(Dd*.35,0),(Dd,0)] if at('wL')>.01 else Z9),wR=Z9,own=[(0,at('own')),(Dd*.18,at('own')),(Dd*.3,0),(Dd,0)] if at('own')>.01 else Z9); tk['wR']=[(0,1.),(Dd,1.)]; tk['bn']=LB[('Chuoi',ix(t0))] if not vao else {}; tk.update(bang)
    m=(g_(t0),g_(210)); m=m[::-1] if vao else m; lam(ten,0,Dd,tk,[(ten,0,Dd)],m); print('CK noi',ten,'dich goc',[round(v,2) for v in D1])
def thay_g_():                                                   # dau noi: goc trong bang duoc tinh bang nam_ cua chuoi
    pass
noi('Ve1',104,14,'l',.10,[(.3,(-.75,-.45,.5)),(.62,(-.75,.6,.1))],ztay=dict(r=dict(u=.5,bt=(-.35,.75,-.55),ct=(-.75,.3,.1)),l=[(.32,(.93,-.15,.30),(.45,-.45,.77))]))
noi('Ve2',119,14,'r',.10,[(.30,(.55,.15,.72),1),(.50,(.35,-.75,.50),1),(.72,(-.25,-.90,-.30),1)],ztay=dict(r=[(.45,(-.80,-.30,-.52),(-.40,-.80,-.30))],l=[(.35,(.85,-.35,-.40),(.60,-.75,-.10))]))
NOI3=dict(via=[(.28,(-.20,.30,.85),1),(.50,(.20,-.75,.55),1),(.72,(-.25,-.90,-.30),1)],ztay=dict(r=[(.45,(-.85,-.05,-.52),(-.50,-.75,-.25))]))
noi('Ve3',142,14,'l',.10,NOI3['via'],ztay=NOI3['ztay'])
noi('Vao4',142,8,'l',.12,NOI3['via'],vao=True,ztay=NOI3['ztay'])
print('CK dich goc cuoi',[round(v,2) for v in KQ['D']]); json.dump(dict(D=list(KQ['D'])),open(R+'anims/giao/tmp/h7/kq.json','w'))
