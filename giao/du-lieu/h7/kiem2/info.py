import bpy
sc=bpy.context.scene; print('FPS',sc.render.fps)
for o in bpy.data.objects: print('O',o.name,o.type,o.parent and o.parent.name,[ (m.type,m.show_viewport) for m in o.modifiers], len(o.data.vertices) if o.type=='MESH' else '')
for a in bpy.data.actions: print('ACT',a.name,tuple(a.frame_range),len(a.slots))
A=bpy.data.objects['Armature']; print([b.name for b in A.data.bones]); print(A.scale[:],A.matrix_world)
for n in('upperarm_r','lowerarm_r','hand_r','chest','upperarm_l','hand_l'):
    b=A.data.bones.get(n); print(n,b and b.matrix_local)
rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); import numpy as np
v=np.array([x.co for x in rx.data.vertices]); print('giao',v.min(0),v.max(0),rx.matrix_world)
for lo in np.arange(-2.4,2.4,.1):
    m=(v[:,2]>=lo)&(v[:,2]<lo+.1)
    if m.any(): print(round(lo,1),v[m][:,:2].min(0),v[m][:,:2].max(0),m.sum())
