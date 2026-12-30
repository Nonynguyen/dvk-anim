import bpy,math
from mathutils import Vector as V, Matrix as M
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
R=arm.data.bones
for t in(168,169,169.5,171,176,181):
    sc.frame_set(int((t-78)*2)); Z=rx.rotation_quaternion@V((0,0,1)); O=rx.location; C=PB['chest'].matrix.to_3x3()@R['chest'].matrix_local.to_3x3().inverted(); ci=C.transposed(); f3=lambda v:[round(x,2) for x in v]
    S=PB['upperarm_l'].matrix.translation; E=PB['lowerarm_l'].matrix.translation; W=PB['hand_l'].matrix.translation; a,b=(E-S).length,(W-E).length
    print('CK',t,'Zc',f3(ci@Z),'u',f3(ci@(E-S).normalized()),'v',f3(ci@(W-E).normalized()),'vai',f3(ci@(S-O)),'tay hien o g=%.2f'%((W-O).dot(Z)))
    for g in(-1.75,-1.6,-1.5,-1.42,-1.3,-1.2,-1.1):
        P=O+Z*g; best=None
        # co tay cach can ~8cm vuong goc voi can
        for k in range(0,360,20):
            q=Z.orthogonal().normalized(); q=M.Rotation(math.radians(k),3,Z)@q; w=P+q*.08; d=w-S; L=d.length
            if L>a+b-.005 or L<.12: continue
            x=(a*a-b*b+L*L)/2/L; r=math.sqrt(max(0,a*a-x*x)); n=d/L; p=n.orthogonal().normalized()
            for j in range(0,360,20):
                e=S+n*x+(M.Rotation(math.radians(j),3,n)@p)*r; u=ci@(e-S)/a; v=ci@(w-e)/b; ec=ci@(e-S)
                if ec.x<-.02 or ec.y>.16 or (ec.y>-.05 and ec.x<.06): continue
                vv=(w-e)/b; le=abs(90-math.degrees(math.acos(max(-1,min(1,vv.dot(Z)))))); fold=math.degrees(vv.angle(-q)); c=le+.4*max(0,fold-60)+(15 if u.z>.3 else 0)
                if best is None or c<best[0]: best=(c,le,fold,f3(u),f3(v),round(math.degrees((e-S).angle(w-e))))
        print('CK   g',g,'d %.2f'%(P-S).length,'chest',f3(ci@(P-S)),best)
