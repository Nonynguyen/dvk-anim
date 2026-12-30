"""Ap xuong mau (anims/riu/tmp/xuong/xuong.npz + kiem/{a,b,c}.json) vao nhan vat. Mo Knight_Rig.blend. Ra anims/riu/tmp/slash2/Combo.blend + riu.npz"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import json, os
R = DVK+"/"; src = open(R + "anims/riu/script/combo_01_dang.py", encoding="utf8").read(); X_ = R + "anims/riu/tmp/xuong/"
cat_ = lambda a, b: src[src.index(a):src.index(b)]
exec(cat_("import bpy", "FT = {}")); exec(cat_("rel = {n:", "def solve("))
# ---------- du lieu
Zk = np.load(X_ + "xuong.npz"); k2, ax2, lap = Zk['k'], Zk['ax'], Zk['lap']; J = {}
for q in 'abc':
    if os.path.exists(X_ + f"kiem/{q}.json"):
        for f, v in json.load(open(X_ + f"kiem/{q}.json", encoding='utf8')).items():
            f = int(f)
            if f in J and q != 'a' and f < {'b': 77, 'c': 141}[q]: continue
            J[f] = v
if not J: J = {f: {} for f in range(24, 232) if not lap[f - 24]}
[J.pop(f, None) for f in (210,)]                    # khung lap an trong video
FK_ = sorted(J); LIM = dict(RA=(6, 8, 10), LA=(5, 7, 9), RL=(12, 14, 16), LL=(11, 13, 15), T=(17, 18, 19)); TT = np.array(FK_, float)
old = lambda t: her(t, T, Y)[0]
def d3(p, q, s): v = np.array([q[0] - p[0], -(q[1] - p[1])], float); L = np.linalg.norm(v) or 1; s = float(np.clip(s, -.97, .97)); c = math.sqrt(1 - s * s); return np.array([v[0] / L * c, -s, v[1] / L * c])
SEG = {}; YW = []; GRP = []; ON = []; PL = []; AZ = []; AB = []; HIP = []; LOWY = []
def ds(n): return SEG.setdefault(n, [])
for f in FK_:
    v = J[f]; P = {n: np.array(v[n], float) if v.get(n) else k2[f - 24, list(i)] for n, i in LIM.items()}; dp = v.get('depth') or {}; g = lambda n: (list(dp.get(n) or [0, 0]) + [0, 0])[:2]
    for n in ('RA', 'LA', 'RL', 'LL'): a, b = g(n); ds(n + '0').append(d3(P[n][0], P[n][1], a or 0)); ds(n + '1').append(d3(P[n][1], P[n][2], b or 0))
    td = dp.get('T', 0) or 0; td = td[0] if isinstance(td, list) else td; td = {**dict.fromkeys(range(99, 128), -.5), 128: -.3, 129: -.3, 130: -.2}.get(f, td); ds('T').append(d3(P['T'][2], P['T'][1], td)); yw = v.get('yaw') or {}; YW.append([yw.get('pelvis', old(f)), yw.get('chest', yw.get('pelvis', old(f)))])
    a = v.get('axe') or dict(butt=ax2[f - 24, :2], head=ax2[f - 24, 2:], blade=[0, 0], depth=0); z_ = d3(a['butt'], a['head'], (a.get('depth') or 0) * (.35 if 152 <= f <= 195 else 1)); z_ = z_ - np.array([0, 0, .13 if 152 <= f <= 190 else 0]); z_ = z_ / np.linalg.norm(z_); AZ.append(z_); b = a.get('blade') or [0, 0]; b = np.array([b[0], 0, -b[1]], float); b -= z_ * b.dot(z_); AB.append(b / np.linalg.norm(b) if np.linalg.norm(b) > .25 else np.full(3, np.nan))
    gr = v.get('grip') or dict(R=.15, L=.6); GRP.append([np.nan if gr.get(s) is None else gr[s] for s in 'RL']); ON.append([0. if gr.get(s) is None else 1. for s in 'RL']); PL.append(v.get('plant') or 'RL'); HIP.append(P['T'][2]); LOWY.append(max(P['RL'][2][1], P['LL'][2][1]))
YW = np.degrees(np.unwrap(np.radians(np.array(YW, float)), axis=0)); YW[:, 1] = YW[:, 0] + (YW[:, 1] - YW[:, 0] + 180) % 360 - 180; GRP = np.array(GRP); ON = np.array(ON); HIP = np.array(HIP); LOWY = np.array(LOWY, float)
for c in (0, 1): ok = ~np.isnan(GRP[:, c]); GRP[:, c] = np.interp(TT, TT[ok], GRP[ok, c]) if ok.any() else .3
SEG = {n: np.array(v) for n, v in SEG.items()}
def loc(A_, w=.5):                                           # loc rung nhe, giu cu dong nhanh
    B_ = A_.copy()
    for i in range(1, len(A_) - 1):
        d = np.linalg.norm(A_[i + 1] - A_[i - 1]); u = w * max(0, 1 - d / .7); B_[i] = (1 - u) * A_[i] + u * (A_[i - 1] + A_[i + 1]) / 2
    return B_
for n in SEG: SEG[n] = loc(loc(SEG[n]))
# riu: quaternion; luoi khuyet thi giu tu khung truoc/sau
AZ = loc(np.array(AZ)); QA2 = []; gb = None; good = [i for i in range(len(FK_)) if not np.isnan(AB[i][0])]
for i in range(len(FK_)):
    if not np.isnan(AB[i][0]): q = fr(AZ[i], AB[i]).to_quaternion()
    else:
        base = QA2[-1] if QA2 else fr(AZ[good[0]], AB[good[0]]).to_quaternion() if good else fr(AZ[i], (0, .3, 1)).to_quaternion(); q = (base @ V((0, 0, 1))).rotation_difference(V(AZ[i]).normalized()) @ base
    if QA2 and q.dot(QA2[-1]) < 0: q.negate()
    QA2.append(q)
QA2 = np.array([list(q) for q in QA2])
# ---------- lam muot theo thoi gian: tay nhieu, than vua, luc trung don it
LG = np.arange(T0, T1 + .001, .25); _B = {}
def ga(A_, sg):                                              # gauss do rong thay doi (sg: khung, theo LG)
    D = (LG[:, None] - LG[None]) / np.maximum(sg, .05)[:, None]; w = np.exp(-.5 * D * D); return (w / w.sum(1, keepdims=True)) @ A_
def sgm(nen, trung): d = np.min([np.abs(LG - h) for h in (66.5, 91.5, 151.5)], axis=0); return trung + (nen - trung) * np.clip((d - 1.5) / 5, 0, 1)
def hs(t, A_, nen=1.3, trung=.45):
    if id(A_) not in _B: _B[id(A_)] = ga(np.array([her(x, TT, A_) for x in LG]), sgm(nen, trung))
    B_ = _B[id(A_)]; x = min(max((t - T0) * 4, 0), len(LG) - 1); i = min(int(x), len(LG) - 2); return B_[i] + (B_[i + 1] - B_[i]) * (x - i)
def dir_(n, t): v = hs(t, SEG[n], *((.9, .3) if n[1:2] == 'A' else (1.2, .3))); return V(v / (np.linalg.norm(v) + 1e-9))
# ---------- than
DOC = {'pelvis': .55, 'spine_01': .85, 'spine_02': 1.1, 'chest': 1.25, 'neck': .95, 'head': .55}
def nga(sp, k, yw): Zv = V((0, 0, 1)); q = Zv.rotation_difference(sp); x, a = q.to_axis_angle(); return Mx.Rotation(min(a * k, 2.1), 3, x) @ Rz(yw)
l1, l2 = (hd('calf_l') - hd('thigh_l')).length, (hd('foot_l') - hd('calf_l')).length; GD = .125
H_px = np.percentile(LOWY - HIP[:, 1], 95); PX = H_px / (l1 + l2 + hd('pelvis').z - hd('thigh_l').z - .02); print("CK px/m", round(PX), 'khung', len(FK_))
def chan(t):                                                 # vi tri goi, co chan so voi pelvis
    y = hs(t, YW); Rp = nga(dir_('T', t), DOC['pelvis'], y[0]); o = {}
    for s in 'lr': S_ = 'LL' if s == 'l' else 'RL'; h = Rp @ (hd('thigh_' + s) - hd('pelvis')); kn = h + dir_(S_ + '0', t) * l1; o[s] = (h, kn, kn + dir_(S_ + '1', t) * l2)
    return o, y, Rp
DT = .5; TG_ = np.arange(T0, T1 + .01, DT); root = []; khoa = {}; FP = {'l': [], 'r': []}; pos = None
for t in TG_:
    i = int(np.clip(np.searchsorted(TT, t, 'right') - 1, 0, len(TT) - 1)); pl = PL[i]; o, y, Rp = chan(t); S_ = [s for s in 'lr' if s.upper() in pl] if pl != 'none' else []
    low = min(min(o[s][2].z - GD for s in 'lr'), min(o[s][1].z - .075 for s in 'lr')); z = -low - np.interp(t, [66, 67.5, 80, 86, 90], [0, .12, .12, .08, 0])     # quy sau hon
    if not S_:
        a = max([j for j in range(i + 1) if PL[j] != 'none'], default=0); b = min([j for j in range(i, len(TT)) if PL[j] != 'none'], default=len(TT) - 1); yg = np.interp(t, [TT[a], TT[b]], [LOWY[a], LOWY[b]]) if b > a else LOWY[a]; u = (t - TT[a]) / max(1, TT[b] - TT[a]); z += max(0, (yg - np.interp(t, TT, LOWY)) / PX) * 1.5 * min(1, 8 * u * (1 - u))
        hx = np.interp(t, TT, HIP[:, 0]) / PX; xy = V((pos[0] + (hx - np.interp(t - DT, TT, HIP[:, 0]) / PX), pos[1])) if pos else V((0, 0))
    else:
        for s in list(khoa):
            if s not in S_: del khoa[s]
        if pos is None: pos = V((0, 0))
        moi = [s for s in S_ if s not in khoa]; cu = [s for s in S_ if s in khoa]
        xy = sum((khoa[s] - o[s][2].xy for s in cu), V((0, 0))) / len(cu) if cu else pos.copy()
        for s in cu:                                          # chan tru: neo cung; chi truot ve dung the khi lech nhieu
            e_ = xy + o[s][2].xy - khoa[s]
            if e_.length > .10: khoa[s] = khoa[s] + e_ * (.6 if e_.length > .28 else .10)
        for s in moi: khoa[s] = xy + o[s][2].xy
    if not S_: khoa = {}
    pos = xy.copy(); root.append([xy.x, xy.y, z])
    for s in 'lr':
        p = V((xy.x, xy.y, z)) + o[s][2]
        if s in khoa: p = V((khoa[s].x, khoa[s].y, max(GD, p.z)))
        FP[s].append([p.x, p.y, max(GD, p.z)])
root = np.array(root); FP = {s: np.array(v) for s, v in FP.items()}; print("CK di", root.min(0).round(2), root.max(0).round(2))
for _ in range(2): q = root.copy(); root[1:-1] = .25 * q[:-2] + .5 * q[1:-1] + .25 * q[2:]
tb = np.array([.30, 0]) ; mx = np.array([(root[:, 0].min() + root[:, 0].max()) / 2, root[0, 1]]); root[:, :2] -= mx - tb; [FP[s].__setitem__((slice(None), slice(0, 2)), FP[s][:, :2] - (mx - tb)) for s in 'lr']
ip = lambda t, A_: V([np.interp(t, TG_, A_[:, c]) for c in range(3)])
zs = None
with bpy.data.libraries.load(R + "models/riu/blender/Riu.blend") as (a, b): b.meshes = [m for m in a.meshes if 'SM_RiuVong' in m][:1]
zB = min(v.co.z for v in b.meshes[0].vertices); zH = -.10; print("CK can", round(zB, 2)); prev_e = {}; KN, AN, VEL = {}, {}, V()
sli = lambda g: zB + (zH - zB) * min(.97, max(.04, g))
THU = CUOI = LUU = None
def LAT(s, t): f = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x))); return 1 - f((t - 86) / 3.5) if s == 'l' else f((t - 64) / 3.0) * (1 - f((t - 150.3) / 1.7))
def NANG(t): return .22 * math.exp(-.5 * ((t - 59.5) / 1.7) ** 2) - float(np.interp(t, [151, 152, 186, 200], [0, .20, .20, 0]))
def solve(t, full=True):
    o, yw, Rp = chan(t); sp = dir_('T', t); pz = ip(t, root); M = {}; Rx = Q(hs(t, QA2, 1.0, .3)).normalized().to_matrix(); Yw = Rz(yw[1]); mixy = {'pelvis': 0, 'spine_01': .35, 'spine_02': .7}
    TG = {n: nga(sp, k, yw[0] + (yw[1] - yw[0]) * mixy.get(n, 1)) for n, k in DOC.items()}; TG['root'] = Mx.Identity(3)
    def fk(n):
        p = B[n].parent; M[n] = (M[p.name] @ rel[n]) if p else rel[n].copy()
        if n in TG and n != 'root': lo = M[n].translation if n != 'pelvis' else pz; M[n] = Mx.Translation(lo) @ (TG[n] @ REST[n].to_3x3()).to_4x4()
    for n in ('root', 'pelvis', 'spine_01', 'spine_02', 'chest', 'neck', 'head', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r'): fk(n)
    F = Yw @ V((0, -1, 0)); Z = Rx @ V((0, 0, 1)); g = hs(t, GRP, 2.5, 1.5); g = np.array(g); g[0] += max(0, .40 - g[0]) * float(np.interp(t, [61, 66, 81, 86], [0, 1, 1, 0])); on = np.clip(hs(t, ON, 2., 1.5), 0, 1); la, lb = (hd('lowerarm_l') - hd('upperarm_l')).length, (hd('hand_l') - hd('lowerarm_l')).length; W, H, SL, WF, EF, ONs, PO = {}, {}, {}, {}, {}, {}, {}
    for s, c in (('r', 0), ('l', 1)): n = 'RA' if s == 'r' else 'LA'; S = M['upperarm_' + s].translation; EF[s] = S + dir_(n + '0', t) * la; WF[s] = EF[s] + dir_(n + '1', t) * lb * 1.12; PO[s] = EF[s] - (S + WF[s]) / 2; SL[s] = sli(g[c]); ONs[s] = on[c]
    if abs(SL['r'] - SL['l']) < .13: m_ = (SL['r'] + SL['l']) / 2; e = 1 if SL['r'] > SL['l'] else -1; SL = {'r': m_ + e * .065, 'l': m_ - e * .065}
    w_ = {s: ONs[s] + 1e-3 for s in 'lr'}; O = sum(((WF[s] - Z * SL[s]) * w_[s] for s in 'lr'), V()) / sum(w_.values())
    # can khong xuyen than: day ra xa truc than
    c0 = M['spine_01'].translation; c1 = M['neck'].translation; ax_ = (c1 - c0).normalized()
    for _ in range(3):
        best = min(((O + Z * z - c0 - ax_ * max(0, min((c1 - c0).length, (O + Z * z - c0).dot(ax_))), z) for z in np.linspace(zB, .3, 24)), key=lambda q: q[0].length); d = best[0]
        if d.length < .19: O += (d.normalized() if d.length > .02 else F) * (.19 - d.length) * .7 + F * .02
    Cm = M['chest'].to_3x3() @ REST['chest'].to_3x3().inverted(); Ci = Cm.inverted(); c_ = M['chest'].translation
    if THU is not None:                                       # luot 1: ghi goc riu va huong khuyu trong he truc nguc
        THU.append([*(Ci @ (O - c_)), *(x for s in 'lr' for x in (Ci @ PO[s]).normalized())]); return
    y_ = np.array([np.interp(t, LG, TAY[:, c]) for c in range(9)]); O = c_ + Cm @ V(y_[:3]) + V((0, 0, NANG(t))); MAU = {s: V(y_[3 + 3 * i:6 + 3 * i]).normalized() for i, s in enumerate('lr')}
    CUI = {}
    for it in range(14):
        for s in 'lr':
            S = M['upperarm_' + s].translation; g_ = O + Z * SL[s]; e = (g_ - S).normalized() if s not in W else (W[s] - prev_e[s]).normalized()
            fd = (tl('hand_' + s) - hd('hand_' + s)).normalized(); a0 = V((0, -1, 0)); f0 = (fd - a0 * fd.dot(a0)).normalized(); f1 = e - Z * e.dot(Z); f2 = (g_ - c_); f2 = f2 - Z * f2.dot(Z); f1 = f1 + f2.normalized() * .45 if f2.length > .02 else f1; f1 = f1.normalized() if f1.length > .05 else F
            Rn = Mx((a0, f0, a0.cross(f0))); H[s] = Mx((Z, f1, Z.cross(f1))).transposed() @ Rn; lt = LAT(s, t)
            if lt > 0: H[s] = H[s] @ (Rn.transposed() @ Mx.Rotation(math.pi * lt, 3, 'Y') @ Rn)          # nam nguoc: ngon cai ve phia chuoi
            W[s] = (g_ - H[s] @ GR[s]).lerp(WF[s], 1 - ONs[s]); dc = Ci @ (W[s] - S).normalized(); pole = Cm @ (V((1, 0, 0)).cross(dc) + V((.12 if s == 'l' else -.12, .25, -.45)) + MAU[s] * .7) if CUOI is None else Cm @ V([np.interp(t, LG, CUOI[:, c + (0 if s == 'l' else 3)]) for c in range(3)]); CUI[s] = pole; prev_e[s] = ik(S, W[s], la, lb, pole)
            v = W[s] - S; ex = v.length - (la + lb) * .985
            if ex > 0 and ONs[s] > .5: O -= v.normalized() * ex * .75
    A = Mx.Translation(O) @ Rx.to_4x4()
    if LUU is not None: LUU.append([x for s in 'lr' for x in (Ci @ CUI[s]).normalized()])
    if not full: return A
    for s in 'lr':
        hp = M['thigh_' + s].translation if 'thigh_' + s in M else pz + Rp @ (hd('thigh_' + s) - hd('pelvis')); an = ip(t, FP[s]); v = an - hp
        if v.length > (l1 + l2) * .995: an = hp + v.normalized() * (l1 + l2) * .995
        pole = (pz + o[s][1]) - (hp + an) / 2 + (Rp @ V((0, -1, 0))) * .06; kn = ik(hp, an, l1, l2, pole); KN[s], AN[s] = kn, an; kn.z = max(kn.z, .06); M['_k' + s] = kn; M['_a' + s] = an
    H['on'] = ONs; H['ban'] = {s: (W[s] - M['upperarm_' + s].translation).cross(CUI[s]) for s in 'lr'}; THAN(M, H, W, fk, F, Yw, yw, t)
    return A, M, prev_e
body = cat_("    for n in ORD:\n        if n in M and not", "    return A, M, prev_e")
i0 = body.index("            ft = foot(s, t)"); i1 = body.index("        elif n in ('calf_l'"); body = body[:i0] + "            aim(M, n, M['_k' + s] - M[n].translation)\n" + body[i1:]
i0 = body.index("        elif n in ('foot_l', 'foot_r')"); i1 = body.index("        elif n.startswith('skirt_")
body = body[:i0] + """        elif n in ('foot_l', 'foot_r'):
            li = M['_a' + s].z - .125; q1 = (Rz(yw[0] + (12 if s == 'l' else -12)) @ Mx.Rotation(rad(min(55, li * 200)), 3, 'X') @ REST[n].to_3x3()).to_quaternion(); q2 = M[n].to_quaternion(); q1 = q1 if q1.dot(q2) > 0 else -q1; M[n] = Mx.Translation(M[n].translation) @ q1.slerp(q2, min(1, max(0, (li - .12) / .25))).to_matrix().to_4x4()
""" + body[i1:]
for a_, b_ in (("aim(M, n, prev_e[s] - M[n].translation)", "xoay(M, n, prev_e[s] - M[n].translation, H['ban'][s])"), ("aim(M, n, W[s] - M[n].translation)", "xoay(M, n, W[s] - M[n].translation, H['ban'][s])")): assert a_ in body; body = body.replace(a_, b_)
VAN = []
sm_ = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x)))
def khg(d, h): y = V(d).normalized(); x = V(h) - y * V(h).dot(y); x.normalize(); return Mx((x, y, x.cross(y))).transposed()
def xoay(M, n, d, p):                                        # huong xuong + truc xoan khoa theo khuyu (nghi: khuyu huong ra sau +Y)
    d0 = tl(n) - hd(n); M[n] = Mx.Translation(M[n].translation) @ (khg(d, p) @ khg(d0, d0.cross(V((0, 1, 0)))).transposed() @ REST[n].to_3x3()).to_4x4()
a_ = "M[n] = Mx.Translation(M[n].translation) @ (H[s] @ REST[n].to_3x3()).to_4x4()"; assert a_ in body
body = body.replace(a_, "q1 = (H[s] @ REST[n].to_3x3()).to_quaternion(); q2 = M[n].to_quaternion(); VAN.append((t, s, H['on'][s], math.degrees(2 * math.acos(min(1, abs(q1.dot(q2))))))); q1 = q1 if q1.dot(q2) > 0 else -q1; M[n] = Mx.Translation(M[n].translation) @ q2.slerp(q1, 1 if s == 'l' and 76 < t < 94 else H['on'][s]).to_matrix().to_4x4()")
exec("def THAN(M, H, W, fk, F, Yw, yw, t):\n" + body.replace("(M, n, prev_e[s]", "(M, n, prev_e[s]"))
THU = []; [solve(t) for t in LG]; TAY = np.array(THU); THU = None
TAY = np.c_[ga(TAY[:, :3], sgm(1.0, .3)), ga(TAY[:, 3:], sgm(3.5, 3.0))]
LUU = []; [solve(t, False) for t in LG]; CUOI = ga(np.array(LUU), sgm(3.0, 3.0)); LUU = None
tail = src[src.index("bs = arm.pose.bones"):]; i0 = tail.index("KN, AN, VEL = {}"); i1 = tail.index("bpy.context.view_layer.objects.active = arm"); tail = tail[:i0] + "last = None; lq = {}\n" + tail[i1:]
exec(tail.replace("kneeank(t); ", "").replace("anims/riu/tmp/slash/", "anims/riu/tmp/slash2/"))

for s_ in 'lr': print('CK van', s_, ' '.join(f'{int(t)}:{int(g)}' for t, s, o, g in VAN if s == s_ and o > .5 and t == int(t) and int(t) % 3 == 0))
