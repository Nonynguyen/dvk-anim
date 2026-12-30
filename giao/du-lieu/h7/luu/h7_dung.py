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
_thay('max(0,.19-kc)','max(0,.22-kc)')
_thay("q1=q1 if q1.dot(q2)>0 else -q1; M[k]=Mx.Translation(M[k].translation)@q2.slerp(q1,wi).to_matrix().to_4x4()","M[k]=Mx.Translation(M[k].translation)@co_chan_(ten,k,q2,q1,wi).to_matrix().to_4x4()")
_i=_m.index("g_=lam('Chuoi',160"); _duoi=_m[_i:]; _m=_m[:_i]; LB={}; RF={}; exec(_m)
def co_chan_(ten,k,q2,q1,wi):                                    # tron ban chan theo cang / theo dat, giu chieu xoay lien tuc
    q1=q1 if q1.dot(q2)>0 else -q1; r=q2.inverted()@q2.slerp(q1,wi); c=RF.get((ten,k))
    if c is not None:
        r=r if r.dot(c)>0 else -r; a=2*math.degrees(math.acos(max(-1,min(1,r.dot(c))))); r=c.slerp(r,min(1,40/max(a,1e-3)))
    RF[(ten,k)]=r.copy(); return q2@r
def day_(M,W,S,gw,r0=.29):                                       # day co tay (va giua cang tay) ra khoi truc than
    a,b=M['pelvis'].translation,M['neck'].translation; d=b-a; u=max(0,min(1,(W-a).dot(d)/d.length_squared)); c=a+d*u; r=W-c; r=r-d*(r.dot(d)/d.length_squared) if 0<u<1 else r; L=r.length
    if L>=r0+.06 or L<1e-4: return W
    q=r0+.06-L; e=q if q>.12 else q*q/.24+.0*q; e=q-.06 if q>.12 else q*q/.24; return W+r/L*(e*(1-gw))
exec(open(R+'anims/giao/script/h7_bang.py',encoding='utf-8').read())
_k=_duoi.index("[setattr(m,'show_viewport',True)"); exec(_duoi[_k:].replace('anims/giao/tmp/moi/Danh.blend','anims/giao/tmp/h7/Danh.blend'))
