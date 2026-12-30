"""Ghep combo giao len nhan vat (ban xem thu). blender -b Knight_Rig.blend -P g1_ghep.py  -> anims/giao/tmp/ghep/Combo_giao.blend, so.json
Doc xuong video (anims/giao/tmp/vid/d.json), suy chieu sau tu do dai xuong + huong than, chay theo nhip 3 don da duyet (combo.js). Khung hinh 60/giay, t = khung 30/giay."""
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
# giao
SP = np.zeros((N, 3)); G = [D['g'][i] for i in ii]; sau = [D['sau'][i] or 0 for i in ii]
for i, g in enumerate(G): v = np.array([(g[2] - g[0]) / 915, sau[i], -(g[3] - g[1]) / 915]) if g else np.array([-.05, 1, .12]); SP[i] = v / np.linalg.norm(v)
tay = [D['tay'][i] for i in ii]; ON = {s: np.array([1. if c in t or t == '' else 0. for t in tay]) for s, c in (('r', 'P'), ('l', 'T'))}
for s in 'lr':                                               # bo nhay 1 khung
    q = ON[s]; [q.__setitem__(i, q[i - 1]) for i in range(1, N - 1) if q[i - 1] == q[i + 1] != q[i]]
GRP = {}
for s, w in (('r', 10), ('l', 9)):
    v = np.full(N, np.nan)
    for i, g in enumerate(G):
        if g and not g[5] and ON[s][i]:
            b, t = np.array(g[:2], float), np.array(g[2:4], float); L = np.linalg.norm(t - b)
            if L > 420: v[i] = np.clip((P(w)[i] - b) @ (t - b) / L ** 2, .10, .62)
    ok = ~np.isnan(v); GRP[s] = np.interp(F, F[ok], v[ok])
# tay: 16 kha nang dau, hai co tay phai cung nam tren can
D_ = {s: (do(a, b, 92), do(b, c, 87)) for s, (a, b, c) in (('r', (6, 8, 10)), ('l', (5, 7, 9)))}; C, X = [], []; tor = T_ * .47
for m in range(16):
    cs = np.zeros(N); W, x = {}, []
    for j, s in enumerate('rl'):
        (d1, z1), (d2, z2) = D_[s]; u, v = d1.copy(), d2.copy(); u[:, 1] = z1 * (1 if m >> (2 * j) & 1 else -1); v[:, 1] = z2 * (1 if m >> (2 * j + 1) & 1 else -1); S = tor + (right if s == 'r' else -right) * .16; W[s] = S + u * la + v * lb; loc = W[s] - tor
        cs += 1.5 * np.maximum(0, .08 - (loc * fwd).sum(1)) * ON[s] + 1.2 * np.maximum(0, -.12 - (u * fwd).sum(1)) + .8 * np.maximum(0, .15 - np.linalg.norm(loc, axis=1)); x += [rot(u, -YAW), rot(v, -YAW)]
        e = np.cross(u, v); cs += .5 * np.maximum(0, (v * -fwd).sum(1) - .3)
    q = W['r'] - W['l']; pe = np.linalg.norm(q - SP * (q * SP).sum(1)[:, None], axis=1); cs += 3 * pe * ON['r'] * ON['l']; C.append(cs); X.append(np.stack(x, 1))
C, X = np.array(C).T, np.array(X).transpose(1, 0, 2, 3); o = viterbi(C, X, .35); AR = X[np.arange(N), o]; ARMD = {'r': AR[:, :2], 'l': AR[:, 2:]}
# ---------- nhip da duyet
KT = np.array([(-10, 20), (0, 22), (23, 45), (39, 61), (42, 61.7), (46, 66), (51, 70.5), (54, 75), (55, 77), (59, 77.12), (62, 80), (68, 97), (87, 122), (98, 132)], float); T0, T1 = -10., 98.; TG = np.arange(T0, T1 + .01, .5); FT = np.interp(TG, KT[:, 0], KT[:, 1])
CH = (15, 34, 55); dg = lambda n, tr: tr + (n - tr) * np.clip((np.min([np.abs(TG - c) for c in CH], axis=0) - 2) / 4, 0, 1)
def ga(A, s): E = (TG[:, None] - TG[None]) / s[:, None]; w = np.exp(-.5 * E * E); return (w / w.sum(1, keepdims=True)) @ A
def lay(A, n=1.2, tr=.55): A = np.asarray(A, float); q = A.reshape(len(A), -1); q = np.stack([np.interp(FT, F, q[:, c]) for c in range(q.shape[1])], 1); return ga(q, dg(n, tr)).reshape((len(TG),) + A.shape[1:])
nz = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
yp = lay(YAW, .8, .5); yc = yp - np.clip(np.gradient(yp) * 2.0, -28, 28); yc = ga(yc, dg(1., .5))
TL = nz(lay(rot(T_, -YAW), 1.4, .6)); LG = {s: nz(lay(LEGD[s], 1.4, .6)) for s in 'lr'}; AM = {s: nz(lay(ARMD[s], 1.8, .9)) for s in 'lr'}
# giao: noi suy cau trong he than, roi lam muot
SL = rot(SP, -YAW); S6 = []
for f in FT:
    i = int(np.clip(np.searchsorted(F, f, 'right') - 1, 0, N - 2)); u = np.clip((f - F[i]) / (F[i + 1] - F[i]), 0, 1); a, b = V(SL[i]), V(SL[i + 1]); q = a.rotation_difference(b); S6.append(Q().slerp(q, u) @ a)
SW = nz(rot(nz(ga(np.array([list(v) for v in S6]), dg(1.0, .45))), yp)); ONt = {s: np.clip(lay(ON[s], 1.6, 1.6), 0, 1) for s in 'lr'}; GRt = {s: lay(GRP[s], 3., 2.5) for s in 'lr'}
H = 1.09 * 1.95
def cao(t):
    if t <= 42 or t >= 54: return 0.
    if t < 48.5: return H * (1 - (1 - (t - 42) / 6.5) ** 2)
    if t < 50: return H
    return H * (1 - ((t - 50) / 4) ** 2.2)
# ---------- than
DOC = {'pelvis': .6, 'spine_01': 1.05, 'spine_02': 1.35, 'chest': 1.55, 'neck': 1.0, 'head': .45}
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
root = np.array(root); hg = np.array([D['hong'][i] for i in ii]); ok = (F < 62) | (F > 75); hg = lay(np.interp(F, F[ok], hg[ok])[:, None], 1.2, .6)[:, 0]; HZ = GD + hg * (l1 + l2 + .03); CZ = np.array([cao(t) for t in TG]); nen = np.minimum(root[:, 2] - CZ, np.maximum(.50, HZ)); print('CK hong truoc/sau tai t=40,55,65', [(round(float(root[i, 2] - CZ[i]), 2), round(float(nen[i]), 2)) for i in (100, 130, 150)]); mat = np.array([0 if 42.5 < t < 53.5 else 1. for t in TG]); mat = ga(mat, np.full(len(TG), .8)); DAT = (nen - (root[:, 2] - CZ)) * mat; root[:, 2] += DAT; q = root.copy(); q[:, :2] = ga(root[:, :2], np.full(len(TG), 1.6)); z_ = ga(root[:, 2] - np.array([cao(t) for t in TG]), dg(1., .5)); root = np.c_[q[:, :2], z_ + np.array([cao(t) for t in TG])]
for i, t in enumerate(TG):
    o, _ = CN[i]; h = cao(t)
    for s in 'lr':
        p = V(root[i]) + o[s][2]; p.z = max(GD, p.z - DAT[i]); yf = yp[i] + (14 if s == 'l' else -14); gan = h < .01 and p.z - GD < .07
        if gan:
            if s not in pin: pin[s] = [p.xy.copy(), yf]
            e = p.xy - pin[s][0]; pin[s][0] = pin[s][0] + e * (0 if e.length < .13 else .35 * (e.length - .13) / e.length + .05); ey = yf - pin[s][1]; pin[s][1] += 0 if abs(ey) < 38 else (abs(ey) - 38) * math.copysign(.6, ey); p = V((*pin[s][0], GD + (p.z - GD) * .5)); yf = pin[s][1]
        else: pin.pop(s, None)
        FP[s].append(list(p)); FY[s].append(yf); TRU[s].append(gan)
for s in 'lr': FP[s] = ga(np.array(FP[s]), np.full(len(TG), .7)); FY[s] = ga(np.array(FY[s]), np.full(len(TG), .7))
# ---------- tay + giao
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
MT = [than(i) for i in range(len(TG))]; ZB, ZT = -1.8485, 1.0016; trg = lambda g: min(-.16, max(-1.36, ZB + g * (ZT - ZB))); OO, POL = [], {'l': [], 'r': []}
for i in range(len(TG)):
    M = MT[i]; Z = V(SW[i]); on = {s: ONt[s][i] for s in 'lr'}; Sl = {s: trg(GRt[s][i]) for s in 'lr'}; WF = {}
    if abs(Sl['r'] - Sl['l']) < .30: m_ = (Sl['r'] + Sl['l']) / 2; e = 1 if Sl['r'] >= Sl['l'] else -1; Sl = {'r': m_ + e * .15, 'l': m_ - e * .15}
    for s in 'lr': S = M['upperarm_' + s].translation; E = S + tow(AM[s][i][0], yp[i]) * la; WF[s] = E + tow(AM[s][i][1], yp[i]) * (lb + .06); POL[s].append(E - (S + WF[s]) / 2)
    w = {s: on[s] + 1e-3 for s in 'lr'}; O = sum(((WF[s] - Z * Sl[s]) * w[s] for s in 'lr'), V()) / sum(w.values()); c0, c1 = M['pelvis'].translation, M['neck'].translation; ax = (c1 - c0).normalized(); Fw = Rz(yc[i]) @ V((0, -1, 0))
    for it in range(40):
        for s in 'lr':
            S = M['upperarm_' + s].translation; v = O + Z * Sl[s] - S; mx = (la + lb) * .93 + .05
            if on[s] > .5 and v.length > mx: O -= v.normalized() * (v.length - mx) * .5
        q = min((O + Z * z - c0 - ax * max(0, min((c1 - c0).length, (O + Z * z - c0).dot(ax))) for z in np.linspace(ZB, .1, 40)), key=lambda q: q.length)
        if q.length < .20: O += (q.normalized() if q.length > .03 else Fw) * (.20 - q.length) * .4 + Fw * .01
        zt = min((O + Z * ZT).z, (O + Z * ZB).z)
        if zt < .03: O.z += (.03 - zt) * .5
    OO.append([list(O - V(root[i])), Sl['r'], Sl['l']])
Or = ga(np.array([o[0] for o in OO]), dg(1.5, .6)) + root; SLt = {'r': ga(np.array([o[1] for o in OO]), np.full(len(TG), 2.)), 'l': ga(np.array([o[2] for o in OO]), np.full(len(TG), 2.))}
bs = arm.pose.bones; arm.animation_data_clear(); lq = {}; GOC = []
for b in bs: b.rotation_mode = 'QUATERNION'; [b.constraints.remove(c) for c in list(b.constraints)]
with bpy.data.libraries.load(R + "models/giao/blender/Giao_285.blend") as (a, b): b.objects = ["SM_GiaoVong"]
rx = b.objects[0]; bpy.context.scene.collection.objects.link(rx); rx.parent = None; rx.hide_set(False); rx.hide_viewport = rx.hide_render = False; rx.rotation_mode = 'QUATERNION'
def aim(M, n, d): p = M[n]; r = p.to_3x3(); M[n] = Mx.Translation(p.translation) @ ((r @ V((0, 1, 0))).rotation_difference(V(d).normalized()).to_matrix() @ r).to_4x4()
def khg(d, h): y = V(d).normalized(); x = V(h) - y * V(h).dot(y); x.normalize(); return Mx((x, y, x.cross(y))).transposed()
def xoay(M, n, d, p): d0 = tl(n) - hd(n); M[n] = Mx.Translation(M[n].translation) @ (khg(d, p) @ khg(d0, d0.cross(V((0, 1, 0)))).transposed() @ REST[n].to_3x3()).to_4x4()
PO = {s: ga(np.array([list(rot(np.array(p), -yc[i])) for i, p in enumerate(POL[s])]), np.full(len(TG), 3.)) for s in 'lr'}
LAT = {s: np.zeros(len(TG)) for s in 'lr'}; DOI = {'l': [], 'r': []}
try:
    q = np.load(R + 'anims/giao/tmp/ghep/lat.npz'); LAT = {s: ga(q[s].astype(float), np.full(len(TG), 1.6)) for s in 'lr'}
except FileNotFoundError: pass
so = dict(tay=[], van=[], chan=[], tip=[], duoi=[]); VEL = V(); last = None; qg = None; acts = []; VET = []
arm.animation_data_create(); act = bpy.data.actions.new("Combo_giao"); arm.animation_data.action = act; [setattr(m, 'show_viewport', False) for m in sk.modifiers]
for i, t in enumerate(TG):
    M = MT[i]; pz = V(root[i]); o, Rp = CN[i]; Yw = Rz(yc[i]); Fw = Yw @ V((0, -1, 0)); Z = V(SW[i]); O = V(Or[i]); HH, W, EL, on = {}, {}, {}, {s: ONt[s][i] for s in 'lr'}; bn = {}
    zt = min((O + Z * ZT).z, (O + Z * ZB).z); O.z += max(0, .015 - zt); so['tip'].append(min((O + Z * ZT).z, (O + Z * ZB).z))
    for lp in range(12):
        for s in 'lr':
            S = M['upperarm_' + s].translation; g = O + Z * SLt[s][i]; e = (g - S).normalized() if s not in W else (W[s] - EL[s]).normalized(); fd = (tl('hand_' + s) - hd('hand_' + s)).normalized(); a0 = V((0, -1, 0)); f0 = (fd - a0 * fd.dot(a0)).normalized(); f1 = e - Z * e.dot(Z); f1 = f1.normalized() if f1.length > .05 else Fw
            Rn = Mx((a0, f0, a0.cross(f0))); HH[s] = Mx((Z, f1, Z.cross(f1))).transposed() @ Mx.Rotation(math.pi * LAT[s][i], 3, 'Y') @ Rn; LB = Mx((Z, f1, Z.cross(f1))).transposed(), Rn; DOI[s] = DOI[s][:i] + [LB]; fr_ = S + tow(AM[s][i][0], yp[i]) * la + tow(AM[s][i][1], yp[i]) * lb; W[s] = fr_.lerp(g - HH[s] @ GR[s], sm(on[s])); dc = (W[s] - S).normalized(); pole = V(rot(PO[s][i], yc[i])).normalized() * .8 + Yw @ V((.35 if s == 'l' else -.35, .25, -.55)); EL[s] = ik(S, W[s], la, lb, pole); bn[s] = (W[s] - S).cross(pole)
            v = W[s] - S; ex = v.length - (la + lb) * .99
            if ex > 0 and on[s] > .5: O -= v.normalized() * ex * .8
    KNe, ANk = {}, {}
    for s in 'lr':
        hp = pz + o[s][0]; an = V(FP[s][i]); v = an - hp; an = hp + v.normalized() * min(v.length, (l1 + l2) * .995); pole = (pz + o[s][1]) - (hp + an) / 2 + Rp @ V((0, -1, 0)) * (.08 - DAT[i] * .8); KNe[s] = ik(hp, an, l1, l2, pole); ANk[s] = an
    c = M['chest'].translation.copy(); VEL = VEL * .75 + ((c - last) * 60 if last else V()) * .25; last = c
    for n in ORD:
        if n in M and not n.startswith('upperarm'): continue
        if n not in M: fk(M, n)
        s = n[-1]; h = n.split('_')[0]
        if n in ('upperarm_l', 'upperarm_r'): xoay(M, n, EL[s] - M[n].translation, bn[s])
        elif n in ('lowerarm_l', 'lowerarm_r'): xoay(M, n, W[s] - M[n].translation, bn[s])
        elif n in ('hand_l', 'hand_r'):
            GOC.append((i, s, *[math.degrees(M[n].to_quaternion().rotation_difference((DOI[s][i][0] @ Mx.Rotation(math.pi * e_, 3, 'Y') @ DOI[s][i][1] @ REST[n].to_3x3()).to_quaternion()).angle) for e_ in (0, 1)])); q1 = (HH[s] @ REST[n].to_3x3()).to_quaternion(); q2 = M[n].to_quaternion(); q1 = q1 if q1.dot(q2) > 0 else -q1; so['van'].append((t, s, on[s], math.degrees(2 * math.acos(min(1, abs(q1.dot(q2))))))); M[n] = Mx.Translation(M[n].translation) @ q2.slerp(q1, sm(on[s])).to_matrix().to_4x4()
            if on[s] > .95: g = M[n].translation + (M[n].to_3x3() @ REST[n].to_3x3().inverted()) @ GR[s] - O; so['tay'].append((t, s, (g - Z * g.dot(Z)).length))
        elif h in ('index', 'middle', 'ring', 'pinky'):
            fd = (tl('hand_' + s) - hd('hand_' + s)).normalized(); pn = GR[s] - fd * GR[s].dot(fd); ax = fd.cross(pn).normalized(); c_ = {'01': 48, '02': 62, '03': 45}[n.split('_')[1]] * (.35 + .65 * on[s]); p = M[n]; axw = (M['hand_' + s].to_3x3() @ REST['hand_' + s].to_3x3().inverted()) @ ax; M[n] = Mx.Translation(p.translation) @ (Mx.Rotation(rad(c_), 3, axw) @ p.to_3x3()).to_4x4()
        elif n.startswith('lowerarm_twist') and False: pass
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
    q = V((0, 0, 1)).rotation_difference(Z) if qg is None else (qg @ V((0, 0, 1))).rotation_difference(Z) @ qg; qg = q; rx.location = O; rx.rotation_quaternion = q; rx.keyframe_insert('location', frame=fn); rx.keyframe_insert('rotation_quaternion', frame=fn); VET.append([*(O + Z * ZT), *(O + Z * .45)])
    for s in 'lr': so['chan'].append((t, s, bool(TRU[s][i]), *ANk[s])); 
[setattr(m, 'show_viewport', True) for m in sk.modifiers]
with bpy.data.libraries.load(KN_ + "Knight_Full.blend") as (a, b): b.objects = ["Toc"]
h = b.objects[0]; h.parent = None; h.modifiers.clear(); h.matrix_world = Mx.Identity(4); h.name = "Toc_xem"; bpy.context.scene.collection.objects.link(h); h.data.transform(Mx.Scale(.01, 4)); h.data.update(); md = h.modifiers.new("a", 'ARMATURE'); md.object = arm; h.hide_render = h.hide_viewport = False
bi = [i for i, m in enumerate(sk.data.materials) if m.name == 'Body']; bm_ = bmesh.new(); bm_.from_mesh(sk.data); bmesh.ops.delete(bm_, geom=[f for f in bm_.faces if f.material_index in bi and .55 < f.calc_center_median().z < 1.07 and f.calc_center_median().y > .02], context='FACES'); bm_.to_mesh(sk.data); bm_.free()
sc = bpy.context.scene; sc.frame_start, sc.frame_end = 0, len(TG) - 1; sc.render.fps = 60
for n, t in (('Don 1', 0), ('Trung 1', 15), ('Don 2', 23), ('Trung 2', 34), ('Don 3', 39), ('Trung 3', 55)): sc.timeline_markers.new(n, frame=int((t - T0) * 2))
np.save(R + 'anims/giao/tmp/ghep/vet.npy', np.array(VET)); np.save(R + 'anims/giao/tmp/ghep/root.npy', root)
bpy.ops.wm.save_as_mainfile(filepath=R + "anims/giao/tmp/ghep/Combo_giao.blend", copy=True)
ty = np.array([x[2] for x in so['tay']]); print("CK tay cach can cm: tb %.2f max %.2f" % (ty.mean() * 100, ty.max() * 100), "| mui/chuoi thap nhat cm %.1f" % (min(so['tip']) * 100))
for s in 'lr':
    c = [x for x in so['chan'] if x[1] == s]; v = [math.dist(a[3:5], b[3:5]) * 100 for a, b in zip(c, c[1:]) if a[2] and b[2]]; print("CK chan", s, "truot tb/max cm moi khung60 %.2f %.2f" % (np.mean(v), max(v)), "thap nhat", round(min(x[5] for x in c), 3)); w = [(x[0], x[3]) for x in so['van'] if x[1] == s and x[2] > .6]; print("CK van co tay", s, ' '.join(f"{int(a)}:{int(b)}" for a, b in w if a == int(a) and int(a) % 4 == 0))
az = np.unwrap(np.arctan2(SW[:, 1], SW[:, 0])); print("CK goc giao", ' '.join(f"{int(t)}:{int(math.degrees(a))}" for t, a in zip(TG, az) if t == int(t) and any(abs(t - c) < 5 for c in CH))); print("CK root", root.min(0).round(2), root.max(0).round(2), "giay", round(time.time() - clk, 1))

gw = lambda a: min(a, 360 - a); LA_ = {}
for s in 'lr':
    C = np.array([[gw(a) ** 2 / 3600, gw(b) ** 2 / 3600] for _, q, a, b in GOC if q == s]) * np.clip(ONt[s], .02, 1)[:, None]; a = C[0].copy(); bk = []; ph = 6 + 60 * ((TG > -9) & (ONt[s] > .5)) * 1.
    for i in range(1, len(C)): k = np.array([[a[0], a[1] + 45], [a[0] + 45, a[1]]]) ; bk.append(k.argmin(1)); a = k.min(1) + C[i]
    o = [int(a.argmin())]; [o.append(int(b[o[-1]])) for b in bk[::-1]]; LA_[s] = np.array(o[::-1]); z = [i for i in range(1, len(C)) if LA_[s][i] != LA_[s][i - 1]]; print('CK nam', s, 'bat dau', LA_[s][0], 'doi tai t', [float(TG[i]) for i in z], 'van tb thuan/nguoc', np.sqrt(C.mean(0) * 3600).round())
np.savez(R + 'anims/giao/tmp/ghep/lat.npz', **LA_)
