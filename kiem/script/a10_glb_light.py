"""a10_glb_light.py -- doc Sword_-_light_combo.glb (Universal Animation Library 2, Quaternius, CC0; 30 fps) thanh npz cung dang a10_mixamo.py (60 fps, ten xuong Mixamo) + truc kiem.
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P a10_glb_light.py -- <glb> <ra.npz>"""
import bpy, sys, numpy as np
src, out = sys.argv[sys.argv.index('--') + 1:][:2]; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = 60; sc.render.fps_base = 1; bpy.ops.import_scene.gltf(filepath=src); sc.render.fps = 60
a = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); act = bpy.data.actions[0]; f0, f1 = act.frame_range; n = int(round(f1 - f0)); print('KHUNG', f0, f1, 'GIAY', (f1 - f0) / 60)
MAP = {'pelvis': 'Hips', 'spine_01': 'Spine', 'spine_02': 'Spine1', 'spine_03': 'Spine2', 'neck_01': 'Neck', 'Head': 'Head'}
for s, S in (('_l', 'Left'), ('_r', 'Right')): MAP.update({'clavicle' + s: S + 'Shoulder', 'upperarm' + s: S + 'Arm', 'lowerarm' + s: S + 'ForeArm', 'hand' + s: S + 'Hand', 'thigh' + s: S + 'UpLeg', 'calf' + s: S + 'Leg', 'foot' + s: S + 'Foot', 'ball' + s: S + 'ToeBase'})
B = list(MAP); W = np.array(a.matrix_world); Wr = W[:3, :3]; r0 = np.array([np.array(a.data.bones[b].matrix_local) for b in B]); R0 = Wr @ r0[:, :3, :3]; H0 = (Wr @ r0[:, :3, 3].T).T + W[:3, 3]
sw = [o for o in bpy.data.objects if o.type == 'MESH' and o.parent and o.parent.name.startswith('Node_')]; print('KIEM', [(o.name, [round(x, 3) for x in o.dimensions], [round(x, 2) for x in o.location]) for o in sw]); nd = sw[0].parent; far = max(sw, key=lambda o: o.location.length); ax = far.location.normalized(); L = far.location.length + max(far.dimensions) / 2; loc = [np.array([v.co for v in o.data.vertices]) for o in sw]; blade = max(sw, key=lambda o: max(o.dimensions)); bb = np.array([v.co for v in blade.data.vertices]); wd = bb.max(0) - bb.min(0); print('LUOI', blade.name, wd, 'truc', ax[:])
o_ = np.argsort(wd); edge_l = np.eye(3)[o_[1]]                          # chieu rong luoi = canh chem
P, D, SP, SD, SE = [], [], [], [], []
for k in range(n + 1):
    sc.frame_set(int(f0) + k); m = np.array([np.array(a.pose.bones[b].matrix) for b in B]); r = m[:, :3, :3] / np.linalg.norm(m[:, :3, :3], axis=1, keepdims=True); P.append((Wr @ m[:, :3, 3].T).T + W[:3, 3]); D.append(Wr @ r @ R0.transpose(0, 2, 1))
    M = np.array(nd.matrix_world); q = M[:3, :3] / np.linalg.norm(M[:3, :3], axis=0); SP.append(M[:3, 3]); SD.append(q @ np.array(ax)); SE.append(np.array(blade.matrix_world)[:3, :3] @ edge_l)
P, D, SP, SD, SE = map(np.array, (P, D, SP, SD, SE)); SE /= np.linalg.norm(SE, axis=1, keepdims=True); c = 'Light Combo'
np.savez_compressed(out, **{c + '|P': P, c + '|D': D, c + '|H': H0, c + '|B': np.array([MAP[b] for b in B]), c + '|fps': 60, c + '|SP': SP, c + '|SD': SD, c + '|SE': SE, c + '|SL': L})
tip = SP + SD * L; v = np.r_[0, np.linalg.norm(np.diff(tip, axis=0), axis=1) * 60]; ix = lambda b: B.index(b); print('NGHI', {b: H0[ix(b)].round(2).tolist() for b in ('hand_l', 'hand_r', 'foot_l', 'ball_l', 'upperarm_r')}, 'L', L)
for k in range(0, n + 1, 2): print('F%3d v%5.1f mui' % (k, v[k]), tip[k].round(2), 'huong', SD[k].round(2), 'tay', P[k, ix('hand_r')].round(2), 'hong', P[k, ix('pelvis')].round(2), 'L', P[k, ix('foot_l')].round(2), 'R', P[k, ix('foot_r')].round(2))
