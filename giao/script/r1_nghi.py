"""The nghi cam giao xuong dat, theo spear-relaxing.mp4. Nghi_vao (khung 31-91), Nghi_lap (tho, 4 s), Nghi_vuon (vuon vai, 121-172), Nghi_ra (189-279: da giao len, bat, xoay, ve thu the).
blender -b Knight_Rig.blend -P r1_nghi.py [-- ten...]. He truc hinh: x phai anh, u len, c ve phia may. phi = huong mat: 0 nhin may, +90 nhin phai anh."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys
R=DVK+"/"; _s=open(R+'anims/giao/script/l2_dung.py',encoding='utf-8').read(); exec(_s[:_s.index("LOG={}")])
pc=lambda x,u,c=0.:G50@V((x,-c,u)); FY=lambda p:Rz(-50+p); HUONG=lambda p:(math.sin(rad(p)),math.cos(rad(p)))
def ang(a,c=0.): s=math.sqrt(max(0,1-c*c)); return np.array([math.sin(rad(a))*s,-math.cos(rad(a))*s,c])   # chi: 0 = chuc xuong, + sang phai anh
def mui(a,c=0.): s=math.sqrt(max(0,1-c*c)); return np.array([math.sin(rad(a))*s,math.cos(rad(a))*s,c])     # mui giao: 0 = chi len, + sang phai anh
def tc(v): w=G50.transposed()@v; return np.array([w.x,w.z,-w.y])   # the gioi -> he hinh
def pchip(xs,ys):
    x=np.array(xs,float); y=np.array(ys,float); h=np.diff(x); d=np.diff(y)/h; m=np.zeros_like(y)
    for i in range(1,len(x)-1):
        if d[i-1]*d[i]>0: w1,w2=2*h[i]+h[i-1],h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    def f(t):
        t=min(max(t,x[0]),x[-1]); i=int(min(max(np.searchsorted(x,t)-1,0),len(h)-1)); u=(t-x[i])/h[i]; return float(y[i]*(1+2*u)*(1-u)**2+m[i]*h[i]*u*(1-u)**2+y[i+1]*u*u*(3-2*u)+m[i+1]*h[i]*u*u*(u-1))
    return f
class Bang:                                                      # bang khoa: [(t,v0,v1,...)]
    def __init__(s,k): s.f=[pchip([r[0] for r in k],[r[j] for r in k]) for j in range(1,len(k[0]))]
    def __call__(s,t): return [f(t) for f in s.f]
class Huong:                                                     # khoa huong, slerp deu, muot sau
    def __init__(s,k): s.k=[(t,V(v).normalized()) for t,v in k]
    def __call__(s,t):
        k=s.k; t=min(max(t,k[0][0]),k[-1][0]); j=max(i for i,q in enumerate(k) if q[0]<=t); j=min(j,len(k)-2); u=(t-k[j][0])/(k[j+1][0]-k[j][0]); a,b=k[j][1],k[j+1][1]; return Q().slerp(a.rotation_difference(b),u)@a
# ---------- the dung nghi + thu the
tng=tc(THU['ng']); TH0=math.degrees(math.atan2(tng[0],tng[1])); LC0=float(tng[2]/tng[1])
GUU=(TH0,LC0,0.,0.,0.,28.,0.,0.,.816); NG_=(0.,0.,2.,20.,14.,38.,.235,-.135,.925)          # th,lc,cu,phi hong/nguc/dau,hong x,c,z
gu={k:tc(THU[k]) for k in('ur','vr','ul','vl')}; ngu={'ur':ang(-20,-.15),'vr':ang(0,.38),'ul':ang(17,.05),'vl':ang(10,.35)}
def bong(P,p): d=HUONG(p); return P[0]+.08*d[0],P[1]+.08*d[1]
BR0=(*bong((-.426,-.202),-14),-14.,0.,0.); BL0=(*bong((.489,-.175),14),14.,0.,0.)       # x,c cua mui ban chan, phi, do nhac got (am), nang
BRN=(*bong((-.03,-.19),-22),-22.,0.,0.); BLN=(BL0[0],BL0[1],58.,0.,0.)
CAM=pc(1.20,-.15,.24); TRU=pc(-.235,.97,-.03).normalized()      # diem mui giao (chon 15 cm), truc mui->chuoi
XT=(lambda x:(x-TRU*x.dot(TRU)).normalized())(pc(1,0,.12))       # mat luoi quay ra may
BU=1.0016
# ---------- kich ban
K={}
A0=lambda t,b,**k:(t,*b)
K['Nghi_vao']=dict(t=(31,92),than=[(31,*GUU),(33,TH0,LC0,3,0,0,30,.0,-.01,.800),(36,6,0,0,4,-10,36,.03,-.03,.845),(38,9,0,-2,2,-20,42,.07,-.05,.88),(41,13,0,-4,0,-30,48,.125,-.07,.90),(45,15.5,0,-5,0,-38,52,.155,-.08,.907),(48,16.5,0,-5,2,-42,55,.17,-.08,.90),(50,19,0,4,40,42,68,.235,-.09,.82),(51,30,0,11,58,80,78,.265,-.10,.755),(52.5,38,0,16,66,104,82,.285,-.11,.725),(54,40,0,18,68,111,82,.29,-.11,.715),(58,41,0,18,69,113,82,.29,-.11,.715),(61.5,41,0,18,69,110,82,.29,-.11,.72),(63.5,37,0,17,65,100,80,.31,-.12,.755),(65,30,0,15,60,85,76,.32,-.12,.82),(66.5,22,0,13,53,72,70,.315,-.13,.87),(68,16,0,11,45,58,64,.305,-.13,.895),(70,9,0,8,36,38,54,.29,-.135,.91),(74,3,0,5,28,22,44,.265,-.135,.922),(80,-1,0,3,22,15,39,.245,-.135,.926),(92,*NG_)],
 ur=[(31,gu['ur']),(33,ang(-25,-.65)),(36,ang(-74,-.55)),(38,ang(-122,-.5)),(41,ang(-134,-.42)),(48,ang(-140,-.36)),(50,ang(-176,.05)),(51,ang(105,.35)),(52.3,ang(50,.2)),(62,ang(42,.1)),(63.5,ang(24,.05)),(65,ang(11,.1)),(68,ang(-3,.2)),(72,ang(-10,.25)),(75,ang(-19,.12)),(80,ang(-24,-.05)),(92,ngu['ur'])],
 vr=[(31,gu['vr']),(33,ang(-40,.1)),(34.7,ang(-95,.35)),(36,ang(-150,.3)),(38,ang(-164,.2)),(41,ang(-172,.12)),(48,ang(178,.12)),(50,ang(166,.15)),(51,ang(70,.5)),(52.3,ang(32,.4)),(61.5,ang(32,.4)),(63.2,ang(85,.4)),(65,ang(62,.35)),(68,ang(50,.35)),(72,ang(34,.52)),(76,ang(22,.5)),(82,ang(9,.45)),(92,ngu['vr'])],
 ul=[(31,gu['ul']),(33,ang(34,.17)),(36,ang(45,0)),(41,ang(58,.1)),(48,ang(58,.15)),(50,ang(20,-.6)),(51,ang(-55,-.75)),(53,ang(-105,-.4)),(55,ang(-116,-.18)),(61.5,ang(-117,-.18)),(63,ang(-112,-.35)),(65,ang(-100,-.65)),(66.5,ang(-70,-.8)),(68,ang(-32,-.7)),(70,ang(2,-.5)),(74,ang(8,-.28)),(80,ang(11,-.12)),(92,ngu['ul'])],
 vl=[(31,gu['vl']),(33,ang(20,.45)),(36,ang(2,.6)),(41,ang(8,.8)),(48,ang(24,.8)),(50,ang(75,.3)),(51,ang(110,-.6)),(53,ang(-170,-.6)),(55,ang(-135,-.35)),(57,ang(-126,-.25)),(61.5,ang(-122,-.25)),(63,ang(-95,-.6)),(65,ang(-55,-.7)),(68,ang(-22,-.6)),(70,ang(6,-.3)),(74,ang(13,0)),(80,ang(16,.25)),(92,ngu['vl'])],
 br=[(31,*BR0),(33.5,*BR0),(38,BR0[0],BR0[1],0,-32,0),(41,BR0[0],BR0[1],12,-38,0),(48,BR0[0],BR0[1],18,-40,0),(51,BR0[0],BR0[1],46,-46,0),(54,BR0[0],BR0[1],54,-50,0),(61.6,BR0[0],BR0[1],54,-52,0),(63,BR0[0]+.06,BR0[1],50,-58,.03),(66.3,-.21,BRN[1]+.01,8,-34,.07),(68.4,BRN[0]-.012,BRN[1],-18,6,.022),(69.4,*BRN),(92,*BRN)],
 bl=[(31,*BL0),(47.5,*BL0),(49.4,BL0[0],BL0[1],34,-7,0),(51.6,*BLN),(92,*BLN)],
 giao=[('R',31),('cam',51.6)],Z=[(31,tc(THU['z'])),(33,mui(-118,.38)),(34.7,mui(-88,.55)),(36,mui(-42,.6)),(38,mui(22,.72)),(41,mui(66,.74)),(45,mui(79,.70)),(48.3,mui(84,.66)),(50,mui(140,.35)),(51.3,tc(-TRU)),(92,tc(-TRU))],TG=[(31,-.70),(49.6,-.70),(51.6,.02),(92,.02)],bam=(50.2,62.2),kep=[(31,1),(62.5,1),(64.5,.55),(92,.55)])
K['Nghi_lap']=dict(t=(0,120),lap=True)
rn=lambda t,**d:(t,*[a+b for a,b in zip(NG_,d.get('d',(0,)*9))])
K['Nghi_vuon']=dict(t=(121,174),than=[rn(121),rn(125,d=(1,0,3,0,0,0,0,0,-.006)),rn(128,d=(2,0,9,0,0,0,-.004,0,-.018)),rn(130.5,d=(1,0,5,0,-2,0,-.006,0,-.012)),rn(133,d=(-2,-.02,-5,0,-3,2,-.006,0,.0)),rn(137,d=(-3,-.04,-9,0,-4,3,-.004,0,.003)),rn(141.5,d=(-3,-.04,-10,0,-5,3,-.004,0,.003)),rn(143.2,d=(1,0,4,0,0,2,0,0,-.006)),rn(145,d=(5,.02,15,2,4,4,.004,0,-.014)),rn(149,d=(7,.03,20,2,5,6,.006,0,-.018)),rn(155,d=(6,.03,18,2,5,6,.005,0,-.016)),rn(161,d=(3,.01,8,1,2,3,.002,0,-.007)),rn(167,d=(0,0,0,0,0,0,0,0,0)),rn(174)],
 ur=[(121,ngu['ur']),(125,ang(-30,-.2)),(128,ang(-52,-.28)),(130.5,ang(-68,-.28)),(133,ang(-84,-.25)),(137,ang(-92,-.22)),(141.5,ang(-101,-.22)),(142.6,ang(-55,-.15)),(143.6,ang(-17,-.05)),(145,ang(-15,.05)),(150,ang(-15,.1)),(156,ang(-16,.08)),(163,ang(-20,-.05)),(174,ngu['ur'])],
 vr=[(121,ngu['vr']),(125,ang(-3,.45)),(130.5,ang(-5,.5)),(141.5,ang(-4,.5)),(143.6,ang(8,.4)),(146,ang(6,.42)),(156,ang(6,.40)),(163,ang(3,.38)),(174,ngu['vr'])],
 ul=[(121,ngu['ul']),(125,ang(12,-.2)),(128,ang(20,-.45)),(130.5,ang(32,-.6)),(133,ang(50,-.65)),(137,ang(58,-.62)),(141.5,ang(64,-.6)),(143,ang(26,-.3)),(145,ang(14,0)),(150,ang(12,.1)),(156,ang(12,.08)),(174,ngu['ul'])],
 vl=[(121,ngu['vl']),(128,ang(20,.45)),(133,ang(22,.45)),(141.5,ang(25,.45)),(143.6,ang(8,.35)),(150,ang(0,.3)),(156,ang(1,.3)),(163,ang(8,.35)),(174,ngu['vl'])],
 br=[(121,*BRN),(174,*BRN)],bl=[(121,*BLN),(174,*BLN)],giao=[('cam',121)],Z=[(121,tc(-TRU)),(174,tc(-TRU))],TG=[(121,.02),(174,.02)],bam=None,kep=[(121,.55),(174,.55)])
N9=lambda th,cu,a,b,h,x,z,c=-.14,lc=0.:(th,lc,cu,a,b,h,x,c,z)
BRC=(*bong((-.165,-.19),-45),-45.,0.,0.); BRL=(-.36,BR0[1],408.,-46.,0.); g360=lambda b:(b[0],b[1],b[2]+360,b[3],b[4])
K['Nghi_ra']=dict(t=(189,280),than=[(189,*NG_),(191,*N9(-1,3,14,9,32,.225,.918)),(193,*N9(-4,5,-2,0,18,.16,.895)),(194.5,*N9(-9,7,-16,-20,0,.08,.855)),(196,*N9(-12,8,-25,-42,-20,.0,.82)),(197.5,*N9(-15,8,-31,-60,-42,-.035,.797)),(200,*N9(-17,8,-35,-76,-62,-.045,.79)),(204,*N9(-20,10,-39,-94,-76,-.035,.787)),(206,*N9(-23,13,-35,-92,-68,.03,.825)),(207,*N9(-20,12,-22,-68,-45,.10,.865)),(208.3,*N9(-6,7,14,-6,15,.27,.91,-.15)),(210,*N9(0,2,54,56,56,.43,.935,-.15)),(211,*N9(1,0,70,66,68,.465,.94,-.15)),(212.2,*N9(-4,0,83,68,78,.465,.945,-.15)),(214,*N9(-10,0,100,86,88,.46,.948,-.15)),(215.3,*N9(-13,0,118,116,104,.46,.945,-.15)),(217,*N9(-9,2,165,165,155,.465,.94,-.15)),(219,*N9(-1,6,252,256,262,.46,.925,-.14)),(221,*N9(9,5,330,330,345,.43,.895,-.14)),(222.2,*N9(17,5,370,372,395,.37,.83,-.13)),(223.4,*N9(27,7,406,428,432,.30,.745,-.13)),(225,*N9(30,8,420,446,438,.295,.72,-.12)),(228,*N9(30,8,423,448,438,.29,.72,-.12)),(232,*N9(31,8,423,446,438,.28,.722,-.12)),(233.3,*N9(30,8,421,436,434,.28,.733,-.12)),(235,*N9(24,8,415,416,428,.255,.735,-.12)),(237,*N9(18,8,410,404,422,.24,.735,-.12)),(241,*N9(17,9,404,398,416,.205,.737,-.12)),(245,*N9(17,11,402,394,414,.18,.742,-.12)),(249,*N9(9,8,399,386,406,.16,.757,-.12)),(251,*N9(3,5,395,379,402,.15,.77,-.12)),(254,*N9(3,4,388,375,400,.135,.80,-.12)),(258,*N9(1,2,380,372,398,.11,.845,-.12)),(261,*N9(-1,1,374,371,394,.09,.862,-.11)),(265,*N9(0,2,369,368,386,.065,.862,-.09)),(270,*N9(3,2,366,364,385,.045,.85,-.05)),(273,*N9(5,2,363,361,387,.02,.822,-.02)),(276,TH0,LC0,2,360,360,388,0,0,.810),(280,TH0,LC0,0,360,360,388,0,0,.816)],
 ur=[(189,ngu['ur']),(191,ang(-18,0)),(193,ang(-19,.1)),(194.5,ang(-32,-.35)),(196,ang(-50,-.6)),(197.5,ang(-75,-.8)),(200,ang(-90,-.9)),(204,ang(-98,-.9)),(206,ang(-98,-.88)),(207.2,ang(-88,-.75)),(208.3,ang(-78,-.3)),(209.2,ang(-45,.7)),(210,ang(118,.75)),(211,ang(105,.75)),(212.2,ang(20,.9)),(214,ang(-60,.82)),(215.3,ang(-20,.85)),(217,ang(62,.55)),(218.2,ang(60,-.2)),(219,ang(25,-.75)),(220.2,ang(-40,-.75)),(221,ang(-66,-.35)),(222,ang(-55,.45)),(222.8,ang(40,.75)),(223.5,ang(95,.35)),(225,ang(98,.25)),(228,ang(84,.25)),(232,ang(76,.2)),(233.2,ang(60,.55)),(234.2,ang(5,.75)),(235.3,ang(-70,.55)),(237,ang(-98,.15)),(238.2,ang(-97,0)),(240,ang(-92,-.15)),(241.3,ang(-72,-.35)),(244,ang(-50,-.35)),(249,ang(-50,-.22)),(251,ang(-50,0)),(254,ang(-58,0)),(258,ang(-58,.15)),(260,ang(-60,.5)),(263,ang(-58,.7)),(265,ang(-55,.78)),(268,ang(-46,.78)),(270,ang(-46,.7)),(272,ang(-64,.2)),(274,ang(-50,-.35)),(277,gu['ur']),(280,gu['ur'])],
 vr=[(189,ngu['vr']),(191,ang(16,.45)),(193,ang(34,.45)),(194.5,ang(0,.2)),(196,ang(-52,-.3)),(197.5,ang(-75,-.7)),(200,ang(-100,-.85)),(204,ang(-110,-.85)),(206,ang(-90,-.85)),(207.2,ang(-78,-.7)),(208.3,ang(-76,-.2)),(209.2,ang(-30,.85)),(210,ang(114,.65)),(211,ang(112,.45)),(212.2,ang(60,.8)),(214,ang(-80,.75)),(215.3,ang(-60,.75)),(217,ang(66,.45)),(218.2,ang(40,-.6)),(219,ang(-65,-.6)),(220.2,ang(-66,-.4)),(221,ang(-64,-.1)),(222,ang(-60,.7)),(222.8,ang(80,.75)),(223.5,ang(104,.3)),(225,ang(108,.2)),(228,ang(104,.15)),(232,ang(94,.25)),(233.2,ang(82,.4)),(234.2,ang(50,.75)),(235.3,ang(-40,.85)),(237,ang(-62,.35)),(238.2,ang(-58,.1)),(240,ang(-38,.0)),(241.3,ang(-22,-.3)),(244,ang(12,-.42)),(249,ang(10,-.35)),(251,ang(0,.2)),(254,ang(-10,.25)),(258,ang(-20,.55)),(260,ang(20,.9)),(261.5,ang(95,.75)),(263,ang(112,.6)),(265,ang(122,.45)),(268,ang(112,.35)),(270,ang(100,.4)),(272,ang(-45,.6)),(274,ang(-42,.35)),(277,gu['vr']),(280,gu['vr'])],
 ul=[(189,ngu['ul']),(191,ang(12,-.1)),(193,ang(30,-.2)),(194.5,ang(58,0)),(196,ang(70,.4)),(197.5,ang(74,.65)),(200,ang(68,.82)),(204,ang(20,.92)),(206,ang(-88,.75)),(207.2,ang(-80,.75)),(208.3,ang(25,.75)),(209.2,ang(20,.2)),(210,ang(0,-.55)),(212.2,ang(0,-.65)),(214,ang(-5,-.7)),(215.3,ang(-40,-.65)),(217,ang(-66,-.4)),(218.2,ang(-45,.5)),(219,ang(10,.7)),(221,ang(46,.35)),(222.2,ang(40,.1)),(223.4,ang(-15,-.7)),(225,ang(-60,-.55)),(228,ang(-64,-.45)),(232,ang(-50,-.45)),(233.3,ang(-30,-.4)),(235,ang(14,.3)),(237,ang(18,.5)),(241,ang(16,.6)),(245,ang(20,.65)),(247,ang(48,.55)),(249,ang(92,.1)),(250,ang(112,-.1)),(251,ang(118,.05)),(254,ang(104,.25)),(258,ang(114,.3)),(260,ang(108,.5)),(263,ang(66,.7)),(265,ang(36,.75)),(268,ang(18,.65)),(270,ang(18,.4)),(272.5,ang(34,.3)),(276,gu['ul']),(280,gu['ul'])],
 vl=[(189,ngu['vl']),(193,ang(18,.4)),(194.5,ang(30,.45)),(196,ang(45,.6)),(197.5,ang(66,.7)),(200,ang(74,.8)),(204,ang(-60,.92)),(206,ang(-106,.5)),(207.2,ang(-100,.6)),(208.3,ang(30,.9)),(209.2,ang(40,.6)),(210,ang(15,-.2)),(212.2,ang(65,-.4)),(214,ang(80,-.6)),(215.3,ang(-150,-.75)),(217,ang(-98,-.35)),(218.2,ang(-85,.3)),(219,ang(-85,.35)),(221,ang(-5,.75)),(222.2,ang(20,.5)),(223.4,ang(40,-.6)),(225,ang(-27,-.6)),(228,ang(-35,-.65)),(232,ang(-36,-.55)),(233.3,ang(-30,-.1)),(235,ang(-50,.65)),(237,ang(-68,.7)),(241,ang(-76,.62)),(245,ang(-88,.6)),(247,ang(-80,.7)),(248.3,ang(-120,.4)),(249,ang(-60,-.8)),(250,ang(20,-.6)),(251,ang(40,0)),(254,ang(74,.12)),(258,ang(98,.2)),(260,ang(104,.6)),(261.5,ang(140,.8)),(263,ang(-125,.8)),(265,ang(-120,.65)),(268,ang(-105,.65)),(270,ang(-88,.65)),(272.5,ang(-20,.45)),(276,gu['vl']),(280,gu['vl'])],
 br=[(189,*BRN),(190.6,*BRN),(192.4,-.13,BRN[1],-34,-18,.035),(194.2,*BRC),(206.4,*BRC),(208,BRC[0],BRC[1],-10,-46,0),(209,BRC[0]+.02,BRC[1],20,-60,.03),(223.0,BRL[0]+.03,BRL[1],400,-44,.03),(223.8,*BRL),(230,BRL[0],BRL[1],410,-50,0),(245,BRL[0],BRL[1],402,-44,0),(253,BRL[0],BRL[1],385,-26,0),(260,BRL[0],BRL[1],362,-6,0),(270.6,BRL[0],BRL[1],354,-4,0),(272.2,(BRL[0]+BR0[0])/2,BR0[1],350,-14,.03),(274,*g360(BR0)),(280,*g360(BR0))],
 bl=[(189,*BLN),(207.6,*BLN),(209,BLN[0],BLN[1],60,-5,0),(211,BLN[0],BLN[1],72,-9,0),(214,BLN[0],BLN[1],100,-12,0),(215.3,BLN[0],BLN[1],122,-16,0),(217,BLN[0],BLN[1],172,-22,0),(219,BLN[0],BLN[1],254,-24,0),(221,BLN[0],BLN[1],332,-22,0),(222.4,BLN[0],BLN[1],392,-14,0),(223.6,BLN[0],BLN[1],418,0,0),(250,BLN[0],BLN[1],418,0,0),(255,BLN[0],BLN[1],396,-5,0),(260,*g360(BL0)),(280,*g360(BL0))],
 fk=(209,223.0),dr=[(209,ang(-26,.05)),(210,ang(-24,.1)),(210.8,ang(14,.4)),(211.7,ang(62,.3)),(213.3,ang(75,.05)),(215.3,ang(66,-.05)),(217,ang(18,-.45)),(219,ang(-22,-.15)),(221,ang(-30,.15)),(222.4,ang(-38,.1))],or_=[(209,ang(-52,-.05)),(210,ang(-62,-.1)),(210.8,ang(-52,.3)),(211.7,ang(28,.35)),(213,ang(72,.1)),(215.3,ang(71,-.05)),(217,ang(62,.0)),(219,ang(52,.3)),(221,ang(2,-.35)),(222.4,ang(-42,-.05))],
 giao=[('cam',189),('bay',211.9),('R',223.4),('L',249.6),('R',264.2)],
 Z=[(189,tc(-TRU)),(211.9,tc(-TRU)),(212.6,mui(142,.0)),(213.4,mui(92)),(214.2,mui(35)),(215.3,mui(-30)),(217,mui(-125)),(218,mui(-172)),(219,mui(147)),(220,mui(128)),(221,mui(110)),(222,mui(78)),(223,mui(25)),(224,mui(-4)),(226,mui(-26)),(227,mui(-40,.2)),(228.2,mui(-65,.93)),(229.2,mui(150,.75)),(230.2,mui(158,.45)),(232,mui(134,.2)),(233,mui(108,.2)),(233.7,mui(62,.1)),(234.3,mui(22,0)),(235.3,mui(-44,-.35)),(236.3,mui(-90,-.35)),(237.4,mui(-122,-.35)),(238.7,mui(-150,.05)),(240,mui(-92,.4)),(241,mui(-45,.45)),(241.8,mui(-14,.42)),(242.6,mui(14,.2)),(243.3,mui(36,-.2)),(244.1,mui(56,-.42)),(245.4,mui(112,-.5)),(247,mui(150,-.84)),(248,mui(180,-.9)),(248.9,mui(-140,-.75)),(249.8,mui(-90,-.45)),(251,mui(-30,-.1)),(252.2,mui(20,.1)),(253.2,mui(60,.15)),(254.4,mui(96,.2)),(255.6,mui(125,.45)),(256.8,mui(165,.85)),(257.7,mui(-75,.8)),(258.6,mui(-45,.3)),(259.8,mui(20,0)),(261.2,mui(72,-.3)),(263,mui(18,-.14)),(265,mui(1,-.14)),(267,mui(16,-.14)),(268.5,mui(44,-.12)),(270.4,mui(56,-.05)),(271.8,mui(12,.22)),(273,mui(-40,.42)),(274.4,mui(-92,.42)),(276,tc(THU['z'])),(280,tc(THU['z']))],
 TG=[(189,-.70),(280,-.70)],bam=None,kep=[(189,.55),(222.5,.35),(223.8,1),(249,1),(250.5,.6),(263,.6),(265,1),(280,1)],
 bay=[(211.9,None),(212.6,.95,1.45,.22),(213.4,1.0,1.85,.2),(214.5,1.0,2.4,.17),(216.3,.95,2.75,.15),(218,.82,2.62,.13),(219.3,.74,2.36,.12),(221,.86,1.86,.10),(222.2,.98,1.52,.08)])
CURL={'pelvis':-.35,'spine_01':.1,'spine_02':.35,'chest':.6,'neck':.8,'head':.75}
def tuthe(c,t):
    if c.get('lap'):                                             # vong nghi: tho 2 nhip, nguoi dua nhe, giua vong lien nhin ngon giao (video 107-114)
        w=2*math.pi*t/120; b=math.sin(2*w); b2=math.sin(2*w-.7); s=math.sin(w); g=math.exp(-((t-62)/13.)**2)-math.exp(-(62/13.)**2)
        th=list(NG_); th[0]+=-.5*s; th[1]+=-.012*b; th[2]+=-2.6*b+1.2*g; th[3]+=1.2*s+3*g; th[4]+=1.5*s+9*g; th[5]+=2*math.sin(w+.6)+12*g; th[6]+=.007*s+.006*g; th[7]+=.003*math.cos(w)-.003; th[8]+=.002*b2-.002*g
        z=lambda v,a,c_:V(v+ang(a,0)*0+np.array([a*.01,0,c_*.01])).normalized()
        return th,dict(ur=z(ngu['ur'],-2.2*b2-3*g,-1*b2),vr=z(ngu['vr'],-1.5*b2+2*g,1.5*b2),ul=z(ngu['ul'],2.2*b2-4*g,-1*b2),vl=z(ngu['vl'],1.5*b2,1.5*b2+2*g)),BRN,BLN
    return c['_than'](t),{k:c['_'+k](t) for k in('ur','vr','ul','vl')},c['_br'](t),c['_bl'](t)
def chan(b): x,c,p,g,h=b; f,z=got(g); d=HUONG(p); return pc(x+d[0]*(f-.08),z+h,c+d[1]*(f-.08))
def nams(Z,e,s):
    fd=(tl('hand_'+s)-hd('hand_'+s)).normalized(); a0=V((0,-1,0)); a0=(a0-fd*fd.dot(a0)).normalized(); f1=e-Z*e.dot(Z); f1=f1.normalized() if f1.length>.05 else (Z.orthogonal()).normalized(); Rn=Mx((a0,fd,a0.cross(fd))); H=Mx((Z,f1,Z.cross(f1))).transposed()@Rn; q=math.asin(max(-1,min(1,e.dot(Z)))); return Mx.Rotation(math.copysign(min(abs(q),rad(40)),q),3,f1.cross(Z))@H
GRS={'r':GR['r'],'l':V((-GR['r'].x,*GR['r'].yz))}
def vanh(M,s,H):                                                 # do van cang tay (do) khi ban tay = H
    loc=(M['lowerarm_'+s].to_3x3().inverted()@H@REST['hand_'+s].to_3x3())@(REST['lowerarm_'+s].inverted()@REST['hand_'+s]).to_3x3().inverted(); q=loc.to_quaternion(); return (math.degrees(2*math.atan2(q.y,q.w))+180)%360-180
ga=lambda a_,sg:np.stack([np.convolve(np.pad(a_[:,k],15,'edge'),(lambda w:w/w.sum())(np.exp(-.5*(np.arange(-15,16)/sg)**2)),'valid') for k in range(a_.shape[1])],1); no=lambda a_:a_/np.linalg.norm(a_,axis=1,keepdims=True)
CO={}
def lam(ten):
    c=K[ten]; a,b=c['t']; lap=c.get('lap'); n=int((b-a)*2)+1; tt=[a+i/2 for i in range(n)]; act=bpy.data.actions.new(ten); act.use_fake_user=True; arm.animation_data.action=act; ar=bpy.data.actions.new('Giao_'+ten); ar.use_fake_user=True; rx.animation_data.action=ar
    if not lap:
        c['_than']=Bang(c['than']); c['_br'],c['_bl']=Bang(c['br']),Bang(c['bl'])
        for k in('ur','vr','ul','vl'): c['_'+k]=Huong(c[k])
        fZ,fTG,fK=Huong(c['Z']),Bang(c['TG']),Bang(c['kep'])
    P=[]
    for t in tt: th,arr,br,bl=tuthe(c,t); P.append(dict(th=np.array(th),br=br,bl=bl,**{k:np.array(v) for k,v in arr.items()}))
    if not lap:                                                  # lam muot nhe huong chi va than
        for k,sg in(('ur',1.3),('vr',1.3),('ul',1.3),('vl',1.3),('th',.9)):
            q=np.array([p[k] for p in P]); q=ga(q,sg) if k!='th' else ga(q,sg); q[0],q[-1]=P[0][k],P[-1][k]
            for i in(1,n-2): q[i]=(q[i]+P[i][k])/2
            for i,p in enumerate(P): p[k]=q[i] if k=='th' else q[i]/np.linalg.norm(q[i])
        ZS=ga(np.array([list(fZ(t)) for t in tt]),1.1); ZS=no(ZS); ZS[0],ZS[-1]=list(fZ(a)),list(fZ(b))
    # hong: ha them khi chan khong voi toi
    HA=np.zeros(n); mh=(hd('thigh_r')+hd('thigh_l'))/2-hd('pelvis')
    for i,p in enumerate(P):
        th=p['th']; ng=pc(math.sin(rad(th[0])),math.cos(rad(th[0])),th[1]*math.cos(rad(th[0]))).normalized(); X=lambda k,f:nga(ng,DOC[k],-50+f)@Mx.Rotation(rad(th[2]*CURL[k]),3,'X')
        f1,f2,f3=th[3],th[4],th[5]; RR={'pelvis':X('pelvis',f1),'spine_01':X('spine_01',f1+(f2-f1)*.3),'spine_02':X('spine_02',f1+(f2-f1)*.65),'chest':X('chest',f2),'neck':nga(ng,DOC['neck'],-50+f2+(f3-f2-28)*.4)@Mx.Rotation(rad(th[2]*CURL['neck']),3,'X'),'head':nga(ng,DOC['head'],-50+f3)@Mx.Rotation(rad(th[2]*CURL['head']),3,'X')}
        p['R']=RR; p['hp']=pc(th[6],th[8],th[7]); p['HJ']={s:p['hp']+RR['pelvis']@(hd('thigh_'+s)-hd('pelvis')-mh) for s in 'rl'}; p['A']={'r':chan(p['br']),'l':chan(p['bl'])}; p['w']={'r':1.,'l':1.}
        t=tt[i]
        if 'fk' in c and c['fk'][0]-.01<=t<=c['fk'][1]+.01:
            if '_dr' not in c: c['_dr'],c['_or']=Huong(c['dr']),Huong(c['or_'])
            d1,d2=pc(*c['_dr'](t)),pc(*c['_or'](t)); KN_f=p['HJ']['r']+d1*l1; Af=KN_f+d2*l2; Af.z=max(Af.z,.23); w=min(sm((t-c['fk'][0])/1.5),sm((c['fk'][1]-t)/1.5)); p['A']['r']=p['A']['r'].lerp(Af,w); p['w']['r']=1-w; p['kf']=KN_f
        for s in 'rl':
            v=p['A'][s]-p['HJ'][s]; 
            if p['w'][s]>.5: HA[i]=max(HA[i],-v.z-math.sqrt(max(.01,(.990*LL)**2-v.xy.length_squared)))
    if not lap and HA.max()>0:
        q=np.pad(HA,8,'edge'); q=np.array([q[max(0,j-2):j+3].max() for j in range(len(q))]); w_=np.exp(-.5*(np.arange(-5,6)/1.6)**2); HA=np.convolve(q,w_/w_.sum(),'same')[8:-8]
    elif lap: HA[:]=HA.max()
    BN={}; lq={}; QA={}; PL=[]; last=None; VEL=V(); KEY={}; so=dict(goi=[],van=[],ct=[],tam=[]); PALM={'r':[],'l':[]}; TWH={'r':[],'l':[]}; HH=[]
    TH_=c.get('giao',[('cam',0)])
    def giu(t):                                                  # trong so tung tay dang cam giao
        r=l=0.
        for j,(m,t0) in enumerate(TH_):
            t1=TH_[j+1][1] if j+1<len(TH_) else 1e9
            if t0<=t<t1: r,l=(m=='R'),(m=='L')
        if ten=='Nghi_vao': r=1. if t<65 else 0.
        return float(r),float(l)
    HMUOT={'r':[],'l':[]}; Ms=[]
    for i,(t,p) in enumerate(zip(tt,P)):
        M={}; RR=p['R']; dz=V((0,0,-HA[i])); pz=p['hp']+dz-RR['pelvis']@mh; TGm=dict(RR); TGm['root']=Mx.Identity(3); E,W={},{}
        for k in('root','pelvis','spine_01','spine_02','chest','neck','head','clavicle_l','clavicle_r','upperarm_l','upperarm_r'): fk(M,k,TGm,pz)
        t0_,t1_=M['pelvis'].translation,M['neck'].translation; fw=RR['chest']@V((0,-1,0)); Z=V(pc(*ZS[i])).normalized() if not lap else -TRU
        for s in 'rl':
            S=M['upperarm_'+s].translation; E[s]=S+pc(*p['u'+s])*la; W[s]=E[s]+pc(*p['v'+s])*lb
            def day(q,rr):
                d=t1_-t0_; u_=min(1,max(0,(q-t0_).dot(d)/d.length_squared)); c0=t0_+d*u_; v_=q-c0; v_=v_ if v_.length>.03 else fw*.04; rr=rr+.11*max(0,v_.normalized().dot(fw)); return q if v_.length>=rr else c0+v_.normalized()*(v_.length*.3+rr*.7)
            ed=min(1,i/8,(n-1-i)/8) if not lap else 1; w1=W[s].lerp(day(W[s],.225),ed); e1=E[s].lerp(day(E[s],.20),ed)
            if (w1-W[s]).length+(e1-E[s]).length>1e-4: v_=w1-S; w1=S+v_*min(1,.985*(la+lb)/v_.length); E[s]=ik(S,w1,la,lb,e1-(S+w1)/2); W[s]=w1
        if c.get('bam') and c['bam'][0]<=t<=c['bam'][1]+1.5:      # tay nam giao da cam: dua co tay toi dung cho nam
            q=sm((t-c['bam'][0])/1.)*(1-sm((t-c['bam'][1])/1.5)); g_=CAM+TRU*(BU-fTG(t)[0]); S=M['upperarm_r'].translation
            for _ in range(4): H=nams(TRU,(W['r']-E['r']).normalized(),'r'); w1=g_-H@GRS['r']; w1=W['r'].lerp(w1,1. if q>.999 else q); v_=w1-S; w1=S+v_*min(1,.995*(la+lb)/v_.length); E['r']=ik(S,w1,la,lb,E['r']-(S+w1)/2+pc(-.12,.02,.28)*q) ; W['r']=w1 if q>.999 else w1
            so.setdefault('hut',[]).append(round((g_-H@GRS['r']-W['r']).length*100,1) if q>.999 else 0)
        KN,HP,AN,bg={},{},{},{}
        for s in 'rl':
            hp=p['HJ'][s]+dz; wi=p['w'][s]; an=p['A'][s]+dz*(1-wi); fp=p['b'+s][2]; Fk=RR['pelvis']@V((0,-1,0)); fo=FY(fp)@V((0,-1,0)); v_=an-hp; pg=Fk*.45+fo*.55; pg=(pg-v_*(pg.dot(v_)/v_.length_squared)).normalized()
            if wi<1: pk=p['kf']+dz-(hp+an)/2; pk=pk-v_*(pk.dot(v_)/v_.length_squared); pg=(pg*wi+(pk.normalized() if pk.length>.03 else pg)*(1-wi)).normalized()
            if v_.length>.998*LL: an=hp+v_*(.998*LL/v_.length)
            KN[s]=ik(hp,an,l1,l2,pg); HP[s],AN[s]=hp,an; v=an-hp; bg[s]=-v.cross(KN[s]-(hp+an)/2); bg[s]=bg[s] if bg[s].length>1e-5 else -v.cross(pg); so['goi'].append(180-math.degrees((hp-KN[s]).angle(an-KN[s])))
        c_=M['chest'].translation.copy(); VEL=VEL*.8+((c_-last)*60 if last else V())*.2; last=c_; bn={}
        if lap: VEL=V()
        for s in 'lr':
            S=M['upperarm_'+s].translation; b_=(W[s]-S).cross(E[s]-(S+W[s])/2); b_=b_.normalized()*min(1,b_.length/.02) if b_.length>1e-6 else V(); b0=BN.get(s)
            if b0 is not None and i and not lap: b_=b_+b0*.35
            bn[s]=b_.normalized(); BN[s]=bn[s]
        gr,gl=giu(t); kp=fK(t)[0] if not lap else .55
        for k in ORD:
            if k in M and not k.startswith('upperarm'): continue
            if k not in M: fk(M,k)
            s=k[-1]; h=k.split('_')[0]
            if k in('upperarm_l','upperarm_r'): xoay(M,k,E[s]-M[k].translation,bn[s])
            elif k in('lowerarm_l','lowerarm_r'): xoay(M,k,W[s]-M[k].translation,bn[s])
            elif k in('hand_l','hand_r'):
                e=(W[s]-E[s]).normalized(); g=gr if s=='r' else gl; Hf=M['lowerarm_'+s].to_3x3()@REST['lowerarm_'+s].to_3x3().inverted()   # tay buong: theo cang tay
                tn={'r':28,'l':-28}[s]; Ht=Mx.Rotation(rad(tn),3,e)@Hf
                if g:
                    H=nams(TRU if ten=='Nghi_vao' and t>50.6 else Z,e,s); tw=vanh(M,s,H)*(1 if s=='r' else -1); lo,hi=-75,112; d=0
                    if tw>hi or tw<lo: d=(hi-tw) if abs((tw-hi+180)%360-180)<abs((lo-tw+180)%360-180) else (lo-tw); d=(d+180)%360-180; so['van'].append((round(tw),t,s))
                    H=Mx.Rotation(rad(d)*(1 if s=='r' else -1),3,e)@H
                    if ten=='Nghi_vao' and t>62: a_,b_=Ht.to_quaternion(),H.to_quaternion(); b_=b_ if a_.dot(b_)>0 else -b_; H=a_.slerp(b_,1-sm((t-62)/3.)).to_matrix()
                else: H=Ht
                M[k]=Mx.Translation(M[k].translation)@(H@REST[k].to_3x3()).to_4x4()
            elif h in('index','middle','ring','pinky'):
                gq=GRS[s]; fd=(tl('hand_'+s)-hd('hand_'+s)).normalized(); pn=gq-fd*gq.dot(fd); ax=fd.cross(pn).normalized(); g=gr if s=='r' else gl; am=max(g*kp,.42 if s=='l' else .5) if ten!='Nghi_vao' or s=='l' else (1-.55*max(0,1-abs(t-51)/1.2)-.7*max(0,1-abs(t-63)/1.4) if t<64.4 else .5); ed=1
                if s=='l': am=max(am,0); gu_=.32; q=0 if lap or ten=='Nghi_vuon' else (1-sm((t-a)/8)) if ten=='Nghi_vao' else sm((t-(b-8))/8); am=am*(1-q)+gu_*q
                cg={'01':48,'02':57,'03':36}[k.split('_')[1]]*am; m=M[k]; aw=(M['hand_'+s].to_3x3()@REST['hand_'+s].to_3x3().inverted())@ax; M[k]=Mx.Translation(m.translation)@(Mx.Rotation(rad(cg),3,aw)@m.to_3x3()).to_4x4()
            elif h=='thumb' and s=='r' and (gr or (ten=='Nghi_vao' and t<64)):
                H3=M['hand_r'].to_3x3()@REST['hand_r'].to_3x3().inverted(); d=M[k].to_3x3()@V((0,1,0)); g=M['hand_r'].translation+H3@GR['r']; e_=g+Z*((M[k].translation-g).dot(Z)+.012); r=e_-M[k].translation; r=(r-Z*r.dot(Z)); w=(.15,.5,.75)[int(k.split('_')[1])-1]*(1 if t<62 or ten!='Nghi_vao' else 1-sm((t-62)/2)); w=w*(sm((t-223)/1.5) if ten=='Nghi_ra' and t<249 else 1); aim(M,k,d*(1-w)+(r.normalized()*.8+Z*.45*(1 if d.dot(Z)>0 else -1))*w)
            elif k in('thigh_l','thigh_r'): xoay(M,k,KN[s]-M[k].translation,bg[s])
            elif k in('calf_l','calf_r'): xoay(M,k,AN[s]-M[k].translation,bg[s])
            elif k in('foot_l','foot_r'):
                wi=p['w'][s]; q1=(FY(p['b'+s][2])@Mx.Rotation(rad(-p['b'+s][3]),3,'X')@REST[k].to_3x3()).to_quaternion()
                if wi<1: q2=(M[k].to_3x3()@REST[k].to_3x3().inverted()@Mx.Rotation(rad(24),3,'X')@REST[k].to_3x3()).to_quaternion(); q1=q1 if q1.dot(q2)>0 else -q1; q1=q2.slerp(q1,sm(wi))
                M[k]=Mx.Translation(M[k].translation)@q1.to_matrix().to_4x4()
            elif k in('ball_l','ball_r') and p['b'+s][3]<0 and p['w'][s]>0: q1=(FY(p['b'+s][2])@REST[k].to_3x3()).to_quaternion(); q2=M[k].to_quaternion(); q1=q1 if q1.dot(q2)>0 else -q1; M[k]=Mx.Translation(M[k].translation)@q2.slerp(q1,p['w'][s]).to_matrix().to_4x4()
            elif k.startswith('skirt_'):
                _,w,k_=k.split('_'); k_=int(k_); L_={'l':'l','fl':'l','bl':'l','r':'r','fr':'r','br':'r','b':None}[w]; dx={x:((KN[x]-HP[x]) if k_<=1 else (AN[x]-KN[x])).normalized() for x in 'lr'}; d=dx[L_] if L_ else (dx['l']+dx['r'])*.5; rst=RR['pelvis']@(REST[k].to_3x3()@V((0,1,0))); dn=RR['pelvis']@V((0,0,-1)); kq={'fl':.85,'fr':.85,'l':.6,'r':.6}.get(w,.45); dd=d*kq+V((0,0,-1))*(1-kq)+(rst-dn*rst.dot(dn))*.5+VEL*-.035; vz=M[k].translation.z; ln=(tl(k)-hd(k)).length; dd.normalize()
                if not lap: KEY.setdefault(k,dd); KEY[k]=(KEY[k]*.65+dd*.35).normalized(); dd=KEY[k].copy()
                if vz+dd.z*ln<.02: dd.z=min(.95,max(-1,(.02-vz)/ln)); xy=V((dd.x,dd.y,0)).normalized(); h_=math.sqrt(max(0,1-dd.z**2)); dd=V((xy.x*h_,xy.y*h_,dd.z))
                aim(M,k,dd)
            elif k.startswith('cape_') or k.startswith('chain_back'):
                k_=int(k[-2:]); base=M[k].to_3x3()@V((0,1,0)); dd=base*.25+V((0,0,-1))+VEL*-.07*(.6+.12*k_)-fw*.10; vz=M[k].translation.z; ln=(tl(k)-hd(k)).length; dd.normalize()
                if not lap: KEY.setdefault(k,dd); KEY[k]=(KEY[k]*.7+dd*.3).normalized(); dd=KEY[k].copy()
                if vz+dd.z*ln<.03: dd.z=min(.9,max(-1,(.03-vz)/ln)); xy=V((dd.x,dd.y,0)).normalized(); h_=math.sqrt(max(0,1-dd.z**2)); dd=V((xy.x*h_,xy.y*h_,dd.z))
                aim(M,k,dd)
        for k in ORD:
            bm=rel[k].inverted()@(M[B[k].parent.name].inverted()@M[k]) if B[k].parent else rel[k].inverted()@M[k]; q=bm.to_quaternion()
            if k in lq and q.dot(lq[k])<0: q.negate()
            lq[k]=q; QA.setdefault(k,[]).append(list(q))
            if k=='pelvis': PL.append(bm.translation.copy())
        m_=0; cg=V()                                              # trong tam gan dung
        for k,w in dict(pelvis=.15,spine_01=.1,spine_02=.1,chest=.17,head=.08,thigh_l=.1,thigh_r=.1,calf_l=.045,calf_r=.045,foot_l=.015,foot_r=.015,upperarm_l=.027,upperarm_r=.027,lowerarm_l=.022,lowerarm_r=.022).items(): cg+=(M[k]@V((0,B[k].length/2,0)))*w; m_+=w
        w=tc(cg/m_); so['tam'].append((t,w[0],w[2]))
    # ---- lam muot cho giat (tru luc tay nam giao cam)
    for lan in range(3 if not lap else 0):
        for nh,s,ng in((('clavicle','upperarm','lowerarm','hand'),'r',20),(('clavicle','upperarm','lowerarm','hand'),'l',20),(('thigh','calf','foot'),'r',50)):
            ks=[k+'_'+s for k in nh]; ac=np.zeros(n)
            for k in ks: q=np.array(QA[k]); v=2*np.degrees(np.arccos(np.clip(np.abs((q[1:]*q[:-1]).sum(1)),0,1))); ac[1:-1]=np.maximum(ac[1:-1],np.abs(np.diff(v)))
            w=np.clip((ac-ng*.5)/(ng*.5),0,1); w=np.array([w[max(0,i-4):i+5].max() for i in range(n)]); w=np.convolve(np.pad(w,4,'edge'),np.ones(9)/9,'valid')*np.array([min(1,i/5,(n-1-i)/5) for i in range(n)])
            if c.get('bam') and s=='r': w*=np.array([1-min(sm((t-c['bam'][0]-1.4)/1.),1-sm((t-c['bam'][1])/1.5)) for t in tt])
            if nh[0]=='thigh': w*=np.array([1-min(1,p['w']['r']*1.5) if p['w']['r']>0 else 1 for p in P])
            for k in ks: q=np.array(QA[k]); QA[k]=no(q*(1-w[:,None])+no(ga(q,2.2))*w[:,None])
    def toan(k,i):
        ch=[]
        while k: ch.append(k); k=B[k].parent.name if B[k].parent else None
        m=Mx.Identity(4)
        for k in ch[::-1]: L=Q(QA[k][i]).to_matrix().to_4x4(); m=m@rel[k]@(Mx.Translation(PL[i])@L if k=='pelvis' else L)
        return m
    if ten=='Nghi_ra':                                           # do van la so lien tuc: cho vuot gioi han thi quay ve qua 0, khong quay tat qua sau 180
        for s in 'lr':
            C_=(REST['lowerarm_'+s].inverted()@REST['hand_'+s]).to_3x3(); R3=rel['hand_'+s].to_3x3(); sw,tv=[],[]
            for i in range(n):
                q=(R3@Q(QA['hand_'+s][i]).to_matrix()@C_.inverted()).to_quaternion(); tq=Q((q.w,0,q.y,0)); tq.normalize(); sw.append(q@tq.inverted()); tv.append((math.degrees(2*math.atan2(q.y,q.w))+180)%360-180)
            tv=np.array(tv); lo,hi=(-78,114) if s=='r' else (-114,78); d_=np.abs((np.diff(tv,prepend=tv[0])+180)%360-180); xau=(tv<lo)|(tv>hi)|(d_>26); xau=np.array([xau[max(0,i-3):i+4].any() for i in range(n)]); xau[:2]=False; xau[-2:]=False; ok=np.where(~xau)[0]; new=np.interp(np.arange(n),ok,tv[ok]); g3=ga(new[:,None],2.)[:,0]; ed=np.array([min(1,i/6,(n-1-i)/6) for i in range(n)]); new=new*(1-ed)+g3*ed; q0=None; L_=[]
            for i in range(n):
                q=(R3.inverted()@(sw[i]@Q((math.cos(rad(new[i])/2),0,math.sin(rad(new[i])/2),0))).to_matrix()@C_).to_quaternion(); q=q if q0 is None or q.dot(q0)>0 else -q; q0=q; L_.append(list(q))
            QA['hand_'+s]=L_; print('CK   van sau sua',s,round(new.min()),round(new.max()),'khung sua',int(xau.sum()))
    for s in 'lr':                                               # xuong xoan cang tay theo ban tay
        t_='lowerarm_twist_01_'+s; q0=None; L_=[]
        for i in range(n):
            loc=(rel['hand_'+s]@Q(QA['hand_'+s][i]).to_matrix().to_4x4()).to_3x3()@(REST['lowerarm_'+s].inverted()@REST['hand_'+s]).to_3x3().inverted(); q=loc.to_quaternion(); tw=2*math.atan2(q.y,q.w); tw=(tw+math.pi)%(2*math.pi)-math.pi; so['ct'].append((round(math.degrees(tw)),tt[i],s)); m=rel[t_].inverted()@Mx.Rotation(tw*.6,4,'Y')@rel[t_]; q=m.to_quaternion(); q=q if q0 is None or q.dot(q0)>0 else -q; q0=q; L_.append(list(q))
        QA[t_]=L_
    # ---- giao
    OO,ZZ=[],[]; fb=None
    if 'bay' in c: k0=CAM+TRU*(BU+.45); q=tc(k0); kb=[(c['bay'][0][0],float(q[0]),float(q[1]),float(q[2]))]+list(c['bay'][1:])
    palm=lambda s,i:(lambda m:m.translation+(m.to_3x3()@REST['hand_'+s].to_3x3().inverted())@GRS[s])(toan('hand_'+s,i))
    if 'bay' in c: i_=int(round((223.5-a)*2)); q=tc(palm('r',i_)+V(pc(*ZS[i_])).normalized()*(-.45+.70)); fb=Bang(kb+[(223.5,float(q[0]),float(q[1]),float(q[2]))])
    for i,t in enumerate(tt):
        Z=V(pc(*ZS[i])).normalized() if not lap else -TRU; md=[m for m,t0 in TH_ if t0<=t+1e-6][-1]
        if md=='cam': O=CAM+TRU*BU; Z=-TRU
        elif md=='bay' or (fb and 223.4<=t<223.5): O=pc(*fb(t))+Z*.45
        else:
            tg=fTG(t)[0]; pa=palm(md.lower(),i)
            if ten=='Nghi_ra':
                for tc_,x,y in((249.6,'r','l'),(264.2,'l','r')):
                    if abs(t-tc_)<1.6: q=sm((t-tc_+1.6)/3.2); pa=palm(x,i).lerp(palm(y,i),q)+(pc(0,0,-.26)*math.sin(math.pi*q) if x=='r' else V())
            if ten=='Nghi_ra':                                   # khong cho mui/chuoi xuong san
                h=V((Z.x,Z.y,0)); h=h.normalized() if h.length>1e-4 else pc(0,0,1); lo=(.04-pa.z)/(ZT-tg); hi=(.04-pa.z)/(ZB-tg); q=min(max(Z.z,lo),hi); q=q if abs(q-Z.z)<1e-5 else q; Z=(h*math.sqrt(1-q*q)+V((0,0,q))).normalized()
            O=pa-Z*tg
            if ten=='Nghi_vao' and t>49.8: q=sm((t-50.2)/1.4); O=O.lerp(CAM+TRU*BU,q)
        OO.append(O); ZZ.append(Z)
        for s in 'rl':
            if giu(t)['rl'.index(s)] and not (ten=='Nghi_vao' and t>62.2): v_=palm(s,i)-O; so.setdefault('ho',[]).append((round((v_-Z*v_.dot(Z)).length*100),t,s))
    lo_=[min((O+Z*ZT).z,(O+Z*ZB).z) for O,Z in zip(OO,ZZ)]
    x=XT if ten!='Nghi_vao' else (lambda z:(z-ZZ[0]*z.dot(ZZ[0])).normalized())(V((0,0,1))); XX=[x]
    for i in range(1,n): x=ZZ[i-1].rotation_difference(ZZ[i])@x; x=(x-ZZ[i]*x.dot(ZZ[i])).normalized(); XX.append(x)
    dich=XT if ten!='Nghi_ra' else (lambda z:(z-ZZ[-1]*z.dot(ZZ[-1])).normalized())(V((0,0,1))); lech=math.atan2(XX[-1].cross(dich).dot(ZZ[-1]),XX[-1].dot(dich)); t0,t1=(33,50.5) if ten=='Nghi_vao' else (212,275) if ten=='Nghi_ra' else (a,b); qg=None
    for i,t in enumerate(tt):
        for k in ORD:
            bs[k].rotation_quaternion=Q(QA[k][i]); bs[k].keyframe_insert('rotation_quaternion',frame=i)
            if k=='pelvis': bs[k].location=PL[i]; bs[k].keyframe_insert('location',frame=i)
        Z=ZZ[i]; x=Mx.Rotation(lech*min(1,max(0,(t-t0)/(t1-t0))),3,Z)@XX[i]; q=Mx((x,Z.cross(x),Z)).transposed().to_quaternion(); q=q if qg is None or q.dot(qg)>0 else -q; qg=q; rx.location=OO[i]; rx.rotation_quaternion=q; rx.keyframe_insert('location',frame=i); rx.keyframe_insert('rotation_quaternion',frame=i)
    ct=sorted(so['ct']); g_=np.array(so['tam'])
    print('CK   long tay cach can >3 cm:',[x for x in so.get('ho',[]) if x[0]>3]); print('CK',ten,'khung',n,'%.2f s'%((n-1)/60),'| goi %.0f..%.0f'%(min(so['goi']),max(so['goi'])),'| ha hong max cm %.1f'%(HA.max()*100),'luc',tt[int(HA.argmax())],'| van cang',ct[:2],ct[-2:],'| kep van',len(so['van']),'| dau giao thap nhat',sorted((round(z*100),t) for z,t in zip(lo_,tt) if not (abs(z+.15)<.02))[:4],'| hut tay cm',max(so.get('hut',[0])))
    if ten!='Nghi_ra': print('CK   trong tam x: ',[(int(t),round(x,2),round(c_,2)) for t,x,c_ in so['tam'][::max(1,n//10)]])
    else: print('CK   trong tam 209-222 (mui chan tru x %.2f c %.2f):'%BLN[:2],[(int(t),round(x,2),round(c_,2)) for t,x,c_ in so['tam'] if 209<=t<=222 and t%2==0])
print('CK tam voi chan',round(LL,3),'tay',round(la+lb,3),'xuong ban chan',[k for k in ORD if k.startswith(('ball','toe'))])
TEN=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(K)
for ten in TEN: lam(ten)
[setattr(m,'show_viewport',True) for m in sk.modifiers]
with bpy.data.libraries.load(KN_+"Knight_Full.blend") as (a,b): b.objects=["Toc"]
h=b.objects[0]; h.parent=None; h.modifiers.clear(); h.matrix_world=Mx.Identity(4); h.name="Toc_xem"; bpy.context.scene.collection.objects.link(h); h.data.transform(Mx.Scale(.01,4)); h.data.update(); md=h.modifiers.new("a",'ARMATURE'); md.object=arm; h.hide_render=h.hide_viewport=False
bi=[i for i,m in enumerate(sk.data.materials) if m.name=='Body']; bm_=bmesh.new(); bm_.from_mesh(sk.data); bmesh.ops.delete(bm_,geom=[f for f in bm_.faces if f.material_index in bi and .55<f.calc_center_median().z<1.07 and f.calc_center_median().y>.02],context='FACES'); bm_.to_mesh(sk.data); bm_.free()
sc=bpy.context.scene; sc.render.fps=60; sc.frame_start=0; bpy.ops.wm.save_as_mainfile(filepath=R+"anims/giao/tmp/nghi/Nghi1.blend",copy=True); print('CK xong',round(time.time()-clk,1),'s')
