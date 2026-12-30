import bpy,math,random
from mathutils import Vector as V, Matrix as M
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones; R=arm.data.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
sc.frame_set(188); p=lambda k:PB[k].matrix.translation.copy(); C=PB['chest'].matrix.to_3x3()@R['chest'].matrix_local.to_3x3().inverted()
Z=rx.rotation_quaternion@V((0,0,1)); O=rx.location.copy(); h=V((-.46,-.888,0)).normalized(); up=V((0,0,1)); l=up.cross(h)   # l = ben trai
pts={k:p(k) for k in('pelvis','spine_01','chest','neck','head','upperarm_l','upperarm_r','hand_l','hand_r','lowerarm_l','thigh_l','calf_l','foot_l','thigh_r','calf_r')}; o0=pts['pelvis']; f3=lambda v:'(%.2f %.2f %.2f)'%((v-o0).dot(h),(v-o0).dot(l),v.z)
print('CK toa do (truoc, trai, cao):',{k:f3(v) for k,v in pts.items()}); print('CK truc z nguc',f3(o0+C@up),'phai->trai',f3(o0+C@V((1,0,0))))
inv_=lambda Rm,v:'(%.2f,%.2f,%.2f)'%tuple(C.transposed()@(Rm.transposed()@v.normalized())); random.seed(4); K=[]; a,b=.28,.25; ax=C@V((1,0,0)); piv=pts['spine_01']
def dseg(p1,p2,q1,q2):
    m=9
    for i in range(24):
        x=p1.lerp(p2,i/23)
        d=q2-q1; u=max(0,min(1,(x-q1).dot(d)/d.length_squared)); m=min(m,(q1+d*u-x).length)
    return m
for it in range(260000):
    de=random.choice((0,5,10)); yw=random.choice((0,0,6)); Rm=M.Rotation(math.radians(yw),3,'Z')@M.Rotation(math.radians(-de),3,ax); g=lambda v:piv+Rm@(v-piv); SL,SR,NK=g(pts['upperarm_l']),g(pts['upperarm_r']),g(pts['neck']); lat=(Rm@ax); lat.z=0; lat.normalize(); fw=lat.cross(up)*1.; fw=fw if fw.dot(h)>0 else -fw
    P=o0+h*random.uniform(.2,.55)+l*random.uniform(.18,.42); P.z=random.uniform(.27,.46); r=(P-SR).length
    if not .40<r<.60: continue
    q=(-.15-P.z)/2.0; d=h*math.sqrt(1-q*q)+up*q; T=P+d*2.; gg=random.uniform(.33,.46); L=P-d*gg; tail=P-d*.85
    if dseg(P,tail,pts['pelvis'],NK)<.19 or dseg(P,tail,pts['thigh_l'],pts['calf_l'])<.11 or dseg(P,tail,pts['calf_l'],pts['foot_l'])<.09 or dseg(P,tail,pts['thigh_r'],pts['calf_r'])<.10: continue
    k=random.uniform(0,6.283); o_=d.orthogonal().normalized(); W=L+(M.Rotation(k,3,d)@o_)*.08; v=W-SL; D=v.length
    if not .2<D<.52: continue
    x=(a*a-b*b+D*D)/2/D; rr=math.sqrt(max(0,a*a-x*x)); n=v/D; e=SL+n*x+(M.Rotation(random.uniform(0,6.283),3,n)@n.orthogonal().normalized())*rr; f=(W-e)/b; go=math.degrees(f.angle(d)); lech=abs(90-go); ed=e-SL; ngoai=ed.dot(lat); cao=ed.z; fold=math.degrees(f.angle((L-W)))
    if ngoai>.13 or cao>-.08 or ed.dot(fw)<-.14 or dseg(e,W,pts['pelvis'],NK)<.15: continue
    be=math.degrees((e-SL).angle(W-e)); R_=Rm.transposed(); K.append((max(0,lech-15)*1.5+lech*.2+.25*be+de*.5+abs(yw)*.6+max(0,fold-55)*.5+max(0,ngoai-.04)*200+max(0,.36-(P-o0).dot(h))*60,round(lech),round(be),de,yw,round(gg,2),f3(P),f3(L),f3(e),round(ngoai,2),round(cao,2),round(r,2),round(fold),'GG4=('+inv(R_@(e-SL))+','+inv(R_@(W-e))+') P-SR nguc '+inv(R_@(P-SR)))) if 0 else K.append((max(0,lech-15)*1.5+lech*.2+.25*be+de*.5+abs(yw)*.6+max(0,fold-55)*.5+max(0,ngoai-.04)*200+max(0,.36-(P-o0).dot(h))*60,round(lech),round(be),de,yw,round(gg,2),f3(P),f3(L),f3(e),round(ngoai,2),round(r,2),round(fold),'u,v,PR',inv_(Rm,e-SL),inv_(Rm,W-e),inv_(Rm,P-SR)))
K.sort(key=lambda k:k[0]); 
CI=C.transposed(); inv=lambda v:'(%.2f,%.2f,%.2f)'%tuple(CI@v.normalized())
print('CK so',len(K))
for k in K[:7]: print('CK',k)
