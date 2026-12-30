"""a10_combo.py -- 5 don chem noi tiep AS_Combo1..5 (nguon anims/mocap/user_anim_slash). blender -b <blend co Armature> -P a10_combo.py -- <blend ra>
Khung 0 cua don N+1 = dung tu the don N o khung_noi (hong, chan, kiem), nen blend 0,1 s khong keo chan. Cuoi moi clip = AS_Idle khung 0."""
import sys, os
_o = sys.argv[sys.argv.index('--') + 1:]; OUTC = _o[0]; sys.argv = sys.argv[:sys.argv.index('--') + 1] + [OUTC, 'KHONG']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a10_v3 as Q
globals().update({k: v for k, v in Q.__dict__.items() if not k.startswith('__')})
_z = np.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'Mocap', 'user_anim_slash', 'user_anim_slash.npz')); MX2 = {k: Q.MX[k] for k in Q.MX.files}; MX2.update({k: _z[k] for k in _z.files}); Q.MX = MX2
YAW5 = -22.1; _r = np.array(rot(Z, YAW5)); c5 = 'C5 Sword And Shield Attack'                 # don 5 goc di cheo 22 do sang trai: xoay ca clip cho di thang
MX2['C5r|P'] = MX2[c5 + '|P'].astype(float) @ _r.T; MX2['C5r|D'] = _r @ MX2[c5 + '|D'].astype(float); MX2['C5r|H'] = MX2[c5 + '|H']; MX2['C5r|B'] = MX2[c5 + '|B']
LK = {}; mid_ = lambda A: (A.P['thigh_l'] + A.P['thigh_r']) / 2; IH = mid_(I0); eo = lambda u: math.sin(pi / 2 * max(0., min(1., u)))
class CShot(Shot):                                                       # hong the gioi: tu dang dau A -> nguon -> Idle da tien S
    def setup(s, A, S, wi, wo): s.A0, s.S, s.wi, s.wo = A, S, wi, wo; s.muot = True
    def hips(s, i): h = Shot.hips(s, i); return mid_(s.A0).lerp(h, s.wi(i)).lerp(IH + V((0, -s.S, 0)), 1 - s.wo(i))
    def loc(s, b, i):                                                      # hong: go vong xoay theo goc yaw lien tuc cua nguon (clip 5 xoay tron vong), khong di duong tat
        R_ = Shot.loc(s, b, i)
        if b != 'pelvis' or not getattr(s, 'xoay', None): return R_
        if not hasattr(s, 'YA'): f = s.m.d('Hips') @ np.array([0, -1., 0]); s.YS = np.degrees(np.unwrap(np.arctan2(f[:, 0], -f[:, 1]))); g = s.A0.loc['pelvis'] @ V((0, -1, 0)); s.YA = deg(math.atan2(g.x, -g.y))
        u = .6 * ss(i / s.xoay) + .4 * max(0, min(1, i / s.xoay)); y = float(s.at(s.YS, i)); y0 = float(s.at(s.YS, 0)); return rot(Z, y - y0 + (y0 - s.YA) * u) @ slerpm(s.A0.loc['pelvis'], rot(Z, s.YA - y) @ R_, u)
def flat_of(L, sf): a, p, y, toe, ct = L['feet'][sf](L['k']); F = a + V((0, L['go'](L['k']), 0)) - ankle(V((0, 0, 0)), p, y, sf); return F, p, y, ct
def travel(sh, n, A, S, adv=10.):
    d = IH.y - mid_(A).y; raw = np.array([mid_(A).y - sh.hips(i).y + d * ss(i / adv) for i in range(n + 1)]); k = np.hanning(9)[1:-1]; k /= k.sum(); sm = np.maximum.accumulate(np.convolve(np.pad(raw, 3, 'edge'), k, 'valid')); sm = (sm - sm[0]) / max(1e-6, sm[-1] - sm[0]) * S; return lambda i: float(np.interp(i, range(n + 1), sm))
def ket(name, ps, go, prev, k, feet, sh, LB, T, peak, nhan, chem_, extra=None):
    n = len(ps) - 1; ends = ({b: v[LK[prev]['k']] for b, v in CLOTH[prev].items()} if prev else C0_, C0_); CLOTH[name] = cloth(ps, False, {'cape': (2, 3, 4, 4), 'skirt_b': (2, 2, 2)}, {}, 0, ends=ends, floor=True); write(name, ps, False); a = bpy.data.actions[name]; r = range(n + 1)
    a['san'] = [float(go(i)) for i in r]; a['tien_cm'] = [round(go(i) * 100, 2) for i in r]; a['cao_cm'] = [round((P.off.z - I0.off.z) * 100, 2) for P in ps]; a['ngang_cm'] = [round((P.off.x - I0.off.x) * 100, 2) for P in ps]; a['khung_noi'] = k; a['khung_nhan_bam'] = nhan; nguon_khung(name, T, n)
    A = LK[prev]['A'] if prev else I0; v_ = rep('CB', name, ps, A, I0); fast = max(range(*peak), key=lambda i: v_[i]); a['nhanh_nhat'] = fast; a['chem'] = [fast + chem_[0], fast + chem_[1]]; print('CBK', name, 'n', n, 'dinh', fast, 'noi', k, 'tien', round(go(n) * 100, 1), 'tien tai noi', round(go(k) * 100, 1), 'ngang', list(a['ngang_cm'])[::4])
    tw = [P.info['tw'] for P in ps]; print('CBX', name, 'xoan cang/khung', [round((b - c + 180) % 360 - 180) for b, c in zip(tw[1:], tw)]); LK[name] = dict(A=ps[k], k=k, feet=feet, go=go, LB=LB(k), LBf=LB, T=T); return ps

# ---------- 1: AS_Slash da giao, rut lay da tu 14 con 12 khung ----------
def combo1(name='AS_Combo1', PK=12.):
    TK = (4.2, 6.0, 7.4, 4.0, 5.8, 7.4, 4.4); N0 = 44; T0 = tmap([(0, 20), (14, 49), (20, 61), (34, 87), (N0, 99)]); n = N0 - int(14 - PK); ph = lambda i: float(np.interp(i, [0, PK, n], [0, 14, N0])); q = lambda x: float(np.interp(x, [0, 14, N0], [0, PK, n])); T = lambda i: T0(ph(i))
    m0 = Mix('light slash'); lf = m0.p('LeftFoot')[40] * m0.s; sh = Shot('light slash', T, (FI['_l'][0].x - lf[0], FI['_l'][0].y - lf[1])); xs = np.linspace(0, n, 400); inv = lambda t: float(np.interp(t, [T(x) for x in xs], xs))
    w = lambda i: ss(ph(i) / 8.5) * (1 - ss((ph(i) - 26) / 18)); feet = idle_feet(sh, n, [n], [1.2, (inv(33.5), 17.5), inv(83)]); ps, drop = settle(n + 1, lambda i, d: body(sh, i, w(i), I0, d, feet), fixed=(0, n))
    wl = lambda i: ss(ph(i) / 9) * (1 - ss((ph(i) - 28) / 16)); left_track(ps, sh, wl, lambda i: I0, off=lambda i: (.06 + .22 * ss((ph(i) - 28) / 7), 0, 0), base=LBASE)
    H_ = [sh.hand(i) for i in range(n + 1)]; cl = lambda i: slerpm(ICR, clav_of(H_[i][0]), ss(ph(i) / 8) * ss((N0 - 1 - ph(i)) / 10)); clav_r(ps, cl); J = [i for i in range(n + 1) if 12 <= ph(i) < 26]; fw = lambda i: sh.dirs('Right', i)[1] * .085; ts = lambda i, a=20: (H_[i][1] * math.cos(rad(a)) + H_[i][2] * math.sin(rad(a))).normalized(); f = lambda L: [(q(k), v) for k, v in L]
    gk = f([(TK[6], (-.10, -.46, -.36)), (6.8, (.22, -.36, -.35)), (9.2, (.40, -.16, -.37))]) + [(j, H_[j][0] + fw(j)) for j in J] + f([(30, (-.44, -.16, .08)), (35.5, (-.37, -.33, -.26))])
    tk = f([(TK[0], (.36, -.80, -.48)), (TK[1], (.52, -.52, -.68)), (TK[2], (.60, .02, -.74)), (8.8, (.50, .64, -.55)), (10.2, (.55, .75, -.38)), (11.4, (.76, .50, -.40)), (12.5, (.90, .08, -.43)), (13.3, (.80, -.38, -.45))]) + [(j, ts(j, 20 * (1 - ss((ph(j) - 16) / 3)))) for j in J if ph(j) >= 13.9] + f([(30, (-.42, -.55, .72)), (35, (-.30, -.94, .06))])
    c = [int(q(x) + .5) for x in (19, 22, 25)]; ek = f([(TK[3], (-.95, -.05, .05)), (TK[4], (-.50, -.65, .55)), (TK[5], (.50, -.75, .45)), (9, (.88, -.35, .30))]) + [(j, H_[j][2]) for j in c] + f([(30, (-.75, .30, .10))])
    carry_track(ps, gk, tk, ek, I0, I0, cl, lambda i: 5.0 if 11 <= ph(i) <= 18 else .12, edge=(int(round(q(11))), int(round(q(17)))), el=el_src(sh, ps, lambda i: ss((ph(i) - 7) / 4) * (1 - ss((ph(i) - 25) / 8))))
    LB = lambda i: tuple(c0 + (c1 - c0) * wl(i) for c0, c1 in zip(LBASE, (16, -15, 5))); return ket(name, ps, lambda i: 0., None, 15, feet, sh, LB, T, (9, 18), 5, (-2, 2))

# ---------- khung chung cho don 2..5 ----------
def don(name, prev, clip, n, keys, org, S, win, wout, steps, right, k, peak, nhan, chem_=(-2, 2), hin=None, loff=(.10, 0, 0), adv=10., clear=.04, hold=1.2, lim=.985, xoay=None, lw=None):
    """org(L, m) -> goc nguon; steps(sh, L, inv) -> {sf: [(a, b, (x, y), yaw, goc nhac them truoc khi nhac chan)]}, phan tu dau dung cho A, cuoi la Idle; right(sh, H_, ts, fw, inv) -> gk, tk, ek, edge, wel, roll"""
    L = LK[prev]; A = L['A']; T = tmap(keys); m = Mix(clip); sh = CShot(clip, T, org(L, m)); xs = np.linspace(0, n, 600); inv = lambda t: float(np.interp(t, [T(x) for x in xs], xs)); wi = lambda i: eo(i / win); wo = lambda i: 1 - ss((i - wout) / (n - wout)); w = lambda i: wi(i) * wo(i)
    sh.xoay = xoay; sh.setup(A, S, (lambda i: ss(i / hin)) if hin else wi, wo); go = travel(sh, n, A, S, adv); feet = {}; st = steps(sh, L, inv)
    for sf in ('_l', '_r'):
        F, p0, y0, ct = flat_of(L, sf); print('CBF', name, sf, 'dau', [round(x * 100, 1) for x in F], 'goc %.0f yaw %.0f cham %s' % (p0, y0, ct)); con = []; b_ = lambda sf=sf: min(8, max(-8, sh.foot(sf, wout)[1])); q = st[sf]; FI_ = FI[sf]
        for j, (a, b, xy, yaw, up) in enumerate(q):
            if j == 0: P_ = lambda i, p0=p0, b=b, up=up: p0 + (up - p0) * ss((i - max(0, b - 2.5)) / (b - max(0, b - 2.5))); con.append((a, b, ((F.x, F.y), P_, y0)))
            elif j == len(q) - 1: con.append((a, b, ((FI_[0].x, FI_[0].y - S), 0., FI_[1])))
            else: con.append((a, b, (xy, (lambda i, b=b, up=up: up * ss((i - b + 2.5) / 2.5)), yaw)))
        feet[sf] = foot_plan(sh, sf, con, clear, .035, hold=hold)
    if os.environ.get('DBG'): [print('CHO', name, i, 'T %.0f' % T(i), 'go %.0f' % (go(i) * 100), 'hong', (np.array(sh.hips(i)) * 100).round(), *['%s %s tam %.2f' % (sf, (np.array(feet[sf](i)[0]) * 100).round(), (feet[sf](i)[0] - sh.hips(i)).length / LEG) for sf in feet]) for i in range(n + 1)]
    if xoay: f0_ = feet['_l']; feet['_l'] = lambda i: (lambda q: (q[0] + V((0, 0, .016 * ss((i - .8) / .3) * (1 - ss((i - 3) / 1.5)))),) + q[1:])(f0_(i)); f1_ = feet['_r']; feet['_r'] = lambda i: (lambda q: (q[0] + V((0, 0, .026 * ss((i - 4.2) / .8) * (1 - ss(i - 6)))),) + q[1:])(f1_(i))     # xoay nhanh: nang chan dang vung de nua khung khong lun san
    AA = lambda i: A if i <= win + .01 else I0; ps, drop = settle(n + 1, lambda i, d: body(sh, i, w(i), AA(i), d, feet, W={'hong': 1., **({'pelvis': wo(i) if i else 0.} if xoay else {})}, go=go(i)), lim=lim, fixed=(0, n)); print('CB ha', name, np.round(drop * 100, 1).tolist())
    L0 = L['LB']; LS = (16, -15, 5); lw = lw or win; wl = (lambda i: ss(i / lw) * wo(i)) if lw != win else w; left_track(ps, sh, wl, lambda i: A if i <= lw + .01 else I0, off=loff, base=lambda i: L0 if i <= lw + .01 else LBASE); LB = lambda i: tuple(c0 + (c1 - c0) * wl(i) for c0, c1 in zip(L0 if i <= lw else LBASE, LS))
    H_ = [sh.hand(i) for i in range(n + 1)]; cl = lambda i: slerpm(A.loc['clavicle_r'] if i <= win + .01 else ICR, clav_of(H_[i][0]), w(i)); clav_r(ps, cl); fw = lambda i: sh.dirs('Right', i)[1] * .085; ts = lambda i, a=20: (H_[i][1] * math.cos(rad(a)) + H_[i][2] * math.sin(rad(a))).normalized()
    if os.environ.get('DBG'): [print('TAY', name, i, 'T %.1f' % T(i), 'tay', (np.array(H_[i][0] + fw(i)) * 100).round(), 'mui', np.array(ts(i)).round(2), 'canh', np.array(H_[i][2]).round(2)) for i in range(n + 1)]; print('A', (rel_s(A) * 100)[:], [x[:] for x in sword_axes(A)], 'I0', (rel_s(I0) * 100)[:], [x[:] for x in sword_axes(I0)])
    gk, tk, ek, edge, wel, roll = right(sh, H_, ts, fw, inv); carry_track(ps, gk, tk, ek, A, I0, cl, roll, zmin=.10, edge=edge, el=el_src(sh, ps, wel)); return ket(name, ps, go, prev, k, feet, sh, LB, T, peak, nhan, chem_)
U = .932
def xy(sh, m_foot): return m_foot
def combo2():
    def org(L, m): F = flat_of(L, '_l')[0]; q = flat_feet({k: m.p(k) * m.s for k in m.B}, {k: m.d(k) for k in m.B}, m, False)['_l'][0][60]; return F.x - q[0], F.y - q[1]
    def steps(sh, L, inv): r = V(sh.FF['_r'][0][54]) + sh.org; return {'_l': [(0, 15.5, None, 0, 25), (24, n, None, 0, 0)], '_r': [(0, 1, None, 0, 12), (8.5, 24.5, (r.x, r.y + .12), float(sh.FF['_r'][2][54]), 10), (31.5, n, None, 0, 0)]}
    def right(sh, H_, ts, fw, inv): return ([(3, (-.36, .02, -.24)), (4.5, (-.32, -.06, -.26)), (7.6, (-.10, -.52, -.13)), (9, (-.05, -.60, -.09)), (12, (-.06, -.57, -.12)), (18, (-.18, -.42, -.30)), (24, (-.27, -.24, -.46))], [(3, (-.22, -.95, .16)), (4.5, (-.12, -.98, .10)), (7.5, (.02, -1, .04)), (12, (.02, -1, .03)), (18, (-.05, -.98, -.10)), (24, (-.12, -.92, -.35))], [], None, lambda i: 0., lambda i: .15)
    n = 34; return don('AS_Combo2', 'AS_Combo1', 'C2 Thrust Slash', n, [(0, 31), (7.5, 46), (12, 52), (n, 60)], org, .72, 4., 15., steps, right, 12, (4, 11), 5, adv=9.)
def combo3():
    def org(L, m): q = (m.p('LeftUpLeg')[52] + m.p('RightUpLeg')[52]) / 2 * m.s; h = mid_(L['A']); return h.x - q[0], h.y - .27 - q[1]
    def steps(sh, L, inv): l = V(sh.FF['_l'][0][52]) + sh.org; return {'_l': [(0, 1, None, 0, 25), (8.5, 28.5, (l.x, l.y), float(sh.FF['_l'][2][52]), 6), (34.5, n, None, 0, 0)], '_r': [(0, 19, None, 0, 14), (28, n, None, 0, 0)]}
    def right(sh, H_, ts, fw, inv): J = [i for i in range(4, 29)]; return ([(j, H_[j][0] + fw(j)) for j in J], [(j, ts(j)) for j in J], [(j, H_[j][2]) for j in J if not 7 <= j <= 13], (7, 13), lambda i: ss((i - 2) / 3) * (1 - ss((i - 22) / 7)), lambda i: 3. if 7 <= i <= 13 else .3)
    def thu(sh, H_, ts, fw, inv): J = [i for i in range(4, 15)]; return ([(j, H_[j][0] + fw(j)) for j in J] + [(16.5, (.43, .10, -.14)), (19, (.40, .00, -.19)), (22.5, (.26, -.26, -.25)), (26.5, (.02, -.42, -.32)), (31, (-.20, -.28, -.46))], [(j, ts(j)) for j in J] + [(16.5, (.78, .05, .62)), (19, (.66, -.25, .70)), (22.5, (.42, -.72, .55)), (26.5, (.16, -.97, .15)), (31, (-.06, -.95, -.30))], [(j, H_[j][2]) for j in J if not 7 <= j <= 13], (7, 13), lambda i: ss((i - 2) / 3) * (1 - ss((i - 14) / 5)), lambda i: 3. if 7 <= i <= 13 else .3)
    n = 36; nm = 'AS_Combo3'; chay = lambda r: don(nm, 'AS_Combo2', 'C3 Stable Sword Outward Slash', n, [(0, 34), (4.5, 41), (10.5, 53), (14, 60), (28, 92), (n, 106)], org, .50, 5., 20., steps, r, 14, (6, 14), 6, hin=9., adv=10.)
    cu = chay(right); Lc = dict(LK[nm]); moi = chay(thu); print('SPL3 lech ban 1', [round(max((a.P[b] - c.P[b]).length for b in BN if not b.startswith(('skirt', 'cape'))) * 100, 1) for a, c in zip(cu, moi)])     # khung 0..14 nguyen ban 1, tu 15 kiem di vong ngoai than
    ps = [sao(P) for P in cu[:15] + moi[15:]]; r_ = ket(nm, ps, Lc['go'], 'AS_Combo2', 14, Lc['feet'], None, Lc['LBf'], Lc['T'], (6, 14), 6, (-2, 2)); LK[nm] = Lc; return r_
def combo4():
    def org(L, m): F = flat_of(L, '_l')[0]; h = mid_(L['A']); q = flat_feet({k: m.p(k) * m.s for k in m.B}, {k: m.d(k) for k in m.B}, m, False)['_l'][0][66]; hx = m.p('Hips')[60][0] * m.s; return h.x - .10 - hx, F.y - q[1]
    def steps(sh, L, inv): r = V(sh.FF['_r'][0][78]) + sh.org; return {'_l': [(0, 14.5, None, 0, 25), (23, n, None, 0, 0)], '_r': [(0, .8, None, 0, 14), (6.8, 23.5, (r.x + .10, r.y), float(sh.FF['_r'][2][78]), 8), (31, n, None, 0, 0)]}
    def right(sh, H_, ts, fw, inv): J = [i for i in range(5, 15)]; return ([(3, (.24, .26, -.24))] + [(j, H_[j][0] + fw(j)) for j in J] + [(19, (-.46, -.12, -.22)), (25, (-.36, -.24, -.40))], [(3, (.72, .66, .10))] + [(j, ts(j)) for j in J if j >= 7] + [(19, (-.40, -.86, -.05)), (25, (-.22, -.92, -.30))], [(j, H_[j][2]) for j in J if j in (5, 12, 14)], (6, 11), lambda i: ss((i - 3) / 3) * (1 - ss((i - 13) / 6)), lambda i: 3. if 6 <= i <= 11 else .3)
    n = 34; return don('AS_Combo4', 'AS_Combo3', 'C4 Sword And Shield Slash', n, [(0, 58), (8.75, 75), (13, 83), (n, 92)], org, .78, 4., 15., steps, right, 13, (6, 13), 5, adv=9.)
def combo5():                                                            # ban 1 + rieng goc xoay hong trai deu 6 khung dau (ban 1 quay 122 do trong mot khung nen nua khung chan trai tut duoi san)
    def org(L, m): q = (m.p('LeftUpLeg')[12] + m.p('RightUpLeg')[12]) / 2 * m.s; h = mid_(L['A']); return h.x - q[0], h.y - q[1]
    def steps(sh, L, inv): l, r = [V(sh.FF[s][0][t]) + sh.org for s, t in (('_l', 20), ('_r', 45))]; return {'_l': [(0, .8, None, 0, 25), (5., 8.6, (l.x, l.y), float(sh.FF['_l'][2][20]), 30), (23, n, None, 0, 0)], '_r': [(0, 5., None, 0, 32), (9.8, 25, (r.x, r.y), float(sh.FF['_r'][2][45]), 10), (33, n, None, 0, 0)]}
    def right(sh, H_, ts, fw, inv): J = [i for i in range(3, 29)]; return ([(j, H_[j][0] + fw(j)) for j in J], [(j, ts(j)) for j in J], [(j, H_[j][2]) for j in J if not 9 <= j <= 15], (9, 15), lambda i: ss((i - 2) / 3) * (1 - ss((i - 22) / 8)), lambda i: 3. if 9 <= i <= 15 else .3)
    m = Mix('C5r'); n = 38; h = (m.p('LeftUpLeg') + m.p('RightUpLeg')) / 2 * m.s; S5 = float(h[12, 1] - h[78, 1]) + (IH.y - mid_(LK['AS_Combo4']['A']).y); nm = 'AS_Combo5'
    chay = lambda x, st: don(nm, 'AS_Combo4', 'C5r', n, [(0, 12), (12.5, 37), (23, 58), (n, 78)], org, S5, 3., 23., st, right, 26, (9, 16), 12, adv=12., xoay=x, lw=x and 13.)
    def st0(sh, L, inv): q = steps(sh, L, inv); q['_r'][0] = (0, 5.) + q['_r'][0][2:]; return q
    cu = chay(None, st0); Lc = LK[nm]; moi = chay(6., steps); f7 = 7                          # tu khung 7: nguyen ban 1; khung 0..6: hong moi, tay trai di deu tu the noi toi tay cua ban 1 o khung 7
    lech = [round(max((cu[i].P[b] - moi[i].P[b]).length for b in BN if not b.startswith(('skirt', 'cape')) and b not in ARML) * 100, 1) for i in range(n + 1)]; print('SPL lech than, chan, tay phai so voi ban 1', lech)
    for i in range(1, f7):
        P = moi[i]; u = i / f7; u = .5 * u + .5 * ss(u)
        for b in ARML: P.loc[b] = slerpm(cu[0].loc.get(b, I3), cu[f7].loc.get(b, I3), u)
    ps = [sao(P) for P in moi[:f7] + cu[f7:]]; return ket(nm, ps, Lc['go'], 'AS_Combo4', 26, Lc['feet'], None, Lc['LBf'], Lc['T'], (9, 16), 12, (-2, 2))
def sao(P): Q_ = Pose(); Q_.loc = {b: v.copy() for b, v in P.loc.items() if not b.startswith(('skirt', 'cape'))}; Q_.lo = {b: v.copy() for b, v in P.lo.items()}; Q_.off = P.off.copy(); Q_.info = dict(P.info); Q_.fk(BN); return Q_

# ---------- dam ban 2: phan 0..15 dung moi, ket thuc dung tu the khung_noi cu; phan thu ve giu nguyen ban 1 ----------
class Dam(CShot):
    SH = {'pelvis': .35, 'spine_01': .55, 'spine_02': .75, 'chest': 1., 'neck': .5, 'head': .15}
    def loc(s, b, i):
        def ab(c): p = next(p_ for b_, c_, p_ in TRK if b_ == c); return Shot.loc(s, c, i) if p is None else ab(next(b_ for b_, c_, p_ in TRK if c_ == p)) @ Shot.loc(s, c, i)
        ln, yw = s.them(i); W_ = lambda c: rot(X, ln * s.SH[c]) @ rot(Z, yw * s.SH[c]) @ ab(c); p = next(p_ for b_, c_, p_ in TRK if b_ == b); return W_(b) if p is None else W_(next(b_ for b_, c_, p_ in TRK if c_ == p)).transposed() @ W_(b)
    def hips(s, i): return s.hk(i)
def dam2(name='AS_Combo2'):
    old, L1 = CL2['ps'], LK['AS_Combo1']; A, B_ = L1['A'], old[12]; oa = bpy.data.actions[name]; ot = list(oa['san']); k, PK = 15, 8.6; D2 = eval(os.environ.get('D2', '.95')); n = k; T = tmap([(0, 25), (3.2, 31), (PK, 48), (11, 51), (n, 52)]); clip = 'C2 Thrust Slash'; sh = Dam(clip, T); sh.muot = False; sh.A0 = A
    ha, hb = mid_(A), mid_(B_) + V((0, -D2, 0)); L2 = dict(k=12, feet=CL2['feet'], go=CL2['go']); fa, fb = {sf: flat_of(L1, sf) for sf in FI}, {sf: flat_of(L2, sf) for sf in FI}; print('DAM hong dau', ha[:], 'cuoi', hb[:], 'chan dau', [fa[s_][0][:] for s_ in fa], 'cuoi', [fb[s_][0][:] for s_ in fb])
    yf = fb['_r'][0].y - D2; HK = eval(os.environ.get('HK', '(.05, -.07, .44, -.17, .38)')); sh.hk = vk0([(0, ha), (3, ha + V((-.03, HK[0], HK[1]))), (PK, V((hb.x * .7 + ha.x * .3, yf + HK[2], hb.z + HK[3]))), (11, V((hb.x, yf + HK[4], hb.z + HK[3] + .01))), (n, hb)]); LN = eval(os.environ.get('LN', '(-4, 20, -14, 14)')); sh.them = lambda i: (hermite([(0, 0), (3, LN[0]), (PK, LN[1]), (11, LN[1]), (n, 0)], i, 0., 0.), hermite([(0, 0), (3, LN[2]), (PK, LN[3]), (11, LN[3]), (n, 0)], i, 0., 0.))
    wi, wo = lambda i: ss(i / 3.), lambda i: 1 - ss((i - 11) / (n - 11)); w = lambda i: wi(i) * wo(i); raw = np.array([ha.y - sh.hips(i).y for i in range(n + 1)]); raw = np.maximum.accumulate(np.maximum(raw, 0)); q = np.linspace(0, 1, n + 1); d = D2 - raw[-1]; e = np.array([ss((i - 2) / (PK - 2)) for i in range(n + 1)]); sm = np.maximum.accumulate(raw + d * e); vv = np.gradient(sm); vv[0] = 0; sm = np.r_[0, np.cumsum((vv[1:] + vv[:-1]) / 2)]; vv = vv * D2 / sm[-1]; sm = sm * D2 / sm[-1]; go = lambda i: float(np.interp(i, range(n + 1), sm)); feet = {}     # toc do capsule la goc, quang duong la tich phan hinh thang cua no
    for sf, a, b, up in (('_r', 3.2, 8.3, 14), ('_l', 11., 14.6, 38)):
        F, p0, y0, _ = fa[sf]; G, p1, y1, _ = fb[sf]; f = 5 if sf == '_l' else b; a0 = a - (5. if sf == '_l' else 2.5); feet[sf] = foot_plan(sh, sf, [(0, a, ((F.x, F.y), (lambda i, p0=p0, a=a, a0=a0, up=up: p0 + (up - p0) * ss((i - a0) / (a - a0) / (.6 if a > 9 else 1))), y0)), (b, n, ((G.x, G.y - D2), 0., y1))], .04, .05 if sf == '_r' else .02, hold=1.)
    AA = lambda i: A if i <= 3.01 else B_; ps, drop = settle(n + 1, lambda i, d: body(sh, i, w(i), AA(i), d, feet, W={'hong': 1.}, go=go(i)), lim=.985, fixed=(0, n)); print('DAM ha', np.round(drop * 100, 1).tolist(), 'go', np.round(sm * 100, 1).tolist())
    LA, LS, LBb = L1['LB'], (16, -15, 5), CL2['LBf'](12); left_track(ps, sh, w, AA, off=(.10, 0, 0), base=lambda i: LA if i <= 3.01 else LBb); cd = lambda i: V((0, 0, 0)); H_ = [sh.hand(i) for i in range(n + 1)]
    GK = eval(os.environ.get('GK', '[(3.8, (-.17, .11, -.33)), (5.3, (-.18, .06, -.31)), (6.9, (-.10, -.28, -.18)), (8.5, (.01, -.66, -.03)), (11, (.01, -.66, -.03))]')); gk = [(a, V(v)) for a, v in GK]; cl = lambda i: slerpm(A.loc['clavicle_r'] if i <= 3.01 else B_.loc['clavicle_r'], clav_of(vk0([(0, rel_s(A))] + gk + [(n, rel_s(B_))])(i)), w(i)); clav_r(ps, cl)
    carry_track(ps, gk, eval(os.environ.get('TKD', '[(1.8, (-.55, -.74, .39)), (3.7, (-.32, -.92, .22)), (5.5, (-.13, -.99, .09)), (7., (-.03, -1, .04)), (8.5, (.02, -1, .03)), (11, (.02, -1, .02))]')), [], A, B_, cl, lambda i: .15, zmin=.10)
    rv = []
    for P in old[13:]: Q_ = Pose(); Q_.loc = {b: v.copy() for b, v in P.loc.items() if not b.startswith(('skirt', 'cape'))}; Q_.lo = {b: v.copy() for b, v in P.lo.items()}; Q_.off = P.off.copy(); Q_.info = dict(P.info); Q_.fk(BN); rv.append(Q_)
    dm = max(((ps[k].P[b] - old[12].P[b]).length * 100, b) for b in BN if b in ps[k].P and not b.startswith(('skirt', 'cape'))); print('DAM khung_noi truoc khi ghim', dm); P = old[12]; Q_ = Pose(); Q_.loc = {b: v.copy() for b, v in P.loc.items() if not b.startswith(('skirt', 'cape'))}; Q_.lo = {b: v.copy() for b, v in P.lo.items()}; Q_.off = P.off.copy(); Q_.info = dict(P.info); Q_.fk(BN); ps[k] = Q_
    TG = [(P.P['Sword_R'] + sword_axes(P)[0] * SW_TIP) - V((0, go(i), 0)) for i, P in enumerate(ps)]; print('DAM mui TG m/s', [round((b - a).length * 30, 1) for a, b in zip(TG, TG[1:])]); print('DAM duoi tay %', [round((P.P['hand_r'] - P.P['upperarm_r']).length / (UL('_r') + FL('_r')) * 100) for P in ps], 'kiem lech cang tay', [round(deg((P.P['hand_r'] - P.P['lowerarm_r']).angle(sword_axes(P)[0]))) for P in ps])
    ps = ps + rv; N_ = len(ps) - 1; ot = [x - ot[12] for x in ot]; gg = lambda i: go(i) if i <= k else D2 + float(np.interp(i - k + 12, range(len(ot)), ot)); T2 = lambda i: T(i) if i <= k else CL2['T'](i - k + 12); KC = CL2['ps']; dm = max((ps[k].P[b] - old[12].P[b]).length for b in BN if b in ps[k].P and not b.startswith(('skirt', 'cape'))); print('DAM khung_noi lech ban 1 (cm)', round(dm * 100, 4))
    keep = dict(LK[name]); ket(name, ps, gg, 'AS_Combo1', k, feet, sh, lambda i: LBb, T2, (6, 11), 6, (-2, 2)); a_ = bpy.data.actions[name]; sp_ = [0] + [(b - a).length * 15 for a, b in zip(TG, TG[2:])]; f_ = max(range(5, 10), key=lambda i: sp_[i]); a_['nhanh_nhat'] = f_; vo = np.gradient(np.array(ot)); a_['v_cms'] = [round(float(x) * 3000, 1) for x in np.r_[vv[:k], (vv[k] + vo[12]) / 2, vo[13:]]]; a_['chem'] = [f_ - 1, f_ + 2]; print('DAM dinh TG', f_, [round(x, 1) for x in sp_]); LK[name] = keep; return ps
CL2 = {}
if __name__ == '__main__':
    import time
    for f in [globals()['combo' + c] for c in os.environ.get('CB', '12345')]: t0 = time.time(); r_ = f(); CL2.update(ps=r_, **{q: LK['AS_Combo2'][q] for q in ('feet', 'go', 'LBf', 'T')}) if f is combo2 else None; print('GIAY', f.__name__, round(time.time() - t0, 1)); sys.stdout.flush()
    if CL2 and os.environ.get('DAM', '1') == '1': dam2()
    bpy.ops.wm.save_as_mainfile(filepath=OUTC, compress=True)
