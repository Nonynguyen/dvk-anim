"""a10_clips.py -- thong so va cach dung tung clip. Chay: blender -b <blend co Armature> -P a10_clips.py -- <blend ra> [Idle,Walk,Run,...]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a10_gait import *
arg = sys.argv[sys.argv.index('--') + 1:]; OUTB = arg[0]; WANT = arg[1].split(',') if len(arg) > 1 else ['Idle', 'Walk', 'Run', 'Slash', 'Trans', 'Move']
# ---------- nguon mocap ----------
LADY = Cycle('137_24', (638, 690, 739)); WLEG = Cycle('08_02', (135, 197, 259)); WARM = WLEG; RUN = Cycle('104_48', (31, 76, 114), 'R'); RLEG = Cycle('16_45', (12, 54, 96), 'R')
# ---------- IDLE: dang concept, mui kiem dung yen tren dat ----------
TIP = V((-.645, -.215, .004)); TD = V((.045, -.075, -1)).normalized()
def planted(lean=0.0, spin=0.0, dy=0.0):                              # kiem chong dat: nghieng quanh mui, xoay quanh truc; dy = dat troi ve sau
    z = (TD * SW_TIP + V((-.085, .015, 0)) * lean).normalized(); x = V((-1, .10, 0)); x = (x - z * x.dot(z)).normalized(); x = Matrix.Rotation(rad(spin), 3, z) @ x
    Ds = Matrix((x, z.cross(x), z)).transposed() @ SW0.transposed(); return TIP + V((0, dy, 0)) - z * SW_TIP, Ds
_sp, DS0 = planted(); R0 = DS0.transposed() @ align(FWD, PALM, V((-.93, -.30, -.20)).normalized(), V((0, 0, -1))); SL[0] = Slide(R0)
ILF, IRF = V((.080, -.055, AZ)), V((-.106, .062, AZ)); IRY, IRH, ILY = -20, 9, -5
def foot_ball(ball, h, yaw): R_ = rot(Z, yaw) @ rot(X, h); return ball - R_ @ V(BALL)
IRB = IRF + rot(Z, IRY) @ BALL                                         # diem ty mui chan phai
IPOLE = V((-.1, .9, -.38)); ICL = E3(0, 5, -3); ILW = V((.300, -.075, 1.055))
IT = dict(pelvis=(0, -3.6, 5), spine_01=(-.8, 1.3, -1), spine_02=(-1.0, 1.4, -1.2), chest=(-1.2, .6, -1), neck=(4, .8, 3), head=(9, 3.0, 6)); IOFF = V((.030, .004, -.010))
def rvd(r): a = V([rad(x) for x in r]); return Matrix.Rotation(a.length, 3, a.normalized()) if a.length > 1e-9 else I3.copy()
def idle_trunk(P, dev=None, off=(0, 0, 0)):
    P.off = IOFF + V(off); P.loc.update({b: rvd(IT[b]) @ (rvd(dev[b]) if dev else I3) for b in DEV}); P.fk(['root'] + list(DEV))
def idle_legs(P): P.leg('_l', ILF, 0, ILY, 0, V((.10, -1, 0))); P.leg('_r', foot_ball(IRB, IRH, IRY), IRH, IRY, 0, V((-.32, -1, 0)))
def left_wrist(P, w, curl=12, br=0.0): P.arml(w, V((.35, 1, 0)), E3(0, -2 + br, 0), curl, -20, 6)
NI = 210
def idle_dev():
    O = B.local_track(MOC + '111_28.bvh', 931, 931 + 839 + 120, 'mean', 1, 14); t = np.arange(NI) * 4.0; out = {}
    for k in ['hip'] + ['r_' + b for b in DEV]:
        v = O[k]; f = lambda q: np.stack([np.interp(q, np.arange(len(v)), v[:, j]) for j in range(3)], 1); w = np.array([ss(x / 120) for x in t])[:, None]; y = f(t) * w + f(t + 840) * (1 - w); out[k] = y - y.mean(0)
    return out
def make_idle():
    D_ = idle_dev(); ps = []; LW = []
    for i in range(NI):
        b = math.sin(4 * pi * i / NI) ; bl = math.sin(4 * pi * i / NI - .5); P = Pose(); dv = {k: np.degrees(D_['r_' + k][i]) * g for k, g in zip(DEV, (.6, .7, .7, .7, .8, .9))}
        dv['chest'] = dv['chest'] + np.array([-.9 * b, 0, 0]); dv['spine_02'] = dv['spine_02'] + np.array([-.5 * b, 0, 0]); dv['neck'] = dv['neck'] + np.array([.9 * bl, 0, 0]); h = D_['hip'][i] * np.array([.42, .30, .5]) + np.array([.006 * math.sin(2 * pi * i / NI), 0, .0015 * b])
        idle_trunk(P, dv, h); idle_legs(P); P.loc['clavicle_l'] = E3(0, -2, 0); P.fk(['clavicle_l', 'upperarm_l']); LW.append(np.array(P.P['upperarm_l'])); ps.append(P)
    LW = np.array(LW); L0 = LW.mean(0); lw = spring_loop(np.array(ILW) + (LW - L0) * 1.25, 5.5, .55); sp, Ds = planted()
    for i, P in enumerate(ps):
        b = math.sin(4 * pi * i / NI); left_wrist(P, V(lw[i]), 12 + 1.5 * b, .7 * b); hold(P, sp, Ds, 0.0, SL[0], IPOLE, E3(0, 5 - .5 * b, -3))
    CLOTH['AS_Idle'] = cloth(ps, True, {'cape': (1, 1, 1, 0)}, {}, .5); write('AS_Idle', ps, True)
    m = max((a.P[n] - ps[0].P[n]).length for a in ps for n in ('head',)); print('IDLE dau dich toi da %.3f m' % m, 'tay voi thieu', max(P.info['overr'] for P in ps)); return ps
CLI = make_idle(); I0 = CLI[0]
# ---------- WALK 1,8 m/s ----------
WALK_G = dict(sym=.75, strike=-13, off=46, lift=1.0, xk=.5, clear=.018, sway=.75, surge=.8, bob=.5, oy=.0, oz=-.045, ax=.062, toe=-5, knee=.06, ext=.990,
    mean=dict(pelvis=(3, 0, 0), spine_01=(-.5, 0, 0), spine_02=(-1, 0, 0), chest=(-1.5, 0, 0), neck=(1.5, 0, 0), head=(2.5, 0, 0)),
    gain=dict(pelvis=(.7, .9, .8), spine_01=(.7, .8, .8), spine_02=(.7, .8, .8), chest=(.7, .8, .8), neck=(.6, .6, .7), head=(.6, .6, .7)))
W_L = dict(u=(.30, .10, -.95), f=(.16, -.32, -.93), gu=.62, gf=.55, clav=-1, curl=13, tw=-22, flex=5)
CARRY = dict(base=(-.262, -.095, -.545), tip=(-.10, -.82, -.56), pole=(-.45, 1, .05), g=(.2, .30, .25), clav=3, ws=11, zs=.42, inert=(.004, .004, .012))
def up_walk(ps, t): left_arm(ps, t, WARM, W_L); right_carry(ps, t, WARM, CARRY)
WCL = dict(drag={'skirt_b': (5, 7, 6), 'cape': (6, 9, 11, 13), 'skirt_l': (2, 2, 0), 'skirt_r': (2, 2, 0)}, back={'skirt_l': (5, 9, 12), 'skirt_r': (5, 9, 12)}, sway=2.2)
# ---------- RUN 4,2 m/s ----------
RUN_G = dict(sym=.8, strike=-6, off=66, lift=1.0, xk=.6, clear=.03, sway=.8, surge=.8, bob=.9, oy=-.075, oz=-.045, ax=.058, toe=-5, knee=.05, ext=.988, ho=.36,
    mean=dict(pelvis=(8, 0, 0), spine_01=(1, 0, 0), spine_02=(0, 0, 0), chest=(0, 0, 0), neck=(-2, 0, 0), head=(-3, 0, 0)),
    gain=dict(pelvis=(.7, .8, .9), spine_01=(.7, .8, .8), spine_02=(.7, .8, .8), chest=(.7, .8, .8), neck=(.5, .5, .8), head=(.5, .5, .8)))
R_L = dict(u=(.30, .42, -.85), f=(.02, -.92, -.05), gu=.72, gf=.75, clav=-1, curl=30, tw=-30, flex=5, cz=10)
RCARRY = dict(base=(-.275, -.02, -.50), tip=(-.13, -.94, -.27), pole=(-.50, 1, -.05), g=(.2, .34, .30), clav=3, ws=13, zs=.40, inert=(.002, .002, .006), follow=(1, 1, .8))
def up_run(ps, t): left_arm(ps, t, RUN, R_L); right_carry(ps, t, RUN, RCARRY)
RCL = dict(drag={'skirt_b': (20, 32, 34), 'cape': (24, 34, 42, 46), 'skirt_l': (5, 6, 5), 'skirt_r': (5, 6, 5), 'skirt_fl': (-4, -14, -26), 'skirt_fr': (-4, -14, -26)}, back={'skirt_l': (14, 24, 32), 'skirt_r': (14, 24, 32)}, sway=5)
CL = {}
if 'Walk' in WANT or 'Trans' in WANT: CL['Walk'], WF = gait('AS_Walk', 26, 1.8, .60, WLEG, LADY, WARM, WALK_G, up_walk, WCL)
if 'Run' in WANT: CL['Run'], RF = gait('AS_Run', 20, 4.2, .27, RLEG, RUN, RUN, RUN_G, up_run, RCL)

# ---------- dung chung cho Slash va clip noi: ban tay phai doi cho nam khi mui kiem con ty dat ----------
SPIN = -30
def pcurve(u): return ARC * ss(max(0, min(1, u))**1.1)                  # quang duong truot long ban tay
def blade(t, e):                                                       # huong kiem tu mui t va canh dan e (khop ngon di truoc)
    t = t.normalized(); x = (e - t * e.dot(t)).normalized(); return Matrix((x, t.cross(x), t)).transposed() @ SW0.transposed()
REACH = (UL('_r') + FL('_r')) * .985; REACH_F = [None]        # REACH_F[0] = ham(i) -> tam tay rieng tung khung (a10_light: tay duoi thang han)
def right_track(ps, G_, fix, pref, clav, rollw, muot=0, prefw=None):
    """G_(i) -> (vi tri nam, D kiem, p, tu do). Tay bam theo kiem; khuyu va goc xoay kiem do quy hoach dong chon; tu do = 1 thi duoc keo kiem lai gan cho vua tam tay."""
    for i, P in enumerate(ps): P.loc['clavicle_r'] = clav(i); P.fk(['clavicle_r', 'upperarm_r'])
    def place(i, rho):
        S_ = ps[i].P['upperarm_r']; sp, Ds, p, free = G_(i); Ds = Matrix.Rotation(rho, 3, Ds @ SW0.col[2]) @ Ds; R_, o = SL[0].at(p)[:2]; hp = sp + Ds @ o; d = hp - S_; e = d.length - (REACH_F[0](i) if REACH_F[0] else REACH) + .012
        if free > 0 and e > 0: q = d.normalized() * (e if e > .024 else e * e / .048 + e / 2) * free; sp = sp - q; hp = hp - q
        return S_, hp, Ds @ R_, sp, Ds, p
    F, Q_ = solve_arm(len(ps), lambda i, a: place(i, a)[:3], pref, fix, rollw, elbow_clear(ps, lambda i: G_(i)[2] > ARC - 1e-6), clD=lambda i: ps[i].D['clavicle_r'], prefw=prefw, muot=muot)
    for i, P in enumerate(ps): S_, hp, _, sp, Ds, p = place(i, float(Q_[i])); hold(P, sp, Ds, p, SL[0], swivel(S_, hp, F[i]), clav(i)); P.info['phi'] = deg(F[i]); P.info['rho'] = deg(float(Q_[i])); P.info['ut'] = twist(P.loc['upperarm_r'], (H['lowerarm_r'] - H['upperarm_r']).normalized())[0]
    TH = ['thumb_0%d_r' % k for k in (1, 2, 3)]                        # ngon cai: lam muot theo thoi gian khi doi cho nam, giu nguyen hai dau
    from a10_hand import _SEG; tm = _SEG[('thumb', 1)] | _SEG[('thumb', 2)] | _SEG[('thumb', 3)]; O0 = [{b: P.loc[b].copy() for b in TH} for P in ps]
    for _ in range(5):
        L = [{b: P.loc[b].copy() for b in TH} for P in ps]
        for i in range(1, len(ps) - 1):
            for b in TH: ps[i].loc[b] = slerpm(L[i][b], slerpm(L[i - 1][b], L[i + 1][b], .5), .5)
    for P, o_ in zip(ps, O0):                                            # neu ban muot lam ngon cai lun qua 3 mm thi tra dan ve ban cham be mat
        M_ = {b: P.loc[b].copy() for b in TH}; P.fk(HB_[1:]); lim = None
        for a in (0, .15, .3, .45, .6, .75, .9, 1):
            for b in TH: P.loc[b] = slerpm(M_[b], o_[b], a)
            P.fk(HB_[1:])
            if hand_sd(P)[tm].min() > -.003: break
    return F
pcv = lambda k: (lambda i: pchip(k, i))
def vk(keys, f=hermite): return lambda i: V([f([(k, v[c]) for k, v in keys], i) for c in range(3)])
def fk1(keys): return lambda i: pchip(keys, i)
S0 = I0.P['upperarm_r'].copy(); PHI0 = phi_of(S0, _sp + DS0 @ SL[0].at(0)[1], IPOLE)

def pref_elbow(P, g, up=0.0):                                         # dang khuyu uu tien: tay tren duoi kiem = Idle; nam can khi mui ty dat = khuyu nhac len; con lai = xuong va ra ngoai
    sp, Ds, p = g[:3]; S_ = P.P['upperarm_r']; T = sp + Ds @ SL[0].at(p)[1]; k = ss(p / .10); return phi_of(S_, T, IPOLE.lerp(V((-.50, .20, .75)).lerp(V((-.62, .35, -.70)), 1 - up), k))
G_RT = SW0.col[2].copy(); G_RO = H['Sword_R'] - H['hand_r']
def elbow_clear(ps, grip_on=lambda i: True):                                                    # phat khuyu/cang tay lun vao than, dau
    def c(i, E, W_, Dh):
        P = ps[i]; r = 0; zz = Dh @ G_RT; gp = W_ + Dh @ G_RO
        if grip_on(i):                                                 # chuoi kiem phia sau tay khong duoc cat cang tay
            f_ = E - W_; L2 = f_.length_squared
            for q in (gp - zz * .27, gp - zz * .20, gp - zz * .14): t = max(0, min(1, (q - W_).dot(f_) / L2)); r += max(0, .092 - (q - W_ - f_ * t).length) * 90
        A, B_ = P.P['spine_01'], P.P['neck']; hd = P.P['head'] + V((0, 0, .09))
        for q in (E, E.lerp(W_, .35), E.lerp(W_, .7)): t = max(0, min(1, (q - A).dot(B_ - A) / (B_ - A).length_squared)); r += max(0, .185 - (q - A.lerp(B_, t)).length) * 40 + max(0, .16 - (q - hd).length) * 40
        return r
    return c
def make_slash():
    N = 46; REG0, REG1, BACK0 = 0, 8, 37; O_ = pcv([(0, 0), (8, 8), (15.3, 13.6), (17.4, 16), (21.6, 20), (23.7, 22), (28.7, 27), (37, 36), (45, 44)]); ps = []; O = B.local_track(MOC + '02_08.bvh', 440, 620, 'mean', 1, 3)
    src = fk1([(0, 0), (6, 14), (13, 46), (16, 56), (18, 74), (20, 94), (22, 112), (27, 138), (32, 150), (44, 152)]); wm = lambda i: ss((i - 4.5) / 8.5) * (1 - ss((i - 27) / 13))
    at = lambda k, t: np.array([np.interp(t, np.arange(len(O[k])), O[k][:, j]) for j in range(3)]); ref = {k: O['r_' + k].mean(0) for k in DEV}; hm = O['hip'][30:160].mean(0)
    pit = fk1([(0, 0), (8, -2), (15, -7), (18, -1), (21, 11), (25, 15), (30, 10), (38, 2), (44, 0)]); rol = fk1([(0, 0), (9, -3), (15, -7), (20, 1), (24, 6), (31, 3), (40, 0), (44, 0)])
    oy = fk1([(0, 0), (8, .035), (14, .055), (18, -.06), (22, -.155), (27, -.165), (34, -.06), (41, 0), (44, 0)]); oz = fk1([(0, 0), (8, -.022), (14, -.035), (19, -.062), (23, -.088), (28, -.07), (36, -.02), (42, 0), (44, 0)]); ox = fk1([(0, 0), (9, -.045), (15, -.055), (20, .005), (25, .025), (34, .012), (44, 0)])
    hy_ = fk1([(0, 0), (8, 0), (15, 14), (20, -4), (25, -16), (33, -6), (44, 0)])
    fl = vk([(0, ILF), (8, ILF), (15.6, V((.135, -.300, AZ))), (27.5, V((.135, -.300, AZ))), (36, ILF), (44, ILF)], pchip); lz = lambda i: .055 * math.sin(pi * max(0, min(1, (i - 8) / 7.6)))**1.3 + .05 * math.sin(pi * max(0, min(1, (i - 27.5) / 8.5)))**1.3
    lp = fk1([(0, 0), (8, 0), (10.5, 16), (13.5, -9), (15.6, -5), (17, 0), (27, 0), (30, 20), (34, -6), (36, 0), (44, 0)]); ly = fk1([(0, ILY), (8, ILY), (15.6, 4), (27.5, 4), (36, ILY), (44, ILY)])
    rh = fk1([(0, IRH), (8, 2), (14, 0), (18, 16), (22, 34), (27, 36), (35, 14), (41, IRH), (44, IRH)]); ry = fk1([(0, IRY), (8, -26), (14, -34), (18, -18), (23, 4), (28, 4), (36, -14), (42, IRY), (44, IRY)])
    LWk = vk([(0, V((0, 0, 0))), (6, V((.01, -.06, .03))), (14, V((.02, -.25, .17))), (17, V((.05, -.20, .15))), (21, V((.11, .16, .07))), (26, V((.11, .24, .05))), (34, V((.04, .07, .01))), (44, V((0, 0, 0)))], pchip)
    for i in range(N):
        P = Pose(); f_ = i; i = O_(i); w = wm(i); t = src(i)
        P.off = IOFF + V((ox(i), oy(i), oz(i))) + (I0.off - IOFF) * (1 - w)          # goc = AS_Idle khung 0, ke ca nhip mocap
        for b in DEV:
            m = np.degrees(at('r_' + b, t))
            if b == 'pelvis': m = np.array([(m[0] - np.degrees(ref[b])[0]) * .6 + pit(i) * .35, (m[1] - np.degrees(ref[b])[1]) * .5 + rol(i) * .3, -31 + (m[2] + 97) * .72])
            elif b in ('neck', 'head'): m = np.array([(m[0] - np.degrees(ref[b])[0]) * .4 - pit(i) * .22 + 2, (m[1] - np.degrees(ref[b])[1]) * .4, hy_(i) * .5])
            else: m = np.array([(m[0] - np.degrees(ref[b])[0]) * .7 + pit(i) * .30, (m[1] - np.degrees(ref[b])[1]) * .6 + rol(i) * .3, (m[2] - np.degrees(ref[b])[2]) * 1.1 + {'spine_01': 1, 'spine_02': 1, 'chest': 1}[b] * 1.5])
            P.loc[b] = slerpm(I0.loc[b], rvd(m), w)
        P.fk(['root'] + list(DEV)); a = fl(i); f = lp(i); R_ = rot(X, f); piv = HEEL if f < 0 else BALL; a = a + V((0, 0, lz(i))) + rot(Z, ly(i)) @ (piv - R_ @ piv); P.leg('_l', a, f, ly(i), 0 if f > 0 and lz(i) < .012 else f, V((.10, -1, 0)))
        P.leg('_r', foot_ball(IRB, rh(i), ry(i)), rh(i), ry(i), 0, V((-.32, -1, 0))); d = P.P['chest'] - I0.P['chest']; left_wrist(P, V(I0.P['hand_l']) + d + LWk(i), 12 + 10 * w, 0); ps.append(P)
        P.loc['clavicle_r'] = ICL; P.fk(['clavicle_r', 'upperarm_r'])
    # quy dao kiem: (thoi diem, tay so voi vai, huong mui, canh dan). Sau vai -> qua dau -> truoc -> trai duoi
    KS = [(13.6, (-.17, -.01, .28), (-.10, .74, .67), (-.02, -.66, .74)), (16, (-.17, .03, .30), (-.04, .88, .47), (0, -.46, .88)), (17.6, (-.18, -.03, .35), (-.05, .74, .67), (-.03, -.67, .74)), (19, (-.15, -.24, .37), (-.12, .30, .94), (.0, -.95, .30)),
          (20, (-.08, -.46, .23), (-.15, -.40, .90), (.05, -.90, -.40)), (21, (.05, -.565, .02), (-.05, -.85, .52), (.22, -.50, -.84)), (22, (.19, -.51, -.18), (.16, -.98, .04), (.62, .08, -.78)), (24, (.29, -.40, -.27), (.46, -.82, -.34), (.80, .42, -.42)), (27, (.29, -.385, -.31), (.58, -.70, -.42), (.74, .60, -.30))]
    sk_ = [vk([(q[0], V(q[c])) for q in KS]) for c in (1, 2, 3)]; pl1 = planted(1, SPIN); t1 = pl1[1] @ SW0.col[2]; e1 = pl1[1] @ SW0.col[0]; J = [(O_(i), i) for i in range(16, 29)]
    gk = [(8., pl1[0]), (10.4, V((-.585, -.130, 1.395)))] + [(j, ps[i].P['upperarm_r'] + sk_[0](j)) for j, i in J] + [(29.3, V((.035, -.700, 1.205))), (31.3, V((-.18, -.635, 1.245))), (36., pl1[0])]
    tk = [(8., t1), (10.4, V((-.60, .42, -.68)).normalized())] + [(j, sk_[1](j).normalized()) for j, i in J] + [(29.4, V((.56, -.70, -.44)).normalized()), (31.6, V((.24, -.52, -.82)).normalized()), (36., t1)]
    ek = [(8., e1), (10.4, V((-.62, .25, .74)))] + [(j, sk_[2](j).normalized()) for j, i in J] + [(31.3, V((-.45, .75, -.45))), (33.8, V((-.95, .20, -.15))), (36., e1)]
    ga, ta, ea = vk(gk), vk(tk), vk(ek)
    cl = lambda i: slerpm(ICL, E3(0, fk1([(8, 5), (15, 14), (20, 4), (27, -2), (36, 3)])(max(8, min(36, i))), fk1([(8, -3), (15, 8), (20, -12), (27, -18), (36, -5)])(max(8, min(36, i)))), ss(i / 8) * ss((44 - i) / 8)); cl0 = cl; cl = lambda i: cl0(O_(i))
    def G_(i):
        u = ss((i - REG0) / (REG1 - REG0)) if i <= 20 else 1 - ss((i - BACK0) / (N - 1 - BACK0)); p = pcurve((i - REG0) / (REG1 - REG0)) if i <= 20 else pcurve((N - 1 - i) / (N - 1 - BACK0)); pl = planted(u, SPIN * u)
        if i <= REG1 or i >= BACK0: return pl[0], pl[1], p, 0
        j = O_(i); t = ta(j).normalized(); return guard_tip(ga(j), t, .03 * min(1, (i - REG1) / 2, (BACK0 - i) / 2)), blade(t, ea(j)), ARC, ss((i - REG1) / 2) * ss((BACK0 - i) / 2)
    UPK = pcv([(0, 1), (8, 1), (11, .3), (13, 0), (30, 0), (35, 1), (45, 1)])
    P_ = lambda i: pref_elbow(ps[i], G_(i), UPK(O_(i)))
    right_track(ps, G_, {0: PHI0, N - 1: PHI0}, P_, cl, lambda i: 100 if i <= REG1 or i >= BACK0 else (1.2 if 16 <= i <= 24 else .35 if i in (15, 25) else .08))
    CLOTH['AS_Slash'] = cloth(ps, False, {'cape': (1, 1, 1, 0)}, {}, 0, ends=({k: v[0] for k, v in CLOTH['AS_Idle'].items()},) * 2); write('AS_Slash', ps, False)
    tip = [P.P['Sword_R'] + P.D['Sword_R'] @ SW0 @ V((0, 0, SW_TIP)) for P in ps]; sp_ = [(tip[min(N - 1, i + 1)] - tip[max(0, i - 1)]).length * 15 for i in range(N)]; fast = max(range(17, 28), key=lambda i: sp_[i]); sc['slash_nhanh_nhat'] = fast
    print('SLASH toc do mui m/s', [round(x, 1) for x in sp_], 'nhanh nhat khung', fast, 'mui thap nhat', round(min(x.z for x in tip), 4)); print('SLASH xoan', [round(P.info['tw']) for P in ps], 'gap', [round(P.info['sw']) for P in ps], 'xoay kiem', [round(P.info['rho']) for P in ps], 'thieu tam', [round(P.info['overr'], 3) for P in ps]); print('SLASH khuyu', [round(P.info['phi']) for P in ps]); print('SLASH chan', max(P.info['over_l'] for P in ps), max(P.info['over_r'] for P in ps)); return ps
if 'Slash' in WANT: CL['Slash'] = make_slash()

# ---------- clip noi ----------
VWALK = 1.8
NT, REGT = 18, 8                                                       # 0,6 s; 7 khung doi cho nam
def make_trans(name, to_walk):
    W_ = CL['Walk']; NW = len(W_); T_ = NT / FPS; k0 = NW // 2 - NT if to_walk else 0; WP = lambda i: W_[(k0 + i) % NW]; yw = (WF.y0 + WF.vT * .5) if to_walk else WF.y0
    D_ = (yw - ILF.y) if to_walk else (ILF.y - yw); g = VWALK * T_ / D_ - 1
    disp = (lambda i: D_ * (i / NT)**(g + 1)) if to_walk else (lambda i: D_ * (1 - (1 - i / NT)**(g + 1)))
    mix_ = lambda i: ss(i / NT) if to_walk else 1 - ss(i / NT)              # 1 = dang di bo
    ARML = ['clavicle_l', 'upperarm_l', 'lowerarm_l', 'hand_l'] + [b for b in BN if b.endswith('_l') and b.startswith(('thumb', 'index', 'middle', 'ring', 'pinky'))]
    def legs(P, i):
        w = mix_(i); y = (ILF.y + disp(i)) if to_walk else (yw + disp(i)); p = .5 - (NT - i) / NW if to_walk else i / NW; a = WF(p, '_l')[3] if 0 <= p <= (WF.S if to_walk else .33) else 0
        a = a * (ss(1 + (p - .3) * 5) if to_walk else 1); R_ = rot(X, a); piv = HEEL if a < 0 else (H['ball_l'] - H['foot_l'] if WALK_G.get('khop_mui') else BALL); x = ILF.x * (1 - w) + WALK_G['ax'] * w; yl = ILY * (1 - w) + WALK_G['toe'] * w; P.leg('_l', V((x, y, AZ)) + rot(Z, yl) @ (piv - R_ @ piv), a, yl, 0 if a > 0 else a, V((.10 * (1 - w) + WALK_G['knee'] * w, -1, 0))); P.info['ct_l'] = (True, a)
        own = (1 + (i - NT) / NW) % 1 if to_walk else .5 + i / NW; yy, zz, xo, f, toe, ct = WF(own, '_r'); wk = V((-WALK_G['ax'] + xo, yy, zz)); yaw = -WALK_G['toe']; go = disp(i) if to_walk else disp(i) - D_
        if to_walk: u = ss((i - 3.5) / 11); lift = .05 * math.sin(pi * max(0, min(1, (i - 3.5) / 12)))**1.5 * (1 - u * .6); hold_ = i <= 3
        else:
            u = 1 - ss((i - 2) / 11.5); lift = .045 * math.sin(pi * max(0, min(1, (i - 3) / 10.5)))**1.5; hold_ = i >= 14; e_ = disp(i) - VWALK * i / FPS; wk = wk + V((0, e_ * (1 if i <= 3 else 1 - ss((i - 3) / 6)), 0))
        fr = IRH * (1 - u) + f * u; yr = IRY * (1 - u) + yaw * u; idl = foot_ball(IRB, IRH, IRY) + V((0, go, 0)); a_ = idl.lerp(wk, u) + V((0, 0, lift)); tr = toe * u
        lo = min((rot(X, fr) @ HEEL).z, (rot(X, fr) @ BALL).z, (rot(X, fr) @ BALL).z + (rot(X, tr) @ V((0, -.075, .004))).z) + a_.z
        if lo < -1e-4: a_.z -= lo
        P.leg('_r', a_, fr, yr, tr, V((-.32 * (1 - u) - WALK_G['knee'] * u, -1, 0))); P.info['ct_r'] = (hold_ or (not to_walk and own <= WF.S and i <= 2) or (to_walk and i == NT), fr)
    drop = np.zeros(NT + 1); La = (H['calf_l'] - H['thigh_l']).length + (H['foot_l'] - H['calf_l']).length
    for it in range(25):
        ps = []
        for i in range(NT + 1):
            P = Pose(); A, w = WP(i), mix_(i); P.off = I0.off.lerp(A.off, w) - V((0, 0, float(drop[i]))); P.loc.update({b: slerpm(I0.loc.get(b, I3), A.loc.get(b, I3), w) for b in list(DEV) + ARML}); P.fk(['root'] + list(DEV)); legs(P, i); ps.append(P)
        ex = np.array([max((P.P['foot' + sf] - P.P['thigh' + sf]).length + P.info['over' + sf] for sf in ('_l', '_r')) for P in ps]) - .9925 * La; ex[0] = ex[-1] = 0; ex = np.maximum(ex, 0)
        if ex.max() < 5e-4: break
        q = np.pad(ex, 2); drop += np.max([q[2 + k:len(q) - 2 + k] * c for k, c in ((-2, .4), (-1, .8), (0, 1.02), (1, .8), (2, .4))], 0); drop[0] = drop[-1] = 0
    for P in ps: P.fk(ARML)
    E_ = W_[NW // 2] if to_walk else W_[0]; phw = phi_of(E_.P['upperarm_r'], E_.P['hand_r'], E_.P['lowerarm_r'] - (E_.P['upperarm_r'] + E_.P['hand_r']) / 2); cw = lambda i: ICL.to_quaternion().slerp(WP(i).info['clav'].to_quaternion(), mix_(i)).to_matrix()
    def G_(i):
        q = i if to_walk else NT - i; dy = disp(i) if to_walk else disp(i) - D_; u = ss(q / REGT); pl = planted(u, SPIN * u, dy)
        if q <= REGT: return pl[0], pl[1], pcurve(q / REGT), 0
        w = ss((q - REGT) / (NT - REGT)); A = WP(i); sp, Ds = pl[0].lerp(A.P['Sword_R'], w), slerpm(pl[1], A.D['Sword_R'], w); return guard_tip(sp, Ds @ SW0.col[2], .035 * ss((q - REGT) / 2.5)) if q < NT else sp, Ds, ARC, ss((q - REGT) / 2) * ss((NT - q) / 2)
    fix = {0: PHI0, NT: phw} if to_walk else {0: phw, NT: PHI0}
    right_track(ps, G_, fix, lambda i: pref_elbow(ps[i], G_(i), 1 - ss(((i if to_walk else NT - i) - 5) / 7)), cw, lambda i: 100 if (i if to_walk else NT - i) <= REGT else .3)
    a, b = {k: v[0] for k, v in CLOTH['AS_Idle'].items()}, {k: v[NW // 2 if to_walk else 0] for k, v in CLOTH['AS_Walk'].items()}; CLOTH[name] = cloth(ps, False, {k: tuple(x * .5 for x in v) for k, v in WCL['drag'].items()}, {}, 0, ends=(a, b) if to_walk else (b, a), blend=(8, 8), backends=({}, WCL['back']) if to_walk else (WCL['back'], {}))
    write(name, ps, False); q = E_; e = ps[-1] if to_walk else ps[0]; dm = lambda A, B_: max(((A.P[b] - B_.P[b]).length, b) for b in BN); sc[name + '_g'] = g; sc[name + '_D'] = D_
    print('TR', name, 'g %.3f D %.3f' % (g, D_), 'khop Walk', dm(e, q), 'khop Idle', dm(ps[0] if to_walk else ps[-1], I0), 'ha hong', round(drop.max(), 3)); print('TR xoan', [round(P.info['tw']) for P in ps], 'gap', [round(P.info['sw']) for P in ps], 'thieu', max(P.info['overr'] for P in ps), 'chan', max(max(P.info['over_l'], P.info['over_r']) for P in ps), 'mui z', [round((P.P['Sword_R'] + P.D['Sword_R'] @ SW0 @ V((0, 0, SW_TIP))).z, 3) for P in ps]); return ps
if 'Trans' in WANT: CL['I2W'] = make_trans('AS_IdleToWalk', True); CL['W2I'] = make_trans('AS_WalkToIdle', False)

# ---------- chem khi dang di / chay: dau va cuoi = AS_Walk khung 0 ----------
def make_slash_move(name='AS_SlashMove', K0=0):                          # K0: khung AS_Walk o hai dau. 0 = chan trai truoc, 13 = chan phai truoc
    N, C0, C1, SH = 33, 9, 20, 7; W0, SS_ = CL['Walk'][K0], CL['Slash']; sf_ = lambda i: SS_[max(16, min(27, i + SH))]     # khung C0..C1 = AS_Slash khung 16..27, cung toc do
    ARML = ['clavicle_l', 'upperarm_l', 'lowerarm_l', 'hand_l'] + [b for b in BN if b.endswith('_l') and b.startswith(('thumb', 'index', 'middle', 'ring', 'pinky'))]
    w = lambda i: ss(i / C0) * (1 - ss((i - C1) / (N - 1 - C1))); wl = lambda i: ss(i / (C0 + 1)) * (1 - ss((i - C1 - 1) / (N - 2 - C1)))
    ft = {}
    FR, RE = ('_l', '_r') if K0 == 0 else ('_r', '_l')                      # chan truoc, chan sau
    for sf, q in ((FR, 0.), (RE, .5)):
        f0 = WF(q, sf)[3]; yw = WALK_G['toe'] * (1 if sf == '_l' else -1); piv = HEEL if f0 < 0 else BALL; a0 = W0.P['foot' + sf].copy(); ft[sf] = (f0, yw, a0 + rot(Z, yw) @ rot(X, f0) @ piv, piv)     # diem ty dung yen suot clip
    fl = pcv([(0, ft[FR][0]), (4, 0), (27, 0), (32, ft[FR][0])]); fr0 = ft[RE][0]; fr = pcv([(0, fr0), (8, max(4, fr0 * .5)), (12, fr0), (17, max(fr0, 34)), (21, max(fr0, 34)), (32, fr0)])
    def legs(P, i):
        for sf, f in ((FR, fl(i)), (RE, fr(i))): _, yw, G0, piv = ft[sf]; sg = 1 if sf == '_l' else -1; P.leg(sf, G0 - rot(Z, yw) @ rot(X, f) @ piv, f, yw, 0 if f > 0 else f, V((WALK_G['knee'] * sg, -1, 0))); P.info['ct' + sf] = (True, f)
    La = (H['calf_l'] - H['thigh_l']).length + (H['foot_l'] - H['calf_l']).length; drop = np.zeros(N)
    for it in range(30):
        ps = []
        for i in range(N):
            P = Pose(); A = sf_(i); d = A.off - I0.off; u = w(i); P.off = W0.off + V((d.x * .8, d.y * .8, d.z * .5)) * u - V((0, 0, float(drop[i])))
            P.loc.update({b: slerpm(W0.loc[b], A.loc[b], u) for b in DEV}); P.loc.update({b: slerpm(W0.loc.get(b, I3), A.loc.get(b, I3), wl(i)) for b in ARML}); P.fk(['root'] + list(DEV)); legs(P, i); ps.append(P)
        ex = np.array([max((P.P['foot' + sf] - P.P['thigh' + sf]).length + P.info['over' + sf] for sf in ('_l', '_r')) for P in ps]) - .9925 * La; ex[0] = ex[-1] = 0; ex = np.maximum(ex, 0)
        if ex.max() < 5e-4: break
        q = np.pad(ex, 3); drop += np.max([q[3 + k:len(q) - 3 + k] * c for k, c in ((-3, .3), (-2, .6), (-1, .9), (0, 1.02), (1, .9), (2, .6), (3, .3))], 0); drop[0] = drop[-1] = 0
    for P in ps: P.fk(ARML)
    cw = lambda i: slerpm(W0.info['clav'], sf_(i).loc['clavicle_r'], w(i))
    for i, P in enumerate(ps): P.loc['clavicle_r'] = cw(i); P.fk(['clavicle_r', 'upperarm_r'])
    rel_ = lambda P: P.P['Sword_R'] - P.P['upperarm_r']; r0 = rel_(W0); D0 = W0.D['Sword_R']; t0, e0 = D0 @ SW0.col[2], D0 @ SW0.col[0]; cut = [(i, SS_[i + SH]) for i in range(C0, C1 + 1)]
    gk = [(0, r0), (5.0, V((-.27, -.33, -.08)))] + [(i, rel_(A)) for i, A in cut] + [(26, V((.09, -.40, -.42)))] + ([(29.3, r0.lerp(V((.09, -.40, -.42)), .32) + V((-.02, -.07, .03)))] if K0 else []) + [(N - 1, r0)]
    tk = [(0, t0), (3.2, V((-.28, -.90, .15)).normalized()), (5.4, V((-.38, -.45, .80)).normalized()), (7.1, V((-.25, .25, .94)).normalized())] + [(i, A.D['Sword_R'] @ SW0.col[2]) for i, A in cut] + [(N - 1, t0)]
    ek = [(0, e0), (3.2, V((-.10, -.25, -.96))), (5.4, V((-.10, -.85, -.50))), (7.1, V((-.05, -.97, .20)))] + [(i, A.D['Sword_R'] @ SW0.col[0]) for i, A in cut] + [(N - 1, e0)]
    z3 = V((0, 0, 0)); sm = lambda K: (lambda i: V([hermite([(k, v[c]) for k, v in K], i, 0., 0.) for c in range(3)])); ga, ta, ea = sm(gk), sm(tk), sm(ek)
    def G_(i):
        if i in (0, N - 1): return W0.P['Sword_R'].copy(), D0.copy(), ARC, 0
        t = ta(i).normalized(); return guard_tip(ps[i].P['upperarm_r'] + ga(i), t, .06), blade(t, ea(i)), ARC, ss(i / 2) * ss((N - 1 - i) / 2)
    phw = phi_of(W0.P['upperarm_r'], W0.P['hand_r'], W0.P['lowerarm_r'] - (W0.P['upperarm_r'] + W0.P['hand_r']) / 2)
    right_track(ps, G_, {0: phw, N - 1: phw}, lambda i: pref_elbow(ps[i], G_(i), 0), cw, lambda i: 1.2 if C0 <= i <= C0 + 8 else .15)
    b = {k: v[K0] for k, v in CLOTH['AS_Walk'].items()}; CLOTH[name] = cloth(ps, False, {k: tuple(x * .5 for x in v) for k, v in WCL['drag'].items()}, {}, 0, ends=(b, b), blend=(8, 8), backends=(WCL['back'], WCL['back']))
    write(name, ps, False); tip = [P.P['Sword_R'] + P.D['Sword_R'] @ SW0.col[2] * SW_TIP for P in ps]; v_ = [(tip[min(N - 1, i + 1)] - tip[max(0, i - 1)]).length * 15 for i in range(N)]; fast = max(range(C0 + 1, C1), key=lambda i: v_[i]); sc[name + '_nhanh_nhat'] = fast
    dm = lambda A, B_: max(((A.P[b] - B_.P[b]).length, b) for b in BN)
    print('SM', name, 'nhanh nhat', fast, 'mui m/s', [round(x, 1) for x in v_], 'mui z min', round(min(x.z for x in tip), 3), 'khop', dm(ps[0], W0), dm(ps[-1], W0)); print('SM xoan', [round(P.info['tw']) for P in ps], 'gap', [round(P.info['sw']) for P in ps], 'rho', [round(P.info['rho']) for P in ps]); print('SM khuyu', [round(P.info['phi']) for P in ps], 'thieu', max(P.info['overr'] for P in ps), 'chan', max(max(P.info['over_l'], P.info['over_r']) for P in ps), 'ha', np.round(drop.max(), 3), 'pitch phai', round(fr0)); return ps
if 'Move' in WANT: CL['Move'] = make_slash_move(); CL['MoveR'] = make_slash_move('AS_SlashMove_R', 13)
if __name__ == '__main__' and 'NOSAVE' not in arg:
    bpy.ops.wm.save_as_mainfile(filepath=OUTB, compress=True)
