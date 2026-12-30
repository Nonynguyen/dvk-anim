s = open('anims/riu/script/combo_04_xuong.py', encoding='utf8').read()
def thay(a, b, n=1): global s; assert s.count(a) >= 1, a[:60]; s = s.replace(a, b)
i = s.index("# ---------- du lieu"); j = s.index("def loc(A_")
s = '"""Ap xuong 3D mot vong (anims/riu/tmp/xuong_b/x3d.npz) vao nhan vat cam riu, 3 vong, vong giua la vong chuan. Ra anims/riu/tmp/vong/Combo.blend + riu.npz"""\n' + s[s.index('\n') + 1:i] + '''# ---------- du lieu: 3 vong x 50 khung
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
''' + s[j:]
thay("(66.5, 91.5, 151.5)", "[T0 + 50 * k_ + h_ for k_ in range(3) for h_ in (21., 38.5)]")
i = s.index("GD = .125\n"); j = s.index("def chan(t)"); s = s[:i] + "GD = .125\n" + s[j:]
i = s.index("DT = .5; TG_"); j = s.index("ip = lambda t, A_:"); s = s[:i] + '''TG_ = TT; root = []
for t in TT: i = VG[int(t - T0)]; o, y, Rp = chan(t); root.append((P3[i, 9] + P3[i, 12]) / 2 - np.array(Rp @ ((hd('thigh_l') + hd('thigh_r')) / 2 - hd('pelvis'))))
root = np.array(root); FP = {'l': P3[VG, 14].copy(), 'r': P3[VG, 11].copy()}; [np.maximum(v[:, 2], GD, out=v[:, 2]) for v in FP.values()]
root = ga(np.array([her(x, TT, root) for x in LG]), np.full(len(LG), .5))[::4]
''' + s[j:]
thay("sgm(3.5, 3.0)", "sgm(5., 5.)"); thay("sgm(3.0, 3.0)", "sgm(4.5, 4.5)")
thay("zH = -.10", "zH = .27")
i = s.index("def LAT("); j = s.index("def solve(t, full=True)"); s = s[:i] + "def LAT(s, t): p = (t - T0) % 50; f = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x))); return f((p - 22.2) / 2.6) * (1 - f((p - 34.8) / 2.4)) if s == 'r' else 0\n" + s[j:]
i = s.index("g = np.array(g); g[0] +="); j = s.index("on = np.clip(hs(t, ON"); s = s[:i] + s[j:]
thay("O = c_ + Cm @ V(y_[:3]) + V((0, 0, NANG(t)))", "O = V(hs(t, GOC, .7, .3))")
thay("1 if s == 'l' and 76 < t < 94 else H['on'][s]", "H['on'][s]")
thay('replace("anims/riu/tmp/slash/", "anims/riu/tmp/slash2/")', 'replace("anims/riu/tmp/slash/", "anims/riu/tmp/vong/")')
thay('exec("def THAN(', '''for a_, b_ in (("if vz + dd.z * ln < .015: dd.z = max(-1, (.015 - vz) / ln)", "if vz + dd.z * ln < .07: dd.z = min(1, max(-1, (.07 - vz) / ln))"), ("- F * .18); aim(M, n, dd)", "- F * .18); dd.normalize(); vz = M[n].translation.z; ln = (tl(n) - hd(n)).length; low_ = min(.95, max(-1, (.09 - vz) / ln)); q_ = V((dd.x, dd.y, 0)); q_ = q_.normalized() if q_.length > .01 else -F; dd = q_ * math.sqrt(1 - low_ ** 2) + V((0, 0, low_)) if dd.z < low_ else dd; aim(M, n, dd)")): assert a_ in body, a_; body = body.replace(a_, b_)
exec("def THAN(''')
s += '''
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
