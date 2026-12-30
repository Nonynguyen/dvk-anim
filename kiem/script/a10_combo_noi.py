"""a10_combo_noi.py -- gia lap UE: phat 5 don lien tiep, tai khung_noi tron sang don sau 0,1 s (quaternion cuc bo, don cu van chay tiep), capsule theo toc do cua don dang vao.  blender -b <blend combo> -P ... -- <ra.npz> [ra.blend]
Tuy chon: --blend=<so khung> (mac dinh 3 = 0,1 s), --tron_toc_do (tron ca toc do capsule).
Ra: clip 'NOI_12345' va 'NOI_12','NOI_23',... (5 khung truoc, 10 khung sau diem noi) de do bang a10_check.py; '|v' = toc do capsule m/s."""
import bpy, sys, numpy as np
a_ = sys.argv[sys.argv.index('--') + 1:]; BL_ = next((float(x[8:]) for x in a_ if x.startswith('--blend=')), 3.); arm = bpy.data.objects['Armature']; pb = arm.pose.bones; arm.animation_data_create(); BN = [b.name for b in pb]; PA = [b.parent.name if b.parent else '' for b in pb]; C = {}; A = bpy.data.actions; N = ['AS_Combo%d' % i for i in range(1, 6)]
for c in N:
    arm.animation_data.action = A[c]; o = []
    for f in range(int(A[c].frame_end) + 1): bpy.context.scene.frame_set(f); bpy.context.view_layer.update(); o.append([(b.rotation_quaternion.copy(), b.location.copy()) for b in pb])
    C[c] = o
q_ = lambda a, b, w: a.slerp(b if a.dot(b) >= 0 else -b, w); mix = lambda a, b, w: [(q_(p[0], q[0], w), p[1].lerp(q[1], w)) for p, q in zip(a, b)]
K = [int(A[c]['khung_noi']) for c in N]; V = {c: (np.array(A[c]['v_cms'], float) / 100 if 'v_cms' in A[c] else np.gradient(np.array(A[c]['tien_cm'], float)) * .3) for c in N}; S, v, M = [], [], []
for j, c in enumerate(N):
    n = K[j] if j < 4 else len(C[c]) - 1
    for f in range(n + (j == 4)):
        w = f / BL_ if BL_ > 0 else 1.; p = C[c][f]
        if j and w < 1: p = mix(C[N[j - 1]][min(len(C[N[j - 1]]) - 1, K[j - 1] + f)], p, w)
        if f == 0 and j: M.append(len(S))
        vf = float(V[c][f])
        if j and w < 1 and '--tron_toc_do' in a_: vp = V[N[j - 1]]; vf = float(vp[min(len(vp) - 1, K[j - 1] + f)]) * (1 - w) + vf * w
        S.append(p); v.append(vf)
arm.animation_data.action = None; T = []
act = bpy.data.actions.new('NOI_12345'); arm.animation_data.action = act
for i, p in enumerate(S):
    for b, x in zip(pb, p): b.rotation_quaternion = x[0]; b.location = x[1]; b.keyframe_insert('rotation_quaternion', frame=i); b.keyframe_insert('location', frame=i)
    bpy.context.view_layer.update(); T.append([np.array(arm.matrix_world @ b.matrix) for b in pb])
T = np.array(T); R = {}
def put(n, a, b): R[n] = T[a:b]; R[n + '|b'] = np.array(BN); R[n + '|p'] = np.array(PA); R[n + '|v'] = np.array(v[a:b])
put('NOI_12345', 0, len(T)); [put('NOI_%d%d' % (j + 1, j + 2), m - 5, m + 10) for j, m in enumerate(M)]
np.savez_compressed(a_[0], **R); act['san'] = [float(x) for x in np.r_[0, np.cumsum(v[:-1])] / 30]; act.frame_start = 0; act.frame_end = len(S) - 1; act.use_frame_range = True; act.use_fake_user = True; print('NOI khung', len(S), 'diem noi', M, 'dai s', round(len(S) / 30, 2))
if len(a_) > 1 and not a_[1].startswith('--'): bpy.ops.wm.save_as_mainfile(filepath=a_[1], compress=True)
