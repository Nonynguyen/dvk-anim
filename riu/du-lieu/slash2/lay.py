import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, numpy as np
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); rx = next(o for o in bpy.data.objects if o.name.startswith('SM_RiuVong')); sc = bpy.context.scene
for o in bpy.data.objects:
    for m in o.modifiers: m.show_viewport = False
N = {}
for s, d in (('l', 0), ('r', 1)): N.update({5 + d: 'upperarm_' + s, 7 + d: 'lowerarm_' + s, 9 + d: 'hand_' + s, 11 + d: 'thigh_' + s, 13 + d: 'calf_' + s, 15 + d: 'foot_' + s})
hd = next(b.name for b in arm.pose.bones if b.name.lower().startswith('head')); nk = next(b.name for b in arm.pose.bones if b.name.lower().startswith('neck')); print('CK', hd, nk); from mathutils import Vector as V
k = np.zeros((208, 26, 3)); ax = np.zeros((208, 2, 3)); zs = [v.co.z for v in rx.data.vertices]
for i in range(208):
    sc.frame_set(i); w = arm.matrix_world
    for j, n in N.items(): k[i, j] = w @ arm.pose.bones[n].head
    k[i, 17] = w @ arm.pose.bones[hd].tail; k[i, 18] = w @ arm.pose.bones[nk].head; k[i, 19] = (k[i, 11] + k[i, 12]) / 2; ax[i, 0] = rx.matrix_world @ V((0, 0, min(zs))); ax[i, 1] = rx.matrix_world @ V((0, 0, .27))
np.savez(DVK+'/anims/riu/tmp/slash2/xuong3d.npz', k=k, ax=ax)
