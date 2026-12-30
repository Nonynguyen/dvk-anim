p='anims/giao/script/h7_bang.py';s=open(p,encoding='utf-8').read()
def th(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
th("def nguon(t):\n","""# ---- cu giang: nguoi quay ve phia mui giao (vai phai dua ra truoc), mat nhin mui giao
HUW=pchip([(78,0.),(165.,0.),(168.2,1.),(181.5,1.),(188.,0.),(211,0.)]); HUL=dict(pelvis=48.,chest=24.)      # so do con lech sang trai so voi huong mui
def huong_mui(t,q):
    w=HUW(t)
    if w<.001: return q
    az=lambda v:math.degrees(math.atan2(v.x,-v.y)); a0=az(CAMh); d={}
    for k in('pelvis','chest'): d[k]=((a0+HUL[k]-az(q[k].to_matrix()@V((0,-1,0)))+180)%360-180)*w
    for k,u in(('pelvis',0.),('spine_01',.33),('spine_02',.66),('chest',1.),('head',1.)): q[k]=Q((0,0,1),rad(d['pelvis']+(d['chest']-d['pelvis'])*u))@q[k]
    f=(CAMh.normalized()*1.9+V((0,0,-.95))).normalized(); l=(V((0,0,1)).cross(-f)).normalized()*-1; b=-f; u_=V((0,0,1)); u_=(u_-b*u_.dot(b)).normalized(); l=b.cross(u_); h=Mx((l,b,u_)).transposed().to_quaternion(); q['head']=q['head'].slerp(h if h.dot(q['head'])>0 else -h,w); return q
def nguon(t):
""")
th("e['q']={k:v.copy() for k,v in _LUNG[ix(t)].items()}; return e","e['q']=huong_mui(t,{k:v.copy() for k,v in _LUNG[ix(t)].items()}); return e")
th("GIU=((-.38,-.70,-.60),(-.02,-.99,-.10))","GIU=((-.16,-.97,-.16),(.12,-.98,-.10))")
th("GG4=((.35,-.64,-.68),(-.15,-.65,.74))","GG4=((.25,-.90,-.36),(-.55,-.82,-.10))")
th("(167.4,((-.45,-.85,.12),(.45,-.78,.42)))","(167.4,((-.34,-.90,.28),(.25,-.90,.34)))")
th("(163.5,-1.20),(167,-1.24),(168.8,-1.58),(183,-1.58),(187,-1.50)","(163.5,-1.20),(167,-1.26),(168.8,-1.30),(183,-1.30),(187,-1.45)")
th("(166.4,1),(167.2,0),(168.4,0),(169.1,1),(182.4,1)","(182.4,1)")
open(p,'w',encoding='utf-8').write(s)
p='anims/giao/script/h7_dung.py';s=open(p,encoding='utf-8').read()
th("def xoe_(","""XG={}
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
def xoe_(""")
th("_i=_m.index(\"g_=lam('Chuoi',160\")","""_thay("    for tn,t0,t1 in cat:","    XL_=lan_(ten,GG,tt)\\n    for tn,t0,t1 in cat:"); _thay("x=x0 if x0 is not None else V((0,0,1)); x=","x=XL_[i]; x=")
_i=_m.index("g_=lam('Chuoi',160")""")
open(p,'w',encoding='utf-8').write(s)
