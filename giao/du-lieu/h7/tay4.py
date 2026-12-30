import bpy,math
from mathutils import Vector as V
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones; R=arm.data.bones
vs=[v.co for v in rx.data.vertices if v.co.z>.6]; print('CK luoi x %.3f y %.3f z %.2f..%.2f'%(max(abs(v.x) for v in vs),max(abs(v.y) for v in vs),min(v.co.z for v in rx.data.vertices),max(v.co.z for v in rx.data.vertices)))
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
f2=lambda v:[round(x,2) for x in v]
for f in range(168,214,2):
    sc.frame_set(f); q=rx.rotation_quaternion; Z=q@V((0,0,1)); O=rx.location; tip=O+Z*1.0
    D=lambda b:PB[b].matrix.to_3x3()@R[b].matrix_local.to_3x3().inverted(); C=D('chest'); fw=C@V((0,-1,0)); hf=D('head')@V((0,-1,0)); c=PB['chest'].matrix.translation; h=PB['head'].matrix.translation
    s_=''
    for s in 'rl':
        S,E,W=(PB[k+s].matrix.translation for k in('upperarm_','lowerarm_','hand_')); s_+=' |%s gap %3.0f xa %.2f u %s v %s'%(s,math.degrees((E-S).angle(W-E)),(W-S).length/((E-S).length+(W-E).length),f2(C.transposed()@(E-S).normalized()),f2(C.transposed()@(W-E).normalized()))
    a=lambda v,p:math.degrees(math.atan2(v.x*(p.y)-v.y*(p.x),v.x*p.x+v.y*p.y))
    print('CK',78+f/2,'mui',f2(tip),'O',f2(O),'nguc',f2(c),'Z',f2(Z),'| X.z %.2f Y.z %.2f'%((q@V((1,0,0))).z,(q@V((0,1,0))).z),'| nguc lech mui %.0f dau %.0f'%(a(fw,tip-c),a(hf,tip-h)),'nguc fz %.2f dau fz %.2f'%(fw.z,hf.z),s_)
