"""Combo 4 don theo clip 3 goc 'spear slash new.mp4' len nhan vat, dang NGUOI lay thang tu khung 3D (h6_dl.py -> dl.npz), khong tu ve tay.
blender -b Knight_Rig.blend -P h7_dung.py. Action: Chuoi, Danh1..Danh4, Thu + tu lam: Ve1, Ve2, Ve3 (ve the), Vao4 (vao don manh).
Dung lai bo giai tay/giao cua m4_dung.py (thay phan than + chan + huong giao). t = so khung goc truoc cua clip (30 hinh/s), dung 60 hinh/s."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
R=DVK+"/"; _m=open(R+'anims/giao/script/m4_dung.py',encoding='utf-8').read()
def _thay(a,b,n=1):
    global _m
    assert _m.count(a)>=1,a[:60]; _m=_m.replace(a,b) if n==0 else _m.replace(a,b,n)
_i=_m.index("    # ---- than + chan"); _j=_m.index("    H_=np.zeros(n)"); _m=_m[:_i]+"    P=tk['P'](tt,F)\n"+_m[_j:]
_thay("for k in ('hong','yp','yc','cui','nghi','g','rh','lh','tR','wL','gL','own','xt','chong','yd')","for k in ('g','xt','chong','tR','gL','own','wL','wR')")
_i=_m.index("exec(open(R+'anims/giao/script/m4_bang.py'"); _m=_m[:_i]+_m[_m.index("def nam_("):]
_i=_m.index("def huong("); _j=_m.index("def san("); _m=_m[:_i]+"huong=lambda tk,t: tk['z'](t)\n"+_m[_j:]
_i=_m.index("        t=tt[i]; o=P[i]; yc=F['yc'](t)"); _j=_m.index("        return S,W,(pole.normalized()"); _m=_m[:_i]+"""        o=P[i]; S=M['upperarm_'+s].translation; b_,c_=o['bt'][s],o['ct'][s]; gw=o['g']; gu,gv=THU['u'+s]*la,THU['v'+s]*lb; W=S+toi((b_*la+c_*lb).lerp(gu+gv,gw)); Rc=o['R']['chest']; pole=o['pl'][s]; W=day_(M,W,S,gw); pg=gu-(gu+gv)*.5
"""+_m[_j:]
_thay("hr=1-ow if ow<=.02 or ow>=.98 else 1.; hl=max(wL,1. if ow>.02 else 0)","hr=F['wR'](t); hl=wL")
_thay("        if ow>.02 and ow<.98: hr=min(1,(1-ow)*3); hl=min(1,ow*3)\n","")
_thay("O=O.lerp(l_[2]+l_[3]@GR['l']-Z*gR,ow)","O=O.lerp(l_[2]+l_[3]@GR['l']-Z*gL,ow)"); _thay("('l',hl,gR if ow>.02 else gL)","('l',hl,gL)")
_thay("(F['gL'](t) if s=='l' and F['own'](t)<.02 else F['tR'](t))","(F['gL'](t) if s=='l' else F['tR'](t))")
_thay("+(SG[:,None]!=SG[None])*(9 if s=='r' else 3)","; LAT=(SG[:,None]!=SG[None]); PL_=[(4000. if F['wR' if s=='r' else 'wL'](t)>.35 else 1.5) for t in tt]")
_thay("t_=c_[None]+ph;","t_=c_[None]+ph+LAT*PL_[i];")
_thay('BN={}\n',"BN=dict(tk.get('bn',{}))\n"); _thay("BN[s]=bn[s];","BN[s]=bn[s]; LB.setdefault((ten,i),{})[s]=bn[s].copy();")
_thay('(SG[j]<0)*(.25+',"(SG[j]<0)*(.25+1e4*(s=='l' and ten in('Chuoi','Nhap') and 163<tt[i]<185)+"); _thay("        TW_[s]=(y,q)\n","        y,q=nhanh_(ten,tt,s,y,q,a_,RAW)\n        TW_[s]=(y,q)\n")
_thay('max(0,.19-kc)','max(0,.22-kc)')
_thay("Mx.Rotation(rad(o['pit'][s]),3,'X')@REST[k].to_3x3()).to_quaternion(); q2","Mx.Rotation(rad(o['pit'][s]),3,'X')@Mx.Rotation(rad(o.get('lan',{}).get(s,0)*LANS),3,'Y')@REST[k].to_3x3()).to_quaternion(); q2"); LANS=-1.
_thay("    T1=np.arange(-180,180,12.);","    CHO[0](HA); T1=np.arange(-180,180,12.);")
_thay("q1=q1 if q1.dot(q2)>0 else -q1; M[k]=Mx.Translation(M[k].translation)@q2.slerp(q1,wi).to_matrix().to_4x4()","M[k]=Mx.Translation(M[k].translation)@co_chan_(ten,k,q2,q1,wi).to_matrix().to_4x4()")
# khuyu: phat theo quang duong khuyu di that (he nguc), khong theo goc quanh huong uu tien
_thay("    CO={s:np.zeros((n,len(TH))) for s in 'rl'}; ga=","    CO={s:np.zeros((n,len(TH))) for s in 'rl'}; EK={s:np.zeros((n,len(TH),3)) for s in 'rl'}; ga=")
_thay("Ej=khuyu(S,W,pl,th); kc=","Ej=khuyu(S,W,pl,th); EK[s][i,j]=list(P[i]['R']['chest'].transposed()@(Ej-S)); kc=")
_thay("t_=c_[None]+ph+LAT*PL_[i];","dk=np.linalg.norm(EK[s][i][:,None]-EK[s][i-1][None],axis=2); t_=c_[None]+(dk/.055)**2*.7+(np.maximum(0,dk-.10)/.03)**2*3+LAT*PL_[i];")
_thay("y=np.degrees(np.unwrap(np.radians(TH[np.array(a_[::-1])]))); DS[s]=ga(y,2.);","DS[s]=goc_(i_n=n,EK=EK[s],a_=a_[::-1],P=P,s=s,than=than,giai=giai,dich_tay=dich_tay,ga=ga);")
_thay("san(pr,gR,Z,ben,tk['nga'](t) if 'nga' in tk else 0)","san_c(t,ten,pr,gR,Z,ben,0)")
_thay("m=.985*(la+lb)","m=TOI_[0]*(la+lb)"); _thay("        t=tt[i]; o=P[i]; Z=huong(tk,t);","        t=tt[i]; TOI_[0]=.985+.0125*DUOI(ten,t); o=P[i]; Z=huong(tk,t);"); TOI_=[.985]
_thay("M[k]=Mx.Translation(M[k].translation)@(res[s][3]@REST[k].to_3x3()).to_4x4()","M[k]=Mx.Translation(M[k].translation)@(xoe_(ten,t,s,M,res[s][3],TWP)@REST[k].to_3x3()).to_4x4()")
_thay("mo=.32+(.68-.18*xt)*h_;","mo=(.32+(.68-.18*xt)*h_)*(1-(.85*XOE(ten,t) if s=='l' else 0))*(MONG(ten,t,h_) if s=='l' else 1)*(LUN(ten,t) if s=='l' and h in('ring','pinky') and k.split('_')[1]!='01' else 1);")
_thay("rad(res[s][4])*.6","rad(TWP.get(s,res[s][4]))*.6"); _thay("KN,HP,AN,bg,bn={},{},{},{},{}","KN,HP,AN,bg,bn={},{},{},{},{}; TWP={}")
_thay("    for tn,t0,t1 in cat:","    XL_=lan_(ten,GG,tt)\n    for tn,t0,t1 in cat:"); _thay("x=x0 if x0 is not None else V((0,0,1)); x=","x=XL_[i]; x=")
_i=_m.index("g_=lam('Chuoi',160"); _duoi=_m[_i:]; _m=_m[:_i]; LB={}; RF={}; exec(_m)
def nhanh_(ten,tt,s,y,q,a_,RAW):                                 # luc giang giao quet 90 do trong 1 khung: co tay trai theo sat, khong lam muot dai
    if s!='l' or ten not in('Chuoi','Nhap'): return y,q
    y=y.copy(); q=q.copy(); A,B_=(min(range(len(tt)),key=lambda i:abs(tt[i]-t)) for t in(168.,170.5)); y0,y1=a_[A],a_[B_]; Q0,Q1=(Q(RAW[s][i][1]) for i in(A,B_)); Q1=Q1 if Q0.dot(Q1)>0 else -Q1
    for i,t in enumerate(tt):
        if 166.<t<173.5:
            u=sm(max(0,min(1,(t-NHA)/NHB))); yy=(y0 if t>=168 else a_[i])+(y1-y0)*u; qq=(Q0 if t>=168 else Q(RAW[s][i][1])).slerp(Q1,u); w=min(sm((t-166.)/1.5),sm((173.5-t)/2.5)); y[i]=y[i]*(1-w)+yy*w; p=Q(q[i]); p=p.slerp(qq if qq.dot(p)>0 else -qq,w); q[i]=list(p)
    print('CK Chuoi co tay trai: van %.0f -> %.0f'%(y0,y1)) if ten=='Chuoi' else 0
    return y,q
XG={}
def lan_(ten,GG,tt):                                             # chieu xoay quanh can: cu giang don 4 canh luoi di truoc; moi doan noi khop nhau
    vg=lambda a,b,z:math.degrees(math.atan2(z.dot(a.cross(b)),a.dot(b))); v1=lambda v,z:(v-z*v.dot(z)).normalized(); n=len(GG); Z=[g[1] for g in GG]; X=[]
    x=XG[142 if ten=='Ve3' else 104 if ten=='Ve1' else 119] if ten in('Ve1','Ve2','Ve3') else V((0,0,1))
    for z in Z: x=v1(x,z); X.append(x)
    w01=lambda t,a,b:sm(max(0,min(1,(t-a)/(b-a))))
    if ten in('Chuoi','Nhap'):
        nn=CAMh.cross(V((0,0,1))).normalized(); de=[]
        for i in range(n):
            a=vg(X[i],v1(nn.cross(Z[i]),Z[i]),Z[i]); a=(a+90)%180-90 if not de else a+180*round((de[-1]-a)/180); de.append(a)
        k=min(range(n),key=lambda i:abs(tt[i]-168)); c=180*round(de[k]/180); de=[d-c for d in de]; j=min(range(n),key=lambda i:abs(tt[i]-182.5)); e=vg(X[-1],X[0],Z[-1]); e+=360*round((de[j]-e)/360)
        fi=[de[i]*w01(tt[i],160,166.2) if i<=j else de[j]+(e-de[j])*w01(tt[i],tt[j],200) for i in range(n)]
    else:
        dich=XG[142] if ten=='Vao4' else XG[78]; e=vg(X[-1],v1(dich,Z[-1]),Z[-1]); fi=[e*sm(i/(n-1)) for i in range(n)]
        if ten=='Vao4': x=XG[78]; X=[x:=v1(x,z) for z in Z]; e=vg(X[-1],v1(dich,Z[-1]),Z[-1]); fi=[e*sm(i/(n-1)) for i in range(n)]
    X=[Mx.Rotation(rad(f),3,z)@x for f,z,x in zip(fi,Z,X)]
    if ten=='Chuoi': XG.update({t:x for t,x in zip(tt,X)}); print('CK Chuoi lan: goc bu luc giang %.0f, cuoi %.0f, nhanh nhat %.0f do/khung'%(fi[k],e,max(abs(a-b) for a,b in zip(fi[1:],fi))))
    return X
def xoe_(ten,t,s,M,H,TWP):                                       # ban tay trai dung len, long ban tay huong ra ngoai
    w=XOE(ten,t) if s=='l' else 0
    if w<.001: return H
    k='hand_'+s; L=M['lowerarm_'+s].to_3x3(); v=(L@V((0,1,0))).normalized(); fd=(tl(k)-hd(k)).normalized(); pn=(GR[s]-fd*GR[s].dot(fd)).normalized(); up=V((0,0,1)); up=(up-v*up.dot(v)).normalized(); f2=(v*.45+up*.89).normalized(); p2=(v*.89-up*.45).normalized()
    A=Mx((fd,pn,fd.cross(pn))).transposed(); B_=Mx((f2,p2,f2.cross(p2))).transposed(); H2=B_@A.transposed(); q=H.to_quaternion().slerp(H2.to_quaternion() if H.to_quaternion().dot(H2.to_quaternion())>0 else -H2.to_quaternion(),w).to_matrix()
    X=(REST['lowerarm_'+s].inverted()@REST[k]).to_3x3()
    def van(q): lo=((L.inverted()@(q@REST[k].to_3x3()))@X.inverted()).to_quaternion(); return (math.degrees(2*math.atan2(lo.y,lo.w))+180)%360-180
    for _ in range(3):                                           # cang tay khong van qua 75 do
        a=van(q)
        if abs(a)>75: q=Mx.Rotation(rad(math.copysign(75,a)-a),3,v)@q
    TWP[s]=van(q)
    if ten=='Chuoi' and abs(t-139)<.1: print('CK Chuoi xoe tay: van cang tay %.0f do'%TWP[s])
    return q
def co_chan_(ten,k,q2,q1,wi):                                    # tron ban chan theo cang / theo dat, giu chieu xoay lien tuc
    q1=q1 if q1.dot(q2)>0 else -q1; r=q2.inverted()@q2.slerp(q1,wi); c=RF.get((ten,k))
    if c is not None:
        r=r if r.dot(c)>0 else -r; a=2*math.degrees(math.acos(max(-1,min(1,r.dot(c))))); r=c.slerp(r,min(1,40/max(a,1e-3)))
    RF[(ten,k)]=r.copy(); return q2@r
def goc_(i_n,EK,a_,P,s,than,giai,dich_tay,ga):                   # lam muot vi tri khuyu trong he nguc roi doi nguoc ra goc
    y=np.array([EK[i,j] for i,j in enumerate(a_)]); y=np.stack([ga(y[:,k],1.7) for k in range(3)],1); o=np.zeros(i_n)
    for i in range(i_n):
        M=than(i); S,_,W=giai(i,M)[2][s][:3]; v=(W-S).normalized(); pl=dich_tay(i,M,s)[2]; e0=ik(S,W,la,lb,pl)-S; e1=P[i]['R']['chest']@V([float(q) for q in y[i]]); e0=e0-v*e0.dot(v); e1=e1-v*e1.dot(v)
        o[i]=math.degrees(math.atan2(v.dot(e0.cross(e1)),e0.dot(e1))) if e0.length>1e-4 and e1.length>1e-4 else (o[i-1] if i else 0)
    return o
def day_(M,W,S,gw,r0=.29):                                       # day co tay (va giua cang tay) ra khoi truc than
    a,b=M['pelvis'].translation,M['neck'].translation; d=b-a; u=max(0,min(1,(W-a).dot(d)/d.length_squared)); c=a+d*u; r=W-c; r=r-d*(r.dot(d)/d.length_squared) if 0<u<1 else r; L=r.length
    if L>=r0+.06 or L<1e-4: return W
    q=r0+.06-L; e=q if q>.12 else q*q/.24+.0*q; e=q-.06 if q>.12 else q*q/.24; return W+r/L*(e*(1-gw))
exec(open(R+'anims/giao/script/h7_bang.py',encoding='utf-8').read())
_k=_duoi.index("[setattr(m,'show_viewport',True)"); exec(_duoi[_k:].replace('anims/giao/tmp/moi/Danh.blend','anims/giao/tmp/h7/Danh.blend'))
