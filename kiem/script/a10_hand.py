"""a10_hand.py -- ban tay phai va kiem: lan tu duoi kiem xuong can theo dung bien dang cua kiem, do do xuyen bang luoi ban tay that."""
from a10_lib import *
import numpy as np
# bien dang chuoi kiem do tu SM_KiemVong (z cuc bo m, ban kinh m); kich thuoc nay da khoa trong hop dong
PROF = [(-.2865, .0208), (-.276, .0268), (-.266, .0301), (-.256, .0301), (-.246, .0268), (-.236, .0225), (-.226, .0196), (-.206, .0197), (-.186, .0198), (-.146, .0202), (-.126, .0199), (-.096, .019), (-.076, .0181), (-.05, .0179), (.024, .0179), (.044, .0196), (.064, .0245), (.072, .040)]
PZ, PR_ = np.array([p[0] for p in PROF]), np.array([p[1] for p in PROF])
sk = bpy.data.objects.get('SK_NuHiepSi') or next(o for o in bpy.data.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers))
HB_ = ['hand_r'] + ['%s_0%d_r' % (n, k) for n in ('thumb', 'index', 'middle', 'ring', 'pinky') for k in (1, 2, 3)]
_gn = {g.index: g.name for g in sk.vertex_groups}; HV = []; HW = []; HK = []
for v in sk.data.vertices:
    w = [(_gn[g.group], g.weight) for g in v.groups if g.weight > .001]; s_ = sum(x for _, x in w); h_ = sum(x for n, x in w if n in HB_)
    if s_ and h_ / s_ > .95:
        HV.append(v.co[:]); HW.append([sum(x for n, x in w if n == b) / h_ for b in HB_]); HK.append(max(range(len(HB_)), key=lambda i: HW[-1][i]))
HV, HW, HK = np.array(HV), np.array(HW), np.array(HK); ISPALM = HK == 0
if (np.array(sk.matrix_world) - np.eye(4)).any(): HV = HV @ np.array(sk.matrix_world.to_3x3()).T + np.array(sk.matrix_world.translation)
def hand_sd(P):
    """khoang cach ky hieu (m, am = xuyen) tu tung dinh ban tay toi be mat chuoi kiem"""
    x = np.zeros((len(HV), 3))
    for i, b in enumerate(HB_): x += HW[:, i:i + 1] * ((HV - np.array(H[b])) @ np.array(P.D[b]).T + np.array(P.P[b]))
    S = np.array(P.D['Sword_R'] @ SW0); q = (x - np.array(P.P['Sword_R'])) @ S; rr = np.hypot(q[:, 0], q[:, 1]); z = q[:, 2]; d = rr - np.interp(z, PZ, PR_); d = np.where(z < PZ[0], np.hypot(np.maximum(0, rr - .0208), PZ[0] - z), d); return np.where(z > .070, .05, d)
GRIP2 = dict(GRIP); POM = {'index': (22, 74, 118), 'middle': (26, 80, 124), 'ring': (30, 84, 128), 'pinky': (34, 88, 132)}
OPEN = {'index': (16, 52, 84), 'middle': (20, 56, 90), 'ring': (22, 58, 92), 'pinky': (22, 60, 96)}
KM = sum(KN, V()) / 4
HULL = [(0, -.2885), (.012, -.2885), (.0215, -.284), (.0285, -.274), (.0308, -.262), (.0300, -.248), (.0262, -.230), (.0226, -.212), (.0208, -.19), (.0204, -.14), (.0192, -.09), (.0182, -.05), (.0181, 0)]
_L = [0]
for a, b in zip(HULL, HULL[1:]): _L.append(_L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
ARC = _L[-1]
def rel(p, R0, lift=0.0):
    """p = quang duong cham long ban tay tren be mat kiem (0 = dinh duoi, ARC = diem nam). R0 = huong tay so voi kiem luc dat tren duoi. -> (D_tay so voi D_kiem, lech co tay trong khung kiem nghi)"""
    e = p / ARC; r_ = ss(p / .13); R_ = slerpm(R0, I3, r_); y = float(np.interp(p, _L, [h[0] for h in HULL])); z = float(np.interp(p, _L, [h[1] for h in HULL])); k = ss(p / .16)
    c = KM + FWD * (-.030 + .018 * k) + LAT * .014 * k + PALM * (.021 - .0021 * k); C = SW0 @ V((0, -y, z)); return R_, C + R_ @ (H['hand_r'] - c) - (R_ @ PALM) * lift
def tri(a, b, t): return {n: tuple(a[n][m] * (1 - t) + b[n][m] * t for m in range(3)) for n in a}
def grips(p, dip):                                                     # dang ngon: vom duoi kiem -> mo -> nam can
    e = p / ARC; g = tri(POM, GRIP2, ss((e - .25) / .75)); return tri(g, OPEN, dip)
# ---------- khep tay cho toi khi cham: lap bang theo quang duong p ----------
FN5 = ('index', 'middle', 'ring', 'pinky')
_SEG = {(n, k): HK == HB_.index('%s_0%d_r' % (n, k)) for n in ('thumb',) + FN5 for k in (1, 2, 3)}
def thumb_g(P, g):                                                     # g: 1 = khep, 0 = nghi, am = dang ra
    for k in (1, 2, 3):
        b = 'thumb_0%d_r' % k; q = P.loc[b].to_quaternion(); P.loc[b] = Matrix.Rotation(q.angle * g, 3, q.axis)
def _probe(R_, o, grip, g):
    P = Pose(); P.D['hand_r'] = R_; P.P['hand_r'] = o; P.D['Sword_R'] = I3.copy(); P.P['Sword_R'] = V(); fingers_r(P, 1.0, grip); thumb_g(P, g); P.fk(HB_[1:]); return P
_ROOT = ISPALM | np.isin(HK, [HB_.index(n + '_01_r') for n in FN5]); LIFTP = {n: (28, 60, 92) for n in FN5}
def fit(p, R0, tol=.0012, loose=0.0):
    """loose (m): khe ho mong muon luc truot. Tra ve lift, goc ngon, he so ngon cai"""
    def dmin(l): R_, o = rel(p, R0, l); d = hand_sd(_probe(R_, o, POM if p < .03 else LIFTP, 1 if p < .03 else -.6)); return min(d[ISPALM].min() + tol, d[_ROOT].min() + .003) - loose
    a, b = -.004, .03
    for _ in range(12): m = (a + b) / 2; a, b = (m, b) if dmin(m) < 0 else (a, m)
    lift = b; R_, o = rel(p, R0, lift); G_ = {n: list(map(float, OPEN[n])) for n in FN5}
    for n in FN5:
        G_[n] = [0., 10., 20.]
        for k in (1, 2, 3):
            lo = G_[n][k - 2] - 4 if k > 1 else -6.; hi = POM[n][0] + 50 if k == 1 else lo + (84 if k == 2 else 62); best = lo; hit = False; w = (28, 24)[k - 2] if k > 1 else 0
            for a in np.arange(lo, hi + .1, 2.0):
                G_[n][k - 1] = float(a)
                for j in range(k, 3): G_[n][j] = G_[n][j - 1] + 10.
                dd = hand_sd(_probe(R_, o, {m: tuple(G_[m]) for m in FN5}, -.6))
                if dd[_SEG[(n, k)]].min() < -(.004 if k == 1 else tol) + loose or (k == 2 and dd[_SEG[(n, 3)]].min() < -.003): hit = True; break
                best = float(a)
            G_[n][k - 1] = best if hit else ((max(lo + 4, POM[n][0]) if k == 1 else G_[n][k - 2] + w) * (1 - ss((p - .09) / .06)) + min(best, GRIP[n][k - 1]) * ss((p - .09) / .06))     # khong cham gi: tren duoi kiem thi cong tu nhien, tren can thi khep het
            for j in range(k, 3): G_[n][j] = G_[n][j - 1] + 10.
    ki = ss((p - .10) / .05); G_['index'] = [x * (1 - ki) + y * ki for x, y in zip(G_['index'], (40., 104., 133.))]     # ngon tro: goc ngon von da lun 4,5 mm nen vong do tren dung som; tren can dung goc khop rieng
    g = -.6; gr = {m: tuple(G_[m]) for m in FN5}; th = _SEG[('thumb', 1)] | _SEG[('thumb', 2)] | _SEG[('thumb', 3)]
    for a in np.arange(-.6, 1.01, .05):
        if hand_sd(_probe(R_, o, gr, float(a)))[th].min() < -tol + loose: break
        g = float(a)
    return lift, gr, g
class Slide:
    def __init__(s, R0, n=26):
        s.R0 = R0; s.p = np.linspace(0, ARC, n); A = []
        for q in s.p: l, g, t = fit(q, R0, loose=.0015 * math.sin(pi * min(1, q / ARC))); A.append([l] + [x for m in FN5 for x in g[m]] + [t])
        A = np.array(A); k = np.array([.25, .5, .25]); B_ = np.pad(A, ((1, 1), (0, 0)), 'edge'); s.A = np.stack([np.convolve(B_[:, i], k, 'valid') for i in range(A.shape[1])], 1); s.A[0], s.A[-1] = A[0], A[-1]
        s.A[:, 0] = np.maximum(s.A[:, 0], A[:, 0])
    def at(s, p):
        a = np.array([np.interp(p, s.p, s.A[:, i]) for i in range(s.A.shape[1])]); R_, o = rel(p, s.R0, float(a[0])); return R_, o, {n: tuple(a[1 + 3 * i:4 + 3 * i]) for i, n in enumerate(FN5)}, float(a[-1])
def hold(P, sp, Ds, p, SL, pole, clav=I3):
    """dat kiem sp/Ds roi dat tay theo p; ngon theo bang cham"""
    R_, o, gr, g = SL.at(p); P.armh(sp + Ds @ o, Ds @ R_, sp, Ds, pole, clav, 1.0, gr)
    thumb_g(P, g); P.info['p'] = p

# ---------- chon huong khuyu tay: quy hoach dong theo xoan/gap co tay, do muot, gan dang mong muon ----------
REFP = V((-.35, .85, -.40)).normalized()
def swivel(S, T, phi):
    d = (T - S).normalized(); a = (REFP - d * REFP.dot(d)).normalized(); return a * math.cos(phi) + d.cross(a) * math.sin(phi)
def phi_of(S, T, pole):
    d = (T - S).normalized(); a = (REFP - d * REFP.dot(d)).normalized(); return math.atan2(pole.dot(d.cross(a)), pole.dot(a))
_u0, _f0 = H['lowerarm_r'] - H['upperarm_r'], H['hand_r'] - H['lowerarm_r']; _h0 = _u0.cross(_f0).normalized()
def wrist_of(S, hp, Dh, pole):                                         # nhanh: xoan cang tay, gap co tay, khuyu
    E, T, h, over = two(S, hp, _u0.length, _f0.length, pole); tw, sw = twist(align(_f0, _h0, T - E, h).transposed() @ Dh, _f0.normalized()); return tw, sw, E, over
def upper_twist(S, hp, pole, Dc):                                      # xoan bap tay quanh truc cua no so voi xuong don (do)
    E, T, h, over = two(S, hp, _u0.length, _f0.length, pole); return twist(Dc.transposed() @ align(_u0, _h0, E - S, h), _u0.normalized())[0]
UTW = [1.0]                                                            # trong so gioi han xoan bap tay
def solve_arm(n, get, pref, fix, rollw, cost, step=12, rate=20, rrate=16, clD=None, prefw=None, muot=0):
    """chon dong thoi goc khuyu phi va goc xoay kiem quanh truc rho. get(i, rho) -> (S, hp, Dh); rollw(i): do cung giu rho = 0"""
    # goc khuyu do theo khung chuyen song song doc duong tay (psi = phi - ofs) de khong nhay khi tay di qua huong tham chieu REFP
    ofs = np.zeros(n); t_ = None
    for i in range(n):
        S, hp, _ = get(i, 0.0); d = (hp - S).normalized()
        if i == 0: t_ = swivel(S, hp, 0.0)
        else: t_ = d0.rotation_difference(d) @ t_; t_ = (t_ - d * t_.dot(d)).normalized()
        ofs[i] = phi_of(S, hp, t_); d0 = d
    fix = {q: a - ofs[q] for q, a in fix.items()}
    A = np.radians(np.arange(-180, 180, step)); R_ = np.radians(np.arange(-120, 121, 15)); nA, nR = len(A), len(R_); wr = lambda x: np.abs((x + pi) % (2 * pi) - pi); C = np.zeros((n, nA * nR)); INF = 1e6
    for i in range(n):
        for b, r_ in enumerate(R_):
            k = rollw(i) * (r_ / rad(30))**2
            if i in fix or k > 60:
                if abs(r_) > .01: C[i, b::nR] = INF; continue
            S, hp, Dh = get(i, r_)
            for a, x in enumerate(A):
                if i in fix: C[i, a * nR + b] = wr(x - fix[i]) * 50; continue
                tw, sw, E, over = wrist_of(S, hp, Dh, swivel(S, hp, x + ofs[i])); C[i, a * nR + b] = (abs(tw) / 70)**2 + (sw / 32)**2 + (max(0, sw - 50) / 12)**2 + (max(0, abs(tw) - 80) / 11)**2 + .22 * (1 + (prefw(i) if prefw else 0)) * wr(x + ofs[i] - pref(i))**2 + k + cost(i, E, hp, Dh)
                if clD: ut = upper_twist(S, hp, swivel(S, hp, x + ofs[i]), clD(i)); C[i, a * nR + b] += UTW[0] * ((abs(ut) / 60)**2 * .5 + (max(0, abs(ut) - 60) / 6)**2)
    a_, r_ = np.repeat(A, nR), np.tile(R_, nA); T_ = (wr(a_[:, None] - a_[None]) / rad(rate))**2 + ((r_[:, None] - r_[None]) / rad(rrate))**2; V_ = C[0].copy(); B_ = np.zeros((n, nA * nR), int)
    for i in range(1, n): M_ = V_[:, None] + T_; B_[i] = M_.argmin(0); V_ = M_.min(0) + C[i]
    k = int(V_.argmin()); path = [k]
    for i in range(n - 1, 0, -1): k = B_[i][k]; path.append(k)
    path = path[::-1]; f = np.unwrap(a_[path]); r = r_[path].copy()
    for _ in range(4 + muot):
        g = np.pad(f, 1, 'edge'); f = .25 * g[:-2] + .5 * g[1:-1] + .25 * g[2:]; g = np.pad(r, 1, 'edge'); r = .25 * g[:-2] + .5 * g[1:-1] + .25 * g[2:]
    for q, a in fix.items(): e = (a - f[q] + pi) % (2 * pi) - pi; f = np.array([x + e * (1 - ss(abs(i - q) / 6)) for i, x in enumerate(f)]); r = np.array([x * ss(abs(i - q) / 3) for i, x in enumerate(r)])
    return f + np.array(ofs), r
def guard_tip(sp, z, lo):                                              # nang kiem de mui khong bao gio duoi lo
    e = lo - (sp.z + z.z * SW_TIP); return sp + V((0, 0, e if e > .03 else (0 if e < -.03 else (e + .03)**2 / .12)))
