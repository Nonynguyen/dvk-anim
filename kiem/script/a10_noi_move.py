"""a10_noi_move.py -- gia lap UE: AS_SlashMove phat khi dang di 180 / chay 320 cm/s, moi pha buoc.  -- <ra.npz> [ra.blend]
TT = toan than: tron 0,1 s, capsule ham theo duong cong ve 0. TL = tach lop: chan va hong van cua Walk/Run, tu spine_01 len lay AS_SlashMove (mesh space rotation), capsule khong ham."""
import bpy, sys, numpy as np
from mathutils import Matrix, Quaternion
a_ = sys.argv[sys.argv.index('--') + 1:]; npz = a_[0]; sc = bpy.context.scene; arm = bpy.data.objects['Armature']; pb = arm.pose.bones; arm.animation_data_create(); BN = [b.name for b in pb]; PA = [b.parent.name if b.parent else '' for b in pb]; C = {}
def grab(c):
    act = bpy.data.actions[c]; arm.animation_data.action = act; o = []
    for f in range(int(act.frame_end) + 1): sc.frame_set(f); bpy.context.view_layer.update(); o.append([(b.rotation_quaternion.copy(), b.location.copy(), b.matrix.to_quaternion()) for b in pb])
    C[c] = o
for c in ('AS_Walk', 'AS_Run', 'AS_SlashMove', 'AS_WalkToIdle'): grab(c)
q_ = lambda a, b, w: a.slerp(b if a.dot(b) >= 0 else -b, w)
def lay(c, t):
    P = C[c]; n = len(P) - 1; t %= n; k = int(t); w = t - k; return [(q_(p[0], q[0], w), p[1].lerp(q[1], w), q_(p[2], q[2], w)) for p, q in zip(P[k], P[k + 1])]
mix = lambda a, b, w: [(q_(p[0], q[0], w), p[1].lerp(q[1], w), q_(p[2], q[2], w)) for p, q in zip(a, b)]
SP = BN.index('spine_01'); PE = BN.index('pelvis')
def upper(i):
    while i >= 0:
        if i == SP: return True
        i = BN.index(PA[i]) if PA[i] else -1
    return False
UP = [upper(i) for i in range(len(BN))]; M = C['AS_SlashMove']; NM = len(M) - 1; RT = {'AS_Walk': (180 / (sc['AS_Walk_v'] * 100), 1.8), 'AS_Run': (320 / (sc['AS_Run_v'] * 100), 3.2)}; REST = {b.name: b.bone.matrix_local.to_quaternion() for b in pb}
def layered(base, clip, w):
    out = []
    for i in range(len(BN)):
        if not UP[i]: out.append(base[i]); continue
        b, c = base[i], clip[i]
        if i == SP: loc = (REST['pelvis'].inverted() @ REST['spine_01']).inverted() @ (base[PE][2].inverted() @ q_(b[2], c[2], w)); out.append((loc, b[1].lerp(c[1], w), b[2]))
        else: out.append((q_(b[0], c[0], w), b[1].lerp(c[1], w), b[2]))
    return out
def seq(base, ph, mode, tin=.1, tdec=.1, pre=3, post=8):
    r, v0 = RT[base]; S, v = [], []; f0 = ph - pre * r
    for k in range(-pre, NM + 1 + post):
        loco = lay(base, ph + k * r)
        if mode == 'TL': w = max(0, min(1, k / 30 / tin)) * max(0, min(1, (NM - k) / 5)); S.append(layered(loco, M[max(0, min(NM, k))], w) if w > 0 else loco); v.append(v0)
        elif k <= NM: w = max(0, min(1, k / 30 / tin)); S.append(mix(loco, M[k], w) if k >= 0 else loco); v.append(v0 if k < 0 else v0 * max(0, 1 - k / 30 / tdec))
    return S, v
JOB = {}
for base, n in (('AS_Walk', 28), ('AS_Run', 24)):
    for p in range(0, n, 4):
        for m in ('TT', 'TL'): JOB['NOI_%s_%s_%02d' % (base[3:], m, p)] = seq(base, p, m)
R = {}; act = bpy.data.actions.new('NOI_tam'); arm.animation_data.action = None
for c, (S, v) in JOB.items():
    A = []
    for p in S:
        for b, x in zip(pb, p): b.rotation_quaternion = x[0]; b.location = x[1]
        bpy.context.view_layer.update(); A.append([np.array(arm.matrix_world @ b.matrix) for b in pb])
    R[c] = np.array(A); R[c + '|b'] = np.array(BN); R[c + '|p'] = np.array(PA); R[c + '|v'] = np.array(v, float)
np.savez_compressed(npz, **R); print('NOI', len(JOB))
