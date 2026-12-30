import bpy,json
from mathutils import Vector as V
a=bpy.data.objects['Armature']; sc=bpy.context.scene; r=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); out={}
for f in (0,8,216):
    sc.frame_set(f); bpy.context.view_layer.update(); print('CK f',f)
    for n in ('pelvis','spine_01','chest','neck','head','upperarm_r','lowerarm_r','hand_r','upperarm_l','lowerarm_l','hand_l','thigh_r','calf_r','foot_r','ball_r','thigh_l','calf_l','foot_l'):
        b=a.pose.bones.get(n)
        if b: print('CK',n,[round(x,3) for x in (a.matrix_world@b.head)])
    print('CK giao',[round(x,3) for x in r.location],'truc',[round(x,3) for x in r.rotation_quaternion@V((0,0,1))])
print('CK xuong',[b.name for b in a.data.bones]); print('CK mod',[(o.name,o.type,o.parent and o.parent.name) for o in bpy.data.objects])
for n in ('pelvis','thigh_r','calf_r','foot_r','ball_r','upperarm_r','lowerarm_r','hand_r'):
    b=a.data.bones.get(n)
    if b: print('CK rest',n,[round(x,3) for x in b.head_local],[round(x,3) for x in b.tail_local])
