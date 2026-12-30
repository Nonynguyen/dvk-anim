import bpy,sys,math
from mathutils import Vector as V
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
zs=[v.co.z for v in rx.data.vertices]; print('CK dai',min(zs),max(zs)); p=lambda k:PB[k].matrix.translation
for f in range(166,222):
    sc.frame_set(f); Z=rx.rotation_quaternion@V((0,0,1)); O=rx.location; P=p('pelvis'); a=[P.z]+[p(k).z for k in('calf_l','calf_r','hand_l','hand_r')]; H=p('hand_r'); B=O+Z*max(zs); T=O+Z*min(zs)
    hx=[]
    for s in 'lr': d=p('foot_'+s)-p('thigh_'+s); k=(p('calf_'+s)-p('thigh_'+s)).angle(p('foot_'+s)-p('calf_'+s)); hx+= [d.xy.length,math.degrees(k),p('thigh_'+s).z]
    c=PB['chest'].matrix.to_3x3().col[1]
    print('CK',78+f/2,'hong %.2f goiL %.2f goiR %.2f tayL %.2f tayR %.2f'%tuple(a),'| L xa %.2f gap %.0f | R xa %.2f gap %.0f'%(hx[0],hx[1],hx[3],hx[4]),'| luoi z %.2f chuoi z %.2f'%(B.z,T.z),'Z',[round(x,2) for x in Z],'hong xy',[round(x,2) for x in P.xy],'chan l r',[round(x,2) for k in('foot_l','foot_r') for x in p(k).xy],'nguc',[round(x,2) for x in c])
