import bpy,math
from mathutils import Vector as V
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones; R=arm.data.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
p=None; r=[]
for f in range(176,216):
    sc.frame_set(f); t=78+f/2; Z=rx.rotation_quaternion@V((0,0,1)); O=rx.location.copy(); H=PB['hand_l'].matrix.to_quaternion(); W=PB['hand_l'].matrix.translation.copy(); e=(W-PB['lowerarm_l'].matrix.translation).normalized(); hr=PB['hand_l'].matrix.to_3x3()@R['hand_l'].matrix_local.to_3x3().inverted(); fd=(R['hand_l'].tail_local-R['hand_l'].head_local).normalized(); a0=V((0,-1,0)); a0=(a0-fd*fd.dot(a0)).normalized()
    c=(H,e,(W-O).dot(Z)); a=lambda x:min(x,360-x)
    if p and (166<=t<=171 or t>=180.5): r.append('%s:x%.0f c%.0f tr%.0f g%.0f d%.0f'%(t,a(math.degrees(H.rotation_difference(p[0]).angle)),math.degrees(e.angle(p[1])),(c[2]-p[2])*100,math.degrees((hr@a0).angle(Z)),((W-O)-Z*c[2]).length*100))
    p=c
print('CK',' | '.join(r))
