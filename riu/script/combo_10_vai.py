"""Vay + ao choang bay theo don: mo phong day xuong vai (Verlet) tren vong chuan 50 khung, ghi de khoa xoay xuong vai trong anims/riu/tmp/vong/Combo.blend"""
import bpy, math, numpy as np
from mathutils import Matrix as Mx, Quaternion as Q, Vector as V
sc = bpy.context.scene; arm = bpy.data.objects['Armature']; pb = arm.pose.bones; rb = arm.data.bones
AW = arm.matrix_world.copy(); AI = AW.inverted(); SUB = 10; VONG = 5; rng = np.random.default_rng(4)
CAPE = ['cape_f', 'cape', 'cape_b']; VAY = ['skirt_fl', 'skirt_l', 'skirt_bl', 'skirt_b', 'skirt_br', 'skirt_r', 'skirt_fr']; CH = CAPE + VAY; nm = lambda c, k: f'{c}_{k:02d}'
COL = [('pelvis', 'spine_02', .13, .13), ('spine_02', 'neck', .13, .09), ('thigh_l', 'calf_l', .095, .07), ('calf_l', 'foot_l', .07, .055), ('thigh_r', 'calf_r', .095, .07), ('calf_r', 'foot_r', .07, .055), ('upperarm_r', 'lowerarm_r', .07, .06), ('lowerarm_r', 'hand_r', .06, .05)]
riu = next(o for o in bpy.data.objects if o.name.startswith('SM_Riu'))
rest = {b.name: np.array(AW @ b.matrix_local) for b in rb}; N = len(CH); RN = np.array([[np.array(AW @ rb[nm(c, k)].head_local) for k in range(1, 6)] + [np.array(AW @ rb[nm(c, 5)].tail_local)] for c in CH])      # (chuoi, 6 nut)
PA = [rb[nm(c, 1)].parent.name for c in CH]; need = set(PA) | {x for c in COL for x in c[:2]}
MM = {n: [] for n in need}; RI = []
for f in range(50, 101):
    sc.frame_set(f)
    for n in need: MM[n].append(np.array(AW @ pb[n].matrix))
    RI.append(np.array(riu.matrix_world @ V((-.15, 0, .55))))
RI = np.array(RI)
def dense(L):                                                # noi suy ma tran -> 50*SUB buoc, vong kin
    o = []
    for i in range(50):
        A, B = Mx(L[i]), Mx(L[i + 1]); qa, qb = A.to_quaternion(), B.to_quaternion(); qb = qb if qa.dot(qb) > 0 else -qb
        for j in range(SUB): u = j / SUB; o.append(np.array(Mx.Translation(A.translation.lerp(B.translation, u)) @ qa.slerp(qb, u).to_matrix().to_4x4()))
    return np.array(o)
DM = {n: dense(L) for n, L in MM.items()}; NB = 50 * SUB; tR = np.arange(NB) / SUB; RD = np.stack([np.interp(tR, np.arange(51), RI[:, c]) for c in range(3)], -1); dt = 1 / 30 / SUB; VR = (np.roll(RD, -1, 0) - np.roll(RD, 1, 0)) / (2 * dt)
# vi tri "cung" cua tung nut neu vai bam chat vao xuong cha
RG = np.array([[[*(np.linalg.inv(rest[PA[i]]) @ np.r_[RN[i, k], 1])] for k in range(6)] for i in range(N)]); GP = np.stack([np.einsum('tab,kb->tka', DM[PA[i]], RG[i])[:, :, :3] for i in range(N)], 1)      # (t, chuoi, nut, 3)
LEN = np.linalg.norm(np.diff(RN, axis=1), axis=2); isC = np.array([c in CAPE for c in CH])
CUNG = np.where(isC[:, None], [[1, .30, .04, .0, .0, .0]], [[1, .45, .14, .04, .01, .0]])      # do cung bam theo xuong cha
def dseg(p, a, b): d = b - a; u = np.clip(((p - a) * d).sum(-1) / (d @ d), 0, 1); return u, p - (a + u[..., None] * d)
BK = []                                                      # ban kinh va cham, khong lon hon khoang cach luc dung yen
for a, b, r0, r1 in COL:
    u, d = dseg(RN, rest[a][:3, 3], rest[b][:3, 3]); um, dm = dseg((RN[:, 1:] + RN[:, :-1]) / 2, rest[a][:3, 3], rest[b][:3, 3]); BK.append((np.minimum(r0 + .02, np.linalg.norm(d, axis=-1) * .97), np.minimum(r0 + .02, np.linalg.norm(dm, axis=-1) * .97)))
LAN = [(0, 1, .55, 1.35), (1, 2, .55, 1.35)] + [(3 + i, 4 + i, .45, 1.9) for i in range(6)]; LK = [(i, j, np.linalg.norm(RN[i] - RN[j], axis=1), lo, hi) for i, j, lo, hi in LAN]
X = GP[0].copy(); XP = X.copy(); OUT = np.zeros((VONG, 50, N, 6, 3)); G = np.array([0, 0, -15.])
for lp in range(VONG):
    for s in range(NB):
        g = GP[s]; v = (X - XP) / dt; sp = np.linalg.norm(v, axis=2, keepdims=True); v *= np.minimum(1, 8.5 / (sp + 1e-9))
        d = X - RD[s]; w = np.exp(-(np.linalg.norm(d, axis=2, keepdims=True) / .75) ** 2); gio = VR[s] * w * .55 + np.array([0, 0, 1.]) * w * min(1, np.linalg.norm(VR[s]) / 30) * 2.5
        cx = np.linspace(1.6, 4.2, 6)[None, :, None]; ac = G + (gio - v) * cx; XP = X.copy(); X = X + v * dt + ac * dt * dt; X[:, 0] = g[:, 0]
        for it in range(6):
            if it == 0: X += (g - X) * (1 - (1 - CUNG) ** (60 * dt))[:, :, None]; X[:, 0] = g[:, 0]
            for k in range(5):
                e = X[:, k + 1] - X[:, k]; l = np.linalg.norm(e, axis=1, keepdims=True) + 1e-9; c = e * (1 - LEN[:, k:k + 1] / l)
                if k == 0: X[:, 1] -= c
                else: X[:, k] += c * .35; X[:, k + 1] -= c * .65
            for i, j, L0, lo, hi in LK:
                e = X[j, 1:] - X[i, 1:]; l = np.linalg.norm(e, axis=1) + 1e-9; t = np.clip(l, L0[1:] * lo, L0[1:] * hi); c = e * ((1 - t / l) * .25)[:, None]; X[i, 1:] += c; X[j, 1:] -= c
            for (a, b, r0, r1), (rk, rm) in zip(COL, BK):
                A, B = DM[a][s][:3, 3], DM[b][s][:3, 3]; u, d = dseg(X, A, B); l = np.linalg.norm(d, axis=2) + 1e-9; p = np.maximum(0, rk - l); p[:, 0] = 0; X += d / l[..., None] * p[..., None]
                m = (X[:, 1:] + X[:, :-1]) / 2; u, d = dseg(m, A, B); l = np.linalg.norm(d, axis=2) + 1e-9; p = np.maximum(0, rm - l); q = d / l[..., None] * p[..., None]; X[:, 1:] += q; X[:, 1:-1] += q[:, 1:] * .8
            z = np.array([.035, .04, .06, .08, .085]); low = X[:, 1:, 2] < z; X[:, 1:, 2] = np.maximum(X[:, 1:, 2], z)
            if it == 0: X1 = X.copy()
        XP[:, 1:] += (X - X1)[:, 1:] * .6      # va cham khong them da
        XP[:, 1:][low] += (X[:, 1:] - XP[:, 1:])[low] * np.array([.12, .12, 1.])      # ma sat san
        if s % SUB == 0: OUT[lp, s // SUB] = X
kv = [round(float(np.abs(OUT[l, 0] - OUT[l - 1, 0]).max() * 100), 1) for l in range(1, VONG)]; print('CK lech dau vong lien tiep cm', kv)
w = np.clip((np.arange(50) - 28) / 22, 0, 1); w = (w * w * (3 - 2 * w))[:, None, None, None]; OUT = OUT[-1] * (1 - w) + OUT[-2] * w      # hoa dan ve vong truoc -> khep kin
g = np.exp(-.5 * (np.arange(-3, 4) / .8) ** 2); g /= g.sum(); OUT = sum(g[k + 3] * np.roll(OUT, k, 0) for k in range(-3, 4)); OUT[:, :, 0] = GP[::SUB, :, 0]
act = arm.animation_data.action; FC = {}
for l in act.layers:
    for st in l.strips:
        for cb in st.channelbags:
            for f in cb.fcurves: FC[(f.data_path, f.array_index)] = f
R3 = {n: rest[n][:3, :3] for n in rest}; QU = {}
for t in range(50):
    for i, c in enumerate(CH):
        P = MM[PA[i]][t][:3, :3]; D = P @ R3[PA[i]].T
        for k in range(1, 6):
            n = nm(c, k); d0 = V(D @ (RN[i, k] - RN[i, k - 1])).normalized(); d1 = V(OUT[t, i, k] - OUT[t, i, k - 1]).normalized(); R = np.array(d0.rotation_difference(d1).to_matrix()); D = R @ D; W = D @ R3[n]; p = rb[n].parent.name; Pl = P @ (R3[p].T @ R3[n]); QU[(n, t)] = Mx((Pl.T @ W).tolist()).to_quaternion().normalized(); P = W
for c in CH:
    for k in range(1, 6):
        n = nm(c, k); F = [FC[(f'pose.bones["{n}"].rotation_quaternion', a)] for a in range(4)]; prev = None
        for i in range(len(F[0].keyframe_points)):
            q = QU[(n, int(round(F[0].keyframe_points[i].co.x)) % 50)].copy(); q = -q if prev is not None and q.dot(prev) < 0 else q; prev = q
            for a, f in enumerate(F): kp = f.keyframe_points[i]; kp.co.y = q[a]; kp.handle_left.y = q[a]; kp.handle_right.y = q[a]
        for f in F: f.update()
        for a in range(3):
            f = FC.get((f'pose.bones["{n}"].location', a))
            if f:
                for kp in f.keyframe_points: kp.co.y = kp.handle_left.y = kp.handle_right.y = 0
e = 0
for f in (60, 72, 90): sc.frame_set(f); e = max(e, max((np.array(AW @ pb[nm(c, 5)].tail) - OUT[f % 50, i, 5]) @ (np.array(AW @ pb[nm(c, 5)].tail) - OUT[f % 50, i, 5]) for i, c in enumerate(CH)) ** .5)
print('CK sai ghi khoa cm', round(e * 100, 2)); T = OUT[:, :, 5]; v = np.linalg.norm(np.roll(T, -1, 0) - T, axis=2) * 30
for i, c in enumerate(CH): print('CK', c, 'toc do mep m/s', v[:, i].round(1)[::2].tolist(), 'cao nhat', T[:, i, 2].max().round(2))
bpy.ops.wm.save_mainfile()
