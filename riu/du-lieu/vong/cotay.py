import bpy, math
from mathutils import Vector as V
a=bpy.data.objects['Armature']; pb=a.pose.bones; rb=a.data.bones
for s in 'rl':
    o=[]
    R0=(rb['lowerarm_'+s].matrix_local.inverted()@rb['hand_'+s].matrix_local).to_quaternion(); prev=None
    for i in range(50,100):
        bpy.context.scene.frame_set(i); q=(pb['lowerarm_'+s].matrix.inverted()@pb['hand_'+s].matrix).to_quaternion(); d=R0.inverted()@q
        ax=(rb['hand_'+s].matrix_local.to_3x3().inverted()@(rb['hand_'+s].tail_local-rb['hand_'+s].head_local)).normalized()
        tw=math.degrees(2*math.atan2(V((d.x,d.y,d.z)).dot(ax),d.w)); tw=(tw+180)%360-180
        v=R0.inverted()@(q@ax); sw=math.degrees((R0@ax).angle(q@ax)); w=(a.matrix_world@pb['hand_'+s].matrix).to_quaternion(); st=0 if prev is None else math.degrees(prev.rotation_difference(w).angle); st=min(st,360-st); prev=w
        o.append(f'{i-50}:{tw:.0f}/{sw:.0f}/{st:.0f}')
    print('CK co tay',s,'xoan/gap/xoay moi khung',' '.join(o))
