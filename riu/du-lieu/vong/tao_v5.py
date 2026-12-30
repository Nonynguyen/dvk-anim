s = open('anims/riu/script/combo_04_xuong.py', encoding='utf8').read()
def thay(a, b, n=1): global s; assert s.count(a) >= 1, a[:60]; s = s.replace(a, b)
i = s.index("# ---------- du lieu"); j = s.index("def loc(A_")
s = '"""Ap xuong 3D mot vong (anims/riu/tmp/xuong_b/x3d.npz) vao nhan vat cam riu, 3 vong, vong giua la vong chuan. Ra anims/riu/tmp/vong/Combo.blend + riu.npz"""\n' + s[s.index('\n') + 1:i] + '''# ---------- du lieu: 3 vong x 50 khung
T1 = T0 + 150; z3 = np.load(R + "anims/riu/tmp/xuong_b/x3d.npz"); P3, pt_, TL = z3['P'], z3['pt'], float(z3['T']); TT = np.arange(T0, T1 + 1.); P3g = P3.copy(); VG = (np.arange(151) % 50)
NEN = lambda i: np.interp(i, [0, 8, 14, 18, 20, 22.5, 24.6, 28, 33, 36.3, 40.3, 44, 50], [0, 7.5, 13, 16.6, 19.2, 22.9, 24.9, 28, 33, 36, 40.6, 44, 50])      # nhip: ghim lau roi bung nhanh
IX = NEN(np.arange(50.))
def lm(A):                                                   # lay mau lai vong kin (Catmull-Rom)
    A = np.asarray(A, float); i = np.floor(IX).astype(int); u = (IX - i).reshape((-1,) + (1,) * (A.ndim - 1)); a, b, c, d = (A[(i + k) % 50] for k in (-1, 0, 1, 2)); return b + .5 * u * (c - a + u * (2 * a - 5 * b + 4 * c - d + u * (3 * (b - c) + d - a)))
P3 = lm(P3); z3 = {k: (lm(z3[k]) if z3[k].shape[:1] == (50,) and k != 'pt' else z3[k]) for k in z3.files}; pt_ = IX * TL / 50
D_ = lambda a, b: (lambda v: v / np.linalg.norm(v, axis=1, keepdims=True))(P3[VG, b] - P3[VG, a])
SEG = dict(RA0=D_(3, 4), RA1=D_(4, 5), LA0=D_(6, 7), LA1=D_(7, 8), RL0=D_(9, 10), RL1=D_(10, 11), LL0=D_(12, 13), LL1=D_(13, 14), T=D_(0, 1))
YW = np.c_[z3['yP'][VG], z3['yC'][VG]]; GRP = np.c_[z3['gR'][VG], z3['gL'][VG]]; ON = np.c_[np.ones(151), z3['onL'][VG]]; AZ = D_(15, 16); FK_ = list(range(151)); GOC = P3[VG, 15] + AZ * .54
KB = {0:(0,-.3,-1),11:(0,-.3,-1),13:(.1,-.4,-1),15:(.3,-.6,-.7),17:(.3,-.9,-.2),18.4:'t',23:'t',30:'t',35:'t',36.2:'t',37.1:(-.3,.9,.4),37.8:(.2,.5,.9),38.6:(0,.1,1),39.6:(-1,0,-.1),41:(-.2,-.2,-1),46:(0,-.3,-1)}; kb = sorted(KB); AB = np.full((151, 3), np.nan); QB = []
for p in kb:
    x = P3g[int(round(p / TL * 50)) % 50]; d = x[16] - x[15]; d = d / np.linalg.norm(d); b = np.cross((0, 0, 1), d) if KB[p] == 't' else np.array(KB[p], float); q = fr(d, b).to_quaternion()
    if QB and q.dot(QB[-1]) < 0: q.negate()
    QB.append(q)
QB.append(QB[0].copy() if QB[0].dot(QB[-1]) > 0 else -QB[0]); kb.append(TL)
for i in range(151):
    p = pt_[VG[i]]; a = int(np.clip(np.searchsorted(kb, p, 'right') - 1, 0, len(kb) - 2)); q = QB[a].slerp(QB[a + 1], (p - kb[a]) / (kb[a + 1] - kb[a])); b = np.array(q @ V((-1, 0, 0))); b -= AZ[i] * b.dot(AZ[i]); AB[i] = b / np.linalg.norm(b)
''' + s[j:]
thay("(66.5, 91.5, 151.5)", "[T0 + 50 * k_ + h_ for k_ in range(3) for h_ in (18.5, 20., 22., 23.5, 37.5, 39.5)]")
i = s.index("GD = .125\n"); j = s.index("def chan(t)"); s = s[:i] + "GD = .125\n" + s[j:]
i = s.index("DT = .5; TG_"); j = s.index("ip = lambda t, A_:"); s = s[:i] + '''TG_ = TT; root = []
for t in TT: i = VG[int(t - T0)]; o, y, Rp = chan(t); root.append((P3[i, 9] + P3[i, 12]) / 2 - np.array(Rp @ ((hd('thigh_l') + hd('thigh_r')) / 2 - hd('pelvis'))))
root = np.array(root); FP = {'l': P3[VG, 14].copy(), 'r': P3[VG, 11].copy()}; [np.maximum(v[:, 2], GD, out=v[:, 2]) for v in FP.values()]
root = ga(np.array([her(x, TT, root) for x in LG]), np.full(len(LG), .5))[::4]
''' + s[j:]
thay("sgm(3.5, 3.0)", "sgm(5., 5.)"); thay("sgm(3.0, 3.0)", "sgm(4.5, 4.5)")
thay("LUU.append([x for s in 'lr' for x in (Ci @ CUI[s]).normalized()])", "LUU.append([x for s in 'lr' for x in (Ci @ CUI[s]).normalized()]); PHU.append((np.array(Ci), {s: np.array(Ci @ (M['upperarm_' + s].translation - c_)) for s in 'lr'}, {s: np.array(Ci @ (W[s] - c_)) for s in 'lr'}, np.array(Ci @ (c0 - c_)), np.array(Ci @ (c1 - c_))))")
thay("            v = W[s] - S; ex = v.length - (la + lb) * .985", """            u_ = max(-.2, min(1, (W[s] - c0).dot(ax_) / (c1 - c0).length)); q_ = W[s] - c0 - ax_ * u_ * (c1 - c0).length - F * .03
            if q_.length < .25 and ONs[s] > .5: O += (q_.normalized() * .7 + F * .5) * (.25 - q_.length) * .6
            v = W[s] - S; ex = v.length - (la + lb) * .985""")
thay("LUU = []; [solve(t, False) for t in LG];", "PHU = []; LUU = []; [solve(t, False) for t in LG];")
i = s.index("tail = src[src.index(")
s = s[:i] + """# ---------- khuyu ne than: quay khuyu quanh truc vai-co tay, chon duong muot nhat khong cham than (quy hoach dong)
from mathutils.bvhtree import BVHTree
gn_ = [g.name for g in sk.vertex_groups]; dm_ = [gn_[max(v.groups, key=lambda g: g.weight).group] if v.groups else '' for v in sk.data.vertices]; TH0 = {'pelvis', 'spine_01', 'spine_02', 'chest', 'neck'}; c00 = hd('chest'); BT = BVHTree.FromPolygons([sk.matrix_world @ v.co - c00 for v in sk.data.vertices], [p.vertices[:] for p in sk.data.polygons if sk.data.materials[p.material_index].name != 'Cloth' and all(dm_[i] in TH0 for i in p.vertices)])
def xa(p):                                                   # khoang cach co dau toi luoi than (am = o trong)
    q, n, _, d = BT.find_nearest(V(p)); return d if (V(p) - q).dot(n) >= 0 else -d
TH_ = np.radians(np.arange(-130, 131, 10)); la_, lb_ = (hd('lowerarm_l') - hd('upperarm_l')).length, (hd('hand_l') - hd('lowerarm_l')).length
for c, s_ in ((0, 'l'), (3, 'r')):
    CP = []; PO_ = []
    for (Ci_, S_, W_, a0_, a1_), po in zip(PHU, CUOI[:, c:c + 3]):
        S0, W0 = S_[s_], W_[s_]; v = W0 - S0; L = min(np.linalg.norm(v), (la_ + lb_) * .998); u = v / np.linalg.norm(v); p = po - u * po.dot(u); p /= np.linalg.norm(p) + 1e-9; q = np.cross(u, p); cc = (la_ ** 2 + L * L - lb_ ** 2) / (2 * la_ * L); h_ = la_ * math.sqrt(max(0, 1 - cc * cc)); d_ = np.cos(TH_)[:, None] * p + np.sin(TH_)[:, None] * q; E = S0 + u * la_ * cc + d_ * h_; k_ = np.zeros(len(TH_)); bd = a1_ - a0_
        for A_, B_, w, rr in ((S0, E, .6, .045), (S0, E, .8, .055), (S0, E, 1, .065), (E, W0, .3, .065), (E, W0, .6, .06), (E, W0, .85, .055)): x = A_ + (B_ - A_) * w; x = np.broadcast_to(x, E.shape); k_ += np.array([max(0, rr - xa(y)) for y in x]) ** 2 * 6000
        CP.append(k_ + .25 * TH_ ** 2 + 1.5 * np.maximum(0, (E[:, 2] - max(S0[2], W0[2])) / .1)); PO_.append(d_)
    CP = np.array(CP); tr = 14 * (TH_[:, None] - TH_[None]) ** 2; C_ = CP[0]; BK = []
    for k in range(1, len(CP)): m_ = C_[:, None] + tr; b_ = m_.argmin(0); BK.append(b_); C_ = m_[b_, np.arange(len(TH_))] + CP[k]
    j = int(C_.argmin()); du = [j]
    for b_ in BK[::-1]: j = int(b_[j]); du.append(j)
    CUOI[:, c:c + 3] = [PO_[k][j] for k, j in enumerate(du[::-1])]; print('CK khuyu quay', s_, np.degrees(TH_[du[::-1]])[200:400:8].astype(int).tolist())
CUOI = ga(CUOI, sgm(1.8, 1.0))
""" + s[i:]
thay("TG['root'] = Mx.Identity(3)", "LUNG(TG, t, yw); TG['root'] = Mx.Identity(3)")
thay("Rx = Q(hs(t, QA2, 1.0, .3)).normalized().to_matrix()", "Rx = QX(t).to_matrix()")
thay("SAI = []" if False else "THU = CUOI = LUU = None", """THU = CUOI = LUU = None
# ---------- huong luoi: tinh day (1/4 khung), luoi luon dan dau theo huong bay
dg_ = (P3g[:, 16] - P3g[:, 15]); dg_ = dg_ / np.linalg.norm(dg_, axis=1, keepdims=True)
def huong(x):                                                # x: khung xuat -> huong can (Catmull-Rom tren vong goc)
    y = float(NEN(x % 50)); i = int(y); u = y - i; a, b, c, d = (dg_[(i + k) % 50] for k in (-1, 0, 1, 2)); v = b + .5 * u * (c - a + u * (2 * a - 5 * b + 4 * c - d + u * (3 * (b - c) + d - a))); return v / np.linalg.norm(v)
LAN = ([0, 11, 14.5, 17.5, 24.5, 29, 34.5, 36.5, 37.6], [-80, -80, -60, -8, 0, -90, -165, -185, -235])      # goc lan cua luoi quanh can: 0 = theo chieu quet, -90 = chuc xuong
def luoi_(x):
    x = x % 50; d = huong(x); t_ = np.cross((0, 0, 1), d); t_ /= np.linalg.norm(t_); u_ = np.cross(d, t_); f_ = math.radians(float(np.interp(x, *LAN)) if x < 41.6 else -80.); b1 = math.cos(f_) * t_ + math.sin(f_) * u_
    if 36.8 < x < 43: v = huong(x + .3) - huong(x - .3); v -= d * v.dot(d); v /= np.linalg.norm(v) + 1e-9; w = float(np.interp(x, [36.8, 37.6, 40.8, 43], [0, 1, 1, 0])); b1 = b1 * (1 - w) + v * w; b1 -= d * b1.dot(d); b1 /= np.linalg.norm(b1)
    return d, b1
QL = []
for x in LG:
    q = fr(*luoi_(x - T0)).to_quaternion()
    if QL and q.dot(QL[-1]) < 0: q.negate()
    QL.append(q)
QL = ga(np.array([list(q) for q in QL]), np.full(len(LG), .28))
def QX(t): x = min(max((t - T0) * 4, 0), len(LG) - 1.0001); i = int(x); return Q(QL[i] + (QL[i + 1] - QL[i]) * (x - i)).normalized()""")
thay("def QX(t):", """# ---------- lung mem + dau nhin ve muc tieu
def vk(d):                                                   # duong cong vong kin, muot
    k = sorted(d); a = np.array([d[i] for i in k], float); y = np.interp(np.arange(-50, 100, .25) % 50, k + [50], np.r_[a, a[:1]]); g_ = np.exp(-.5 * (np.arange(-16, 17) / 5.) ** 2); return np.convolve(y, g_ / g_.sum(), 'same')[200:401]
GU = vk({0:30, 6:26, 11:27, 15:14, 17.5:4, 19.5:12, 21.5:26, 24:38, 26:32, 28:35, 31:32, 34:18, 36:6, 38.5:-16, 40:-10, 42.5:20, 45:34, 47:29})      # gu lung (+) / uon lung (-)
NG = vk({0:-6, 11:-9, 17:-17, 19.5:-6, 21.5:8, 24:16, 27:10, 34:2, 38:-10, 41:-12, 45:-5})      # nghieng suon
VN = {'pelvis': (-.50, -.45), 'spine_01': (-.15, 0.), 'spine_02': (.40, .45), 'chest': (.95, .85)}; TRE = {'pelvis': 0., 'spine_01': .4, 'spine_02': .9, 'chest': 1.4}      # dot song sau cham hon dot truoc
NHIN = 22.                                                   # huong muc tieu (do)
def LUNG(TG, t, yw):
    x = (t - T0) % 50
    for n, (a, b) in VN.items(): y = (x - TRE[n]) % 50; TG[n] = TG[n] @ Mx.Rotation(rad(a * float(np.interp(y * 4, np.arange(201), GU))), 3, 'X') @ Mx.Rotation(rad(b * float(np.interp(y * 4, np.arange(201), NG))), 3, 'Y')
    lech = 68 * math.tanh((NHIN - yw[1]) / 68); H_ = Rz(yw[1] + lech) @ Mx.Rotation(rad(7), 3, 'X'); q1, q2 = TG['chest'].to_quaternion(), H_.to_quaternion(); q2 = q2 if q1.dot(q2) > 0 else -q2; TG['neck'] = q1.slerp(q2, .5).to_matrix(); TG['head'] = q1.slerp(q2, .97).to_matrix()
def QX(t):""")
thay("< .13: m_", "< .115: m_"); thay("m_ + e * .065, 'l': m_ - e * .065", "m_ + e * .0575, 'l': m_ - e * .0575")
thay("zH = -.10", "zH = .27")
i = s.index("def LAT("); j = s.index("def solve(t, full=True)"); s = s[:i] + "def LAT(s, t): p = (t - T0) % 50; f = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x))); return f((p - 22.4) / 2.4) * (1 - f((p - 34.8) / 2.4)) if s == 'r' else 0\n" + s[j:]
i = s.index("g = np.array(g); g[0] +="); j = s.index("on = np.clip(hs(t, ON"); s = s[:i] + s[j:]
thay("O = c_ + Cm @ V(y_[:3]) + V((0, 0, NANG(t)))", "O = V(hs(t, GOC, .7, .3)) + Z * .73")
thay("1 if s == 'l' and 76 < t < 94 else H['on'][s]", "H['on'][s]")
thay('replace("anims/riu/tmp/slash/", "anims/riu/tmp/slash2/")', 'replace("anims/riu/tmp/slash/", "anims/riu/tmp/vong/")')
thay('exec("def THAN(', '''for a_, b_ in (("if vz + dd.z * ln < .015: dd.z = max(-1, (.015 - vz) / ln)", "if vz + dd.z * ln < .07: dd.z = min(1, max(-1, (.07 - vz) / ln))"), ("- F * .18); aim(M, n, dd)", "- F * .18); dd.normalize(); vz = M[n].translation.z; ln = (tl(n) - hd(n)).length; low_ = min(.95, max(-1, (.09 - vz) / ln)); q_ = V((dd.x, dd.y, 0)); q_ = q_.normalized() if q_.length > .01 else -F; dd = q_ * math.sqrt(1 - low_ ** 2) + V((0, 0, low_)) if dd.z < low_ else dd; aim(M, n, dd)")): assert a_ in body, a_; body = body.replace(a_, b_)
exec("def THAN(''')
s += '''
DAU_ = []; TT_ = []
for i in range(50, 100):
    sc.frame_set(i); m = (arm.matrix_world @ bs['head'].matrix).to_3x3() @ REST['head'].to_3x3().inverted(); f = m @ V((0, -1, 0)); DAU_.append((int(math.degrees(math.atan2(f.x, -f.y))), int(math.degrees(math.asin(max(-1, min(1, f.z))))))); TT_.append(round((arm.matrix_world @ bs['pelvis'].head).z, 2))
print('CK dau nhin (ngang, doc)', DAU_[::3]); print('CK trong tam', TT_[::3])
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
'''
open('anims/riu/script/combo_07_vong.py', 'w', encoding='utf8').write(s)

t_ = open('anims/riu/script/combo_07_vong.py', encoding='utf8').read() + '''
E1 = lambda i: (sc.frame_set(i), [(b.name, np.array(arm.matrix_world @ b.head)) for b in bs])[1]
QU = np.array([[q for _, q in E1(i)] for i in range(48, 104)]); print('CK noi vong cm', round(np.abs(QU[2:4] - QU[52:54]).max() * 100, 2)); nm = [b.name for b in bs]; ac = np.linalg.norm(QU[2:] - 2 * QU[1:-1] + QU[:-2], axis=2) * 100
for n in ('pelvis', 'head', 'hand_l', 'hand_r', 'lowerarm_l', 'lowerarm_r', 'foot_l', 'foot_r'): print('CK giat', n, ac[:50, nm.index(n)].round().astype(int).tolist())
dg = bpy.context.evaluated_depsgraph_get(); print('CK san thap nhat cm', [round(min((sk.matrix_world @ v.co).z for v in sk.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices) * 100, 1) for i in (50, 67, 71, 80, 88) if sc.frame_set(i) is None])
'''
open('anims/riu/script/combo_07_vong.py', 'w', encoding='utf8').write(t_)
