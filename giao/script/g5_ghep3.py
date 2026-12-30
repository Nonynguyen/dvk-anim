"""Ban 2: giao dung ben than (sau lung / hai ben hong), tay nam cheo, khuyu ne than, muot ca chuoi. blender -b Knight_Rig.blend -P g4_ghep2.py"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, bmesh, math, json, numpy as np, time
from mathutils import Matrix as Mx, Vector as V, Quaternion as Q
R = DVK+"/"; KN_ = DVK+"/models/nhan-vat/blender/"; rad = math.radians; clk = time.time()
arm = bpy.data.objects['Armature']; sk = bpy.data.objects['SK_NuHiepSi']
for o in list(bpy.data.objects):
    if o not in (arm, sk): bpy.data.objects.remove(o)
B = arm.data.bones; REST = {b.name: b.matrix_local.copy() for b in B}; ORD = []
def di(b): ORD.append(b.name); [di(c) for c in b.children]
[di(b) for b in B if not b.parent]
rel = {n: (REST[B[n].parent.name].inverted() @ REST[n] if B[n].parent else REST[n]) for n in ORD}
hd = lambda n: REST[n].translation; tl = lambda n: V(B[n].tail_local); Rz = lambda a: Mx.Rotation(rad(a), 3, 'Z'); sm = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x)))
l1, l2 = (hd('calf_l') - hd('thigh_l')).length, (hd('foot_l') - hd('calf_l')).length; la, lb = (hd('lowerarm_l') - hd('upperarm_l')).length, (hd('hand_l') - hd('lowerarm_l')).length; GD = .125
# ---------- du lieu video
D = json.load(open(R + 'anims/giao/tmp/vid/d.json', encoding='utf-8')); ii = [i for i, f in enumerate(D['f']) if f <= 133 and f != 63]; F = np.array([D['f'][i] for i in ii], float); K2 = np.array(D['k'], float)[ii]; YAW = -np.array(D['yaw'], float)[ii]; N = len(F)
# hong quay khac nguc: doc bang mat o cu nhay va luc lay da don 2
YAWP = YAW.copy()
for f_, y_ in ((50, 345), (52, 372), (53, 383), (55, 395), (62, 625), (65, 675), (66, 718), (67, 727), (69, 733), (70, 733), (72, 730), (74, 738), (76, 762), (77, 800)): YAWP[int(np.argmin(abs(F - f_)))] = y_
for i_, f_ in enumerate(F):
    if 78 <= f_ <= 99: YAWP[i_] = 818
P = lambda j: K2[:, j - 5]; Zw = lambda d: np.c_[d[:, 0], np.zeros(len(d)), -d[:, 1]]
def rot(v, a): a = np.radians(a); c, s = np.cos(a), np.sin(a); return np.stack([c * v[..., 0] - s * v[..., 1], s * v[..., 0] + c * v[..., 1], v[..., 2]], -1)
def do(a, b, L): d = Zw(P(b) - P(a)) / L; l = np.linalg.norm(d, axis=1); q = np.minimum(1, l * 1.03); d = d / np.maximum(l, 1e-6)[:, None] * q[:, None]; return d, np.sqrt(1 - q ** 2)
fwd = rot(np.tile([0, -1., 0], (N, 1)), YAW); right = rot(np.tile([-1., 0, 0], (N, 1)), YAW); nh = np.array([D['nhay'][i] for i in ii])
d, z = do(19, 18, 182); sg = np.where(fwd[:, 1] >= 0, 1, -1) * np.minimum(1, np.abs(fwd[:, 1]) * 1.4); d[:, 1] = z * sg; T_ = d / np.linalg.norm(d, axis=1)[:, None]
def viterbi(C, X, w):                                        # C[n,s] gia tung khung, X[n,s,...] huong trong he than
    n, s = C.shape; a = C[0].copy(); bk = []
    for i in range(1, n):
        dt = max(1, F[i] - F[i - 1]); tr = ((X[i - 1][:, None] - X[i][None]) ** 2).sum((-1, -2)) * w / dt; q = a[:, None] + tr; bk.append(q.argmin(0)); a = q.min(0) + C[i]
    o = [int(a.argmin())]
    for b in bk[::-1]: o.append(int(b[o[-1]]))
    return np.array(o[::-1])
fwdP = rot(np.tile([0, -1., 0], (N, 1)), YAWP); rightP = rot(np.tile([-1., 0, 0], (N, 1)), YAWP)
LEGD = {}
for s, h, k, a in (('r', 12, 14, 16), ('l', 11, 13, 15)):
    d1, z1 = do(h, k, 151); d2, z2 = do(k, a, 139); X = []; C = []; side = rightP if s == 'r' else -rightP
    for s1 in (1, -1):
        for s2 in (1, -1):
            u, v = d1.copy(), d2.copy(); u[:, 1], v[:, 1] = z1 * s1, z2 * s2; kn = u * l1; an = kn + v * l2; bend = ((kn - an / 2) * fwdP).sum(1); lat = (an * side).sum(1); back = (u * fwdP).sum(1)
            C.append(12 * np.maximum(0, .02 - bend) + 3 * np.maximum(0, -.12 - lat) + 2 * np.maximum(0, lat - .55) + 1.5 * np.maximum(0, -.45 - back) + .6 * np.maximum(0, -(kn * side).sum(1) - .05)); X.append(np.stack([rot(u, -YAWP), rot(v, -YAWP)], 1))
    C, X = np.array(C).T, np.array(X).transpose(1, 0, 2, 3); o = viterbi(C, X, .5); LEGD[s] = X[np.arange(N), o]
# cu nhay: dang chan dat tay theo video (dui ra truoc, dang ngoai, gap goi), do
NHAY = {'r': {62: (55, 8, 80), 65: (25, 6, 35), 66: (50, 6, 70), 67: (66, 7, 88), 69: (68, 8, 90), 70: (66, 8, 88), 72: (40, 6, 50), 74: (16, 5, 16), 76: (42, 8, 62), 77: (62, 10, 88)},
        'l': {62: (30, 6, 45), 65: (5, 6, 15), 66: (-4, 6, 35), 67: (-6, 8, 55), 69: (-5, 8, 72), 70: (-4, 8, 78), 72: (0, 8, 95), 74: (6, 8, 98), 76: (12, 10, 92), 77: (24, 12, 80)}}
for f_ in F:                                                 # giu dang sau khi dap: chan phai truoc, chan trai sau
    if 78 <= f_ <= 97: NHAY['r'][int(f_)] = (55, 10, 90); NHAY['l'][int(f_)] = (18, 10, 82)
for s, dd in NHAY.items():
    sg_ = -1 if s == 'r' else 1
    for f_, (a_, o_, g_) in dd.items():
        i = int(np.where(F == f_)[0][0]); a_, o_, b_ = np.radians([a_, o_, a_ - g_]); LEGD[s][i] = [[sg_ * np.sin(o_), -np.sin(a_) * np.cos(o_), -np.cos(a_) * np.cos(o_)], [sg_ * np.sin(o_ * .5), -np.sin(b_) * np.cos(o_ * .5), -np.cos(b_) * np.cos(o_ * .5)]]
# ---------- nhip da duyet
KT = np.array([(-10, 20), (0, 22), (23, 45), (39, 61), (42, 61.7), (46, 66), (51, 70.5), (54, 75), (55, 77), (59, 77.12), (62, 80), (68, 97), (87, 122), (98, 132)], float); T0, T1 = -10., 98.; TG = np.arange(T0, T1 + .01, .5); FT = np.interp(TG, KT[:, 0], KT[:, 1])
_e = (TG[:, None] - TG[None]) / .6; _w = np.exp(-.5 * _e * _e); _f = (_w / _w.sum(1, keepdims=True)) @ FT; _k = np.clip(np.abs(TG - 57) - 2.5, 0, 1); FT = np.maximum.accumulate(_f * _k + FT * (1 - _k))
CH = (15, 34, 55); dg = lambda n, tr: tr + (n - tr) * np.clip((np.min([np.abs(TG - c) for c in CH], axis=0) - 2) / 4, 0, 1)
def ga(A, s): E = (TG[:, None] - TG[None]) / s[:, None]; w = np.exp(-.5 * E * E); return (w / w.sum(1, keepdims=True)) @ A
def lay(A, n=1.5, tr=.8): A = np.asarray(A, float); q = A.reshape(len(A), -1); q = np.stack([np.interp(FT, F, q[:, c]) for c in range(q.shape[1])], 1); return ga(q, dg(n, tr)).reshape((len(TG),) + A.shape[1:])
nz = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
yp = lay(YAW, 1.1, .8); yc = yp - np.clip(np.gradient(yp) * 1.4, -20, 20); yc = ga(yc, dg(1.6, 1.0)); yh = lay(YAWP, 1.1, .8)
TL = nz(lay(rot(T_, -YAW), 1.8, 1.0)); LG = {s: nz(lay(LEGD[s], 1.6, .9)) for s in 'lr'}
H = 1.09 * 1.95
def cao(t):
    if t <= 42 or t >= 54: return 0.
    if t < 48.5: return H * (1 - (1 - (t - 42) / 6.5) ** 2)
    if t < 50: return H
    return H * (1 - ((t - 50) / 4) ** 2.2)
# ---------- than
CAO = .1; DOC = {'pelvis': .6, 'spine_01': 1.05, 'spine_02': 1.35, 'chest': 1.55, 'neck': 1.35, 'head': .85}
def nga(sp, k, yw): x, a = V((0, 0, 1)).rotation_difference(sp).to_axis_angle(); return Mx.Rotation(min(a * k, 1.9), 3, x) @ Rz(yw)
tow = lambda v, a: Rz(a) @ V(v)
def chan(i):
    Rp = nga(tow(TL[i], yp[i]), DOC['pelvis'], yh[i]); o = {}
    for s in 'lr': h = Rp @ (hd('thigh_' + s) - hd('pelvis')); kn = h + tow(LG[s][i][0], yh[i]) * l1; o[s] = (h, kn, kn + tow(LG[s][i][1], yh[i]) * l2)
    return o, Rp
CN = [chan(i) for i in range(len(TG))]; pos = V((0, 0)); root = []; pin = {}; FP = {'l': [], 'r': []}; FY = {'l': [], 'r': []}; TRU = {'l': [], 'r': []}
for i, t in enumerate(TG):
    o, _ = CN[i]; h = cao(t); low = min(min(o[s][2].z - GD, o[s][1].z - .08) for s in 'lr'); air = h > .01
    if i and not air:
        w = {s: math.exp(-((o[s][2].z - GD - low) / .05) ** 2) + 1e-6 for s in 'lr'}; dv = sum(((o[s][2] - CN[i - 1][0][s][2]).xy * w[s] for s in 'lr'), V((0, 0))) / sum(w.values()); pos = (pos - dv) * .985
    root.append([pos.x, pos.y, -low + h])
root = np.array(root); hg = np.array([D['hong'][i] for i in ii]); ok = (F < 62) | (F > 75); hg = lay(np.interp(F, F[ok], hg[ok])[:, None], 1.2, .6)[:, 0]; HZ = GD + hg * (l1 + l2 + .03); CZ = np.array([cao(t) for t in TG]); v1 = root[:, 2] - CZ; nen = np.minimum(v1, np.maximum(.68, HZ * CAO + v1 * (1 - CAO))); print('CK hong truoc/sau tai t=40,55,65', [(round(float(root[i, 2] - CZ[i]), 2), round(float(nen[i]), 2)) for i in (100, 130, 150)]); mat = np.array([0 if 42.5 < t < 53.5 else 1. for t in TG]); mat = ga(mat, np.full(len(TG), .8)); DAT = (nen - (root[:, 2] - CZ)) * mat; root[:, 2] += DAT; q = root.copy(); q[:, :2] = ga(root[:, :2], np.full(len(TG), 2.2)); z_ = ga(root[:, 2] - np.array([cao(t) for t in TG]), dg(1., .5)); root = np.c_[q[:, :2], z_ + np.array([cao(t) for t in TG])]
for i, t in enumerate(TG):
    o, _ = CN[i]; h = cao(t)
    for s in 'lr':
        p = V(root[i]) + o[s][2]; p.z = max(GD, p.z - DAT[i]); p.z = GD + (p.z - GD) * (1 - sm(min((t - 54.5) / 1., (73 - t) / 3))); yf = yh[i] + (14 if s == 'l' else -14); gan = h < .01 and p.z - GD < .07
        if gan:
            if s not in pin: pin[s] = [p.xy.copy(), yf]
            e = p.xy - pin[s][0]; pin[s][0] = pin[s][0] + e * (0 if e.length < .20 else .35 * (e.length - .20) / e.length + .05); ey = yf - pin[s][1]; pin[s][1] += 0 if abs(ey) < 38 else (abs(ey) - 38) * math.copysign(.6, ey); p = V((*pin[s][0], GD + (p.z - GD) * .5)); yf = pin[s][1]
        else: pin.pop(s, None)
        FP[s].append(list(p)); FY[s].append(yf); TRU[s].append(gan)
RX, RY = .235, .31
def tach(i, a, b):                                           # hai co chan khong duoc trung cho nhau (elip 17 x 24 cm trong he hong)
    d = rot(np.array(a[:2] + [0.]) - np.array(b[:2] + [0.]), -yh[i]); lz = min(1, abs(a[2] - b[2]) / .3); x, y = -d[0], -d[1]; g = 1 - math.hypot(x / RX, y / RY)
    if g <= 0 or lz >= 1: return None
    x2 = max(x, RX * math.sqrt(max(0, 1 - (y / RY) ** 2))); k = (x2 - x) * (1 - lz); return rot(np.array([-k / 2, 0, 0]), yh[i])
def tach_het():
  for i in range(len(TG)):
    k = tach(i, list(FP['r'][i]), list(FP['l'][i]))
    if k is not None: FP['r'][i] = [FP['r'][i][0] + k[0], FP['r'][i][1] + k[1], FP['r'][i][2]]; FP['l'][i] = [FP['l'][i][0] - k[0], FP['l'][i][1] - k[1], FP['l'][i][2]]
tach_het()
for s in 'lr': FP[s] = np.array(FP[s]); FP[s][:, 2] -= CZ; FP[s] = ga(FP[s], np.full(len(TG), 1.0)); FP[s][:, 2] += CZ
tach_het()
# chan nao dang di chuyen thi nhac len khoi san, chan kia lam tru
vf = {s: np.linalg.norm(np.gradient(ga(np.array(FP[s]), np.full(len(TG), .5))[:, :2], axis=0), axis=1) * 100 for s in 'lr'}
for s in 'lr':
    FP[s] = np.array(FP[s]); FP[s][:, 2] -= CZ; FP[s] = ga(FP[s], np.full(len(TG), .5)); FP[s][:, 2] += CZ; o = 'r' if s == 'l' else 'l'; k = np.clip((vf[s] - 1.5) / 3, 0, 1) * np.clip((vf[s] - vf[o] + 1.5) / 3, 0, 1) * (CZ < .01); k = ga(k, np.full(len(TG), .7)); FP[s][:, 2] = np.maximum(FP[s][:, 2], GD + .115 * k)
for s in 'lr': FY[s] = ga(np.array(FY[s]), np.full(len(TG), 1.0))
# ---------- giao: huong, ben than (goc trong he than: 0 truoc, 90 phai, 180 lung, -90 trai), diem nam (0 chuoi .. 1 mui) doc bang mat tung khung
SP = np.zeros((N, 3)); G = [D['g'][i] for i in ii]; sau = [D['sau'][i] or 0 for i in ii]
BONG = {27: .56, 28: .9, 35: .84, 43: -.61, 44: -.85, 55: .8, 76: .67, 105: -.3, 107: -.45, 109: -.25, 111: .37, 112: .63}         # dau chieu sau doc lai theo bong giao tren san
sau = [BONG.get(int(f), q) for f, q in zip(F, sau)]
for i, g in enumerate(G): v = np.array([(g[2] - g[0]) / 915, sau[i], -(g[3] - g[1]) / 915]) if g else np.array([-.05, 1, .12]); SP[i] = v / np.linalg.norm(v)
for f, y in ((18, -.35), (20, -.35), (23, -.40), (121, -.45), (122, -.35), (124, -.35), (125, -.35), (127, -.35), (128, -.35), (130, -.35), (131, -.35), (133, -.35)):      # the thu: giao vat sau lung, mui hoi ra truoc
    i = int(np.argmin(abs(F - f))); v = SP[i].copy(); v[1] = y; SP[i] = v / np.linalg.norm(v)
kf = lambda d: np.interp(F, [a for a, _ in d], [b for _, b in d])
BEN = kf([(23, 180), (24, 90), (25, 130), (27, 150), (28, 90), (30, 10), (32, 0), (58, 0), (59, 50), (60, 80), (62, 85), (63, 75), (65, 35), (66, 0), (78, 0), (80, -60), (98, -90), (101, -110), (102, -85), (104, -35), (107, 0), (114, 0), (116, 20), (118, 100), (119, 150), (121, 180)])
ONR = {'r': kf([(78, 1), (80, 0), (107.5, 0), (109.5, 1)]), 'l': kf([(28, 0), (30, 1), (112, 1), (114, 0)])}; GRP = {}
GRP['r'] = kf([(18, .41), (24, .41), (27, .47), (34, .47), (38, .45), (44, .43), (47, .46), (55, .48), (58, .45), (62, .42), (66, .36), (72, .38), (76, .46), (78, .46), (100, .50), (107, .50), (109, .43), (112, .44), (116, .40), (133, .41)])
GRP['l'] = kf([(18, .20), (30, .19), (34, .19), (38, .14), (41, .20), (46, .27), (53, .25), (56, .15), (65, .13), (77, .15), (78, .17), (81, .43), (99, .43), (101, .41), (105, .37), (108, .35), (109, .28), (133, .27)])
# tay: 16 kha nang dau, hai co tay phai cung nam tren can
D_ = {s: (do(a, b, 92), do(b, c, 87)) for s, (a, b, c) in (('r', (6, 8, 10)), ('l', (5, 7, 9)))}; C, X = [], []; tor = T_ * .47
for m in range(16):
    cs = np.zeros(N); W, x = {}, []
    for j, s in enumerate('rl'):
        (d1, z1), (d2, z2) = D_[s]; u, v = d1.copy(), d2.copy(); u[:, 1] = z1 * (1 if m >> (2 * j) & 1 else -1); v[:, 1] = z2 * (1 if m >> (2 * j + 1) & 1 else -1); S = tor + (right if s == 'r' else -right) * .16; W[s] = S + u * la + v * lb; loc = W[s] - tor
        cs += 1.5 * np.maximum(0, .08 - (loc * fwd).sum(1)) * ONR[s] + 1.2 * np.maximum(0, -.12 - (u * fwd).sum(1)) + .8 * np.maximum(0, .15 - np.linalg.norm(loc, axis=1)); x += [rot(u, -YAW), rot(v, -YAW)]
        e = np.cross(u, v); cs += .5 * np.maximum(0, (v * -fwd).sum(1) - .3)
    q = W['r'] - W['l']; pe = np.linalg.norm(q - SP * (q * SP).sum(1)[:, None], axis=1); cs += 3 * pe * ONR['r'] * ONR['l']; C.append(cs); X.append(np.stack(x, 1))
C, X = np.array(C).T, np.array(X).transpose(1, 0, 2, 3); o = viterbi(C, X, .35); AR = X[np.arange(N), o]; ARMD = {'r': AR[:, :2], 'l': AR[:, 2:]}
SL = rot(SP, -YAW); S6 = []
for f in FT:
    i = int(np.clip(np.searchsorted(F, f, 'right') - 1, 0, N - 2)); u = np.clip((f - F[i]) / (F[i + 1] - F[i]), 0, 1); a, b = V(SL[i]), V(SL[i + 1]); S6.append(Q().slerp(a.rotation_difference(b), u) @ a)
SW = nz(ga(np.array([list(v) for v in S6]), dg(1.5, .85))); SW = nz(rot(SW, yp)); ONt = {s: np.clip(lay(ONR[s], 1.2, 1.2), 0, 1) for s in 'lr'}; GRt = {s: lay(GRP[s], 2.6, 2.2) for s in 'lr'}; BN = lay(BEN, 1.2, 1.2)
D2 = {s: [Zw(P(b) - P(a)) / L for a, b, L in ((x, y, 94), (y, z, 88))] for s, (x, y, z) in (('r', (6, 8, 10)), ('l', (5, 7, 9)))}; W2 = {s: [lay(q, 1.5, .9) for q in D2[s]] for s in 'lr'}       # canh tay tren man hinh (x, z), chieu sau de bo giai tim
GR = {s: hd('Sword_R') - hd('hand_r') if s == 'r' else V((-(hd('Sword_R') - hd('hand_r')).x, *(hd('Sword_R') - hd('hand_r')).yz)) for s in 'lr'}
def fk(M, n, TGm=None, pz=None):
    p = B[n].parent; M[n] = (M[p.name] @ rel[n]) if p else rel[n].copy()
    if TGm and n in TGm: lo = M[n].translation if n != 'pelvis' else pz; M[n] = Mx.Translation(lo) @ (TGm[n] @ REST[n].to_3x3()).to_4x4()
def ik(S, Tg, a, b, pole):
    v = Tg - S; L = min(v.length, (a + b) * .998); u = v.normalized(); c = (a * a + L * L - b * b) / (2 * a * L); p = pole - u * pole.dot(u); p.normalize(); return S + u * (a * c) + p * (a * math.sqrt(max(0, 1 - c * c)))
def than(i):
    yw = yp[i]; sp = tow(TL[i], yw); M = {}; mixy = {'pelvis': 0, 'spine_01': .35, 'spine_02': .7}; TGm = {n: nga(sp, k, yh[i] + (yc[i] - yh[i]) * mixy.get(n, 1)) for n, k in DOC.items()}; TGm['root'] = Mx.Identity(3)
    for n in ('root', 'pelvis', 'spine_01', 'spine_02', 'chest', 'neck', 'head', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r'): fk(M, n, TGm, V(root[i]))
    return M
T_n = len(TG); MT = [than(i) for i in range(T_n)]; ZB, ZT = -1.8485, 1.0016; A3 = lambda n: np.array([list(M[n].translation) for M in MT])
for i in range(T_n):                                         # xuong don nang theo tay
    M = MT[i]
    for s in 'lr':
        S = M['upperarm_' + s].translation; dz = (W2[s][0][i][2] * la + W2[s][1][i][2] * lb); up = max(0, min(1, (dz + .05) / .5)); q = Rz(yc[i]) @ Mx.Rotation(rad((26 if s == 'r' else -26) * up), 3, 'Y') @ Rz(-yc[i]); c = M['clavicle_' + s]; M['clavicle_' + s] = Mx.Translation(c.translation) @ (q @ c.to_3x3()).to_4x4(); fk(M, 'upperarm_' + s)
SH = {s: A3('upperarm_' + s) for s in 'lr'}; PE, NE, HE = A3('pelvis'), A3('neck'), A3('head') + [0, 0, .09]; yr = np.radians(yc); FWv = np.stack([np.sin(yr), -np.cos(yr), 0 * yr], 1); RIv = np.stack([-np.cos(yr), -np.sin(yr), 0 * yr], 1)
br = np.radians(BN); SDv = FWv * np.cos(br)[:, None] + RIv * np.sin(br)[:, None]; HP = {s: np.array([list(V(root[i]) + CN[i][0][s][0]) for i in range(T_n)]) for s in 'lr'}
trg = lambda g: np.clip(ZB + g * (ZT - ZB), -1.42, -.14); TS = np.linspace(ZB, ZT, 40)
def diem(gR, gL, oR, oL): sR, sL = trg(gR), trg(gL); k_ = np.minimum(oR, oL); df = sR - sL; tm = np.where(df >= 0, 1, -1) * np.maximum(abs(df), .28); mi = (sR + sL) / 2; return {'r': sR * (1 - k_) + (mi + tm / 2) * k_, 'l': sL * (1 - k_) + (mi - tm / 2) * k_}
class C_: pass
def boi(**k):
    c = C_(); c.__dict__.update(k); c.n = len(c.SW); c.RC = None; a = c.NE - c.PE; c.aL = np.linalg.norm(a, axis=1); c.ax = a / c.aL[:, None]; b = np.radians(c.ben); c.br = b; y = np.radians(c.yaw); c.FW = np.stack([np.sin(y), -np.cos(y), 0 * y], 1); c.RI = np.stack([-np.cos(y), -np.sin(y), 0 * y], 1); c.SD = c.FW * np.cos(b)[:, None] + c.RI * np.sin(b)[:, None]; return c
def gia(O, c, chi=False):                                    # gia vi tri giao, tinh rieng tung khung
    g = np.zeros(c.n); rc = (la + lb) * .95 + .05; I = np.arange(c.n)
    for s in 'lr':
        w = c.ON[s]; p = O + c.SW * c.SL[s][:, None]; e = p - c.WF[s]; g += w * (e[:, 0] ** 2 + e[:, 2] ** 2 + c.wy * e[:, 1] ** 2) * 6; v = p - c.SH[s]; L = np.linalg.norm(v, axis=1); g += w * (np.maximum(0, L - rc) ** 2 * 160 + np.maximum(0, .24 - L) ** 2 * 60)
        la_ = (v * c.RI).sum(1) * (1 if s == 'r' else -1); g += w * np.maximum(0, -(la_ + .34)) ** 2 * 25; g += w * np.maximum(0, -.32 + .55 * np.clip(np.cos(c.br) * 1.3, 0, 1) - (v * c.FW).sum(1)) ** 2 * 25
    X = O[:, None] + c.SW[:, None] * TS[None, :, None]; r = X - c.PE[:, None]; h = (r * c.ax[:, None]).sum(-1); tr_ = np.exp(-(np.maximum(0, np.maximum(-.12 - h, h - c.aL[:, None] - .02)) / .06) ** 2); d = r - c.ax[:, None] * np.clip(h, -.12, c.aL[:, None])[..., None]
    a, b = (d * c.RI[:, None]).sum(-1), (d * c.FW[:, None]).sum(-1); ql = np.sqrt((a / .21) ** 2 + (b / np.where(b < 0, .25, .19)) ** 2); pen = np.maximum(0, 1.0 - ql) * tr_; sd = (d * c.SD[:, None]).sum(-1); near = np.exp(-(np.linalg.norm(d, axis=-1) / .45) ** 2) * tr_; j = near.argmax(1); rq = .20 + .05 * np.clip(-np.cos(c.br), 0, 1)
    g += (pen ** 2).max(1) * c.kp + near[I, j] * np.maximum(0, rq - sd[I, j]) ** 2 * 110
    hd_ = np.linalg.norm(X - c.HE[:, None], axis=-1).min(1); g += np.maximum(0, .19 - hd_) ** 2 * 80; g += np.maximum(0, c.san + .05 - X[:, (0, -1), 2].min(1)) ** 2 * 60
    if c.KN is not None:
        for s in 'lr':
            for u in (.35, .8): q = c.HP[s] * (1 - u) + c.KN[s] * u; g += np.maximum(0, .13 - np.linalg.norm(X - q[:, None], axis=-1).min(1)) ** 2 * 40
    return (g, pen.max(1), hd_) if chi else g
def adam(O0, c, mu, n=260):
    O = O0.copy(); m = np.zeros_like(O); v = np.zeros_like(O)
    for it in range(n):
        g = np.stack([(gia(O + np.eye(3)[k] * .004, c) - gia(O - np.eye(3)[k] * .004, c)) / .008 for k in range(3)], 1) + rot(lapl(rot(O - c.goc, -c.yaw)), c.yaw) * mu; m = .9 * m + .1 * g; v = .99 * v + .01 * g * g; O -= .02 * (1 - it / (n * 1.15)) * m / (1 - .9 ** (it + 1)) / (np.sqrt(v / (1 - .99 ** (it + 1))) + 1e-6)
    q = rot(O - c.goc, -c.yaw); return O, gia(O, c) + (np.pad(np.diff(q, 2, axis=0), ((1, 1), (0, 0))) ** 2).sum(1) * mu
def lapl(O): d = np.zeros_like(O); d[1:-1] = O[1:-1] * 2 - O[:-2] - O[2:]; e = np.zeros_like(O); e[1:-1] += 2 * d[1:-1]; e[:-2] -= d[1:-1]; e[2:] -= d[1:-1]; return 2 * e
# luot 1: giai tai tung khung video that (goc toa do = hong), nhieu diem xuat phat, chon chuoi lien nhau
Z0 = np.zeros((N, 3)); SHv = {s: T_ * .56 + (right if s == 'r' else -right) * .16 + np.array([0, 0, 1.]) * (np.clip((D2[s][0][:, 2] * la + D2[s][1][:, 2] * lb + .05) / .5, 0, 1) * .06)[:, None] for s in 'lr'}; hz = np.interp(F, FT, np.array([M['pelvis'].translation.z for M in MT])); SLv = diem(GRP['r'], GRP['l'], ONR['r'], ONR['l'])
cv = boi(SW=SP, SL=SLv, ON=ONR, SH=SHv, PE=Z0, NE=T_ * .625, HE=T_ * .80 + [0, 0, .04], yaw=YAW, ben=BEN, WF={s: SHv[s] + D2[s][0] * la + D2[s][1] * (lb + .06) for s in 'lr'}, wy=0., kp=9., san=-hz, KN=None, goc=Z0); wv_ = np.stack([ONR['r'], ONR['l']], 1) + 1e-3; UV = []
for kb in (-.45, -.25, -.1, .1, .25, .45): O0 = sum((cv.WF[s] - SP * SLv[s][:, None]) * wv_[:, [j]] for j, s in enumerate('rl')) / wv_.sum(1, keepdims=True) + np.array([0, kb, 0]); UV.append(adam(O0, cv, .15, 160))
X_ = np.stack([rot(u[0], -YAW) for u in UV], 1); Cc = np.stack([u[1] for u in UV], 1) * 4; o = viterbi(Cc, X_[:, :, None], 1.2); Ov = np.stack([u[0] for u in UV], 1)[np.arange(N), o]; Ov, _ = adam(Ov, cv, .15, 160); c0, p0, h0 = gia(Ov, cv, True); print('CK luot 1: cham than', [(int(f), round(float(p), 2)) for f, p in zip(F, p0) if p > .1], 'gia', round(float(c0.sum()), 2))
# luot 2: noi suy trong he quay theo nguoi, giai lai ca chuoi voi than that
LO = lay(rot(Ov - T_ * .35, -YAW), 1.0, .65); q = diem(GRt['r'], GRt['l'], ONt['r'], ONt['l']); SLt = {s: ga(q[s], np.full(T_n, 1.5)) for s in 'lr'}
KNv = {}
for s in 'lr':
    q = []
    for i in range(T_n):
        o, Rp = CN[i]; hp = V(root[i]) + o[s][0]; an = V(FP[s][i]); v = an - hp; an = hp + v.normalized() * min(v.length, (l1 + l2) * .995); q.append(list(ik(hp, an, l1, l2, (V(root[i]) + o[s][1]) - (hp + an) / 2 + Rp @ V((-.05 if s == 'r' else .05, -1, 0)) * (.10 - DAT[i] * .8))))
    KNv[s] = np.array(q)
OT = PE + (NE - PE) / np.linalg.norm(NE - PE, axis=1)[:, None] * .35 + rot(LO, yp); ct = boi(SW=SW, SL=SLt, ON=ONt, SH=SH, PE=PE, NE=NE, HE=HE, yaw=yp, ben=BN, WF={s: OT + SW * SLt[s][:, None] for s in 'lr'}, wy=1., kp=30., san=0., KN=KNv, HP=HP, goc=root)
Or, _ = adam(OT, ct, 35, 320); q = Or - 0
for s in 'lr':                                               # qua tam voi thi cho tay truot doc can
    q = Or - SH[s]; t0 = -(q * SW).sum(1); dm = np.linalg.norm(q + SW * t0[:, None], axis=1); hf = np.sqrt(np.maximum(0, ((la + lb) * .95 + .03) ** 2 - dm ** 2)); SLt[s] = ga(SLt[s] + (np.clip(SLt[s], t0 - hf, t0 + hf) - SLt[s]) * (ONt[s] > .3), np.full(T_n, 1.3))
c_, p_, h_ = gia(Or, ct, True)
for ten, O_, gt in (('khung video', Ov, None), ('chuoi 60', None, 1)):
    ra = []
    for i in range(N):
        e = []
        for s in 'rl':
            if ONR[s][i] < .9: e.append(0); continue
            if gt is None: q = Ov[i] + SP[i] * SLv[s][i] - cv.WF[s][i]
            else: j = int(np.argmin(abs(FT - F[i]))); q = (Or[j] + SW[j] * SLt[s][j] - PE[j]) - cv.WF[s][i]
            e.append(round(float(math.hypot(q[0], q[2]) * 100)))
        ra.append((int(F[i]), *e))
    print('CK lech co tay so voi video (cm, phai, trai)', ten, [r for r in ra if max(r[1:]) > 14], 'tb', round(float(np.mean([r[1:] for r in ra])), 1))
print('CK giao cham than (0 = khong): max %.2f, so khung %d; gan dau nhat cm %.0f' % (p_.max(), (p_ > .12).sum(), h_.min() * 100), [(float(t), round(float(p), 2)) for t, p in zip(TG, p_) if p > .12][:30])
AMt = {s: nz(lay(ARMD[s], 1.8, 1.2)) for s in 'lr'}
ct.RC = np.array([np.array(M['chest'].to_3x3() @ REST['chest'].to_3x3().inverted()) for M in MT])
# ---------- khuyu tay: chon goc xoay khong cham than, muot theo thoi gian
def nam(i, s, e):                                            # huong ban tay: nam cheo toi 40 do khi can xuoi theo cang tay
    Z = V(SW[i]); fd = (tl('hand_' + s) - hd('hand_' + s)).normalized(); a0 = V((0, -1, 0)); a0 = (a0 - fd * fd.dot(a0)).normalized(); f0 = (fd - a0 * fd.dot(a0)).normalized(); f1 = V(F1[s][i]); f1 = (f1 - Z * f1.dot(Z)).normalized(); Rn = Mx((a0, f0, a0.cross(f0))); H_ = Mx((Z, f1, Z.cross(f1))).transposed() @ Rn
    lech = math.asin(max(-1, min(1, e.dot(Z)))); al = math.copysign(min(abs(lech), rad(42)), lech); H_ = Mx.Rotation(al, 3, f1.cross(Z)) @ H_; h_ = H_ @ fd; g_ = h_.angle(e); return Q().slerp(h_.rotation_difference(e), max(0, g_ - rad(48)) / g_).to_matrix() @ H_ if g_ > rad(48) else H_
def ro(I, X, c):                                             # 1 = mat elip than, <1 = o trong
    r = X - c.PE[I]; h = (r * c.ax[I]).sum(-1); d = r - c.ax[I] * np.clip(h, -.1, c.aL[I])[:, None]; q = np.sqrt(((d * c.RI[I]).sum(-1) / .19) ** 2 + ((d * c.FW[I]).sum(-1) / .175) ** 2); return np.where((h < c.aL[I] - .02) & (h > -.2), q, 9)
def ct_than(W):                                              # day co tay ra khoi than
    r = W - PE; h = (r * ct.ax).sum(1); d = r - ct.ax * np.clip(h, -.1, ct.aL)[:, None]; q = np.sqrt(((d * ct.RI).sum(1) / .20) ** 2 + ((d * ct.FW).sum(1) / .185) ** 2); k = (q < 1) & (h < ct.aL - .02) & (h > -.2); return W + d * (np.where(k, 1 / np.maximum(q, .25) - 1, 0))[:, None]
RD = {s: {n: np.array((tl(n + '_' + s) - hd(n + '_' + s)).normalized()) for n in ('upperarm', 'lowerarm')} for s in 'lr'}
def kh(d, h): y = nz(d); x = nz(h - y * (h * y).sum(-1, keepdims=True)); return np.stack([x, y, np.cross(x, y)], -1)
def tay_ban(s): fd = np.array((tl('hand_' + s) - hd('hand_' + s)).normalized()); a0 = np.array([0, -1., 0]); a0 = nz(a0 - fd * (a0 @ fd)); return np.stack([a0, fd, np.cross(a0, fd)])
RNh = {s: tay_ban(s) for s in 'lr'}
def vat(Ra, Rb, ax): r = np.swapaxes(Ra, -1, -2) @ Rb; v = np.stack([r[..., 2, 1] - r[..., 1, 2], r[..., 0, 2] - r[..., 2, 0], r[..., 1, 0] - r[..., 0, 1]], -1) @ ax; return 2 * np.arctan2(v, 1 + np.trace(r, axis1=-2, axis2=-1))
def khop(c, s, S, E, W, H=None):                             # tra ve (vat bap tay, vat cang tay, lech co tay) rad
    b = np.cross(W - S, E - (S + W) / 2); y = np.array([0, 1., 0]); u1, u2 = nz(E - S), nz(W - E); ref = {n: kh(d, np.cross(d, y)) for n, d in RD[s].items()}
    Ru, Rf = kh(u1, b) @ ref['upperarm'].T, kh(u2, b) @ ref['lowerarm'].T; Z = np.broadcast_to(c.SW.reshape((c.n,) + (1,) * (E.ndim - 2) + (3,)), E.shape)
    if H is None: f = nz(u2 - Z * (u2 * Z).sum(-1, keepdims=True)); H = np.stack([Z, f, np.cross(Z, f)], -1) @ RNh[s]
    return vat(c.RC.reshape((c.n,) + (1,) * (E.ndim - 2) + (3, 3)), Ru, RD[s]['upperarm']), vat(Rf, H, RD[s]['lowerarm']), np.arcsin(np.clip((u2 * Z).sum(-1), -1, 1))
def khuyu(c, s, W, dich, wy, mu):                            # chon goc xoay khuyu bang quy hoach dong
    sg = 1 if s == 'r' else -1; S = c.SH[s]; n = c.n; v = W - S; L = np.linalg.norm(v, axis=1); u = v / L[:, None]; Lc = np.minimum(L, (la + lb) * .995); W = S + u * Lc[:, None]; k_ = (la * la + Lc * Lc - lb * lb) / (2 * la * Lc); h = la * np.sqrt(np.maximum(0, 1 - np.clip(k_, -1, 1) ** 2)); x = nz(np.cross(u, [0, 0, 1.]) + 1e-6); y = np.cross(x, u)
    E = S[:, None] + (u * (la * k_)[:, None])[:, None] + h[:, None, None] * (x[:, None] * np.cos(an_)[None, :, None] + y[:, None] * np.sin(an_)[None, :, None]); e = E - dich[:, None]; C = (e[..., 0] ** 2 + e[..., 2] ** 2 + wy * e[..., 1] ** 2) * 5; r = E - S[:, None]; C += np.maximum(0, -.02 - (r * c.RI[:, None]).sum(-1) * sg) ** 2 * 60; C += np.maximum(0, -(r * c.FW[:, None]).sum(-1) - .18) ** 2 * 25; C += np.maximum(0, E[..., 2] - np.maximum(S[:, 2], W[:, 2])[:, None] - .06) ** 2 * (26 if s == 'r' else 12)
    if c.RC is not None:
        a_, f_, l_ = khop(c, s, S[:, None], E, W[:, None]); gn = c.ON[s][:, None]; C += 1.6 * np.maximum(0, abs(a_) - 1.5) ** 2 + 6 * gn * np.maximum(0, abs(f_) - 1.2) ** 2 + 1.0 * gn * np.maximum(0, abs(l_) - .6) ** 2
    I = np.repeat(np.arange(n), NT)
    for k in (0., .3, .6): C += np.maximum(0, 1.08 - ro(I, (E * (1 - k) + W[:, None] * k).reshape(-1, 3), c).reshape(n, NT)) ** 2 * 5
    q = rot(r, -c.yaw[:, None]); o = [];  a = C[0].copy(); bk = []
    for i in range(1, n): t = a[:, None] + ((q[i - 1][:, None] - q[i][None]) ** 2).sum(-1) * mu; bk.append(t.argmin(0)); a = t.min(0) + C[i]
    o = [int(a.argmin())]; [o.append(int(b[o[-1]])) for b in bk[::-1]]; return E[np.arange(n), np.array(o[::-1])]
F1 = {}; EL = {'l': np.zeros((T_n, 3)), 'r': np.zeros((T_n, 3))}; WR = {'l': np.zeros((T_n, 3)), 'r': np.zeros((T_n, 3))}; NT = 48; an_ = np.linspace(0, 2 * np.pi, NT, endpoint=False)
PRE = {}
for s in 'lr':                                               # khuyu muc tieu lay tai khung video, dua ve he quay theo nguoi
    TGk = rot(khuyu(cv, s, Ov + SP * SLv[s][:, None], SHv[s] + D2[s][0] * la, 0., .5) - SHv[s], -YAW); on3 = ONR[s][:, None]; TGk = TGk * on3 + ARMD[s][:, 0] * la * (1 - on3); PRE[s] = (SH[s] + rot(lay(TGk, 1.6, 1.0), yp), SH[s] + rot(AMt[s][:, 0], yp) * la + rot(AMt[s][:, 1], yp) * lb, np.array([sm(q) for q in ONt[s]])[:, None])
def giu(q, k):                                               # cang tay gan song song can: giu huong cu, khong lat
    q = nz(q); w = np.clip((k - .3) / .35, 0, 1); w = w * w * (3 - 2 * w); o = q.copy(); i0 = int(k.argmax())
    for r in (range(i0 + 1, len(q)), range(i0 - 1, -1, -1)):
        for i in r: j = i - 1 if r.step > 0 else i + 1; o[i] = nz(o[j] * (1.02 - w[i]) + q[i] * w[i])
    return o
NGOAI = 0; DAY = .15; KG, PG = 26, (-1, .6, .3); RC = (la + lb) * .985; EE = {}
for rep in range(9):                                         # tay va giao keo nhau toi khi ca hai tay deu nam dung can
    dO = np.zeros((T_n, 3)); mm = 0
    for s in 'lr':
        EK, fr_, on = PRE[s]; W = Or + SW * SLt[s][:, None]
        if rep == 0: F1[s] = nz(np.cross(np.cross(SW, W - SH[s]), SW) + FWv * .05); EE[s] = nz(W - SH[s])
        for lp in range(3 if rep == 0 else 2):
            W = np.array([list(Or[i] + SW[i] * SLt[s][i] - np.array(nam(i, s, V(EE[s][i])) @ GR[s])) for i in range(T_n)]); W = fr_ * (1 - on) + W * on; W = W * on + ct_than(W) * (1 - on); v = W - SH[s]; L = np.linalg.norm(v, axis=1); ex = v * np.maximum(0, 1 - RC / L)[:, None] * on; W = SH[s] + v * np.minimum(1, (la + lb) * .995 / L)[:, None]; El = khuyu(ct, s, W, EK, 1., 24 if s == 'r' else 14); El = rot(ga(rot(El - SH[s], -yp), dg(1.8, 1.2)), yp); EL[s] = np.array([list(ik(V(SH[s][i]), V(W[i]), la, lb, V(SH[s][i] + El[i] - (SH[s][i] + W[i]) / 2))) for i in range(T_n)]); WR[s] = W
            if rep >= 3 and lp == 0: PRE[s] = (EL[s] * .7 + EK * .3, fr_, on)   # giu khuyu on dinh cho vong lap hoi tu
            if rep == 8 and lp == 1: break
            e = nz(W - EL[s]); EE[s] = nz(rot(ga(rot(EE[s] * (.5 if rep else 0) + e, -yp), np.full(T_n, .8)), yp)); q = e - SW * (e * SW).sum(1, keepdims=True); k = np.linalg.norm(q, axis=1); q = giu(rot(q, -yp), k); q = rot(ga(q, dg(2.0, 1.3)), yp); F1[s] = nz(q + 1e-6)
        al = (ex * SW).sum(1); mm = max(mm, np.linalg.norm(ex, axis=1).max()); SLt[s] = np.clip(SLt[s] - ga(al * .6, np.full(T_n, 1.2)), -1.45, -.12); dO -= ex - SW * (al * .5)[:, None]
    print('CK keo tay', rep, 'vuot tam cm %.1f' % (mm * 100), 'lech huong cang tay do', [(s, round(float(np.degrees(np.arccos(np.clip((EE[s] * nz(WR[s] - EL[s])).sum(1), -1, 1)))[ONt[s] > .5].max()))) for s in 'lr'])
    if rep < 8: Or = Or + rot(ga(rot(dO, -yp), np.full(T_n, 1.1)), yp) * 1.05
# chot: giu nguyen goc xoay khuyu, ban tay chay theo cang tay cho toi khi hai ben khop nhau
def cuc(s): g = EL[s] - (SH[s] + WR[s]) / 2; ax = nz(WR[s] - SH[s]); return rot(nz(g - ax * (g * ax).sum(1, keepdims=True)), -yp)
POL = {s: cuc(s) for s in 'lr'}; ix = np.arange(T_n)
q = POL['r']; w = np.clip((20 - ix) / 8., 0, 1)[:, None]; q = q * (1 - w) + q[216] * w                                # dau vong lap giong cuoi vong lap
k0, k1, k2 = 20, KG, 32; pm = nz(np.array(PG)); 
for i in range(k0, k2 + 1): u = (i - k0) / (k1 - k0) if i <= k1 else (i - k1) / (k2 - k1); u = sm(u); q[i] = nz((q[k0] * (1 - u) + pm * u) if i <= k1 else (pm * (1 - u) + q[k2] * u))
q = nz(q) + np.array([-1., 0, 0]) * (NGOAI * np.exp(-((ix - 87) / 2.2) ** 2) + .6 * NGOAI * np.exp(-((ix - 129) / 2.) ** 2))[:, None]; POL['r'] = nz(ga(nz(q), np.full(T_n, 1.0))); POL['l'] = nz(ga(POL['l'], np.full(T_n, .8)))
Or = Or + FWv * (DAY * np.exp(-((ix - 87) / 2.6) ** 2) + .7 * DAY * np.exp(-((ix - 129) / 2.2) ** 2))[:, None]
for rep in range(14):
    dO = np.zeros((T_n, 3)); mm = 0
    for s in 'lr':
        fr_, on = PRE[s][1:]; pw = rot(POL[s], yp); EL[s] = np.array([list(ik(V(SH[s][i]), V(WR[s][i]), la, lb, V(pw[i]))) for i in ix]); e = nz(WR[s] - EL[s]); EE[s] = nz(rot(ga(rot(EE[s] * (.6 if rep < 11 else 0) + e, -yp), np.full(T_n, .5)), yp)); q = e - SW * (e * SW).sum(1, keepdims=True); k = np.linalg.norm(q, axis=1); F1[s] = nz(rot(ga(giu(rot(q, -yp), k), np.full(T_n, .7)), yp))
        W = np.array([list(Or[i] + SW[i] * SLt[s][i] - np.array(nam(i, s, V(EE[s][i])) @ GR[s])) for i in ix]); W = fr_ * (1 - on) + W * on; v = W - SH[s]; L = np.linalg.norm(v, axis=1); ex = v * np.maximum(0, 1 - RC / L)[:, None] * on; mm = max(mm, np.linalg.norm(ex, axis=1).max()); WR[s] = WR[s] * .3 + (SH[s] + v * np.minimum(1, (la + lb) * .995 / L)[:, None]) * .7 if rep < 13 else SH[s] + v * np.minimum(1, (la + lb) * .995 / L)[:, None]
        al = (ex * SW).sum(1); SLt[s] = np.clip(SLt[s] - ga(al * .6, np.full(T_n, 1.2)), -1.45, -.12); dO -= ex - SW * (al * .5)[:, None]
    if rep < 11: Or = Or + rot(ga(rot(dO, -yp), np.full(T_n, 1.1)), yp)
for s in 'lr': EL[s] = np.array([list(ik(V(SH[s][i]), V(WR[s][i]), la, lb, V(rot(POL[s], yp)[i]))) for i in ix])
IN = 177; d_ = RD['r']['lowerarm']
def tuong(i): b_ = np.cross(WR['r'] - SH['r'], EL['r'] - (SH['r'] + WR['r']) / 2)[i]; Rf_ = kh(nz(WR['r'] - EL['r'])[i], b_) @ kh(d_, np.cross(d_, [0, 1., 0])).T; return Mx((Rf_.T @ np.array(nam(i, 'r', V(EE['r'][i])))).tolist())      # huong ban tay so voi cang tay
RELN = tuong(IN); R21, R26 = tuong(21).to_quaternion(), tuong(26).to_quaternion(); R26 = R26 if R26.dot(R21) > 0 else -R26      # tay phai xoay san ve the nam; luc nhac giao tu sau lung thi xoay deu
print('CK chot vuot tam cm %.1f' % (mm * 100))
for s in 'lr':
    r = np.concatenate([EL[s] * (1 - k) + WR[s] * k for k in (0., .33, .66, 1.)]); q = ro(np.tile(np.arange(T_n), 4), r, ct); q = q.reshape(4, T_n).min(0); print('CK tay', s, 'an vao than: so khung', int((q < .72).sum()), 'sau nhat', round(float(q.min()), 2), [float(t) for t, x in zip(TG, q) if x < .72][:24])
bs = arm.pose.bones; arm.animation_data_clear(); lq = {}; GOC = []
for b in bs: b.rotation_mode = 'QUATERNION'; [b.constraints.remove(c) for c in list(b.constraints)]
with bpy.data.libraries.load(R + "models/giao/blender/Giao_285.blend") as (a, b): b.objects = ["SM_GiaoVong"]
rx = b.objects[0]; bpy.context.scene.collection.objects.link(rx); rx.parent = None; rx.hide_set(False); rx.hide_viewport = rx.hide_render = False; rx.rotation_mode = 'QUATERNION'
def aim(M, n, d): p = M[n]; r = p.to_3x3(); M[n] = Mx.Translation(p.translation) @ ((r @ V((0, 1, 0))).rotation_difference(V(d).normalized()).to_matrix() @ r).to_4x4()
def khg(d, h): y = V(d).normalized(); x = V(h) - y * V(h).dot(y); x.normalize(); return Mx((x, y, x.cross(y))).transposed()
def xoay(M, n, d, p): d0 = tl(n) - hd(n); M[n] = Mx.Translation(M[n].translation) @ (khg(d, p) @ khg(d0, d0.cross(V((0, 1, 0)))).transposed() @ REST[n].to_3x3()).to_4x4()
TP = Or + SW * .6; VT = np.gradient(TP - root * [1, 1, 0], axis=0) * 60; sp = np.linalg.norm(VT, axis=1); wv = np.clip((ga(sp, np.full(T_n, 1.5)) - 5) / 6, 0, 1); LAN = []; tr0 = None
for i in range(T_n):
    Z = SW[i]; a = np.cross([0, -1., 0], Z); a = a - Z * (a @ Z); a /= np.linalg.norm(a) + 1e-6; b = VT[i] - Z * (VT[i] @ Z); b /= np.linalg.norm(b) + 1e-6
    if tr0 is not None: a = a if a @ tr0 > 0 else -a; b = b if b @ tr0 > 0 else -b
    x = a * (1 - wv[i]) + b * wv[i] + (tr0 * .6 if tr0 is not None else 0); x = x - Z * (x @ Z); x /= np.linalg.norm(x); tr0 = x; LAN.append(x)
LAN = nz(ga(np.array(LAN), np.full(T_n, 1.2)))
def fr3(Z, x): x = (x - Z * x.dot(Z)).normalized(); return Mx((x, Z.cross(x), Z)).transposed().to_quaternion()
so = dict(tay=[], van=[], chan=[], tip=[], duoi=[]); VEL = V(); last = None; qg = None; acts = []; VET = []; TWP = {}; VC = {'l': [], 'r': []}
arm.animation_data_create(); act = bpy.data.actions.new("Combo_giao"); arm.animation_data.action = act; [setattr(m, 'show_viewport', False) for m in sk.modifiers]
for i, t in enumerate(TG):
    M = MT[i]; pz = V(root[i]); o, Rp = CN[i]; Yw = Rz(yc[i]); Fw = Yw @ V((0, -1, 0)); Z = V(SW[i]); O = V(Or[i]); on = {s: ONt[s][i] for s in 'lr'}; W = {s: V(WR[s][i]) for s in 'lr'}; ELb = {s: V(EL[s][i]) for s in 'lr'}; HH = {s: nam(i, s, V(EE[s][i])) for s in 'lr'}; W2_ = {s: (O + Z * SLt[s][i] - HH[s] @ GR[s]).lerp(W[s], 1 - sm(on[s])) for s in 'lr'}; LECH = {s: (W2_[s] - W[s]).length for s in 'lr'}; bn = {s: (W[s] - V(SH[s][i])).cross(ELb[s] - (V(SH[s][i]) + W[s]) / 2) for s in 'lr'}; so['tip'].append(min((O + Z * ZT).z, (O + Z * ZB).z))
    KNe, ANk, bg = {}, {}, {}
    for s in 'lr':
        hp = pz + o[s][0]; an = V(FP[s][i]); v = an - hp; an = hp + v.normalized() * min(v.length, (l1 + l2) * .995); pole = (pz + o[s][1]) - (hp + an) / 2 + Rp @ V((-.05 if s == 'r' else .05, -1, 0)) * (.10 - DAT[i] * .8); KNe[s] = ik(hp, an, l1, l2, pole); ANk[s] = an; bg[s] = -(an - hp).cross(KNe[s] - (hp + an) / 2)
    c = M['chest'].translation.copy(); VEL = VEL * .75 + ((c - last) * 60 if last else V()) * .25; last = c
    for n in ORD:
        if n in M and not n.startswith('upperarm'): continue
        if n not in M: fk(M, n)
        s = n[-1]; h = n.split('_')[0]
        if n in ('upperarm_l', 'upperarm_r'): xoay(M, n, ELb[s] - M[n].translation, bn[s])
        elif n in ('lowerarm_l', 'lowerarm_r'): xoay(M, n, W[s] - M[n].translation, bn[s])
        elif n in ('hand_l', 'hand_r'):
            q1 = (HH[s] @ REST[n].to_3x3()).to_quaternion(); q2 = M[n].to_quaternion(); q1 = q1 if q1.dot(q2) > 0 else -q1; so['van'].append((t, s, on[s], math.degrees((HH[s] @ (tl(n) - hd(n))).angle(W[s] - ELb[s])))); q_ = q2.slerp(q1, sm(on[s]))
            if s == 'r' and 160 < i < IN: q3 = ((M['lowerarm_r'].to_3x3() @ REST['lowerarm_r'].to_3x3().inverted()) @ RELN @ REST[n].to_3x3()).to_quaternion(); q3 = q3 if q3.dot(q2) > 0 else -q3; q_ = q2.slerp(q3, sm((i - 160) / 13))
            if s == 'r' and 21 < i < 26: q_ = ((M['lowerarm_r'].to_3x3() @ REST['lowerarm_r'].to_3x3().inverted()) @ R21.slerp(R26, (i - 21) / 5).to_matrix() @ REST[n].to_3x3()).to_quaternion()
            M[n] = Mx.Translation(M[n].translation) @ q_.to_matrix().to_4x4()
            if on[s] > .95: g = M[n].translation + (M[n].to_3x3() @ REST[n].to_3x3().inverted()) @ GR[s] - O; so['tay'].append((t, s, (g - Z * g.dot(Z)).length))
        elif h in ('index', 'middle', 'ring', 'pinky'):
            fd = (tl('hand_' + s) - hd('hand_' + s)).normalized(); pn = GR[s] - fd * GR[s].dot(fd); ax = fd.cross(pn).normalized(); c_ = {'01': 48, '02': 57, '03': 36}[n.split('_')[1]] * (.35 + .65 * on[s]); p = M[n]; axw = (M['hand_' + s].to_3x3() @ REST['hand_' + s].to_3x3().inverted()) @ ax; M[n] = Mx.Translation(p.translation) @ (Mx.Rotation(rad(c_), 3, axw) @ p.to_3x3()).to_4x4()
        elif h == 'thumb':
            H3 = M['hand_' + s].to_3x3() @ REST['hand_' + s].to_3x3().inverted(); d = M[n].to_3x3() @ V((0, 1, 0)); g = M['hand_' + s].translation + H3 @ GR[s]; c = g + Z * ((M[n].translation - g).dot(Z) + .012); r = c - M[n].translation; r = (r - Z * r.dot(Z)); kk = {'01': .15, '02': .5, '03': .75}.get(n.split('_')[1], 0) * on[s]; aim(M, n, d * (1 - kk) + (r.normalized() * .8 + Z * .45 * (1 if d.dot(Z) > 0 else -1)) * kk)
        elif n in ('thigh_l', 'thigh_r'): xoay(M, n, KNe[s] - M[n].translation, bg[s])
        elif n in ('calf_l', 'calf_r'): xoay(M, n, ANk[s] - M[n].translation, bg[s])
        elif n in ('foot_l', 'foot_r'):
            li = ANk[s].z - GD; kd = KNe[s] - (V(M['thigh_' + s].translation) + ANk[s]) / 2; ay = math.degrees(math.atan2(kd.x, -kd.y)); lg = (FY[s][i] - ay + 180) % 360 - 180; lg += (max(-28, min(28, lg)) - lg) * sm((kd.xy.length - .03) / .11); q1 = (Rz(ay + lg) @ Mx.Rotation(rad(min(50, max(0, li) * 200)), 3, 'X') @ REST[n].to_3x3()).to_quaternion(); q2 = M[n].to_quaternion(); q1 = q1 if q1.dot(q2) > 0 else -q1; M[n] = Mx.Translation(M[n].translation) @ q1.slerp(q2, sm((li - .10) / .25)).to_matrix().to_4x4()
        elif n.startswith('skirt_'):
            _, w, k_ = n.split('_'); k_ = int(k_); L = {'l': 'l', 'fl': 'l', 'bl': 'l', 'r': 'r', 'fr': 'r', 'br': 'r', 'b': None}[w]; sd = [L] if L else ['l', 'r']; d = V()
            dx = {x: ((KNe[x] - M['pelvis'].translation - o[x][0]) if k_ <= 1 else (ANk[x] - KNe[x])).normalized() for x in 'lr'}; Fh = Rz(yh[i]) @ V((0, -1, 0)); ls = {x: (ANk[x] - pz).dot(Fh) for x in 'lr'}; wl = sm((ls['r'] - ls['l']) / .3 + .5)     # ta vay sau di theo ong chan nao o phia sau
            for x in sd: d += dx[x] / len(sd)
            if w == 'b': d = dx['l'] * wl + dx['r'] * (1 - wl)
            sau_ = min(1., max(0., -min(ls.values()) - .05) / .2)
            rst = Yw @ (REST[n].to_3x3() @ V((0, 1, 0))); k = {'fl': .85, 'fr': .85, 'l': .6, 'r': .6}.get(w, .45); k = max(k, .92 * sau_) if w == 'b' or (w == 'bl' and wl > .5) or (w == 'br' and wl <= .5) else k; dd = d * k + V((0, 0, -1)) * (1 - k) + V((rst.x, rst.y, 0)) * .6 + V((0, 0, min(.35, max(0, -VEL.z) * .05))); vz = M[n].translation.z; ln = (tl(n) - hd(n)).length; dd.normalize()
            if vz + dd.z * ln < .015: dd.z = max(-1, (.015 - vz) / ln); xy = V((dd.x, dd.y, 0)); xy = xy.normalized() if xy.length > .01 else V((rst.x, rst.y, 0)).normalized(); h_ = math.sqrt(max(0, 1 - dd.z ** 2)); dd = V((xy.x * h_, xy.y * h_, dd.z))
            aim(M, n, dd)
        elif n.startswith('cape_') or n.startswith('chain_back'):
            k_ = int(n[-2:]); base = M[n].to_3x3() @ V((0, 1, 0)); lag = VEL * -.12; lag = lag if lag.length < .7 else lag.normalized() * .7; aim(M, n, base * .25 + V((0, 0, -1)) + lag * (.5 + .2 * k_) - Fw * .18)
    for s in 'lr':
        n, p = 'lowerarm_twist_01_' + s, 'lowerarm_' + s; loc = (M[p].inverted() @ M['hand_' + s]).to_quaternion().to_matrix() @ (REST[p].inverted() @ REST['hand_' + s]).to_quaternion().to_matrix().inverted(); q = loc.to_quaternion(); tw = 2 * math.atan2(q.y, q.w); tw = (tw + math.pi) % (2 * math.pi) - math.pi; tw += 2 * math.pi * round((TWP.get(s, tw) - tw) / (2 * math.pi)); TWP[s] = tw; VC[s].append(math.degrees(tw)); M[n] = M[p] @ Mx.Rotation(tw * .6, 4, 'Y') @ rel[n]
    fn = int(round((t - T0) * 2))
    for n in ORD:
        bm = rel[n].inverted() @ (M[B[n].parent.name].inverted() @ M[n]) if B[n].parent else rel[n].inverted() @ M[n]; q = bm.to_quaternion()
        if n in lq and q.dot(lq[n]) < 0: q.negate()
        lq[n] = q; bs[n].rotation_quaternion = q; bs[n].keyframe_insert('rotation_quaternion', frame=fn)
        if n == 'pelvis': bs[n].location = bm.translation; bs[n].keyframe_insert('location', frame=fn)
    q = fr3(Z, V(LAN[i])); qg = q if qg is None or q.dot(qg) > 0 else -q; q = qg; rx.location = O; rx.rotation_quaternion = q; rx.keyframe_insert('location', frame=fn); rx.keyframe_insert('rotation_quaternion', frame=fn); VET.append([*(O + Z * ZT), *(O + Z * .45)])
    for s in 'lr': so['chan'].append((t, s, bool(TRU[s][i]), *ANk[s])); 
[setattr(m, 'show_viewport', True) for m in sk.modifiers]
with bpy.data.libraries.load(KN_ + "Knight_Full.blend") as (a, b): b.objects = ["Toc"]
h = b.objects[0]; h.parent = None; h.modifiers.clear(); h.matrix_world = Mx.Identity(4); h.name = "Toc_xem"; bpy.context.scene.collection.objects.link(h); h.data.transform(Mx.Scale(.01, 4)); h.data.update(); md = h.modifiers.new("a", 'ARMATURE'); md.object = arm; h.hide_render = h.hide_viewport = False
bi = [i for i, m in enumerate(sk.data.materials) if m.name == 'Body']; bm_ = bmesh.new(); bm_.from_mesh(sk.data); bmesh.ops.delete(bm_, geom=[f for f in bm_.faces if f.material_index in bi and .55 < f.calc_center_median().z < 1.07 and f.calc_center_median().y > .02], context='FACES'); bm_.to_mesh(sk.data); bm_.free()
sc = bpy.context.scene; sc.frame_start, sc.frame_end = 0, len(TG) - 1; sc.render.fps = 60
for n, t in (('Don 1', 0), ('Trung 1', 15), ('Don 2', 23), ('Trung 2', 34), ('Don 3', 39), ('Trung 3', 55)): sc.timeline_markers.new(n, frame=int((t - T0) * 2))
np.save(R + 'anims/giao/tmp/ghep/vet.npy', np.array(VET)); np.save(R + 'anims/giao/tmp/ghep/root.npy', root)
bpy.ops.wm.save_as_mainfile(filepath=R + "anims/giao/tmp/ghep/Combo_giao3.blend", copy=True)
ty = np.array([x[2] for x in so['tay']]); print('CK tay roi can > 3cm', [(float(a), b, round(c * 100, 1)) for a, b, c in so['tay'] if c > .03][:40]); print("CK tay cach can cm: tb %.2f max %.2f" % (ty.mean() * 100, ty.max() * 100), "| mui/chuoi thap nhat cm %.1f" % (min(so['tip']) * 100))
for s in 'lr':
    c = [x for x in so['chan'] if x[1] == s]; v = [math.dist(a[3:5], b[3:5]) * 100 for a, b in zip(c, c[1:]) if a[2] and b[2]]; print("CK chan", s, "truot tb/max cm moi khung60 %.2f %.2f" % (np.mean(v), max(v)), "thap nhat", round(min(x[5] for x in c), 3)); w = [(x[0], x[3]) for x in so['van'] if x[1] == s and x[2] > .6]; print("CK van co tay", s, ' '.join(f"{int(a)}:{int(b)}" for a, b in w if a == int(a) and int(a) % 4 == 0))
az = np.unwrap(np.arctan2(SW[:, 1], SW[:, 0])); print("CK goc giao", ' '.join(f"{int(t)}:{int(math.degrees(a))}" for t, a in zip(TG, az) if t == int(t) and any(abs(t - c) < 5 for c in CH))); print("CK root", root.min(0).round(2), root.max(0).round(2), "giay", round(time.time() - clk, 1))

J3 = lambda A: np.linalg.norm(np.diff(A, 3, axis=0), axis=1).mean() * 1000
print('CK do giat (cang nho cang muot) mui giao %.2f hong %.2f' % (J3(np.array(VET)[:, :3]), J3(root)), 'hong z', [(int(t), round(float(root[i, 2]), 2)) for i, t in enumerate(TG) if t in (0, 8, 15, 34, 40, 57, 65, 75)])

for s in 'lr':
    H = np.array([np.array(nam(i, s, V(EE[s][i]))) for i in range(T_n)]); a_, f_, l_ = (np.degrees(x) for x in khop(ct, s, SH[s], EL[s], WR[s], H)); g = ONt[s] > .9
    def dai(b): j = np.where(b)[0]; o = []; [o.append([k, k]) if not o or k > o[-1][1] + 1 else o[-1].__setitem__(1, k) for k in j]; return ' '.join(f'{a}-{b}' for a, b in o)
    print('CK khop', s, 'vat cang tay max %.0f, qua 95:' % abs(f_[g]).max(), dai(g & (abs(f_) > 95)), '| vat bap tay max %.0f, qua 110:' % abs(a_).max(), dai(abs(a_) > 110), '| lech canh max %.0f, qua 40:' % abs(l_[g]).max(), dai(g & (abs(l_) > 40)), '| nhay cang tay/khung', dai(np.r_[False, abs((np.diff(f_) + 180) % 360 - 180) > 25]))

for s in 'lr':
    h = {round((x[0] - T0) * 2): x[3] for x in so['van'] if x[1] == s and x[2] > .9}; print('CK gap co tay that', s, 'max %.0f, tb %.0f, qua 55:' % (max(h.values()), np.mean(list(h.values()))), {k: round(v) for k, v in h.items() if v > 55})
    fd = np.array((tl('hand_' + s) - hd('hand_' + s)).normalized()); q = np.array([np.degrees(np.arccos(np.clip(nz(rot((EL[s] - SH[s])[[0]], -yp[[0]])) @ nz(rot((EL[s] - SH[s])[[216]], -yp[[216]])).T, -1, 1)))]).ravel(); print('CK noi vong lap', s, 'bap tay lech do', q.round())

import numpy as _n
for s in 'lr':
    a = []
    for f in range(217): sc.frame_set(f); a.append((arm.pose.bones['lowerarm_' + s].matrix.inverted() @ arm.pose.bones['hand_' + s].matrix).to_quaternion())
    j = {f + 1: round(math.degrees(a[f].rotation_difference(a[f + 1]).angle)) for f in range(216)}; print('CK co tay nhay do/khung', s, {f: (v if v < 181 else 360 - v) for f, v in j.items() if 40 < v < 320})
