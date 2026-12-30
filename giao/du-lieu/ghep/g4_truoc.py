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
D = json.load(open(R + 'anims/giao/tmp/vid/d.json', encoding='utf-8')); ii = [i for i, f in enumerate(D['f']) if f <= 133]; F = np.array([D['f'][i] for i in ii], float); K2 = np.array(D['k'], float)[ii]; YAW = -np.array(D['yaw'], float)[ii]; N = len(F)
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
LEGD = {}
for s, h, k, a in (('r', 12, 14, 16), ('l', 11, 13, 15)):
    d1, z1 = do(h, k, 151); d2, z2 = do(k, a, 139); X = []; C = []; side = right if s == 'r' else -right
    for s1 in (1, -1):
        for s2 in (1, -1):
            u, v = d1.copy(), d2.copy(); u[:, 1], v[:, 1] = z1 * s1, z2 * s2; kn = u * l1; an = kn + v * l2; bend = ((kn - an / 2) * fwd).sum(1); lat = (an * side).sum(1); back = (u * fwd).sum(1)
            C.append(12 * np.maximum(0, .02 - bend) + 3 * np.maximum(0, -.12 - lat) + 2 * np.maximum(0, lat - .55) + 1.5 * np.maximum(0, -.45 - back) + .6 * np.maximum(0, -(kn * side).sum(1) - .05)); X.append(np.stack([rot(u, -YAW), rot(v, -YAW)], 1))
    C, X = np.array(C).T, np.array(X).transpose(1, 0, 2, 3); o = viterbi(C, X, .5); LEGD[s] = X[np.arange(N), o]
# ---------- nhip da duyet
KT = np.array([(-10, 20), (0, 22), (23, 45), (39, 61), (42, 61.7), (46, 66), (51, 70.5), (54, 75), (55, 77), (59, 77.12), (62, 80), (68, 97), (87, 122), (98, 132)], float); T0, T1 = -10., 98.; TG = np.arange(T0, T1 + .01, .5); FT = np.interp(TG, KT[:, 0], KT[:, 1])
_e = (TG[:, None] - TG[None]) / .9; _w = np.exp(-.5 * _e * _e); _f = (_w / _w.sum(1, keepdims=True)) @ FT; _k = np.clip(np.abs(TG - 57) - 2.5, 0, 1); FT = np.maximum.accumulate(_f * _k + FT * (1 - _k))
CH = (15, 34, 55); dg = lambda n, tr: tr + (n - tr) * np.clip((np.min([np.abs(TG - c) for c in CH], axis=0) - 2) / 4, 0, 1)
def ga(A, s): E = (TG[:, None] - TG[None]) / s[:, None]; w = np.exp(-.5 * E * E); return (w / w.sum(1, keepdims=True)) @ A
def lay(A, n=1.5, tr=.8): A = np.asarray(A, float); q = A.reshape(len(A), -1); q = np.stack([np.interp(FT, F, q[:, c]) for c in range(q.shape[1])], 1); return ga(q, dg(n, tr)).reshape((len(TG),) + A.shape[1:])
nz = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
yp = lay(YAW, 1.1, .8); yc = yp - np.clip(np.gradient(yp) * 1.4, -20, 20); yc = ga(yc, dg(1.6, 1.0))
TL = nz(lay(rot(T_, -YAW), 1.8, 1.0)); LG = {s: nz(lay(LEGD[s], 1.6, .9)) for s in 'lr'}
H = 1.09 * 1.95
def cao(t):
    if t <= 42 or t >= 54: return 0.
    if t < 48.5: return H * (1 - (1 - (t - 42) / 6.5) ** 2)
    if t < 50: return H
    return H * (1 - ((t - 50) / 4) ** 2.2)
# ---------- than
CAO = .35; DOC = {'pelvis': .6, 'spine_01': 1.05, 'spine_02': 1.35, 'chest': 1.55, 'neck': 1.0, 'head': .45}
def nga(sp, k, yw): x, a = V((0, 0, 1)).rotation_difference(sp).to_axis_angle(); return Mx.Rotation(min(a * k, 1.9), 3, x) @ Rz(yw)
tow = lambda v, a: Rz(a) @ V(v)
def chan(i):
    Rp = nga(tow(TL[i], yp[i]), DOC['pelvis'], yp[i]); o = {}
    for s in 'lr': h = Rp @ (hd('thigh_' + s) - hd('pelvis')); kn = h + tow(LG[s][i][0], yp[i]) * l1; o[s] = (h, kn, kn + tow(LG[s][i][1], yp[i]) * l2)
    return o, Rp
CN = [chan(i) for i in range(len(TG))]; pos = V((0, 0)); root = []; pin = {}; FP = {'l': [], 'r': []}; FY = {'l': [], 'r': []}; TRU = {'l': [], 'r': []}
for i, t in enumerate(TG):
    o, _ = CN[i]; h = cao(t); low = min(min(o[s][2].z - GD, o[s][1].z - .08) for s in 'lr'); air = h > .01
    if i and not air:
        w = {s: math.exp(-((o[s][2].z - GD - low) / .05) ** 2) + 1e-6 for s in 'lr'}; dv = sum(((o[s][2] - CN[i - 1][0][s][2]).xy * w[s] for s in 'lr'), V((0, 0))) / sum(w.values()); pos = (pos - dv) * .985
    root.append([pos.x, pos.y, -low + h])
root = np.array(root); hg = np.array([D['hong'][i] for i in ii]); ok = (F < 62) | (F > 75); hg = lay(np.interp(F, F[ok], hg[ok])[:, None], 1.2, .6)[:, 0]; HZ = GD + hg * (l1 + l2 + .03); CZ = np.array([cao(t) for t in TG]); v1 = root[:, 2] - CZ; nen = np.minimum(v1, np.maximum(.60, HZ * CAO + v1 * (1 - CAO))); print('CK hong truoc/sau tai t=40,55,65', [(round(float(root[i, 2] - CZ[i]), 2), round(float(nen[i]), 2)) for i in (100, 130, 150)]); mat = np.array([0 if 42.5 < t < 53.5 else 1. for t in TG]); mat = ga(mat, np.full(len(TG), .8)); DAT = (nen - (root[:, 2] - CZ)) * mat; root[:, 2] += DAT; q = root.copy(); q[:, :2] = ga(root[:, :2], np.full(len(TG), 2.2)); z_ = ga(root[:, 2] - np.array([cao(t) for t in TG]), dg(1., .5)); root = np.c_[q[:, :2], z_ + np.array([cao(t) for t in TG])]
for i, t in enumerate(TG):
    o, _ = CN[i]; h = cao(t)
    for s in 'lr':
        p = V(root[i]) + o[s][2]; p.z = max(GD, p.z - DAT[i]); yf = yp[i] + (14 if s == 'l' else -14); gan = h < .01 and p.z - GD < .07
        if gan:
            if s not in pin: pin[s] = [p.xy.copy(), yf]
            e = p.xy - pin[s][0]; pin[s][0] = pin[s][0] + e * (0 if e.length < .20 else .35 * (e.length - .20) / e.length + .05); ey = yf - pin[s][1]; pin[s][1] += 0 if abs(ey) < 38 else (abs(ey) - 38) * math.copysign(.6, ey); p = V((*pin[s][0], GD + (p.z - GD) * .5)); yf = pin[s][1]
        else: pin.pop(s, None)
        FP[s].append(list(p)); FY[s].append(yf); TRU[s].append(gan)
for s in 'lr': FP[s] = ga(np.array(FP[s]), np.full(len(TG), 1.0)); FY[s] = ga(np.array(FY[s]), np.full(len(TG), 1.0))
# ---------- giao: huong, ben than (goc trong he than: 0 truoc, 90 phai, 180 lung, -90 trai), diem nam (0 chuoi .. 1 mui) doc bang mat tung khung
SP = np.zeros((N, 3)); G = [D['g'][i] for i in ii]; sau = [D['sau'][i] or 0 for i in ii]
for i, g in enumerate(G): v = np.array([(g[2] - g[0]) / 915, sau[i], -(g[3] - g[1]) / 915]) if g else np.array([-.05, 1, .12]); SP[i] = v / np.linalg.norm(v)
for f, y in ((18, -.35), (20, -.35), (23, -.40), (121, -.45), (122, -.35), (124, -.35), (125, -.35), (127, -.35), (128, -.35), (130, -.35), (131, -.35), (133, -.35)):      # the thu: giao vat sau lung, mui hoi ra truoc
    i = int(np.argmin(abs(F - f))); v = SP[i].copy(); v[1] = y; SP[i] = v / np.linalg.norm(v)
kf = lambda d: np.interp(F, [a for a, _ in d], [b for _, b in d])
BEN = kf([(23, 180), (24, 90), (25, 130), (27, 150), (28, 90), (30, 10), (32, 0), (58, 0), (59, 50), (60, 80), (62, 85), (63, 75), (65, 35), (66, 0), (78, 0), (80, -60), (98, -90), (101, -110), (102, -85), (104, -35), (107, 0), (114, 0), (116, 20), (118, 100), (119, 150), (121, 180)])
ONR = {'r': kf([(78, 1), (80, 0), (105, 0), (107, 1)]), 'l': kf([(28, 0), (30, 1), (112, 1), (114, 0)])}; GRP = {}
GRP['r'] = kf([(18, .41), (24, .41), (27, .47), (34, .47), (38, .45), (44, .43), (47, .46), (55, .48), (58, .45), (62, .42), (66, .36), (72, .38), (76, .46), (78, .46), (100, .50), (107, .50), (109, .43), (112, .44), (116, .40), (133, .41)])
GRP['l'] = kf([(18, .20), (30, .19), (34, .19), (38, .14), (41, .20), (46, .27), (53, .25), (56, .15), (65, .13), (77, .15), (78, .17), (81, .43), (99, .43), (101, .41), (105, .37), (108, .35), (109, .28), (133, .27)])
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
    yw = yp[i]; sp = tow(TL[i], yw); M = {}; mixy = {'pelvis': 0, 'spine_01': .35, 'spine_02': .7}; TGm = {n: nga(sp, k, yw + (yc[i] - yw) * mixy.get(n, 1)) for n, k in DOC.items()}; TGm['root'] = Mx.Identity(3)
    for n in ('root', 'pelvis', 'spine_01', 'spine_02', 'chest', 'neck', 'head', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r'): fk(M, n, TGm, V(root[i]))
    return M
T_n = len(TG); MT = [than(i) for i in range(T_n)]; ZB, ZT = -1.8485, 1.0016; A3 = lambda n: np.array([list(M[n].translation) for M in MT])
for i in range(T_n):                                         # xuong don nang theo tay
    M = MT[i]
    for s in 'lr':
        S = M['upperarm_' + s].translation; dz = (W2[s][0][i][2] * la + W2[s][1][i][2] * lb); up = max(0, min(1, (dz + .05) / .5)); q = Rz(yc[i]) @ Mx.Rotation(rad((26 if s == 'r' else -26) * up), 3, 'Y') @ Rz(-yc[i]); c = M['clavicle_' + s]; M['clavicle_' + s] = Mx.Translation(c.translation) @ (q @ c.to_3x3()).to_4x4(); fk(M, 'upperarm_' + s)
SH = {s: A3('upperarm_' + s) for s in 'lr'}; PE, NE, HE = A3('pelvis'), A3('neck'), A3('head') + [0, 0, .09]; yr = np.radians(yc); FWv = np.stack([np.sin(yr), -np.cos(yr), 0 * yr], 1); RIv = np.stack([-np.cos(yr), -np.sin(yr), 0 * yr], 1)
br = np.radians(BN); SDv = FWv * np.cos(br)[:, None] + RIv * np.sin(br)[:, None]; HP = {s: np.array([list(V(root[i]) + CN[i][0][s][0]) for i in range(T_n)]) for s in 'lr'}
trg = lambda g: np.clip(ZB + g * (ZT - ZB), -1.42, -.14); sR, sL = trg(GRt['r']), trg(GRt['l']); k_ = np.minimum(ONt['r'], ONt['l']); df = sR - sL; tm = np.where(df >= 0, 1, -1) * np.maximum(abs(df), .28); mi = (sR + sL) / 2; sR, sL = sR * (1 - k_) + (mi + tm / 2) * k_, sL * (1 - k_) + (mi - tm / 2) * k_; SLt = {'r': ga(sR, np.full(T_n, 1.5)), 'l': ga(sL, np.full(T_n, 1.5))}
WF = {s: SH[s] + W2[s][0] * la + W2[s][1] * (lb + .06) for s in 'lr'}
TS = np.linspace(ZB, ZT, 36); ax = NE - PE; aL = np.linalg.norm(ax, axis=1); ax = ax / aL[:, None]
def gia(O, chi=False):                                       # gia cua vi tri giao O[T,3], tinh rieng tung khung
    c = np.zeros(T_n); rc = (la + lb) * .95 + .05
    for s in 'lr':
        w = ONt[s]; p = O + SW * SLt[s][:, None]; e = p - WF[s]; c += w * (e[:, 0] ** 2 + e[:, 2] ** 2) * 6; v = p - SH[s]; L = np.linalg.norm(v, axis=1); c += w * (np.maximum(0, L - rc) ** 2 * 120 + np.maximum(0, .24 - L) ** 2 * 60)
        la_ = (v * RIv).sum(1) * (1 if s == 'r' else -1); c += w * np.maximum(0, -(la_ + .34)) ** 2 * 25; c += w * np.maximum(0, -.32 - (v * FWv).sum(1)) ** 2 * 25          # khong vat cheo qua nguoi hay be ra sau qua muc
    X = O[:, None] + SW[:, None] * TS[None, :, None]; r = X - PE[:, None]; h = (r * ax[:, None]).sum(-1); tr_ = np.exp(-(np.maximum(0, np.maximum(-.12 - h, h - aL[:, None] - .02)) / .06) ** 2); d = r - ax[:, None] * np.clip(h, -.12, aL[:, None])[..., None]
    a, b = (d * RIv[:, None]).sum(-1), (d * FWv[:, None]).sum(-1); ql = np.sqrt((a / .21) ** 2 + (b / np.where(b < 0, .25, .19)) ** 2); pen = np.maximum(0, 1.0 - ql) * tr_; sd = (d * SDv[:, None]).sum(-1); near = np.exp(-(np.linalg.norm(d, axis=-1) / .42) ** 2) * tr_; j = near.argmax(1); I = np.arange(T_n); rq = .20 + .05 * np.clip(-np.cos(br), 0, 1)
    c += (pen ** 2).max(1) * 6 + near[I, j] * np.maximum(0, rq - sd[I, j]) ** 2 * 70
    hd_ = np.linalg.norm(X - HE[:, None], axis=-1).min(1); c += np.maximum(0, .19 - hd_) ** 2 * 60; c += np.maximum(0, .05 - X[:, (0, -1), 2].min(1)) ** 2 * 60
    for s in 'lr':
        for u in (.35, .8): q = HP[s] * (1 - u) + KNv[s] * u; c += np.maximum(0, .14 - np.linalg.norm(X - q[:, None], axis=-1).min(1)) ** 2 * 40
    return (c, pen.max(1), hd_) if chi else c
KNv = {}
for s in 'lr':
    q = []
    for i in range(T_n):
        o, Rp = CN[i]; hp = V(root[i]) + o[s][0]; an = V(FP[s][i]); v = an - hp; an = hp + v.normalized() * min(v.length, (l1 + l2) * .995); q.append(list(ik(hp, an, l1, l2, (V(root[i]) + o[s][1]) - (hp + an) / 2 + Rp @ V((0, -1, 0)) * (.08 - DAT[i] * .8))))
    KNv[s] = np.array(q)
def lapl(O): d = np.zeros_like(O); d[1:-1] = O[1:-1] * 2 - O[:-2] - O[2:]; e = np.zeros_like(O); e[1:-1] += 2 * d[1:-1]; e[:-2] -= d[1:-1]; e[2:] -= d[1:-1]; return 2 * e
wt = np.stack([ONt['r'], ONt['l']], 1) + 1e-3; best = None
for kb in (0, 1, 2):                                         # nhieu diem xuat phat chieu sau, chon theo tung khung roi giai chung
    O0 = (sum((WF[s] - SW * SLt[s][:, None]) * wt[:, [j]] for j, s in enumerate('rl'))) / wt.sum(1, keepdims=True) + SDv * (.18, .32, .46)[kb]; m = np.zeros_like(O0); v_ = np.zeros_like(O0)
    for it in range(260):
        g = np.stack([(gia(O0 + np.eye(3)[c] * .004) - gia(O0 - np.eye(3)[c] * .004)) / .008 for c in range(3)], 1); rel_ = O0 - root; g += lapl(rel_) * 14; m = .9 * m + .1 * g; v_ = .99 * v_ + .01 * g * g; lr = .02 * (1 - it / 300); O0 = O0 - lr * m / (1 - .9 ** (it + 1)) / (np.sqrt(v_ / (1 - .99 ** (it + 1))) + 1e-6)
    J = gia(O0).sum() + (lapl(O0 - root) * (O0 - root)).sum() * 7; print('CK giai', kb, round(float(J), 2))
    if best is None or J < best[0]: best = (J, O0)
Or = best[1]
for s in 'lr':                                               # qua tam voi thi cho tay truot doc can
    q = Or - SH[s]; t0 = -(q * SW).sum(1); dm = np.linalg.norm(q + SW * t0[:, None], axis=1); hf = np.sqrt(np.maximum(0, ((la + lb) * .95 + .03) ** 2 - dm ** 2)); SLt[s] = ga(SLt[s] + (np.clip(SLt[s], t0 - hf, t0 + hf) - SLt[s]) * (ONt[s] > .3), np.full(T_n, 1.3))
Or = ga(best[1] - root, dg(.9, .6)) + root; c_, p_, h_ = gia(Or, True); print('CK giao cham than (0 = khong): max %.2f, so khung %d; gan dau nhat cm %.0f' % (p_.max(), (p_ > .12).sum(), h_.min() * 100), 'tai t', [float(t) for t, p in zip(TG, p_) if p > .12][:30])
# ---------- khuyu tay: chon goc xoay khong cham than, muot theo thoi gian
def nam(i, s, e):                                            # huong ban tay: nam cheo toi 40 do khi can xuoi theo cang tay
    Z = V(SW[i]); fd = (tl('hand_' + s) - hd('hand_' + s)).normalized(); a0 = V((0, -1, 0)); f0 = (fd - a0 * fd.dot(a0)).normalized(); f1 = V(F1[s][i]); f1 = (f1 - Z * f1.dot(Z)).normalized(); Rn = Mx((a0, f0, a0.cross(f0))); H_ = Mx((Z, f1, Z.cross(f1))).transposed() @ Rn
    lech = math.asin(max(-1, min(1, e.dot(Z)))); al = math.copysign(min(abs(lech), rad(42)), lech); return Mx.Rotation(al, 3, f1.cross(Z)) @ H_
F1 = {}; EL = {'l': np.zeros((T_n, 3)), 'r': np.zeros((T_n, 3))}; WR = {'l': np.zeros((T_n, 3)), 'r': np.zeros((T_n, 3))}; NT = 48; an_ = np.linspace(0, 2 * np.pi, NT, endpoint=False)
for s in 'lr':
    sg_ = 1 if s == 'r' else -1; W = Or + SW * SLt[s][:, None]; e = nz(W - SH[s]); w3 = np.maximum(np.abs(np.linalg.norm(W2[s][0], axis=1)), .01)
    F1[s] = nz(e - SW * (e * SW).sum(1, keepdims=True) + FWv * .05)
    for lp in range(4):
        for i in range(T_n):
            H_ = nam(i, s, V(e[i])); g = np.array(H_ @ GR[s]); fr_ = SH[s][i] + W2[s][0][i] * la + W2[s][1][i] * lb
            if lp == 0:
                q = max(0, 1 - np.linalg.norm(W2[s][0][i])) ** .5; fr_ = fr_ + FWv[i] * .16
            on = sm(ONt[s][i]); WR[s][i] = fr_ * (1 - on) + (Or[i] + SW[i] * SLt[s][i] - g) * on
        W = WR[s]; v = W - SH[s]; L = np.linalg.norm(v, axis=1); u = v / L[:, None]; Lc = np.minimum(L, (la + lb) * .995); W = SH[s] + u * Lc[:, None]; c = (la * la + Lc * Lc - lb * lb) / (2 * la * Lc); h = la * np.sqrt(np.maximum(0, 1 - c * c))
        x = np.cross(u, [0, 0, 1.]); x = nz(x + 1e-6); y = np.cross(x, u); E = SH[s][:, None] + (u * (la * c)[:, None])[:, None] + h[:, None, None] * (x[:, None] * np.cos(an_)[None, :, None] + y[:, None] * np.sin(an_)[None, :, None]); C = np.zeros((T_n, NT)); v2 = SH[s] + W2[s][0] * la
        C += ((E[..., 0] - v2[:, None, 0]) ** 2 + (E[..., 2] - v2[:, None, 2]) ** 2) * 5; lat = ((E - SH[s][:, None]) * RIv[:, None]).sum(-1) * sg_; C += np.maximum(0, -.02 - lat) ** 2 * 60; bk = -((E - SH[s][:, None]) * FWv[:, None]).sum(-1); C += np.maximum(0, bk - .16) ** 2 * 25; C += np.maximum(0, (E[..., 2] - np.maximum(SH[s][:, 2], W[:, 2])[:, None])) ** 2 * 12
        for k in (0., .3, .6):
            X = E * (1 - k) + W[:, None] * k; r = X - PE[:, None]; hh = (r * ax[:, None]).sum(-1); d = r - ax[:, None] * np.clip(hh, -.1, aL[:, None])[..., None]; ql = np.sqrt(((d * RIv[:, None]).sum(-1) / .20) ** 2 + ((d * FWv[:, None]).sum(-1) / .19) ** 2); C += np.maximum(0, 1 - ql) ** 2 * (hh < aL[:, None] + .05) * 3
        a = C[0].copy(); bk_ = []
        for i in range(1, T_n): tr = ((E[i - 1][:, None] - SH[s][i - 1] - E[i][None] + SH[s][i]) ** 2).sum(-1) * 14; q = a[:, None] + tr; bk_.append(q.argmin(0)); a = q.min(0) + C[i]
        o = [int(a.argmin())]; [o.append(int(b[o[-1]])) for b in bk_[::-1]]; o = np.array(o[::-1]); El = E[np.arange(T_n), o]; El = ga(El - SH[s], dg(1.8, 1.0)) + SH[s]; EL[s] = np.array([list(ik(V(SH[s][i]), V(W[i]), la, lb, V(El[i] - (SH[s][i] + W[i]) / 2))) for i in range(T_n)]); WR[s] = W
        if lp == 3: break
        e = nz(W - EL[s]); q = e - SW * (e * SW).sum(1, keepdims=True); k = np.linalg.norm(q, axis=1); q = ga(q * k[:, None], dg(2.2, 1.6)); F1[s] = nz(q + 1e-6)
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
so = dict(tay=[], van=[], chan=[], tip=[], duoi=[]); VEL = V(); last = None; qg = None; acts = []; VET = []
arm.animation_data_create(); act = bpy.data.actions.new("Combo_giao"); arm.animation_data.action = act; [setattr(m, 'show_viewport', False) for m in sk.modifiers]
for i, t in enumerate(TG):
    M = MT[i]; pz = V(root[i]); o, Rp = CN[i]; Yw = Rz(yc[i]); Fw = Yw @ V((0, -1, 0)); Z = V(SW[i]); O = V(Or[i]); on = {s: ONt[s][i] for s in 'lr'}; W = {s: V(WR[s][i]) for s in 'lr'}; ELb = {s: V(EL[s][i]) for s in 'lr'}; HH = {s: nam(i, s, (W[s] - ELb[s]).normalized()) for s in 'lr'}; bn = {s: (W[s] - V(SH[s][i])).cross(ELb[s] - (V(SH[s][i]) + W[s]) / 2) for s in 'lr'}; so['tip'].append(min((O + Z * ZT).z, (O + Z * ZB).z))
    KNe, ANk = {}, {}
    for s in 'lr':
        hp = pz + o[s][0]; an = V(FP[s][i]); v = an - hp; an = hp + v.normalized() * min(v.length, (l1 + l2) * .995); pole = (pz + o[s][1]) - (hp + an) / 2 + Rp @ V((0, -1, 0)) * (.08 - DAT[i] * .8); KNe[s] = ik(hp, an, l1, l2, pole); ANk[s] = an
    c = M['chest'].translation.copy(); VEL = VEL * .75 + ((c - last) * 60 if last else V()) * .25; last = c
    for n in ORD:
        if n in M and not n.startswith('upperarm'): continue
        if n not in M: fk(M, n)
        s = n[-1]; h = n.split('_')[0]
        if n in ('upperarm_l', 'upperarm_r'): xoay(M, n, ELb[s] - M[n].translation, bn[s])
        elif n in ('lowerarm_l', 'lowerarm_r'): xoay(M, n, W[s] - M[n].translation, bn[s])
        elif n in ('hand_l', 'hand_r'):
            q1 = (HH[s] @ REST[n].to_3x3()).to_quaternion(); q2 = M[n].to_quaternion(); q1 = q1 if q1.dot(q2) > 0 else -q1; so['van'].append((t, s, on[s], math.degrees((HH[s] @ (tl(n) - hd(n))).angle(W[s] - ELb[s])))); M[n] = Mx.Translation(M[n].translation) @ q2.slerp(q1, sm(on[s])).to_matrix().to_4x4()
            if on[s] > .95: g = M[n].translation + (M[n].to_3x3() @ REST[n].to_3x3().inverted()) @ GR[s] - O; so['tay'].append((t, s, (g - Z * g.dot(Z)).length))
        elif h in ('index', 'middle', 'ring', 'pinky'):
            fd = (tl('hand_' + s) - hd('hand_' + s)).normalized(); pn = GR[s] - fd * GR[s].dot(fd); ax = fd.cross(pn).normalized(); c_ = {'01': 48, '02': 62, '03': 45}[n.split('_')[1]] * (.35 + .65 * on[s]); p = M[n]; axw = (M['hand_' + s].to_3x3() @ REST['hand_' + s].to_3x3().inverted()) @ ax; M[n] = Mx.Translation(p.translation) @ (Mx.Rotation(rad(c_), 3, axw) @ p.to_3x3()).to_4x4()
        elif n.startswith('lowerarm_twistX'): pass
        elif n in ('thigh_l', 'thigh_r'): aim(M, n, KNe[s] - M[n].translation)
        elif n in ('calf_l', 'calf_r'): aim(M, n, ANk[s] - M[n].translation)
        elif n in ('foot_l', 'foot_r'):
            li = ANk[s].z - GD; q1 = (Rz(FY[s][i]) @ Mx.Rotation(rad(min(50, max(0, li) * 200)), 3, 'X') @ REST[n].to_3x3()).to_quaternion(); q2 = M[n].to_quaternion(); q1 = q1 if q1.dot(q2) > 0 else -q1; M[n] = Mx.Translation(M[n].translation) @ q1.slerp(q2, sm((li - .10) / .25)).to_matrix().to_4x4()
        elif n.startswith('skirt_'):
            _, w, k_ = n.split('_'); k_ = int(k_); L = {'l': 'l', 'fl': 'l', 'bl': 'l', 'r': 'r', 'fr': 'r', 'br': 'r', 'b': None}[w]; sd = [L] if L else ['l', 'r']; d = V()
            for x in sd: d += ((KNe[x] - M['pelvis'].translation - o[x][0]) if k_ <= 1 else (ANk[x] - KNe[x])).normalized() / len(sd)
            rst = Yw @ (REST[n].to_3x3() @ V((0, 1, 0))); k = {'fl': .85, 'fr': .85, 'l': .6, 'r': .6}.get(w, .45); dd = d * k + V((0, 0, -1)) * (1 - k) + V((rst.x, rst.y, 0)) * .6 + V((0, 0, min(.35, max(0, -VEL.z) * .05))); vz = M[n].translation.z; ln = (tl(n) - hd(n)).length; dd.normalize()
            if vz + dd.z * ln < .015: dd.z = max(-1, (.015 - vz) / ln); xy = V((dd.x, dd.y, 0)); xy = xy.normalized() if xy.length > .01 else V((rst.x, rst.y, 0)).normalized(); h_ = math.sqrt(max(0, 1 - dd.z ** 2)); dd = V((xy.x * h_, xy.y * h_, dd.z))
            aim(M, n, dd)
        elif n.startswith('cape_') or n.startswith('chain_back'):
            k_ = int(n[-2:]); base = M[n].to_3x3() @ V((0, 1, 0)); lag = VEL * -.12; lag = lag if lag.length < .7 else lag.normalized() * .7; aim(M, n, base * .25 + V((0, 0, -1)) + lag * (.5 + .2 * k_) - Fw * .18)
    for s in 'lr':
        n, p = 'lowerarm_twist_01_' + s, 'lowerarm_' + s; loc = (M[p].inverted() @ M['hand_' + s]).to_quaternion().to_matrix() @ (REST[p].inverted() @ REST['hand_' + s]).to_quaternion().to_matrix().inverted(); q = loc.to_quaternion(); tw = 2 * math.atan2(q.y, q.w); tw = (tw + math.pi) % (2 * math.pi) - math.pi; M[n] = M[p] @ Mx.Rotation(tw * .6, 4, 'Y') @ rel[n]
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
bpy.ops.wm.save_as_mainfile(filepath=R + "anims/giao/tmp/ghep/Combo_giao2.blend", copy=True)
ty = np.array([x[2] for x in so['tay']]); print("CK tay cach can cm: tb %.2f max %.2f" % (ty.mean() * 100, ty.max() * 100), "| mui/chuoi thap nhat cm %.1f" % (min(so['tip']) * 100))
for s in 'lr':
    c = [x for x in so['chan'] if x[1] == s]; v = [math.dist(a[3:5], b[3:5]) * 100 for a, b in zip(c, c[1:]) if a[2] and b[2]]; print("CK chan", s, "truot tb/max cm moi khung60 %.2f %.2f" % (np.mean(v), max(v)), "thap nhat", round(min(x[5] for x in c), 3)); w = [(x[0], x[3]) for x in so['van'] if x[1] == s and x[2] > .6]; print("CK van co tay", s, ' '.join(f"{int(a)}:{int(b)}" for a, b in w if a == int(a) and int(a) % 4 == 0))
az = np.unwrap(np.arctan2(SW[:, 1], SW[:, 0])); print("CK goc giao", ' '.join(f"{int(t)}:{int(math.degrees(a))}" for t, a in zip(TG, az) if t == int(t) and any(abs(t - c) < 5 for c in CH))); print("CK root", root.min(0).round(2), root.max(0).round(2), "giay", round(time.time() - clk, 1))

J3 = lambda A: np.linalg.norm(np.diff(A, 3, axis=0), axis=1).mean() * 1000
print('CK do giat (cang nho cang muot) mui giao %.2f hong %.2f' % (J3(np.array(VET)[:, :3]), J3(root)), 'hong z', [(int(t), round(float(root[i, 2]), 2)) for i, t in enumerate(TG) if t in (0, 8, 15, 34, 40, 57, 65, 75)])
