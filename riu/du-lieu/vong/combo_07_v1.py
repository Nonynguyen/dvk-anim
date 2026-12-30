"""Ap xuong 3D mot vong (anims/riu/tmp/xuong_b/x3d.npz) vao nhan vat cam riu, 3 vong, vong giua la vong chuan. Ra anims/riu/tmp/vong/Combo.blend + riu.npz"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import json, os
R = DVK+"/"; src = open(R + "anims/riu/script/combo_01_dang.py", encoding="utf8").read(); X_ = R + "anims/riu/tmp/xuong/"
cat_ = lambda a, b: src[src.index(a):src.index(b)]
exec(cat_("import bpy", "FT = {}")); exec(cat_("rel = {n:", "def solve("))
# ---------- du lieu: 3 vong x 50 khung
T1 = T0 + 150; z3 = np.load(R + "anims/riu/tmp/xuong_b/x3d.npz"); P3, pt_, TL = z3['P'], z3['pt'], float(z3['T']); TT = np.arange(T0, T1 + 1.); VG = (np.arange(151) % 50); D_ = lambda a, b: (lambda v: v / np.linalg.norm(v, axis=1, keepdims=True))(P3[VG, b] - P3[VG, a])
SEG = dict(RA0=D_(3, 4), RA1=D_(4, 5), LA0=D_(6, 7), LA1=D_(7, 8), RL0=D_(9, 10), RL1=D_(10, 11), LL0=D_(12, 13), LL1=D_(13, 14), T=D_(0, 1))
YW = np.c_[z3['yP'][VG], z3['yC'][VG]]; GRP = np.c_[z3['gR'][VG], z3['gL'][VG]]; ON = np.c_[np.ones(151), z3['onL'][VG]]; AZ = D_(15, 16); FK_ = list(range(151)); GOC = P3[VG, 15] + AZ * 1.27
KB = {0:(0,-.3,-1),11:(0,-.3,-1),13:(.1,-.4,-1),15:(.3,-.6,-.7),17:(.3,-.9,-.2),18.4:'t',23:'t',30:'t',35:'t',36.2:'t',37.1:(-.3,.9,.4),37.8:(.2,.5,.9),38.6:(0,.1,1),39.6:(-1,0,-.1),41:(-.2,-.2,-1),46:(0,-.3,-1)}; kb = sorted(KB); AB = np.full((151, 3), np.nan); QB = []
for p in kb:
    x = P3[int(round(p / TL * 50)) % 50]; d = x[16] - x[15]; d = d / np.linalg.norm(d); b = np.cross((0, 0, 1), d) if KB[p] == 't' else np.array(KB[p], float); q = fr(d, b).to_quaternion()
    if QB and q.dot(QB[-1]) < 0: q.negate()
    QB.append(q)
QB.append(QB[0].copy() if QB[0].dot(QB[-1]) > 0 else -QB[0]); kb.append(TL)
for i in range(151):
    p = pt_[VG[i]]; a = int(np.clip(np.searchsorted(kb, p, 'right') - 1, 0, len(kb) - 2)); q = QB[a].slerp(QB[a + 1], (p - kb[a]) / (kb[a + 1] - kb[a])); b = np.array(q @ V((-1, 0, 0))); b -= AZ[i] * b.dot(AZ[i]); AB[i] = b / np.linalg.norm(b)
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
def sgm(nen, trung): d = np.min([np.abs(LG - h) for h in [T0 + 50 * k_ + h_ for k_ in range(3) for h_ in (21., 38.5)]], axis=0); return trung + (nen - trung) * np.clip((d - 1.5) / 5, 0, 1)
def hs(t, A_, nen=1.3, trung=.45):
    if id(A_) not in _B: _B[id(A_)] = ga(np.array([her(x, TT, A_) for x in LG]), sgm(nen, trung))
    B_ = _B[id(A_)]; x = min(max((t - T0) * 4, 0), len(LG) - 1); i = min(int(x), len(LG) - 2); return B_[i] + (B_[i + 1] - B_[i]) * (x - i)
def dir_(n, t): v = hs(t, SEG[n], *((.9, .3) if n[1:2] == 'A' else (1.2, .3))); return V(v / (np.linalg.norm(v) + 1e-9))
# ---------- than
DOC = {'pelvis': .55, 'spine_01': .85, 'spine_02': 1.1, 'chest': 1.25, 'neck': .95, 'head': .55}
def nga(sp, k, yw): Zv = V((0, 0, 1)); q = Zv.rotation_difference(sp); x, a = q.to_axis_angle(); return Mx.Rotation(min(a * k, 2.1), 3, x) @ Rz(yw)
l1, l2 = (hd('calf_l') - hd('thigh_l')).length, (hd('foot_l') - hd('calf_l')).length; GD = .125
def chan(t):                                                 # vi tri goi, co chan so voi pelvis
    y = hs(t, YW); Rp = nga(dir_('T', t), DOC['pelvis'], y[0]); o = {}
    for s in 'lr': S_ = 'LL' if s == 'l' else 'RL'; h = Rp @ (hd('thigh_' + s) - hd('pelvis')); kn = h + dir_(S_ + '0', t) * l1; o[s] = (h, kn, kn + dir_(S_ + '1', t) * l2)
    return o, y, Rp
TG_ = TT; root = []
for t in TT: i = VG[int(t - T0)]; o, y, Rp = chan(t); root.append((P3[i, 9] + P3[i, 12]) / 2 - np.array(Rp @ ((hd('thigh_l') + hd('thigh_r')) / 2 - hd('pelvis'))))
root = np.array(root); FP = {'l': P3[VG, 14].copy(), 'r': P3[VG, 11].copy()}; [np.maximum(v[:, 2], GD, out=v[:, 2]) for v in FP.values()]
root = ga(np.array([her(x, TT, root) for x in LG]), np.full(len(LG), .5))[::4]
ip = lambda t, A_: V([np.interp(t, TG_, A_[:, c]) for c in range(3)])
zs = None
with bpy.data.libraries.load(R + "models/riu/blender/Riu.blend") as (a, b): b.meshes = [m for m in a.meshes if 'SM_RiuVong' in m][:1]
zB = min(v.co.z for v in b.meshes[0].vertices); zH = .27; print("CK can", round(zB, 2)); prev_e = {}; KN, AN, VEL = {}, {}, V()
sli = lambda g: zB + (zH - zB) * min(.97, max(.04, g))
THU = CUOI = LUU = None
def LAT(s, t): p = (t - T0) % 50; f = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x))); return f((p - 22.2) / 2.6) * (1 - f((p - 34.8) / 2.4)) if s == 'r' else 0
def solve(t, full=True):
    o, yw, Rp = chan(t); sp = dir_('T', t); pz = ip(t, root); M = {}; Rx = Q(hs(t, QA2, 1.0, .3)).normalized().to_matrix(); Yw = Rz(yw[1]); mixy = {'pelvis': 0, 'spine_01': .35, 'spine_02': .7}
    TG = {n: nga(sp, k, yw[0] + (yw[1] - yw[0]) * mixy.get(n, 1)) for n, k in DOC.items()}; TG['root'] = Mx.Identity(3)
    def fk(n):
        p = B[n].parent; M[n] = (M[p.name] @ rel[n]) if p else rel[n].copy()
        if n in TG and n != 'root': lo = M[n].translation if n != 'pelvis' else pz; M[n] = Mx.Translation(lo) @ (TG[n] @ REST[n].to_3x3()).to_4x4()
    for n in ('root', 'pelvis', 'spine_01', 'spine_02', 'chest', 'neck', 'head', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r'): fk(n)
    F = Yw @ V((0, -1, 0)); Z = Rx @ V((0, 0, 1)); g = hs(t, GRP, 2.5, 1.5); on = np.clip(hs(t, ON, 2., 1.5), 0, 1); la, lb = (hd('lowerarm_l') - hd('upperarm_l')).length, (hd('hand_l') - hd('lowerarm_l')).length; W, H, SL, WF, EF, ONs, PO = {}, {}, {}, {}, {}, {}, {}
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
    y_ = np.array([np.interp(t, LG, TAY[:, c]) for c in range(9)]); O = V(hs(t, GOC, .7, .3)); MAU = {s: V(y_[3 + 3 * i:6 + 3 * i]).normalized() for i, s in enumerate('lr')}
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
body = body.replace(a_, "q1 = (H[s] @ REST[n].to_3x3()).to_quaternion(); q2 = M[n].to_quaternion(); VAN.append((t, s, H['on'][s], math.degrees(2 * math.acos(min(1, abs(q1.dot(q2))))))); q1 = q1 if q1.dot(q2) > 0 else -q1; M[n] = Mx.Translation(M[n].translation) @ q2.slerp(q1, H['on'][s]).to_matrix().to_4x4()")
for a_, b_ in (("if vz + dd.z * ln < .015: dd.z = max(-1, (.015 - vz) / ln)", "if vz + dd.z * ln < .07: dd.z = min(1, max(-1, (.07 - vz) / ln))"), ("- F * .18); aim(M, n, dd)", "- F * .18); dd.normalize(); vz = M[n].translation.z; ln = (tl(n) - hd(n)).length; low_ = min(.95, max(-1, (.09 - vz) / ln)); q_ = V((dd.x, dd.y, 0)); q_ = q_.normalized() if q_.length > .01 else -F; dd = q_ * math.sqrt(1 - low_ ** 2) + V((0, 0, low_)) if dd.z < low_ else dd; aim(M, n, dd)")): assert a_ in body, a_; body = body.replace(a_, b_)
exec("def THAN(M, H, W, fk, F, Yw, yw, t):\n" + body.replace("(M, n, prev_e[s]", "(M, n, prev_e[s]"))
THU = []; [solve(t) for t in LG]; TAY = np.array(THU); THU = None
TAY = np.c_[ga(TAY[:, :3], sgm(1.0, .3)), ga(TAY[:, 3:], sgm(5., 5.))]
LUU = []; [solve(t, False) for t in LG]; CUOI = ga(np.array(LUU), sgm(4.5, 4.5)); LUU = None
tail = src[src.index("bs = arm.pose.bones"):]; i0 = tail.index("KN, AN, VEL = {}"); i1 = tail.index("bpy.context.view_layer.objects.active = arm"); tail = tail[:i0] + "last = None; lq = {}\n" + tail[i1:]
exec(tail.replace("kneeank(t); ", "").replace("anims/riu/tmp/slash/", "anims/riu/tmp/vong/"))

for s_ in 'lr': print('CK van', s_, ' '.join(f'{int(t)}:{int(g)}' for t, s, o, g in VAN if s == s_ and o > .5 and t == int(t) and int(t) % 3 == 0))

SAI = []
for i in range(50, 100):
    sc.frame_set(i); w = arm.matrix_world; k = VG[i]
    SAI.append([(w @ bs[n].head - V(P3[k, j])).length for n, j in (('foot_r', 11), ('foot_l', 14), ('hand_r', 5), ('hand_l', 8), ('calf_r', 10), ('calf_l', 13), ('neck', 1))] + [(rx.matrix_world.translation - V(GOC[i])).length])
SAI = np.array(SAI); print('CK sai cm (tb, max) chanP chanT tayP tayT goiP goiT co riu', (SAI.mean(0) * 100).round(1), (SAI.max(0) * 100).round(1))
G = {s: [] for s in 'lr'}; DT_ = []
for i in range(50, 101):
    sc.frame_set(i); m = rx.matrix_world.inverted()
    for s in 'lr': g = m @ (arm.matrix_world @ bs['hand_' + s].matrix @ (REST['hand_' + s].to_3x3().inverted() @ GR[s])); G[s].append(math.hypot(g.x, g.y) * 100)
print('CK tay cach can cm P', np.round(G['r'], 1).max(), 'T', [int(x) for x in G['l']])

E1 = lambda i: (sc.frame_set(i), [(b.name, np.array(arm.matrix_world @ b.head)) for b in bs])[1]
QU = np.array([[q for _, q in E1(i)] for i in range(48, 104)]); print('CK noi vong cm', round(np.abs(QU[2:4] - QU[52:54]).max() * 100, 2)); nm = [b.name for b in bs]; ac = np.linalg.norm(QU[2:] - 2 * QU[1:-1] + QU[:-2], axis=2) * 100
for n in ('pelvis', 'head', 'hand_l', 'hand_r', 'lowerarm_l', 'lowerarm_r', 'foot_l', 'foot_r'): print('CK giat', n, ac[:50, nm.index(n)].round().astype(int).tolist())
dg = bpy.context.evaluated_depsgraph_get(); print('CK san thap nhat cm', [round(min((sk.matrix_world @ v.co).z for v in sk.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices) * 100, 1) for i in (50, 67, 71, 80, 88) if sc.frame_set(i) is None])
