"""a10_reimport.py -- nhap tung FBX vao canh TRONG, ghi ma tran moi xuong moi khung ra npz.  -- <ra.npz> <fbx>..."""
import bpy, sys, os, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; R = {}
for f in a[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = 30; bpy.ops.import_scene.fbx(filepath=f, automatic_bone_orientation=False, ignore_leaf_bones=False); arm = [o for o in bpy.data.objects if o.type == 'ARMATURE']; assert len(arm) == 1; arm = arm[0]; act = arm.animation_data.action; f0, f1 = map(int, act.frame_range); n = os.path.basename(f)[:-4]; B = [b.name for b in arm.data.bones]; M = []
    for k in range(f0, f1 + 1): sc.frame_set(k); bpy.context.view_layer.update(); W = arm.matrix_world; M.append([np.array(W @ arm.pose.bones[b].matrix) for b in B])
    M = np.array(M); s = np.linalg.norm(M[:, :, :3, :3], axis=2); R[n] = M; R[n + '|b'] = np.array(B); R[n + '|p'] = np.array([(arm.data.bones[b].parent.name if arm.data.bones[b].parent else '') for b in B]); print('NHAP', n, 'khung', f0, f1, 'xuong', len(B), 'scale %.4f..%.4f' % (s.min(), s.max()), 'obj', len(bpy.data.objects))
np.savez_compressed(a[0], **R)
