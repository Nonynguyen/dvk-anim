# sua co tay: nam cheo trong long ban tay + khuyu chon theo tam xoan that cua cang tay
p='anims/riu/script/combo_07_vong.py'; s=open(p,encoding='utf8').read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
R("            W[s] = (g_ - H[s] @ GR[s])","            fg = (H[s] @ f0).normalized(); go_ = fg.angle(e); tr_ = fg.cross(e)\n            if tr_.length > 1e-4: H[s] = Mx.Rotation(max(0, min(rad(38), go_ - rad(12))) + .7 * max(0, go_ - rad(50)), 3, tr_.normalized()) @ H[s]      # can nam cheo trong long ban tay\n            W[s] = (g_ - H[s] @ GR[s])")
R("np.array(Ci @ (c1 - c_))))","np.array(Ci @ (c1 - c_)), {s: np.array(Ci @ (Z * (-1 if LAT(s, t) > .5 else 1))) for s in 'lr'}, dict(ONs)))")
R("for (Ci_, S_, W_, a0_, a1_), po in","for (Ci_, S_, W_, a0_, a1_, T_, on_), po in")
R("        CP.append(k_ + .25 * TH_ ** 2","        fa = W0 - E; fa = fa / np.linalg.norm(fa, axis=1)[:, None]; pp = lambda x: x - fa * (x * fa).sum(1)[:, None]; n_ = pp(-d_); n_ /= np.linalg.norm(n_, axis=1)[:, None] + 1e-9; z_ = pp(np.broadcast_to(T_[s_], fa.shape)); m2 = np.linalg.norm(z_, axis=1); xo = np.arctan2((np.cross(n_, z_) * fa).sum(1), (n_ * z_).sum(1)); k_ = k_ + on_[s_] * m2 * XO * np.maximum(0, np.abs(xo) - rad(50)) ** 2\n        CP.append(k_ + .08 * TH_ ** 2")
R("TH_ = np.radians(np.arange(-130, 131, 10))","XO = 12.; TH_ = np.radians(np.arange(-130, 131, 10))")
open(p,'w',encoding='utf8').write(s)
# ---- lan 2: huong ngon quanh can (phi) + khuyu (theta) chon cung luc, lien tuc ca vong
s=open(p,encoding='utf8').read()
R("            Rn = Mx((a0, f0, a0.cross(f0))); H[s] =","            if NGON is not None: f1 = Cm @ V([np.interp(t, LG, NGON[s][:, c]) for c in range(3)]); f1 = (f1 - Z * f1.dot(Z)).normalized()\n            Rn = Mx((a0, f0, a0.cross(f0))); RG[s] = np.array(Rn @ GR[s]); H[s] =")
R("def solve(t, full=True):","NGON = None; RG = {}\ndef solve(t, full=True):")
R("for s in 'lr'}, dict(ONs)))","for s in 'lr'}, dict(ONs), {s: np.array(Ci @ (O + Z * SL[s] - c_)) for s in 'lr'}))")
R("T_, on_), po in","T_, on_, g_), po in")
i=s.index("for c, s_ in ((0, 'l'), (3, 'r')):\n    CP = []"); j=s.index("CUOI = ga(CUOI, sgm(1.8, 1.0))")
blk=s[i:j]
a=blk.index("        fa = W0 - E;"); b=blk.index("        CP.append("); c=blk.index("    CP = np.array(CP)")
new='''        kC, aB, bB = len(CP), BAS[s_][0][len(CP)], BAS[s_][1][len(CP)]; T0 = T_[s_]; f_ = np.cos(PH_)[:, None] * aB + np.sin(PH_)[:, None] * bB; e0 = g_[s_] - S0; e0 = e0 / np.linalg.norm(e0)
        go = np.arccos(np.clip(f_ @ e0, -1, 1)); tr3 = np.cross(f_, e0); tr3 /= np.linalg.norm(tr3, axis=1)[:, None] + 1e-9; am = np.clip(go - rad(12), 0, rad(38)) + .7 * np.maximum(0, go - rad(50)); rot = lambda x: x * np.cos(am)[:, None] + np.cross(tr3, x) * np.sin(am)[:, None] + tr3 * (tr3 * x).sum(1)[:, None] * (1 - np.cos(am))[:, None]
        f2 = rot(f_); T2 = rot(np.broadcast_to(T0, f_.shape)); r = RG[s_]; Wp = g_[s_] - (T2 * r[0] + f2 * r[1] + np.cross(T2, f2) * r[2]); v = Wp - S0; Lr = np.linalg.norm(v, axis=1); u2 = v / Lr[:, None]; L2 = np.minimum(Lr, (la_ + lb_) * .998); cc2 = (la_ ** 2 + L2 ** 2 - lb_ ** 2) / (2 * la_ * L2); hh = la_ * np.sqrt(np.maximum(0, 1 - cc2 ** 2))
        dd = d_[None] - u2[:, None] * (d_ @ u2.T).T[:, :, None]; dd /= np.linalg.norm(dd, axis=2)[:, :, None] + 1e-9; E2 = S0 + u2[:, None] * (la_ * cc2)[:, None, None] + dd * hh[:, None, None]; fa = Wp[:, None] - E2; fa /= np.linalg.norm(fa, axis=2)[:, :, None]; pp = lambda x: x - fa * (x * fa).sum(2)[:, :, None]
        n_ = pp(-dd); z_ = pp(np.broadcast_to(T2[:, None], fa.shape)); m2 = np.linalg.norm(z_, axis=2); xo = np.arctan2((np.cross(n_, z_) * fa).sum(2), (n_ * z_).sum(2)); bn = np.arccos(np.clip((fa * f2[:, None]).sum(2), -1, 1)); dai = np.maximum(0, Lr - (la_ + lb_) * .985)
        KA = on_[s_] * (XO * m2 * np.maximum(0, np.abs(xo) - rad(55)) ** 2 + .15 * xo ** 2 + 6 * np.maximum(0, bn - rad(35)) ** 2 + .3 * bn ** 2 + 1.5 * np.maximum(0, go - rad(50))[:, None] ** 2) + 400 * dai[:, None] ** 2
'''
blk=blk[:a]+new+blk[b:c].replace("CP.append(k_ +","CP.append(KA + (k_ +").replace("/ .1)); PO_",  "/ .1))[None]); PO_")+'''    dp = (PH_[:, None] - PH_[None] + math.pi) % (2 * math.pi) - math.pi; tp = 22 * dp ** 2; tt = 14 * (TH_[:, None] - TH_[None]) ** 2; C_ = CP[0]; BK = []
    for k in range(1, len(CP)):
        m1 = C_[:, :, None] + tt[None]; b1 = m1.argmin(1); C1 = m1.min(1); m3 = C1[:, None, :] + tp[:, :, None]; b3 = m3.argmin(0); C_ = m3.min(0) + CP[k]; BK.append((b1, b3))
    i, j = np.unravel_index(C_.argmin(), C_.shape); du = [(i, j)]
    for b1, b3 in BK[::-1]: i = b3[i, j]; j = b1[i, j]; du.append((i, j))
    du = du[::-1]; CUOI[:, c:c + 3] = [PO_[k][j] for k, (_, j) in enumerate(du)]; ph = np.unwrap(PH_[[i for i, _ in du]]); ph = ga(ph[:, None], sgm(1.6, 1.1))[:, 0]; NG_[s_] = np.cos(ph)[:, None] * BAS[s_][0] + np.sin(ph)[:, None] * BAS[s_][1]; print('CK phi', s_, np.degrees(ph)[200:400:8].astype(int).tolist()); print('CK khuyu quay', s_, np.degrees(TH_[[j for _, j in du]])[200:400:8].astype(int).tolist())
'''
pre='''PH_ = np.radians(np.arange(0, 360, 12)); BAS = {}; NG_ = {}; N1 = 200
for s_ in 'lr':                                              # he truc quanh can, van chuyen song song, khep kin moi vong
    Zt = np.array([x[5][s_] for x in PHU]); a = np.cross(Zt[0], [0, 0, 1.]); a /= np.linalg.norm(a); A_ = [a]
    for z in Zt[1:]: a = a - z * (a @ z); a = a / np.linalg.norm(a); A_.append(a)
    A_ = np.array(A_); B_ = np.cross(Zt, A_); h0 = math.atan2(A_[400] @ B_[200], A_[400] @ A_[200]); w_ = -h0 * np.arange(len(Zt)) / N1; BAS[s_] = (np.cos(w_)[:, None] * A_ + np.sin(w_)[:, None] * B_, np.cos(w_)[:, None] * B_ - np.sin(w_)[:, None] * A_); print('CK khep', s_, round(math.degrees(h0)), round(float(np.abs(BAS[s_][0][400] - BAS[s_][0][200]).max()), 4))
'''
fn="def CHON():\n"+"".join("    "+l+"\n" if l.strip() else "\n" for l in (pre+blk).rstrip("\n").split("\n"))+"    return NG_\nNGON = CHON()\n"
s=s[:i]+fn+s[j:]
open(p,'w',encoding='utf8').write(s)
