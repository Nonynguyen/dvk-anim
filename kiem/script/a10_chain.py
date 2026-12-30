"""a10_chain.py -- gia lap Montage: tron tung xuong (cuc bo, tuyen tinh) giua clip nen va AS_SlashMove, ghi NOI_* vao blend tam + npz de a10_check do.  -- <ra.blend> <ra.npz> [PHA: do moi pha buoc cho ca hai ban SlashMove, khong luu blend]"""
import bpy, sys, numpy as np
_a = sys.argv[sys.argv.index('--') + 1:]; out, npz = _a[:2]; PHA = 'PHA' in _a; sc = bpy.context.scene; arm = bpy.data.objects['Armature']; pb = arm.pose.bones; arm.animation_data_create(); BL_ = [b.name for b in pb]; C = {}
def grab(c):
    act = bpy.data.actions[c]; arm.animation_data.action = act; o = []
    for f in range(int(act.frame_end) + 1): sc.frame_set(f); o.append([(b.rotation_quaternion.copy(), b.location.copy()) for b in pb])
    C[c] = o
for c in ('AS_Idle', 'AS_Walk', 'AS_Run', 'AS_SlashMove', 'AS_SlashMove_R', 'AS_WalkToIdle'): grab(c)
def mix(a, b, w): return [(p[0].slerp(q[0] if p[0].dot(q[0]) >= 0 else -q[0], w), p[1].lerp(q[1], w)) for p, q in zip(a, b)]
IN, OT = 3, 4; g = sc['AS_WalkToIdle_g']; V0 = {'AS_Walk': 1.8, 'AS_Run': 4.2}; NM = len(C['AS_SlashMove']) - 1
def chain(base, ph, pre, after, R_=False):                              # R_: ban chan phai, Walk chay lai tu khung 13
    M = C['AS_SlashMove_R' if R_ else 'AS_SlashMove']; k1 = 13 if R_ else 0; B = C[base]; n = len(B) - 1; seq = []; v = []; st = (ph - pre) % n
    for k in range(pre): seq.append(B[(st + k) % n]); v.append(V0[base])
    for k in range(NM + 1):
        w = min(1, k / IN); p = M[k] if w >= 1 else mix(B[(ph + k) % n], M[k], w); u = 0
        if after == 'walk' and k > NM - OT: u = (k - NM + OT) / OT; p = mix(p, C['AS_Walk'][(k1 + k - NM + OT) % 26], u)          # tron ra, Walk chay lai tu khung 0
        seq.append(p); v.append(V0[base] * (1 - w) + 1.8 * u)
    if after == 'walk':
        for k in range(OT + 1, OT + 1 + 39): seq.append(C['AS_Walk'][(k1 + k) % 26]); v.append(1.8)
    else:
        v[-1] = 1.8
        for k in range(1, 19): seq.append(C['AS_WalkToIdle'][k]); v.append(1.8 * (1 - k / 18)**g)          # het chem ma khong di tiep: dung AS_WalkToIdle, cung tu the noi
        for k in range(1, 31): seq.append(C['AS_Idle'][k]); v.append(0)
    return seq, v
S = {} if PHA else {'NOI_WalkSlashWalk': chain('AS_Walk', 0, 26, 'walk'), 'NOI_WalkSlashRWalk': chain('AS_Walk', 13, 39, 'walk', True), 'NOI_RunSlashRWalk': chain('AS_Run', 10, 30, 'walk', True), 'NOI_RunSlashIdle': chain('AS_Run', 0, 40, 'idle')}
for b, ps in (('AS_Walk', range(26)), ('AS_Run', range(20))) if PHA else ():
    for p in ps:
        for R_ in (False, True): q = chain(b, p, 2, 'walk', R_); S['THU_%s_%02d_%s' % (b[3:], p, 'R' if R_ else 'L')] = (q[0][:7], q[1][:7])          # chi doan tron vao, moi pha buoc
R = {}
for c, (seq, v) in S.items():
    a = bpy.data.actions.new(c); a.use_fake_user = True; arm.animation_data.action = a; prev = {}
    for f, p in enumerate(seq):
        for b, (q, l) in zip(pb, p):
            q = q.copy()
            if b.name in prev and prev[b.name].dot(q) < 0: q.negate()
            prev[b.name] = q; b.rotation_quaternion = q; b.location = l; b.keyframe_insert('rotation_quaternion', frame=f)
            if b.name in ('root', 'pelvis', 'Sword_R'): b.keyframe_insert('location', frame=f)
    a.use_frame_range = True; a.frame_start = 0; a.frame_end = len(seq) - 1; A = []
    for f in range(len(seq)): sc.frame_set(f); bpy.context.view_layer.update(); A.append([np.array(arm.matrix_world @ b.matrix) for b in pb])
    R[c] = np.array(A); R[c + '|b'] = np.array(BL_); R[c + '|p'] = np.array([b.parent.name if b.parent else '' for b in pb]); R[c + '|v'] = np.array(v, float); a['san'] = [float(x) for x in np.concatenate([[0], np.cumsum((np.array(v[1:]) + np.array(v[:-1])) / 60)])]; print('NOI', c, len(seq))
np.savez_compressed(npz, **R)
if not PHA: bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
