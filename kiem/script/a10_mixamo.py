"""a10_mixamo.py -- doc clip Mixamo (mixamorig, 65 xuong, 60 fps) do chu du an cung cap thanh npz: vi tri khop (m) va goc quay tuyet doi so voi tu the nghi.
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P a10_mixamo.py -- <thu muc fbx> <ra.npz>"""
import bpy, sys, glob, os, numpy as np
src, out = sys.argv[sys.argv.index('--') + 1:][:2]; R = {}
for f in sorted(glob.glob(src + '/*.fbx')):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f, automatic_bone_orientation=False, ignore_leaf_bones=False); sc = bpy.context.scene
    a = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); act = a.animation_data.action; f0, f1 = map(int, act.frame_range); B = [b.name for b in a.data.bones]; n = os.path.basename(f)[:-4]; W = np.array(a.matrix_world); s = np.linalg.norm(W[:3, 0]); Wr = W[:3, :3] / s
    r0 = np.array([np.array(b.matrix_local) for b in a.data.bones]); R0 = Wr @ r0[:, :3, :3]; H0 = (W[:3, :3] @ r0[:, :3, 3].T).T + W[:3, 3]; P, D = [], []
    for k in range(f0, f1 + 1):
        sc.frame_set(k); m = np.array([np.array(a.pose.bones[b].matrix) for b in B]); r = m[:, :3, :3] / np.linalg.norm(m[:, :3, :3], axis=1, keepdims=True); P.append((W[:3, :3] @ m[:, :3, 3].T).T + W[:3, 3]); D.append(Wr @ r @ R0.transpose(0, 2, 1))
    R[n + '|P'] = np.array(P); R[n + '|D'] = np.array(D); R[n + '|H'] = H0; R[n + '|B'] = np.array([b.split(':')[-1] for b in B]); R[n + '|fps'] = sc.render.fps / sc.render.fps_base; print('MIX', n, len(P), 'khung')
np.savez_compressed(out, **R)
