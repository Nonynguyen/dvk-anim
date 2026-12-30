"""a10_blend_plant.py -- gia lap UE: bam chem khi dang AS_IdlePlant. So blend thang vao AS_Slash voi di qua AS_PlantToIdle.  -- <ra.blend> <ra.npz>"""
import bpy, sys, numpy as np
out, npz = sys.argv[sys.argv.index('--') + 1:][:2]; sc = bpy.context.scene; arm = bpy.data.objects['Armature']; pb = arm.pose.bones; arm.animation_data_create(); C = {}
for c in ('AS_IdlePlant', 'AS_PlantToIdle', 'AS_Slash'):
    a = bpy.data.actions[c]; arm.animation_data.action = a; C[c] = []
    for f in range(int(a.frame_end) + 1): sc.frame_set(f); C[c].append([(b.rotation_quaternion.copy(), b.location.copy()) for b in pb])
mix = lambda a, b, w: [(p[0].slerp(q[0] if p[0].dot(q[0]) >= 0 else -q[0], w), p[1].lerp(q[1], w)) for p, q in zip(a, b)]
I_, S_, T_ = C['AS_IdlePlant'], C['AS_Slash'], C['AS_PlantToIdle']; PRE = 6
def thang(s, k0=0): return [I_[k0 + k] for k in range(PRE)] + [mix(I_[k0 + PRE + k], S_[k], min(1, k / 30 / s)) if k / 30 < s else S_[k] for k in range(len(S_))]
def noi(s1=.1, s2=.08): return [I_[k] for k in range(PRE)] + [mix(I_[PRE + k], T_[k], min(1, k / 30 / s1)) for k in range(len(T_))] + S_[1:]
S = {'THU_blend_008': thang(.08), 'THU_blend_015': thang(.15), 'THU_blend_015_giua': thang(.15, 100), 'THU_blend_025': thang(.25), 'THU_doan_noi': noi()}; R = {}; BL_ = [b.name for b in pb]
for c, seq in S.items():
    a = bpy.data.actions.new(c); a.use_fake_user = True; arm.animation_data.action = a; prev = {}
    for f, p in enumerate(seq):
        for b, (q, l) in zip(pb, p):
            q = q.copy()
            if b.name in prev and prev[b.name].dot(q) < 0: q.negate()
            prev[b.name] = q; b.rotation_quaternion = q; b.location = l; b.keyframe_insert('rotation_quaternion', frame=f)
            if b.name in ('root', 'pelvis', 'Sword_R'): b.keyframe_insert('location', frame=f)
    a.use_frame_range = True; a.frame_start = 0; a.frame_end = len(seq) - 1; A = []
    for f in range(len(seq)): sc.frame_set(f); bpy.context.view_layer.update(); A.append([np.array(arm.matrix_world @ b.matrix) for b in pb])
    R[c] = np.array(A); R[c + '|b'] = np.array(BL_); R[c + '|p'] = np.array([b.parent.name if b.parent else '' for b in pb]); R[c + '|v'] = np.zeros(len(seq)); X = R[c]; Y = X[:, BL_.index('Sword_R')]; tip = Y[:, :3, 3] + Y[:, :3, 2] / np.linalg.norm(Y[:, :3, 2], axis=1)[:, None] * 1.274; v = np.linalg.norm(np.diff(tip[:, :3], axis=0), axis=1) * 30; print('THU', c, 'khung nhanh nhat ke tu luc bam', int(v.argmax()) - PRE, 'mui thap nhat cm', round(float(tip[:, 2].min() * 100), 1), 'o khung', int(tip[:, 2].argmin()) - PRE, 'v mui 8 khung dau', v[PRE - 1:PRE + 8].round(1).tolist())
np.savez_compressed(npz, **R); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
