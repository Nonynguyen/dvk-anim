import bpy                                                       # buoc nhay co tay (so voi nguc) + khe long ban tay toi can, Danh3
from mathutils import Vector as V
sc=bpy.context.scene;A=bpy.data.objects['Armature'];G=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong'))
for o,n in((A,'Danh3'),(G,'Giao_Danh3')):
    o.animation_data.action=bpy.data.actions[n]
    if not o.animation_data.action_slot:o.animation_data.action_slot=o.animation_data.action.slots[0]
P={'l':[],'r':[]};K={'l':[],'r':[]}
for f in range(75):
    sc.frame_set(f);C=A.pose.bones['chest'].matrix.inverted();O=G.matrix_world.translation;Z=(G.matrix_world.to_3x3()@V((0,0,1))).normalized()
    for s in 'lr':
        b=A.pose.bones['hand_'+s];P[s].append(C@b.matrix.translation);m=A.matrix_world@((A.pose.bones['middle_01_'+s].head+b.head)/2);d=m-O;K[s].append(round((d-Z*d.dot(Z)).length*100,1))
for s in 'lr':
    d=[round((P[s][i+1]-P[s][i]).length*100) for i in range(74)];print('CK',s,'buoc cm',list(enumerate(d))[18:50]);print('CK',s,'khe cm',list(enumerate(K[s]))[18:50])
