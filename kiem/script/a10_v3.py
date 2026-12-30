"""a10_v3.py -- bo clip v3 dung tu clip chu du an cung cap (anims/mocap/user_anim). Chay: blender -b <blend co Armature> -P a10_v3.py -- <blend ra> [Walk,Run,...]
Dung lai Idle, ban tay, vai va cach khoa chan cua a10_clips / a10_gait; nguon chuyen dong thay hoan toan."""
import sys, os
_av = sys.argv[sys.argv.index('--') + 1:]; OUT3 = _av[0]; WANT3 = _av[1].split(',') if len(_av) > 1 else ['Walk', 'Run', 'Slash', 'Trans', 'Move', 'Plant', 'Heavy', 'Jump']
sys.argv = sys.argv[:sys.argv.index('--') + 1] + [OUT3, 'Idle', 'NOSAVE']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a10_clips import *
import a10_clips as K, a10_gait as GT
MX = np.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'Mocap', 'user_anim', 'user_anim.npz'))
LEG = ((H['calf_l'] - H['thigh_l']).length + (H['foot_l'] - H['calf_l']).length); TRK = (('pelvis', 'Hips', None), ('spine_01', 'Spine', 'Hips'), ('spine_02', 'Spine1', 'Spine'), ('chest', 'Spine2', 'Spine1'), ('neck', 'Neck', 'Spine2'), ('head', 'Head', 'Neck'))
class Mix:                                                              # clip nguon, da nhan ti le chan
    def __init__(s, clip):
        s.B = list(MX[clip + '|B']); s.H = MX[clip + '|H'].astype(float); ix = s.B.index; h = lambda k: s.H[ix(k)]; s.src_leg = np.linalg.norm(h('LeftLeg') - h('LeftUpLeg')) + np.linalg.norm(h('LeftFoot') - h('LeftLeg')); s.s = LEG / s.src_leg
        s.P = MX[clip + '|P'].astype(float); s.D = MX[clip + '|D'].astype(float); s.n = len(s.P); s.ank0 = h('LeftFoot')[2]
    def p(s, k): return s.P[:, s.B.index(k)]
    def d(s, k): return s.D[:, s.B.index(k)]
    def loc(s, c, p): return s.d(c) if p is None else np.swapaxes(s.d(p), 1, 2) @ s.d(c)
SOLE = {sf: H['ball' + sf] - H['foot' + sf] for sf in ('_l', '_r')}; WPV = lambda p: ss((p + 4) / 8)
def ankle(F, p, yaw, sf):                                              # F = co chan cua ban chan PHANG ao; goc duong nhac got quanh mui, goc am nhac mui quanh got
    Y_, R_ = rot(Z, yaw), rot(Z, yaw) @ rot(X, p); w = WPV(p); return F + (Y_ @ SOLE[sf] - R_ @ SOLE[sf]) * w + (Y_ @ HEEL - R_ @ HEEL) * (1 - w)
def flat_feet(P, D, m, steep):
    """nguon -> {sf: (F n x 3, goc, yaw)}; mui va got giay di dung theo mui va got nguon nen khong can ghep voi mo hinh cham dat"""
    out = {}
    for sd, sf in (('Left', '_l'), ('Right', '_r')):
        a, b, Df = P[sd + 'Foot'], P[sd + 'ToeBase'], D[sd + 'Foot']; f = Df @ np.array([0, -1., 0]); p = np.degrees(np.unwrap(np.arctan2(-f[:, 2], -f[:, 1]))) if steep else np.degrees(np.arcsin(np.clip(-f[:, 2], -1, 1))); y = np.degrees(np.unwrap(np.arctan2(f[:, 0], -f[:, 1]))) if not steep else np.zeros(len(a))
        if not steep:                                                    # ban chan gan dung dung thi yaw khong xac dinh: lam muot co trong so cos^3 cua goc nhac
            wt = np.maximum(np.cos(np.radians(p)), .02)**3; y0_ = y.copy(); xs = np.arange(len(y)); hi = np.clip((np.abs(p) - 30) / 20, 0, 1); ys = np.array([(np.exp(-((xs - i) / 5.)**2) * wt * y0_).sum() / (np.exp(-((xs - i) / 5.)**2) * wt).sum() for i in xs]); y = y0_ * (1 - hi) + ys * hi
        to = (m.H[m.B.index(sd + 'ToeBase')] - m.H[m.B.index(sd + 'Foot')]) * m.s; he = np.array([0, .050, -m.ank0]) * m.s; h = a + Df @ he; c, s_ = np.cos(np.radians(y)), np.sin(np.radians(y)); ry = lambda v: np.stack([c * v[0] - s_ * v[1], s_ * v[0] + c * v[1], np.full(len(c), v[2])], 1); w = np.array([WPV(x) for x in p])[:, None]
        out[sf] = ((b - ry(to)) * w + (h - ry(he)) * (1 - w) + np.array([0, 0, AZ - m.ank0 * m.s]), p, y)
    return out
class MCycle(Cycle):
    """chu ky lap: ev = khung (thap phan) chan trai cham, chan phai cham, trai cham lai (60 fps)"""
    def __init__(s, clip, ev):
        m = s.m = Mix(clip); n = m.n - 1; adv = m.p('Hips')[-1] - m.p('Hips')[0]; adv[2] = 0; tile = lambda a, ad=0: np.concatenate([a[:-1] + ad * k for k in range(3)]); O = {}
        P = {k: tile(m.p(k), adv) * m.s for k in m.B}; hp = P['Hips']; O['hip'] = hp.copy(); D = {k: np.concatenate([m.d(k)[:-1]] * 3) for k in m.B}
        for b, c, p in TRK: r = D[c] if p is None else np.swapaxes(D[p], 1, 2) @ D[c]; O['r_' + b] = B.log(r)
        for sd in ('Left', 'Right'):
            for k in ('UpLeg', 'Leg', 'Foot', 'ToeBase', 'Arm', 'ForeArm', 'Hand'): O[sd + k] = P[sd + k] - hp
            f = D[sd + 'Foot'] @ np.array([0, -1., 0]); O[sd + 'pitch'] = np.degrees(np.unwrap(np.arctan2(-f[:, 2], -f[:, 1]))); O[sd + 'yaw'] = np.degrees(np.arctan2(f[:, 0], -f[:, 1])); u, w = O[sd + 'ForeArm'] - O[sd + 'Arm'], O[sd + 'Hand'] - O[sd + 'ForeArm']; O[sd + 'udir'], O[sd + 'fdir'] = unit(u), unit(w)
        for sf, (F, p, y) in flat_feet(P, D, m, True).items(): O['F' + sf] = F; O['p' + sf] = p
        O['mid'] = (O['LeftUpLeg'] + O['RightUpLeg']) / 2 + hp; a = np.arange(ev[0], ev[2] + 1e-6, (ev[2] - ev[0]) / 240); g = lambda v: np.interp(a, np.arange(len(v)), v) if v.ndim == 1 else np.stack([np.interp(a, np.arange(len(v)), v[:, i]) for i in range(v.shape[1])], -1); O = {k: g(v) for k, v in O.items()}
        s.O = O; s.first = 'L'; s.ev = [0, (ev[1] - ev[0]) / (ev[2] - ev[0]) * 240, 240]; s.stride = O['hip'][-1, 1] - O['hip'][0, 1]; s.T = (ev[2] - ev[0]) / 60; fr = np.arange(241) / 240; s.oz = float(np.mean(O['mid'][:, 2] / m.s - m.ank0) * m.s + AZ - H['thigh_l'].z)
        for k, v in O.items(): O[k] = v - (v[-1] - v[0]) * (fr - .5).reshape((-1,) + (1,) * (v.ndim - 1))
        s.ax = float(np.mean([abs((O[sd + 'Foot'] + O['hip'] - O['hip'].mean(0))[:, 0].mean()) for sd in ('Left', 'Right')])); s.toe = float(np.mean([np.median(O['Leftyaw']), -np.median(O['Rightyaw'])]))
        print('NGUON %s ti le %.3f chu ky %.3f s sai buoc %.3f m toc do %.1f cm/s oz %.3f nua buoc ngang %.3f mui chan %.1f' % (clip, m.s, s.T, abs(s.stride), abs(s.stride) / s.T * 100, s.oz, s.ax, s.toe), 'goc ban chan', [round(float(x)) for x in O['Leftpitch'][::12]])
    def feet(s, N, v, G):
        T = N / FPS; vT = v * T; M = 240; q = np.arange(M) / M; hm = s.O['hip'].mean(0); tab = {}
        for sf, o in (('_l', 0.), ('_r', .5)):
            F = s('F' + sf, q + o) - np.array([hm[0], hm[1], 0]); p = s('p' + sf, q + o); vy = (np.roll(F[:, 1], -2) - np.roll(F[:, 1], 2)) * M / 4; ok = (np.abs(vy - vT) < .16 * vT) & (q < .7); c_ = np.where(ok)[0]; zc = float(np.median(F[c_[:max(3, len(c_) // 2)], 2])); ok &= np.abs(F[:, 2] - zc) < G.get('zc', .014); a = int(np.argmax(ok)); b = a
            while b + 1 < M and ok[b + 1]: b += 1
            z0 = float(np.median(F[a:b + 1, 2])) - AZ; F[:, 2] -= z0; pf = float(np.median(p[a:a + max(2, (b - a) // 2)])); pf = pf if abs(pf) < 8 else 0; p = p - pf; yy = float(np.median(F[a:b + 1, 1] - vT * q[a:b + 1])); xx = float(np.median(F[a:b + 1, 0])); tab[sf] = [q, F, p, a, b, yy, xx]
        y0 = np.mean([t[5] for t in tab.values()])
        if os.environ.get('DBG'):
            for sf, (q, F, p, *_r) in tab.items(): vy = (np.roll(F[:, 1], -2) - np.roll(F[:, 1], 2)) * M / 4; [print('PHA', round(v, 2), sf, round(i / M, 3), 'vy/vT %.2f' % (vy[i] / vT), 'z %.1f' % ((F[i, 2] - AZ) * 100), 'goc %.0f' % p[i], 'x %.1f' % (F[i, 0] * 100)) for i in range(0, M, 10)]
        for sf, (q, F, p, a, b, yy, xx) in tab.items():                    # khoa dung vi tri trong pha tru, phan bu tan dan muot qua pha vung
            tg = np.stack([np.full(M, xx), yy + vT * q, np.full(M, AZ)], 1); off = tg - F; oa, ob = off[a].copy(), off[b].copy(); ma, mb = (off[a + 4] - off[a]) / 4, (off[b] - off[b - 4]) / 4
            for i in range(M):
                if a <= i <= b: continue
                L_ = (a - b) % M; u = ((i - b) % M) / L_; off[i] = ob * (1 - ss(u)) + oa * ss(u) + mb * L_ * u * (1 - u)**4 - ma * L_ * (1 - u) * u**4
            F += off; g_ = np.exp(-(np.arange(-24, 25) / 9.)**2); g_ /= g_.sum(); Fs = np.stack([np.convolve(np.pad(F[:, c], 24, 'wrap'), g_, 'valid') for c in range(3)], 1); us = np.array([0. if a <= i <= b else ((i - b) % M) / ((a - b) % M) for i in range(M)]); k_ = np.array([ss(u / .16) * ss((1 - u) / .16) for u in us])[:, None]; kz = np.array([max(G.get('loc_z', 0.), 1 - ss((u - .3) / .2)) for u in us])[:, None]; F += (Fs - F) * k_ * np.concatenate([np.ones((M, 2)), kz], 1)   # loc rung ban chan nguon o giua pha vung
            lo = min(float(ankle(V(F[i]), float(p[i]), 0, sf).z + min((rot(X, float(p[i])) @ HEEL).z, (rot(X, float(p[i])) @ SOLE[sf]).z - BALLZ)) for i in range(M)); print('CHAN', sf, 'pha tru %.3f..%.3f' % (a / M, b / M), 'bu lon nhat cm', np.round(np.abs(off).max(0) * 100, 2), 'thap nhat cm', round(lo * 100, 2))
        def smp(sf, p):
            q, F, pt, a, b = tab[sf][:5]; x = (p % 1) * M; i = int(x); t = x - i; j = (i + 1) % M; return V(F[i] * (1 - t) + F[j] * t), float(pt[i] * (1 - t) + pt[j] * t)
        def foot(p, sf):
            sg = 1 if sf == '_l' else -1; F, pt = smp(sf, p); a = ankle(F, pt, sg * G['toe'], sf); b = tab[sf][4] / M; pp = p % 1; toe = pt if pt < 0 else pt * ss((pp - b) / .22); Q = rot(Z, sg * G['toe']); lo = a.z + min((rot(X, pt) @ HEEL).z, (rot(X, pt) @ SOLE[sf]).z - BALLZ, (rot(X, pt) @ SOLE[sf]).z - BALLZ + (rot(X, toe) @ V((0, -.075, .004))).z) - G['clear'] * (0 if pp <= b else math.sin(pi * (pp - b) / (1 - b))**2)
            a.z += .5 * (-lo + math.sqrt(lo * lo + 1.6e-5)) if lo < .004 and pp > b else max(0, -lo); return a.y, a.z, a.x - G['ax'] * sg, pt, toe, tab[sf][3] / M <= pp <= b
        foot.y0 = y0; foot.vT = vT; foot.S = min(t[4] for t in tab.values()) / M; foot.F = smp; return foot, y0
FULL = {b: (1, 1, 1) for b in DEV}; ZERO = {b: (0, 0, 0) for b in DEV}
def g3(cy, **k): d = dict(sym=0, sway=1, surge=1, bob=1, oy=0, oz=cy.oz, xk=1, lift=1, toe=cy.toe, khop_mui=1, keepmean=1, mean=ZERO, gain=FULL, ax=cy.ax); d.update(k); return d
SPD = {}
def loop3(name, cy, N, S, G, up, wcl): v = abs(cy.stride) / (N / FPS); SPD[name] = v; sc[name + '_v'] = v; ps, f = gait(name, N, v, S, cy, cy, cy, G, up, wcl); return ps, f
def left3(ps, t, cy, A):                                               # tay trai: dung huong bap tay / cang tay cua nguon, mo ra ngoai du de khong cham giap hong
    u, f = cy('Leftudir', t), cy('Leftfdir', t); u = unit(u + np.array(A['mo'])); f = unit(f + np.array(A.get('mof', (0, 0, 0))))
    for i, P in enumerate(ps):
        cl = E3(0, A['clav'], float(-(u[i, 1] - u[:, 1].mean()) * A.get('cz', 10))); P.loc['clavicle_l'] = cl; P.fk(['clavicle_l', 'upperarm_l']); S_ = P.P['upperarm_l']; E = S_ + V(u[i]) * UL('_l'); W_ = E + V(f[i]) * FL('_l'); P.arml(W_, (E - (S_ + W_) / 2), cl, A['curl'], A['tw'], A['flex'])
if 'Walk' in WANT3 or 'Trans' in WANT3 or 'Move' in WANT3:
    WC = MCycle('Walking', (15, 43.5, 72)); W3 = g3(WC, strike=-22, off=120, clear=.018, knee=.06, ext=float(os.environ.get('EXT', .980)), **{'in': 1}); LW3 = dict(mo=(.10, 0, 0), clav=-1, curl=13, tw=-22, flex=5); CR3 = dict(CARRY, g=(.25, .32, .3))
    def up3w(ps, t): left3(ps, t, WC, LW3); right_carry(ps, t, WC, CR3)
    CL['Walk'], WF = loop3('AS_Walk', WC, 28, .53, W3, up3w, dict(WCL)); K.WF = WF
if 'Run' in WANT3:
    RC = MCycle('Unarmed Run Forward', (14.5, 36.5, 61.5)); R3 = g3(RC, oz=RC.oz - .022, zc=.04, loc_z=1., strike=-14, off=200, clear=.03, knee=.05, ext=.993, ho=.40, **{'in': 1}); LR3 = dict(mo=(.08, 0, 0), clav=-1, curl=30, tw=-30, flex=5); RCR3 = dict(RCARRY, g=(.25, .36, .3)); RCL3 = {k: ({c: tuple(x * .7 for x in v) for c, v in q.items()} if isinstance(q, dict) else q * .8) for k, q in RCL.items()}
    def up3r(ps, t): left3(ps, t, RC, LR3); right_carry(ps, t, RC, RCR3)
    CL['Run'], RF = loop3('AS_Run', RC, 24, .26, R3, up3r, RCL3)

# ---------- khung chung cho clip mot luot ----------
ARML = ['clavicle_l', 'upperarm_l', 'lowerarm_l', 'hand_l'] + [b for b in BN if b.endswith('_l') and b.startswith(('thumb', 'index', 'middle', 'ring', 'pinky'))]
SOLE = {sf: H['ball' + sf] - H['foot' + sf] for sf in ('_l', '_r')}
AR = (UL('_r') + FL('_r')) / .561
def soft(a, d=4.0): return math.copysign(max(0, abs(a) - d), a) if a else 0.0
class Shot:
    muot = False                                                       # True: loc nhe quay than tren [1 2 1]/4 o +-1 khung nguon (don co va cham dat)
    """lay mau clip nguon theo khung ra i qua ham T(i) (khung 60 fps). org = goc toa do nguon (m, sau ti le) dat vao goc clip ra"""
    def __init__(s, clip, T, org=(0, 0)):
        s.m = Mix(clip); s.T = T; s.org = V((org[0], org[1], 0)); s.fl = {}
        s.FF = flat_feet({k: s.m.p(k) * s.m.s for k in s.m.B}, {k: s.m.d(k) for k in s.m.B}, s.m, False)
    def at(s, a, i):
        t = max(0, min(len(a) - 1, s.T(i))); k = min(int(t), len(a) - 2); return a[k] + (a[k + 1] - a[k]) * (t - k)
    def p(s, k, i): q = V(s.at(s.m.p(k), i)) * s.m.s; return q + s.org
    def loc(s, b, i):
        c, p = next((c, p) for b_, c, p in TRK if b_ == b); t = max(0, min(s.m.n - 1, s.T(i))); k = min(int(t), s.m.n - 2); L = s.m.loc(c, p); return slerpm(Matrix(L[k].tolist()), Matrix(L[k + 1].tolist()), t - k)
    def hips(s, i): a = (s.p('LeftUpLeg', i) + s.p('RightUpLeg', i)) / 2; a.z += AZ - s.m.ank0 * s.m.s; return a
    def foot(s, sf, i): F, p, y = s.FF[sf]; return V(s.at(F, i)) + s.org, float(s.at(p, i)), float(s.at(y, i))
    def dirs(s, sd, i):
        a, b, c = [V(s.at(s.m.p(sd + k), i)) for k in ('Arm', 'ForeArm', 'Hand')]; return (b - a).normalized(), (c - b).normalized()
    def hand(s, i):                                                   # tay phai so voi vai, quy theo dai tay; huong ngon cai, huong ngon tay
        a, c = V(s.at(s.m.p('RightArm'), i)), V(s.at(s.m.p('RightHand'), i)); D = Matrix(s.at(s.m.d('RightHand'), i).tolist()); return (c - a) * AR, (D @ V((0, -1, 0))).normalized(), (D @ V((-1, 0, 0))).normalized()
wrap = lambda a: (a + 180) % 360 - 180
PL_ = float(os.environ.get('PL', 12))                                   # got nhac them giua buoc (do)
def foot_plan(sh, sf, con, clear=.012, last=None, air=0., hold=0.):
    """con = [(a, b, None | (F phang (x, y), goc | ham goc(i), yaw))]: khoang khung ra ban chan ty dat. Tra ve f(i) -> co chan, goc, yaw, goc mui, dang cham"""
    C = []
    for a, b, q in con:
        if q: C.append((a, b, V((q[0][0], q[0][1], AZ)), q[1] if callable(q[1]) else (lambda i, v=q[1]: v), q[2]))
        else:
            v = [sh.foot(sf, x) for x in np.linspace(a, b, 9)]; m = lambda k: float(np.median([k(x) for x in v])); fl = m(lambda x: x[1]); fl = fl if abs(fl) < 8 else 0.; C.append((a, b, V((m(lambda x: x[0].x), m(lambda x: x[0].y), AZ)), (lambda i, fl=fl: sh.foot(sf, i)[1] - fl), m(lambda x: x[2])))
    def f(i):
        for a, b, F, pf, y in C:
            if a - 1e-6 <= i <= b + 1e-6: p = pf(i); return ankle(F, p, y, sf), p, y, min(p, 0), True
        c0 = max((c for c in C if c[1] < i), key=lambda c: c[1]); c1 = min((c for c in C if c[0] > i), key=lambda c: c[0]); a, b = c0[1], c1[0]; u = (i - a) / (b - a); w = ss(u); s0, s1, si = sh.foot(sf, a), sh.foot(sf, b), sh.foot(sf, i); e_ = ss((u - .58) / .38) if c1 is C[-1] else 0.
        ka = 1 - air * math.sin(pi * u)**2; F = si[0] + ((c0[2] - s0[0]) * (1 - w) + (c1[2] - s1[0]) * w) * ka; p = si[1] + (c0[3](a) - s0[1]) * (1 - w) + (c1[3](b) - s1[1]) * w; y = si[2] + (wrap(c0[4] - s0[2]) * (1 - w) + wrap(c1[4] - s1[2]) * w) * ka
        dF = lambda x: (sh.foot(sf, x + .5)[0] - sh.foot(sf, x - .5)[0]); L_ = b - a; F = F - dF(a) * L_ * u * (1 - u)**5 + (dF(b) * L_ * (1 - u) * u**5 if c1 is not C[-1] else V())   # roi va cham dat voi van toc 0
        F.x += (c1[2].x - F.x) * e_; F.y += (c1[2].y - F.y) * e_; p += (c1[3](b) - p) * e_; y += wrap(c1[4] - y) * e_
        if hold and c1 is C[-1]: mj = u**3 * (10 - 15 * u + 6 * u * u); F.x = c0[2].x + (c1[2].x - c0[2].x) * mj; F.y = c0[2].y + (c1[2].y - c0[2].y) * mj; y = c0[4] + wrap(c1[4] - c0[4]) * mj; p = c0[3](a) * (1 - mj) + c1[3](b) * mj + PL_ * math.sin(pi * u)**2     # buoc ve the Idle: duong di giat nho nhat, van toc 0 o hai dau
        elif hold: h0, h1 = ss((i - a) / hold), ss((b - i) / hold); F.x = c0[2].x + (F.x - c0[2].x) * h0; F.y = c0[2].y + (F.y - c0[2].y) * h0; F.x = c1[2].x + (F.x - c1[2].x) * h1; F.y = c1[2].y + (F.y - c1[2].y) * h1; y = c0[4] + wrap(y - c0[4]) * h0; y = c1[4] + wrap(y - c1[4]) * h1     # sat san thi ban chan dung yen: khong luot luc nhac va luc dat
        toe = p * ss(u / .4) * (1 - ss((u - .65) / .35)) if p > 0 else p; q = ankle(F, p, y, sf)
        Q = rot(Z, y) @ rot(X, p); lo = q.z + min((Q @ HEEL).z, (Q @ SOLE[sf]).z - BALLZ, (Q @ SOLE[sf]).z - BALLZ + (rot(Z, y) @ rot(X, toe) @ V((0, -.075, .004))).z) - (last if last and c1 is C[-1] else clear) * math.sin(pi * u)**.7
        q.z += .5 * (-lo + math.sqrt(lo * lo + 1.6e-5)) if lo < .02 else 0; return q, p, y, toe, False
    return f
def settle(N, build, lim=.9925, fixed=(), air=None):                               # ha hong muot de goi khong bao gio duoi thang
    drop = np.zeros(N)
    for it in range(40):
        ps = [build(i, float(drop[i])) for i in range(N)]; ex = np.array([max((P.P['foot' + sf] - P.P['thigh' + sf]).length + P.info['over' + sf] - (lim if not air or P.info['ct' + sf][0] else air) * LEG for sf in ('_l', '_r')) for P in ps]); ex[list(fixed)] = 0; ex = np.maximum(ex, 0)
        if ex.max() < 5e-4: break
        q = np.pad(ex, 3); drop += np.max([q[3 + k:len(q) - 3 + k] * c for k, c in ((-3, .3), (-2, .6), (-1, .9), (0, 1.02), (1, .9), (2, .6), (3, .3))], 0); drop[list(fixed)] = 0
    return ps, drop
def P0(A, sf):                                                         # huong goi cua dang A
    d = (A.P['foot' + sf] - A.P['thigh' + sf]).normalized(); k = A.P['calf' + sf] - A.P['thigh' + sf]; return (k - d * k.dot(d)).normalized()
def body(sh, i, w, A, drop, feet, W=None, go=0.0):                               # w: 1 = nguon, 0 = dang A (Pose)
    P = Pose(); W = W or {}; lc = lambda b: sh.loc(b, i) if not sh.muot else slerpm(sh.loc(b, i), slerpm(sh.loc(b, i - .5), sh.loc(b, i + .5), .5), .5); P.loc.update({b: slerpm(A.loc[b], lc(b), W.get(b, w)) for b in DEV}); P.off = V(); P.fk(['root'] + list(DEV) + ['thigh_l', 'thigh_r'])
    mid = lambda Q: (Q.P['thigh_l'] + Q.P['thigh_r']) / 2
    P.off = mid(A).lerp(sh.hips(i) + V((0, go, 0)), W.get('hong', w)) - mid(P) - V((0, 0, drop)); P.fk(['root'] + list(DEV) + ['thigh_l', 'thigh_r'])
    for sf, sg in (('_l', 1), ('_r', -1)):
        a, f, y, toe, ct = feet[sf](i); a = a + V((0, go, 0)); sd = 'Left' if sf == '_l' else 'Right'; th, k, an = sh.p(sd + 'UpLeg', i), sh.p(sd + 'Leg', i), sh.p(sd + 'Foot', i); d = (an - th).normalized(); po = (k - th) - d * (k - th).dot(d); hg = V(-(sh.at(sh.m.d(sd + 'UpLeg'), i)[:, 1])); hg = (hg - d * hg.dot(d)).normalized(); po = hg.lerp(po.normalized(), ss((po.length - .04) / .06)).normalized() if po.length > 1e-4 else hg; base = P0(A, sf)
        P.leg(sf, a, f, y, toe, base.normalized().lerp(po, W.get('goi' + sf, W.get('goi', w)))); P.info['ct' + sf] = (ct, f)
    return P
_ul, _fl = H['lowerarm_l'] - H['upperarm_l'], H['hand_l'] - H['lowerarm_l']; _hl = _ul.cross(_fl).normalized()
def left_track(ps, sh, w, A, curl=16, tw=-15, flex=5, off=(0, 0, 0), base=(13, -20, 6), step=6, rate=16):
    """tay trai theo huong bap tay, cang tay nguon; w -> 0 thi ve dang A(i). Goc khuyu chon bang quy hoach dong: bam nguon, gioi han xoan bap tay, khong giat"""
    n = len(ps); of = off if callable(off) else (lambda i: off); X_ = np.radians(np.arange(-180, 180, step)); C = np.zeros((n, len(X_))); Q = []; wr_ = lambda x: np.abs((x + pi) % (2 * pi) - pi)
    for i, P in enumerate(ps):
        a, v = A(i), w(i); P.loc['clavicle_l'] = slerpm(a.loc['clavicle_l'], E3(0, -2, 0), v); P.fk(['clavicle_l', 'upperarm_l']); S_ = P.P['upperarm_l']; u, f = sh.dirs('Left', i); u = (u + V(of(i))).normalized(); E = S_ + u * UL('_l'); W_ = E + f * FL('_l'); d = P.D['chest'] @ a.D['chest'].transposed(); SA = S_ + d @ (a.P['hand_l'] - a.P['upperarm_l']); EA = S_ + d @ (a.P['lowerarm_l'] - a.P['upperarm_l'])
        # noi hai huong theo cung tron quanh vai de tay khong rut ngan giua chung
        q0, q1 = SA - S_, W_ - S_; L_ = q0.length * (1 - v) + q1.length * v; wr = S_ + (Quaternion().slerp(q0.rotation_difference(q1), v) @ q0).normalized() * L_; e0 = (EA - S_ - (SA - S_) * .5); e1 = (E - S_ - (W_ - S_) * .5); po = e0.lerp(e1, v); dw = (wr - S_).normalized(); bend = (po - dw * po.dot(dw)).length; ph = phi_of(S_, wr, po); Q.append((S_, wr)); Dc = P.D['clavicle_l']
        for k, x in enumerate(X_):
            pl = swivel(S_, wr, x); e_, t_, h, ov = two(S_, wr, _ul.length, _fl.length, pl); ut = twist(Dc.transposed() @ align(_ul, _hl, e_ - S_, h), _ul.normalized())[0]; C[i, k] = (50 if i in (0, n - 1) else min(6, (bend / .05)**2)) * wr_(x - ph)**2 + (0 if i in (0, n - 1) else (max(0, abs(ut) - 58) / 7)**2)
    T_ = (wr_(X_[:, None] - X_[None]) / rad(rate))**2; V_ = C[0].copy(); B_ = np.zeros((n, len(X_)), int)
    for i in range(1, n): M_ = V_[:, None] + T_; B_[i] = M_.argmin(0); V_ = M_.min(0) + C[i]
    k = int(V_.argmin()); path = [k]
    for i in range(n - 1, 0, -1): k = B_[i][k]; path.append(k)
    f = np.unwrap(X_[path[::-1]])
    for q in (0, n - 1): a = A(q); e = (phi_of(a.P['upperarm_l'], a.P['hand_l'], a.P['lowerarm_l'] - (a.P['upperarm_l'] + a.P['hand_l']) / 2) - f[q] + pi) % (2 * pi) - pi; f = np.array([x + e * (1 - ss(abs(i - q) / 7)) for i, x in enumerate(f)])
    for _ in range(4): f[1:-1] = .25 * f[:-2] + .5 * f[1:-1] + .25 * f[2:]
    bs = base if callable(base) else (lambda i: base)
    for i, P in enumerate(ps): S_, wr = Q[i]; v = w(i); c0, t0_, f0 = bs(i); P.arml(wr, swivel(S_, wr, f[i]), P.loc['clavicle_l'], c0 + (curl - c0) * v, t0_ + (tw - t0_) * v, f0 + (flex - f0) * v)
def clav_of(r): f = max(-.4, min(.7, -r.y + .3 * r.x)); return E3(0, 4 + 20 * max(-.25, min(.4, r.z)), -22 * f)
def vk0(keys): return lambda i: V([hermite([(k, v[c]) for k, v in keys], i, 0., 0.) for c in range(3)])
def tmap(keys):                                                        # ham thoi gian muot: noi tuyen tinh roi lam tron goc, giu hai dau
    x = np.linspace(keys[0][0], keys[-1][0], 401); y = np.interp(x, *zip(*keys)); e = y - np.interp(x, [x[0], x[-1]], [y[0], y[-1]]); k = np.hanning(61); k /= k.sum(); e = np.convolve(np.pad(e, 30, 'reflect', reflect_type='odd'), k, 'valid'); y = e + np.interp(x, [x[0], x[-1]], [y[0], y[-1]]); return lambda i: float(np.interp(i, x, y))
def tipv(ps): T_ = [P.P['Sword_R'] + P.D['Sword_R'] @ SW0.col[2] * SW_TIP for P in ps]; n = len(ps); return T_, [(T_[min(n - 1, i + 1)] - T_[max(0, i - 1)]).length * 15 for i in range(n)]
def auto_edge(ps, g, t, ks, a, b):                                     # canh dan = huong chay that cua giua luoi trong khoang chem [a, b]
    f = lambda i: g(i) + t(i).normalized() * .85
    for i in range(a, b + 1): d = f(i + .5) - f(i - .5); ks.append((i, d.normalized()))
    ks.sort(key=lambda q: q[0]); return ks


# ---------- IDLE dung (nguon Standing Idle); dang chong kiem cu doi ten AS_IdlePlant ----------
IPL = CLI; I0P = CLI[0]; CLOTH['AS_IdlePlant'] = CLOTH.pop('AS_Idle')
if 'AS_IdlePlant' in bpy.data.actions: bpy.data.actions.remove(bpy.data.actions['AS_IdlePlant'])
bpy.data.actions['AS_Idle'].name = 'AS_IdlePlant'
LG = 2.0                                                                # he so tang bien do nguc, vai so voi clip nguon
LI3 = dict(curl=13, tw=-20, flex=5); ICAR = dict(base=(-.234, -.052, -.567), tip=(-.12, -.80, -.585), pole=(-.45, 1, .05))
_mi = Mix('Standing Idle'); _L, _R = _mi.p('LeftFoot').mean(0) * _mi.s, _mi.p('RightFoot').mean(0) * _mi.s; OI = (.062 - _L[0], .030); SI = Shot('Standing Idle', lambda i: 2. * (i % 180), OI)
FI = {}                                                                 # ban chan Idle: co chan, yaw (ban chan phang)
for sf in ('_l', '_r'):
    q = [SI.foot(sf, i) for i in range(0, 180, 6)]; FI[sf] = (V((sum(x[0].x for x in q) / 30, sum(x[0].y for x in q) / 30, AZ)), sum(x[2] for x in q) / 30)
def polev(sh, sf, i): sd = 'Left' if sf == '_l' else 'Right'; a, k, b_ = [sh.p(sd + x, i) for x in ('UpLeg', 'Leg', 'Foot')]; d = (b_ - a).normalized(); v = (k - a) - d * (k - a).dot(d); return v.normalized()
IPO = {sf: sum((polev(SI, sf, i) for i in range(0, 180, 6)), V()).normalized() for sf in ('_l', '_r')}
def make_idle3():
    n = 180; L = {b: [SI.loc(b, i) for i in range(n)] for b in DEV}; ps = []
    def grow(b, g):
        q = [m.to_quaternion() for m in L[b]]; m = q[0].copy()
        for _ in range(3): e = sum((V((m.inverted() @ x).to_exponential_map()) if (m.inverted() @ x).w > 0 else V((-(m.inverted() @ x)).to_exponential_map()) for x in q), V()) / n; m = m @ Quaternion(e)  if e.length > 1e-9 else m
        out = []
        for x in q: d = m.inverted() @ x; d = -d if d.w < 0 else d; out.append((m @ Quaternion(V(d.to_exponential_map()) * g)).to_matrix())
        return out
    for b in ('spine_01', 'spine_02', 'chest'): L[b] = grow(b, LG)
    # tho: vai nguon nhac theo Shoulder; lay lech so voi trung binh, nhan LG
    sho = {}
    for sd, sf in (('Left', '_l'), ('Right', '_r')):
        r = np.array([(V(SI.at(SI.m.p(sd + 'Arm'), i)) - V(SI.at(SI.m.p('Spine2'), i)))[:] for i in range(n)]); sho[sf] = (r - r.mean(0)) * SI.m.s
    def build(i, d):
        P = Pose(); P.loc.update({b: L[b][i] for b in DEV}); P.off = V(); P.fk(['root'] + list(DEV) + ['thigh_l', 'thigh_r']); P.off = SI.hips(i) - (P.P['thigh_l'] + P.P['thigh_r']) / 2 - V((0, 0, d)); P.fk(['root'] + list(DEV))
        for sf in ('_l', '_r'): P.leg(sf, FI[sf][0], 0, FI[sf][1], 0, IPO[sf]); P.info['ct' + sf] = (True, 0)
        return P
    ps, drop = settle(n, build, .990); print('IDLE3 ha hong', np.round(drop.max(), 4), 'chan', [[round(x, 3) for x in FI[sf][0]] + [round(FI[sf][1], 1)] for sf in FI])
    cll = lambda i, sf, base: rot(X, 0) @ base @ E3(0, (-1 if sf == '_l' else 1) * deg(float(sho[sf][i][2]) * LG / .17), (1 if sf == '_l' else -1) * -deg(float(sho[sf][i][1]) * LG / .17))
    for i, P in enumerate(ps):
        P.loc['clavicle_l'] = cll(i, '_l', E3(0, -1, 0)); P.fk(['clavicle_l', 'upperarm_l']); S_ = P.P['upperarm_l']; u, f = SI.dirs('Left', i); u = (u + V((.07, 0, 0))).normalized(); f = (f + V((.03, 0, 0))).normalized(); E = S_ + u * UL('_l'); W_ = E + f * FL('_l'); P.arml(W_, E - (S_ + W_) / 2, P.loc['clavicle_l'], LI3['curl'], LI3['tw'], LI3['flex'])
    hd = np.array([(V(SI.at(SI.m.p('RightHand'), i)) - V(SI.at(SI.m.p('RightArm'), i)))[:] for i in range(n)]) * AR; hd = hd - hd.mean(0); fd = np.array([SI.dirs('Right', i)[1][:] for i in range(n)]); fd = fd - fd.mean(0)
    for i, P in enumerate(ps): c = cll(i, '_r', E3(0, 3, 0)); P.loc['clavicle_r'] = c; P.fk(['clavicle_r', 'upperarm_r']); grab(P, P.P['upperarm_r'] + V(ICAR['base']) + V(hd[i]), V(ICAR['tip']) + V(fd[i]) * .8, V(ICAR['pole']), c)
    CLOTH['AS_Idle'] = cloth(ps, True, {'cape': (1, 1, 1, 0)}, {}, .5); write('AS_Idle', ps, True); tip, _ = tipv(ps); rg = lambda b: [round((max(P.P[b][k] for P in ps) - min(P.P[b][k] for P in ps)) * 100, 2) for k in range(3)]
    print('IDLE3 bien do cm nguc', rg('chest'), 'vai trai', rg('upperarm_l'), 'dau', rg('head'), 'mui kiem z', round(min(x.z for x in tip), 3), 'xoan', round(ps[0].info['tw']), 'gap', round(ps[0].info['sw'])); return ps
CL['Idle'] = make_idle3(); I0 = CL['Idle'][0]; ICR = I0.loc['clavicle_r']; phi_p = lambda P: phi_of(P.P['upperarm_r'], P.P['hand_r'], P.P['lowerarm_r'] - (P.P['upperarm_r'] + P.P['hand_r']) / 2); PH0 = phi_p(I0); LBASE = (LI3['curl'], LI3['tw'], LI3['flex']); C0_ = {k: v[0] for k, v in CLOTH['AS_Idle'].items()}
vk0n = lambda keys: vk0(keys)
def sword_axes(P): D = P.D['Sword_R']; return D @ SW0.col[2], D @ SW0.col[0]
def rel_s(P): return P.P['Sword_R'] - P.P['upperarm_r']
ELW = float(os.environ.get('ELW', 12))
def el_src(sh, ps, w):                                                 # goc khuyu cua clip nguon tai khung i, trong so w(i)
    def f(i, g): S_ = ps[i].P['upperarm_r']; return phi_of(S_, g, sh.dirs('Right', i)[0] - (g - S_) * (sh.dirs('Right', i)[0].dot(g - S_) / (g - S_).length_squared)), w(i)
    return f
def carry_track(ps, gk, tk, ek, A, B_, cl, rollw, up=0.0, zmin=.06, edge=None, el=None):
    """kiem luon nam trong tay: gk theo vai, tk huong mui, ek canh dan; hai dau dung dang A, B_"""
    n = len(ps) - 1; (ta0, ea0), (tb, eb) = sword_axes(A), sword_axes(B_); S_ = lambda i: ps[max(0, min(n, int(round(i))))].P['upperarm_r']
    gk = [(0, rel_s(A))] + [(k, V(v)) for k, v in gk] + [(n, rel_s(B_))]; tk = [(k, V(v).normalized()) for k, v in [(0, ta0)] + tk + [(n, tb)]]; ek = [(k, V(v)) for k, v in [(0, ea0)] + ek + [(n, eb)]]; ga, ta = vk0(gk), vk0(tk)
    if edge: ek = auto_edge(ps, lambda i: ga(i) + ps[max(0, min(n, int(i)))].P['upperarm_r'].lerp(ps[max(0, min(n, int(i) + 1))].P['upperarm_r'], i - int(i)), ta, ek, *edge)
    ea = vk0(ek); uf = up if callable(up) else (lambda i: up)
    def G_(i):
        if i in (0, n): Q = A if i == 0 else B_; return Q.P['Sword_R'].copy(), Q.D['Sword_R'].copy(), ARC, 0
        t = ta(i).normalized(); return guard_tip(ps[i].P['upperarm_r'] + ga(i), t, zmin), blade(t, ea(i)), ARC, ss(i / 2) * ss((n - i) / 2)
    def PE(i):
        a = pref_elbow(ps[i], G_(i), uf(i))
        if not el: return a
        b, u = el(i, G_(i)[0]); return a + ((b - a + pi) % (2 * pi) - pi) * u
    right_track(ps, G_, {0: phi_p(A), n: phi_p(B_)}, PE, cl, rollw, prefw=(lambda i: ELW * el(i, G_(i)[0])[1]) if el else None)
def rep(tag, name, ps, A, B_):
    tip, v_ = tipv(ps); dm = lambda P, Q: max(((P.P[b] - Q.P[b]).length, b) for b in BN); print(tag, name, 'mui m/s', [round(x, 1) for x in v_], 'mui z min', round(min(x.z for x in tip), 3), 'khop', dm(ps[0], A), dm(ps[-1], B_))
    print(tag, 'bap', [round(P.info['ut']) for P in ps], 'xoan', [round(P.info['tw']) for P in ps], 'gap', [round(P.info['sw']) for P in ps], 'rho', [round(P.info['rho']) for P in ps], 'thieu', [(i, round(P.info['overr'], 2)) for i, P in enumerate(ps) if P.info['overr'] > .004], 'chan', [(i, round(max(P.info['over_l'], P.info['over_r']), 3)) for i, P in enumerate(ps) if max(P.info['over_l'], P.info['over_r']) > .001]); return v_
def clav_r(ps, cl):
    for i, P in enumerate(ps): P.loc['clavicle_r'] = cl(i); P.fk(['clavicle_r', 'upperarm_r'])
def idle_feet(sh, n, cl, cr, S=0.0, clear=.015, last=None, air=0., hold=0.):
    """khoang cham: phan tu dau (0, a), cuoi (b, n) la ban chan Idle (cuoi da tien S met); giua la (a, b) theo nguon"""
    out = {}
    for sf, con in (('_l', cl), ('_r', cr)):
        F, y_ = FI[sf]; b0 = lambda i0, sf=sf: sh.foot(sf, i0)[1] if abs(sh.foot(sf, i0)[1]) < 8 else 0; pit = lambda i0, sf=sf: (lambda i: max(0., soft(sh.foot(sf, i)[1] - b0(i0), 5)) * ss(abs(i - i0) / 4))
        out[sf] = foot_plan(sh, sf, [(0, con[0], ((F.x, F.y), pit(0), y_))] + [(q[0], q[1], None) for q in con[1:-1]] + [(con[-1], n, ((F.x, F.y - S), pit(n), y_))] if len(con) > 1 else [(0, n, ((F.x, F.y), (lambda i, f=pit(0): f(i) * ss((n - i) / 4)), y_))], clear, last, air, hold)
    return out

# ---------- SLASH: 'light slash', chem nguoc tu trai thap len phai cao; vao tu the xach kiem ----------
def make_slash4():
    TK = eval(os.environ.get('TK', '(4.2, 6.0, 7.4, 4.0, 5.8, 7.4, 4.4)'))
    n = 44; T = tmap([(0, 20), (14, 49), (20, 61), (34, 87), (n, 99)]); m0 = Mix('light slash'); lf = m0.p('LeftFoot')[40] * m0.s; sh = Shot('light slash', T, (FI['_l'][0].x - lf[0], FI['_l'][0].y - lf[1])); inv = lambda t: float(np.interp(t, [T(x) for x in np.linspace(0, n, 400)], np.linspace(0, n, 400)))
    w = lambda i: ss(i / 8.5) * (1 - ss((i - 26) / 18)); feet = idle_feet(sh, n, [n], [1.2, (inv(33.5), inv(54)), inv(83)]); ps, drop = settle(n + 1, lambda i, d: body(sh, i, w(i), I0, d, feet), fixed=(0, n)); print('SLASH4 ha hong', np.round(drop * 100, 1).tolist())
    left_track(ps, sh, lambda i: ss(i / 9) * (1 - ss((i - 28) / 16)), lambda i: I0, off=lambda i: (.06 + .22 * ss((i - 28) / 7), 0, 0), base=LBASE)
    H_ = [sh.hand(i) for i in range(n + 1)]; [print('TAYNG', sh.m.clip if hasattr(sh.m, 'clip') else '', i, 'khuyu', (np.array(sh.dirs('Right', i)[0]) * 28).round(1), 'tay', (np.array(H_[i][0]) * 100).round(1)) for i in range(n + 1)] if os.environ.get('DBG') else 0; cl = lambda i: slerpm(ICR, clav_of(H_[i][0]), ss(i / 8) * ss((n - 1 - i) / 10)); clav_r(ps, cl); J = range(12, 26); fw = lambda i: sh.dirs('Right', i)[1] * .085; ts = lambda i, a=20: (H_[i][1] * math.cos(rad(a)) + H_[i][2] * math.sin(rad(a))).normalized()
    gk = [(TK[6], (-.10, -.46, -.36)), (6.8, (.22, -.36, -.35)), (9.2, (.40, -.16, -.37))] + [(j, H_[j][0] + fw(j)) for j in J] + [(30, (-.44, -.16, .08)), (35.5, (-.37, -.33, -.26))]
    tk = [(TK[0], (.36, -.80, -.48)), (TK[1], (.52, -.52, -.68)), (TK[2], (.60, .02, -.74)), (8.8, (.50, .64, -.55)), (10.2, (.55, .75, -.38)), (11.4, (.76, .50, -.40)), (12.5, (.90, .08, -.43)), (13.3, (.80, -.38, -.45))] + [(j, ts(j, 20 * (1 - ss((j - 16) / 3)))) for j in J if j >= 14] + [(30, (-.42, -.55, .72)), (35, (-.30, -.94, .06))]
    ek = [(TK[3], (-.95, -.05, .05)), (TK[4], (-.50, -.65, .55)), (TK[5], (.50, -.75, .45)), (9, (.88, -.35, .30))]
    carry_track(ps, gk, tk, ek + [(19, H_[19][2]), (22, H_[22][2]), (25, H_[25][2]), (30, (-.75, .30, .10))], I0, I0, cl, lambda i: 5.0 if 11 <= i <= 18 else .12, edge=(11, 17), el=el_src(sh, ps, lambda i: ss((i - 7) / 4) * (1 - ss((i - 25) / 8)))); CLOTH['AS_Slash'] = cloth(ps, False, {'cape': (1, 1, 1, 0)}, {}, 0, ends=(C0_, C0_), floor=True); write('AS_Slash', ps, False)
    bpy.data.actions['AS_Slash']['khung_nguon'] = [round(float(T(i)), 2) for i in range(n + 1)]; v_ = rep('SLASH4', 'AS_Slash', ps, I0, I0); fast = max(range(10, 22), key=lambda i: v_[i]); sc['slash_nhanh_nhat'] = fast; print('SLASH4 nhanh nhat', fast); return ps
if 'Slash' in WANT3 or 'Move' in WANT3: CL['Slash'] = make_slash4()

# ---------- chem khi dang di: dau va cuoi = AS_Walk khung 0, chan khoa tai cho; khung 11..21 cung duong kiem voi AS_Slash ----------
def make_slash_move4(name='AS_SlashMove'):
    n, C0, C1 = 37, int(os.environ.get('SMC0', 9)), 25; W0, SS_ = CL['Walk'][0], CL['Slash']; X0 = lambda i: SS_[max(3, min(30, i))]
    w = lambda i: ss(i / 9) * (1 - ss((i - C1 - 1) / (n - 1 - C1))); wl = lambda i: ss(i / 9) * (1 - ss((i - C1) / (n - C1))); ft = {}
    for sf, q in (('_l', 0.), ('_r', .5)): f0 = WF(q, sf)[3]; yw = W3['toe'] * (1 if sf == '_l' else -1); piv = HEEL if f0 < 0 else SOLE[sf]; ft[sf] = (f0, yw, W0.P['foot' + sf] + rot(Z, yw) @ rot(X, f0) @ piv, piv)
    f0, r0_ = ft['_l'][0], ft['_r'][0]; fl = pcv([(0, f0), (4, 0), (n - 5, 0), (n, f0)]); fr = pcv([(0, r0_), (7, max(4, r0_ * .7)), (11, r0_), (16, max(r0_, 36)), (21, max(r0_, 34)), (n, r0_)])
    def build(i, d):
        P = Pose(); A = X0(i); u = w(i); g = A.off - I0.off; P.off = W0.off + V((g.x * .8, g.y * .8, g.z * .8)) * u - V((0, 0, d)); P.loc.update({b: slerpm(W0.loc[b], A.loc[b], u * (.62 if b == 'pelvis' else 1)) for b in DEV}); P.loc.update({b: slerpm(W0.loc.get(b, I3), A.loc.get(b, I3), wl(i)) for b in ARML}); P.fk(['root'] + list(DEV))
        for sf, f in (('_l', fl(i)), ('_r', fr(i))): _, yw, G0, piv = ft[sf]; P.leg(sf, G0 - rot(Z, yw) @ rot(X, f) @ piv, f, yw, WF(0. if sf == '_l' else .5, sf)[4] * (1 - ss(min(i, n - i) / 5)) if f > 0 else f, V((W3['knee'] * (1 if sf == '_l' else -1), -1, 0)))
        return P
    ps, drop = settle(n + 1, build, fixed=(0, n))
    for P in ps: P.fk(ARML)
    cl = lambda i: slerpm(W0.info['clav'], X0(i).loc['clavicle_r'], w(i)); clav_r(ps, cl); cut = [(i, SS_[i]) for i in range(C0, C1 + 1)]
    gk = [(4.4, (-.10, -.46, -.36)), (7, (.20, -.40, -.34))] + [(i, rel_s(A)) for i, A in cut] + [(29.5, (-.43, -.18, .06)), (33, (-.37, -.33, -.27))]
    tk = [(4.2, (.36, -.80, -.48)), (6, (.52, -.52, -.68)), (7.4, (.62, -.10, -.76))] + [(i, sword_axes(A)[0]) for i, A in cut] + [(29.5, (-.42, -.55, .72)), (33, (-.30, -.94, .02))]
    ek = [(4, (-.95, -.05, .05)), (5.8, (-.50, -.65, .55)), (7.4, (.50, -.75, .45))] + [(i, sword_axes(A)[1]) for i, A in cut] + [(29.5, (-.75, .30, .10))]
    def EL(i, g): A = SS_[max(C0, min(C1, i))]; S_ = ps[i].P['upperarm_r']; e = A.P['lowerarm_r'] - A.P['upperarm_r']; d = (g - S_).normalized(); return phi_of(S_, g, e - d * e.dot(d)), ss((i - C0 + 2) / 3) * (1 - ss((i - C1) / 7))
    carry_track(ps, gk, tk, ek, W0, W0, cl, lambda i: 5.0 if 11 <= i <= 18 else .12, el=EL); b = {k: v[0] for k, v in CLOTH['AS_Walk'].items()}; CLOTH[name] = cloth(ps, False, {k: tuple(x * .5 for x in v) for k, v in WCL['drag'].items()}, {}, 0, ends=(b, b), blend=(8, 8), backends=(WCL['back'], WCL['back']))
    write(name, ps, False); v_ = rep('SM4', name, ps, W0, W0); fast = max(range(10, C1), key=lambda i: v_[i]); sc[name + '_nhanh_nhat'] = fast; print('SM4 nhanh nhat', fast, 'ha', np.round(drop.max(), 3)); return ps
if 'Move' in WANT3: CL['Move'] = make_slash_move4()

# ---------- noi Idle <-> Walk ----------
K.WALK_G = W3 if 'WC' in globals() else K.WALK_G
class Xe:                                                                # dang A doi theo truc y
    def __init__(s, A, dy=0.0): s.loc = A.loc; s.D = A.D; s.P = {k: v + V((0, dy, 0)) for k, v in A.P.items()}; s.off = A.off; s.info = A.info
def swing_pt(A0, A1, u, h, e=1.6): return A0.lerp(A1, ss(u)) + V((0, 0, h * math.sin(pi * u)**e))
def floor_fix(a, f, yw, toe, sf):                                        # khong de diem nao cua de giay duoi san
    Q = rot(Z, yw) @ rot(X, f); lo = a.z + min((Q @ HEEL).z, (Q @ SOLE[sf]).z - BALLZ, (Q @ SOLE[sf]).z - BALLZ + (rot(Z, yw) @ rot(X, toe) @ V((0, -.075, .004))).z); return a + V((0, 0, max(0, -lo)))
def make_w2i4(name='AS_WalkToIdle', n=20):
    W_ = CL['Walk']; NW = len(W_); W0 = W_[0]; V_ = SPD['AS_Walk']; T_ = n / FPS; T = tmap([(0, 53), (n, 92)]); L_ = FI['_l'][0]; m0 = Mix('Female Stop Walking'); lf = m0.p('LeftFoot')[70] * m0.s; sh = Shot('Female Stop Walking', T, (L_.x - lf[0], L_.y - lf[1])); D_ = L_.y - WF.y0; g = V_ * T_ / D_ - 1; go = lambda i: -D_ * (1 - i / n)**(g + 1)
    QW = [float(x) for x in os.environ.get('QW', '6.5,7').split(',')]; w = lambda i: ss((i + .5) / QW[0]) * (1 - ss((i - QW[1]) / (n - QW[1]))) if i else 0.; hx0 = W3['ax'] + (rot(Z, W3['toe']) @ HEEL).x; hx1 = L_.x + (rot(Z, FI['_l'][1]) @ HEEL).x; TL_ = 4.6                                                                      # got dung yen, mui xoay ve huong Idle truoc khi ha xuong
    def left(i):
        a = WF(i / NW, '_l')[3] if i / NW <= .30 else 0; u = ss(i / TL_); y = W3['toe'] * (1 - u) + FI['_l'][1] * u; a = min(a, -3.5 * math.sin(pi * min(1, i / 6))) if i < 6 else 0; hx = hx0 + (hx1 - hx0) * min(1, i / 8); R_ = rot(Z, y) @ rot(X, a); return V((hx, L_.y + .065, 0)) - R_ @ HEEL + V((0, (rot(Z, FI['_l'][1]) @ HEEL).y - .065, 0)), a, y, min(a, 0), True
    F0, f0 = WF.F('_r', .5); y0 = -W3['toe']; a0 = W0.P['foot_r'] - V((0, go(0), 0)); land = 15.5; toe0 = WF(.5, '_r')[4]; pl = foot_plan(sh, '_r', [(-1, 0, ((F0.x, F0.y - go(0)), f0, y0)), (land, n, ((FI['_r'][0].x, FI['_r'][0].y), 0, FI['_r'][1]))], .02); e0 = a0 - pl(0)[0]; el = W0.P['foot_l'] - V((0, go(0), 0)) - left(0)[0]
    def right(i): q = pl(i); return (q[0] + e0 * (1 - ss(i / land)) + V((0, 0, .014 * ss(i / 2) * (1 - ss((i - 4) / 8)))), q[1], q[2], q[3] + (toe0 - pl(0)[3]) * (1 - ss(i / 5)), q[4])
    def left_(i): q = left(i); return (q[0] + el * (1 - min(1, i / 8)),) + q[1:]
    A = lambda i: W_[i % NW] if i <= 6.75 else I0; ps, drop = settle(n + 1, lambda i, d: body(sh, i, w(i), A(i), d, {'_l': left_, '_r': right}, go=go(i)), fixed=(0, n)); print('TR4 W2I ha', np.round(drop.max(), 3), 'g %.2f D %.3f lech got %.3f' % (g, D_, hx1 - hx0), 'sai chan dau', [round(x * 1000, 1) for x in el], [round(x * 1000, 1) for x in e0])
    left_track(ps, sh, w, A, off=(.10, 0, 0), base=lambda i: (LW3['curl'], LW3['tw'], LW3['flex']) if i <= 6.75 else LBASE)
    cl = lambda i: slerpm(W_[i % NW].info['clav'], ICR, ss(i / n)); clav_r(ps, cl); mix = lambda i: ss(i / n); ks = range(2, n - 1, 2); r_ = lambda i: (V(rel_s(W_[i % NW])).lerp(rel_s(I0), mix(i)), sword_axes(W_[i % NW])[0].lerp(sword_axes(I0)[0], mix(i)), sword_axes(W_[i % NW])[1].lerp(sword_axes(I0)[1], mix(i)))
    lag = lambda i: V((0, -.05, .06)) * math.sin(pi * i / n)**2            # mui kiem vuon toi truoc theo quan tinh khi nguoi dung lai
    carry_track(ps, [(i, r_(i)[0]) for i in ks], [(i, r_(i)[1] + lag(i)) for i in ks], [(i, r_(i)[2]) for i in ks], W0, I0, cl, lambda i: .4)
    CLOTH[name] = cloth(ps, False, {k: tuple(x * .5 for x in v) for k, v in WCL['drag'].items()}, {}, 0, ends=({k: v[0] for k, v in CLOTH['AS_Walk'].items()}, C0_), blend=(8, 8), backends=(WCL['back'], {})); write(name, ps, False); sc[name + '_g'] = g; sc[name + '_D'] = D_; rep('TR4', name, ps, W0, I0); return ps
def make_i2w4(name='AS_IdleToWalk', n=18):
    W_ = CL['Walk']; NW = len(W_); h = NW // 2; W1 = W_[h]; V_ = SPD['AS_Walk']; T_ = n / FPS; L_ = FI['_l'][0]; yw = WF.y0 + WF.vT * .5; WP = lambda i: W_[(h - n + i) % NW]; yl = FI['_l'][1]; hl = L_ + rot(Z, yl) @ HEEL
    aL = W1.P['foot_l']; fL = WF(.5, '_l')[3]; ytoe = W3['toe']; tL = WF(.5, '_l')[4]; bL = aL + rot(Z, ytoe) @ rot(X, fL) @ SOLE['_l']                                   # diem ty mui chan trai o khung cuoi; got ung voi ban chan phang
    flat = bL - rot(Z, ytoe) @ SOLE['_l']; flat.z = AZ; D_ = (flat.y + (rot(Z, ytoe) @ HEEL).y) - hl.y; g = V_ * T_ / D_ - 1; go = lambda i: D_ * (i / n)**(g + 1); hx1 = flat.x + (rot(Z, ytoe) @ HEEL).x
    def left(i):                                                          # nhac nhe mui, xoay quanh got, dat phang, roi nhac got day di
        u = ss((i - .5) / 7); y = yl * (1 - u) + ytoe * u; hx = hl.x + (hx1 - hl.x) * min(1, i / 9); a = -5 * math.sin(pi * max(0, min(1, i / 8.5)))**1.5; wf = WF(.5 - (n - i) / NW, '_l')[3]; a = a + max(0, wf) if i > 8 else a; R_ = rot(Z, y) @ rot(X, a)
        base = V((hx, hl.y, 0)) - rot(Z, y) @ HEEL
        return ((V((hx, hl.y, 0)) - R_ @ HEEL) if a <= 0 else base + rot(Z, y) @ SOLE['_l'] - R_ @ SOLE['_l']) + V((0, go(i), (aL.z - (flat + rot(Z, ytoe) @ SOLE['_l'] - rot(Z, ytoe) @ rot(X, fL) @ SOLE['_l']).z) * ss((i - n + 5) / 5))), a, y, min(a, 0) + tL * ss((i - n + 4) / 4), True
    R0_, yr = FI['_r']
    def right(i):
        own = (1 + (i - n) / NW) % 1; yy, zz, xo, f, toe, ct = WF(own, '_r'); wk = V((-W3['ax'] + xo, yy, zz)); u = ss((i - 2.5) / 12.5); up = max(0, min(1, (i - 2.5) / (n - 2.5))); fr = f * u + 14 * math.sin(pi * max(0, min(1, (i - 1) / 9)))**1.3; toe = toe * u; y = yr * (1 - u) - ytoe * u
        idl = R0_ + V((0, go(i), 0)) + rot(Z, yr) @ SOLE['_r'] - rot(Z, y) @ rot(X, fr) @ SOLE['_r'] if u < 1 else wk; a = idl.lerp(wk, u) + V((0, 0, .045 * math.sin(pi * up)**1.4 * (1 - .6 * u))); toe = toe if i > 3 else 0
        return floor_fix(a, fr, y, toe, '_r'), fr, y, toe, i <= 2.5
    mix = lambda i: ss(i / n)
    def build(i, d):
        P = Pose(); A, w = WP(i), mix(i); P.off = I0.off.lerp(A.off, w) - V((0, 0, d)); P.loc.update({b: slerpm(I0.loc.get(b, I3), A.loc.get(b, I3), w) for b in list(DEV) + ARML}); P.fk(['root'] + list(DEV))
        for sf, F in (('_l', left), ('_r', right)): a, f, y, toe, ct = F(i); sg = 1 if sf == '_l' else -1; P.leg(sf, a, f, y, toe, IPO[sf].lerp(V((W3['knee'] * sg, -1, 0)).normalized(), w)); P.info['ct' + sf] = (ct, f)
        return P
    ps, drop = settle(n + 1, build, fixed=(0, n)); print('TR4 I2W ha', np.round(drop.max(), 3), 'g %.2f D %.3f' % (g, D_), 'sai chan dau/cuoi mm', [round((ps[k].P[b] - Q.P[b]).length * 1000, 1) for k, Q in ((0, I0), (n, W1)) for b in ('foot_l', 'foot_r')])
    for P in ps: P.fk(ARML)
    cl = lambda i: slerpm(ICR, WP(i).info['clav'], mix(i)); clav_r(ps, cl); ks = range(2, n - 1, 2); r_ = lambda i: (V(rel_s(I0)).lerp(rel_s(WP(i)), mix(i)), sword_axes(I0)[0].lerp(sword_axes(WP(i))[0], mix(i)), sword_axes(I0)[1].lerp(sword_axes(WP(i))[1], mix(i)))
    carry_track(ps, [(i, r_(i)[0]) for i in ks], [(i, r_(i)[1] + V((0, .03, -.04)) * math.sin(pi * i / n)**2) for i in ks], [(i, r_(i)[2]) for i in ks], I0, W1, cl, lambda i: .4)
    CLOTH[name] = cloth(ps, False, {k: tuple(x * .5 for x in v) for k, v in WCL['drag'].items()}, {}, 0, ends=(C0_, {k: v[h] for k, v in CLOTH['AS_Walk'].items()}), blend=(8, 8), backends=({}, WCL['back'])); write(name, ps, False); sc[name + '_g'] = g; sc[name + '_D'] = D_; rep('TR4', name, ps, I0, W1); return ps
if 'Trans' in WANT3: CL['I2W'] = make_i2w4(); CL['W2I'] = make_w2i4()

# ---------- Idle <-> dang chong kiem ----------
def make_plant():
    """mot chuyen dong lien: tay da truot len chuoi va kiem da nga nguoc TRUOC khi mui cham dat (chong nhip), roi doi thoi gian de toc do co tay la mot dinh tron, khong co khung dung giua chung"""
    n, G0, US = 30, 14., float(os.environ.get('US', 7.5)); IP = I0P; C1_ = {k: v[0] for k, v in CLOTH['AS_IdlePlant'].items()}; w = lambda i: ss(i / n); feet0 = {'_l': (FI['_l'][0], 0, FI['_l'][1]), '_r': (FI['_r'][0], 0, FI['_r'][1])}; feet1 = {'_l': (ILF, 0, ILY), '_r': (foot_ball(IRB, IRH, IRY), IRH, IRY)}; TS = {'_r': (3, 12.5), '_l': (13.5, 23.5)}
    lm = max(.9925, max((IP.P['foot' + sf] - IP.P['thigh' + sf]).length / LEG for sf in ('_l', '_r')) + 3e-4, max((I0.P['foot' + sf] - I0.P['thigh' + sf]).length / LEG for sf in ('_l', '_r')) + 3e-4)
    def build(i, d):
        P = Pose(); u = w(i); sx = .016 * math.sin(pi * max(0, min(1, i / 13)))**2 - .016 * math.sin(pi * max(0, min(1, (i - 9) / 19)))**2; P.off = I0.off.lerp(IP.off, u) + V((sx, 0, -d)); P.loc.update({b: slerpm(I0.loc.get(b, I3), IP.loc.get(b, I3), u) for b in list(DEV) + ARML}); P.fk(['root'] + list(DEV))
        for sf in ('_l', '_r'):
            q = max(0, min(1, (i - TS[sf][0]) / (TS[sf][1] - TS[sf][0]))); e = ss(q); (a0, f0, y0), (a1, f1, y1) = feet0[sf], feet1[sf]; f = f0 + (f1 - f0) * e + 12 * math.sin(pi * q)**1.5; y = y0 + (y1 - y0) * e; a = floor_fix(swing_pt(a0, a1, q, .035), f, y, 0, sf) if 0 < q < 1 else (a1 if q >= 1 else a0); P.leg(sf, a, f, y, 0, P0(I0, sf).lerp(P0(IP, sf), e)); P.info['ct' + sf] = (not 0 < q < 1, f)
        return P
    pl1 = planted(1, SPIN); t1, e1 = pl1[1] @ SW0.col[2], pl1[1] @ SW0.col[0]; (t0, e0) = sword_axes(I0); KZ = eval(os.environ.get('KZ', '((5.5, (-.495, -.21, 1.045)), (10, (-.56, -.195, 1.243)))')); kg = [(0, I0.P['Sword_R'])] + [(k_, V(v)) for k_, v in KZ] + [(G0, pl1[0])]
    ga = vk0(kg); ta = vk0([(0, t0), (6, V((-.13, -.62, -.77)).normalized()), (G0, t1)]); ea = vk0([(0, e0), (6, V((-.75, .30, -.42))), (G0, e1)]); us = lambda x: 1 - ss((x - US) / (n - US)); tau = list(range(n + 1))
    def G_(i):
        x = tau[i]; u = us(x); pl = planted(u, SPIN * u); p = ARC * u
        if i == 0: return I0.P['Sword_R'].copy(), I0.D['Sword_R'].copy(), ARC, 0
        if x >= G0: return pl[0], pl[1], p, 0
        t = (ta(x).normalized() + pl[1] @ SW0.col[2] - t1).normalized(); return guard_tip(ga(x) + pl[0] - pl1[0], t, .004 + .02 * min(1, (G0 - x) / 4)), blade(t, ea(x) + pl[1] @ SW0.col[0] - e1), p, 0
    for vong in range(int(os.environ.get('VONG', 5))):
        ps, drop = settle(n + 1, build, lim=lm, fixed=(0, n))
        for P in ps: P.fk(ARML)
        cl = lambda i: slerpm(ICR, IP.loc['clavicle_r'], ss(i / n)); clav_r(ps, cl); right_track(ps, G_, {0: PH0, n: PHI0}, lambda i: pref_elbow(ps[i], G_(i), ss((tau[i] - 7) / 8)), cl, lambda i: 100 if tau[i] >= G0 else .2 + 3 * ss((tau[i] - 9) / 4), muot=12)
        hs = [P.P['hand_r'].copy() for P in ps]; ds = np.array([(q - r).length for r, q in zip(hs, hs[1:])]); print('PL vong', vong, 'ha %.4f' % drop.max(), 'tay cm/khung', np.round(ds * 100, 1).tolist())
        if vong < int(os.environ.get('VONG', 5)) - 1: c = np.r_[0, np.cumsum(ds)]; F = lambda q: 1 - (1 - q)**2.4 * (1 + 2.4 * q); want = np.array([F(i / n) for i in range(n + 1)]) * c[-1]; tn = np.interp(want, c, tau); tn = np.convolve(np.pad(tn, 1, 'reflect', reflect_type='odd'), [.1, .8, .1], 'valid'); tn[0], tn[-1] = 0, n; tau = [float(x) for x in np.maximum.accumulate(tn)]
    sc['plant_cham_dat'] = min(i for i in range(n + 1) if tau[i] >= G0 - 1e-6); print('PL cham dat khung', sc['plant_cham_dat'], 'tau', np.round(tau, 1).tolist())
    rv = []
    for P in ps[::-1]:
        Q = Pose(); Q.loc = {k: v.copy() for k, v in P.loc.items() if not k.startswith(('skirt', 'cape'))}; Q.lo = {k: v.copy() for k, v in P.lo.items()}; Q.off = P.off.copy(); Q.info = dict(P.info); Q.fk(BN); rv.append(Q)
    CLOTH['AS_IdleToPlant'] = cloth(ps, False, {'cape': (1, 1, 1, 0)}, {}, 0, ends=(C0_, C1_), blend=(8, 8)); write('AS_IdleToPlant', ps, False); rep('PL', 'AS_IdleToPlant', ps, I0, IP); CLOTH['AS_PlantToIdle'] = cloth(rv, False, {'cape': (1, 1, 1, 0)}, {}, 0, ends=(C1_, C0_), blend=(8, 8)); write('AS_PlantToIdle', rv, False); rep('PL', 'AS_PlantToIdle', rv, IP, I0); return ps, rv
if 'Plant' in WANT3: CL['I2P'], CL['P2I'] = make_plant()

# ---------- don nang va nhay: dau, cuoi = AS_Idle khung 0; root dung yen, quang duong tien tach thanh duong cong ----------
def nguon_khung(name, T, n): bpy.data.actions[name]['khung_nguon'] = [round(float(T(i)), 2) for i in range(n + 1)]
def finish(name, ps, go, drag=None):
    CLOTH[name] = cloth(ps, False, drag or {'cape': (1, 1, 1, 0)}, {}, 0, ends=(C0_, C0_), floor=True); write(name, ps, False); N = len(ps); a = bpy.data.actions[name]; a['san'] = [float(go(i)) for i in range(N)]; a['tien_cm'] = [round(go(i) * 100, 2) for i in range(N)]; a['cao_cm'] = [round((P.off.z - I0.off.z) * 100, 2) for P in ps]; a['ngang_cm'] = [round((P.off.x - I0.off.x) * 100, 2) for P in ps]; return a
EK = eval(os.environ.get('EK', '((.40, .40, -.75), (0., .45, -.80))')); HU, RW = float(os.environ.get('HU', 0)), float(os.environ.get('RW', .1))
def make_heavy4(name='AS_SlashHeavy'):
    n = 71; T = tmap([(0, 4), (n, 146)]); X_ = np.linspace(0, n, 600); inv = lambda t: float(np.interp(t, [T(x) for x in X_], X_)); m0 = Mix('Sword And Shield Slash'); q = (m0.p('LeftUpLeg')[4] + m0.p('RightUpLeg')[4]) / 2 * m0.s; I_ = (I0.P['thigh_l'] + I0.P['thigh_r']) / 2; sh = Shot('Sword And Shield Slash', T, (I_.x - q[0], I_.y - q[1]))
    sh.muot = True; HV = eval(os.environ.get('HV', '(53, 62, 62.5, 69.5, .045, 2.5, 48, 9)'))     # buoc ve the Idle: chan trai dat xong chan phai moi nhac
    raw = np.array([-(sh.hips(i).y - sh.hips(0).y) for i in range(n + 1)]); S = float(raw[-1]); k = np.hanning(9)[1:-1]; k /= k.sum(); sm = np.maximum.accumulate(np.convolve(np.pad(raw, 3, 'edge'), k, 'valid')); sm = (sm - sm[0]) / (sm[-1] - sm[0]) * S; go = lambda i: float(np.interp(i, range(n + 1), sm))
    w = lambda i: ss(i / 8) * (1 - ss((i - inv(122)) / (n - inv(122)))); feet = idle_feet(sh, n, [inv(12), (inv(37), inv(42)), (inv(82), HV[0]), HV[1]], [inv(5), (inv(20), inv(31)), (inv(79), HV[2]), HV[3]], S, last=HV[4], hold=HV[5]); ps, drop = settle(n + 1, lambda i, d: body(sh, i, w(i), I0, d, feet, W={'goi_l': w(i) * (1 - ss((i - HV[6]) / HV[7]))}, go=go(i)), lim=.98, fixed=(0, n)); [print('DBG', t, *['%s F %s p %.0f y %.0f' % (sf, (np.array(sh.foot(sf, inv(t))[0]) * 100 + np.array([0, 100 * go(inv(t)), 0])).round(1), sh.foot(sf, inv(t))[1], sh.foot(sf, inv(t))[2]) for sf in ('_l', '_r')]) for t in range(4, 147, 3)] if os.environ.get('DBG') else 0; print('NANG tien %.3f m' % S, 'ha', np.round(drop * 100, 1).tolist())
    wl = lambda i: ss(i / 8) * (1 - ss((i - inv(108)) / (n - 4 - inv(108))))
    left_track(ps, sh, wl, lambda i: I0, off=lambda i: (.12 + .55 * ss((T(i) - 86) / 8), 0, 0), base=LBASE)
    H_ = [sh.hand(i) for i in range(n + 1)]; [print('TAYNG', sh.m.clip if hasattr(sh.m, 'clip') else '', i, 'khuyu', (np.array(sh.dirs('Right', i)[0]) * 28).round(1), 'tay', (np.array(H_[i][0]) * 100).round(1)) for i in range(n + 1)] if os.environ.get('DBG') else 0; cl = lambda i: slerpm(ICR, clav_of(H_[i][0]), ss(i / 8) * ss((n - 1 - i) / 10)); clav_r(ps, cl); fw = lambda i: sh.dirs('Right', i)[1] * .085; J = [i for i in range(6, n - 5) if 16 <= T(i) <= 121]; gk = []
    for i in J: r = H_[i][0] + fw(i); z = ps[i].P['upperarm_r'].z; lo = .21 * ss((T(i) - 82) / 5); r.z = max(r.z, lo - z); r.x -= .13 * ss((T(i) - 88) / 8) * (1 - ss((T(i) - 116) / 10)) + .07 * ss((T(i) - 50) / 10) * (1 - ss((T(i) - 74) / 5)); gk.append((i, r))
    tk = [(18, (-.10, -.80, -.55)), (26, (-.25, -.88, -.38)), (35, (-.42, -.80, -.42)), (45, (-.64, -.70, -.32)), (55, (-.68, -.70, -.20)), (61, (-.90, -.38, .02)), (66, (-.95, .20, .10)), (70, (-.74, .64, .14)), (74, (-.32, .92, .20)), (77.5, (-.04, .82, .56)), (80, (.02, .42, .91)), (82, (.02, -.50, .86)), (84, (0, -.97, .24)), (86, (0, -.99, .10)), (92, (0, -.99, .08)), (104, (0, -.99, .10)), (114, (0, -.98, .12)), (121, (-.10, -.99, -.10)), (130, (-.12, -.92, -.38))]
    ed = (int(round(inv(79))), int(round(inv(85)))); ek = [(inv(18), EK[0]), (inv(26), EK[1])] + [(i, H_[i][2]) for i in J if 33 <= T(i) <= 116 and not ed[0] <= i <= ed[1]] + [(inv(124), (-.45, .15, -.85))]
    carry_track(ps, gk + [(inv(130), (-.30, -.20, -.50))], [(inv(t), v) for t, v in tk], ek, I0, I0, cl, lambda i: .5 if ed[0] <= i <= ed[1] else RW + .5 * ss((T(i) - 46) / 8) * (1 - ss((T(i) - 74) / 5)), zmin=.09, edge=ed, el=el_src(sh, ps, lambda i: ss((T(i) - 46) / 14) * (1 - ss((T(i) - 92) / 16))), up=lambda i: HU * ss((T(i) - 50) / 12) * (1 - ss((T(i) - 78) / 6))); a = finish(name, ps, go, {'cape': (4, 5, 6, 6), 'skirt_b': (3, 4, 3)}); nguon_khung(name, T, n); v_ = rep('NANG', name, ps, I0, I0); fast = max(range(30, 50), key=lambda i: v_[i]); a['nhanh_nhat'] = fast; a['roi_dat'] = round(inv(43), 1); a['cham_dat'] = round(inv(79), 1); a['dinh'] = int(np.argmax([P.off.z for P in ps])); print('NANG phi', [round(P.info['phi']) for P in ps][26:44], 'buoc xoan lon nhat', max(abs((a_.info['tw'] - b_.info['tw'] + 180) % 360 - 180) for a_, b_ in zip(ps, ps[1:]))); print('NANG nhanh nhat', fast, 'roi/dinh/cham', a['roi_dat'], a['dinh'], a['cham_dat']); return ps
def make_jump4(name='AS_Jump'):
    n = 52; T = tmap([(0, 2), (15, 31), (33, 67), (37.5, 76), (n, 105)]); X_ = np.linspace(0, n, 600); inv = lambda t: float(np.interp(t, [T(x) for x in X_], X_)); m0 = Mix('Standing Jump'); I_ = (I0.P['thigh_l'] + I0.P['thigh_r']) / 2; h0 = (m0.p('LeftUpLeg')[0] + m0.p('RightUpLeg')[0]) / 2 * m0.s; sh = Shot('Standing Jump', T, (I_.x - h0[0], I_.y - h0[1])); go = lambda i: 0.0; sh.muot = True
    JV = eval(os.environ.get('JV', '(1, 6.5, 7, 12.5, 38, 44.5, 45, 51, 2.)')); w = lambda i: ss(i / 10.5) * (1 - ss((i - 37) / (n - 37))); up_, dn = inv(31), inv(66.5); feet = idle_feet(sh, n, [JV[0], (JV[1], up_), (dn, JV[4]), JV[5]], [JV[2], (JV[3], up_), (dn, JV[6]), JV[7]], clear=.03, hold=JV[8]); ps, drop = settle(n + 1, lambda i, d: body(sh, i, w(i), I0, d, feet), lim=.985, air=1.012, fixed=(0, n)); print('NHAY ha', np.round(drop * 100, 1).tolist())
    left_track(ps, sh, w, lambda i: I0, off=(.10, 0, 0), base=LBASE)
    H_ = [sh.hand(i) for i in range(n + 1)]; [print('TAYNG', sh.m.clip if hasattr(sh.m, 'clip') else '', i, 'khuyu', (np.array(sh.dirs('Right', i)[0]) * 28).round(1), 'tay', (np.array(H_[i][0]) * 100).round(1)) for i in range(n + 1)] if os.environ.get('DBG') else 0; cl = lambda i: slerpm(ICR, clav_of(H_[i][0]), .7 * ss(i / 8) * ss((n - 1 - i) / 9)); clav_r(ps, cl); z = lambda i: ps[int(round(i))].P['upperarm_r'].z
    gk = [(5.8, (-.34, -.16, -.42)), (11.5, (-.38, -.16, -.38)), (15.5, (-.34, -.12, -.44)), (20, (-.42, -.03, -.34)), (24.5, (-.47, -.01, -.22)), (29.5, (-.46, -.03, -.18)), (33.5, (-.42, -.10, -.28)), (37.5, (-.36, -.18, -.40)), (44, (-.31, -.14, -.48))]
    tk = [(5.8, (-.16, -.95, -.22)), (11.5, (-.20, -.97, .02)), (15.5, (-.18, -.95, -.25)), (20, (-.28, -.86, -.42)), (24.5, (-.40, -.80, -.45)), (29.5, (-.36, -.88, -.30)), (33.5, (-.26, -.96, 0)), (37.5, (-.20, -.97, .02)), (44, (-.15, -.93, -.33))]; ek = [(11.5, (-.50, .15, -.85)), (16.5, (-.50, .40, -.70)), (24.5, (-.55, .40, -.65)), (37.5, (-.50, .15, -.85))]
    carry_track(ps, gk, tk, ek, I0, I0, cl, lambda i: .12, zmin=.08); a = finish(name, ps, go); nguon_khung(name, T, n); a['roi_dat'] = round(up_, 1); a['cham_dat'] = round(dn, 1); a['dinh'] = int(np.argmax([P.off.z for P in ps])); rep('NHAY', name, ps, I0, I0); print('NHAY roi/dinh/cham', a['roi_dat'], a['dinh'], a['cham_dat'], 'cao', list(a['cao_cm'])[::3]); return ps
if 'Heavy' in WANT3: CL['Heavy'] = make_heavy4()
if 'Jump' in WANT3: CL['Jump'] = make_jump4()

if __name__ == '__main__':
    bpy.ops.wm.save_as_mainfile(filepath=OUT3, compress=True)
