import bpy,math
from mathutils import Vector as V
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones; R=arm.data.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
f3=lambda v:[round(x,2) for x in v]; W0=None
for f in range(86,130):
    sc.frame_set(f); C=(PB['chest'].matrix.to_3x3()@R['chest'].matrix_local.to_3x3().inverted()).transposed(); Z=rx.rotation_quaternion@V((0,0,1)); O=rx.location; s_=''
    for s in 'rl':
        S,E,W=(PB[k+s].matrix.translation for k in('upperarm_','lowerarm_','hand_')); s_+=' | %s gap %3.0f u %s v %s'%(s,math.degrees((E-S).angle(W-E)),f3(C@(E-S).normalized()),f3(C@(W-E).normalized()))
    d=0 if W0 is None else math.degrees(Z.angle(W0)); W0=Z.copy(); print('CK',78+f/2,s_,'| Zc',f3(C@Z),'Zw',f3(Z),'quay giao %.0f'%d)
