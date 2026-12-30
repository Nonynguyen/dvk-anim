"""a10_light.py -- chuoi danh thuong moi AS_Light1..4 tu mot mach lien 'Sword - light combo' (Universal Animation Library 2, Quaternius, CC0).
blender -b <blend co Armature> -P a10_light.py -- <blend ra>
Bon don cat tu cung mot mach nen khung 0 don N+1 = tu the don N o khung_noi. Kiem lay thang tu nut kiem cua clip nguon. Duoi moi clip thu ve AS_Idle khung 0."""
import sys, os
_o = sys.argv[sys.argv.index('--') + 1:]; OUTC = _o[0]; sys.argv = sys.argv[:sys.argv.index('--') + 1] + [OUTC]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a10_combo as CB
globals().update({k: v for k, v in CB.__dict__.items() if not k.startswith('__')})
_z = np.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'Mocap', 'user_anim_light', 'user_anim_light.npz')); c0 = 'Light Combo|'
YAW = -12.; _r = np.array(rot(Z, YAW)); M_ = CB.MX2                          # ca mach troi 12 do sang trai: xoay cho di thang
for q in ('P', 'SP', 'SD', 'SE'): M_['LC|' + q] = _z[c0 + q].astype(float) @ _r.T
M_['LC|D'] = _r @ _z[c0 + 'D'].astype(float); M_['LC|H'] = _z[c0 + 'H']; M_['LC|B'] = _z[c0 + 'B']; CB.Q.MX = M_
SG = 1. if SW0.col[0].dot(FWD) > 0 else -1.; _fg = (M_['LC|D'][:, list(M_['LC|B']).index('RightHand')] @ np.array([-1., 0, 0])); _s = np.sign((M_['LC|SE'] * _fg).sum(1)); M_['LC|SE'] = M_['LC|SE'] * _s[:, None] * SG
print('CANH dau', SG, 'doi dau', int((_s < 0).sum()), 'ngon.canh', np.round(np.abs((M_['LC|SE'] * _fg).sum(1)).min(), 2))
class LShot(CShot):
    nga = don = None                                                         # don: them do doi hong (m); nga(b, i): xoay them trong the gioi cho dot b
    def hips(s, i): h = CShot.hips(s, i); return h + s.don(i) * s.wo(i) if s.don else h
    def loc(s, b, i):
        L = CShot.loc(s, b, i)
        if not s.nga: return L
        k = DEV.index(b); D = Matrix.Identity(3)
        for c in DEV[:k]: D = D @ CShot.loc(s, c, i)
        return ((s.nga(DEV[k - 1], i) if k else Matrix.Identity(3)) @ D).transposed() @ s.nga(b, i) @ D @ L
    def hand(s, i): a = V(s.at(s.m.p('RightArm'), i)); return (V(s.at(M_['LC|SP'], i)) - a) * AR, V(s.at(M_['LC|SD'], i)).normalized(), V(s.at(M_['LC|SE'], i)).normalized()
import inspect
_fp = inspect.getsource(CB.Q.foot_plan)                                   # ban foot_plan cho ban chan XOAY quanh mui trong pha tru: vi tri va yaw la ham cua khung
for a_, b_, n_ in (("C.append((a, b, V((q[0][0], q[0][1], AZ)), q[1] if callable(q[1]) else (lambda i, v=q[1]: v), q[2]))", "C.append((a, b, q[0], q[1] if callable(q[1]) else (lambda i, v=q[1]: v), q[2]))", 1), ("p = pf(i); return ankle(F, p, y, sf), p, y, min(p, 0), True", "p = pf(i); return ankle(F(i), p, y(i), sf), p, y(i), min(p, 0), True", 1), ("c0[2]", "c0[2](c0[1])", None), ("c1[2]", "c1[2](c1[0])", None), ("c0[4]", "c0[4](c0[1])", None), ("c1[4]", "c1[4](c1[0])", None)):
    assert _fp.count(a_) == n_ if n_ else _fp.count(a_) > 0, a_; _fp = _fp.replace(a_, b_)
exec(_fp.replace('def foot_plan', 'def foot_xoay'))
def tru(ball, yw, sf): return lambda i: V((ball[0], ball[1], AZ)) - (lambda s_: V((s_.x, s_.y, 0)))(rot(Z, yw(i)) @ SOLE[sf])      # co chan phang khi mui giay dung yen o ball
SRC = lambda x, y: _r @ np.array([x, y, 0.])
def canh_thu(tk, A, e0, i0, n, vong=0):
    """canh luoi luc thu kiem: van chuyen song song theo duong huong mui, rai deu goc lech con lai -> khong qua diem suy bien"""
    f = vk0([(0, sword_axes(A)[0])] + [(k, V(v).normalized()) for k, v in tk] + [(n, sword_axes(I0)[0])]); d = [f(i).normalized() for i in range(i0, n + 1)]; E = [(e0 - d[0] * e0.dot(d[0])).normalized()]
    for a, b in zip(d, d[1:]): e = a.rotation_difference(b) @ E[-1]; E.append((e - b * e.dot(b)).normalized())
    eb = sword_axes(I0)[1]; t = d[-1]; eb = (eb - t * eb.dot(t)).normalized(); ph = math.atan2(E[-1].cross(eb).dot(t), E[-1].dot(eb)) + 2 * pi * vong; print('CANH THU goc bu', round(deg(ph))); m = n - i0
    return [(i0 + j, Matrix.Rotation(ph * ss(j / m), 3, d[j]) @ E[j]) for j in range(1, m)]
def don(name, prev, n, keys, S, wout, k, peak, steps, back, win=3., lim=.985, clear=.04, adv=10., cut=None, org=None, vong=0, duoi=None, luc=None):
    L = LK[prev] if prev else None; A = L['A'] if L else I0; T = lambda i: pchip(keys, max(0, min(n, i))); sh = LShot('LC', T, org if org else (L['org'][0], L['org'][1] + L['go'](L['k']))); sh.don, sh.nga = luc or (None, None); xs = np.linspace(0, n, 900); ts = [T(x) for x in xs]; inv = lambda t: float(np.interp(t, ts, xs))
    wi = lambda i: ss(i / win); wo = lambda i: 1 - ss((i - wout) / (n - wout)); w = lambda i: wi(i) * wo(i); sh.setup(A, S, wi, wo); go = travel(sh, n, A, S, adv); feet = {}; pw = lambda q: V((SRC(*q) * sh.m.s)[:]) + sh.org
    for sf in ('_l', '_r'):
        if L: F, p0, y0, ct = flat_of(L, sf)
        else: F, p0, y0 = FI[sf][0], 0., FI[sf][1]
        q = steps[sf]; con = []; pt = lambda i, sf=sf: float(np.clip(sh.foot(sf, i)[1], 0, 42)); b = q[0]; b = n if len(q) == 1 else inv(b) if b > 0 else -b; sy = lambda i, sf=sf: float(sh.at(sh.FF[sf][2], i)); bl = F + rot(Z, y0) @ SOLE[sf]; dy = wrap(sy(0) - y0); yl = lambda i, sy=sy, y0=y0, dy=dy: y0 + dy * wi(i) + sy(i) - sy(0)
        if len(q) == 1: yl = lambda i, f=yl, y0=y0: y0 + (f(i) - y0) * wo(i)
        con.append((0, b, (tru(bl, yl, sf), (lambda i, p0=p0, b=b: p0 + (max(p0, 14.) - p0) * ss((i - max(0, b - 3)) / max(.5, b - max(0, b - 3)))) if len(q) > 1 else (lambda i, p0=p0: p0 + (pt(i) - p0) * w(i)), yl)))
        for t0, t1, xy_, e in q[1:-1]:                                    # xy_ = cho mui giay ty xuong, toa do nguon
            a = inv(t0); g = pw(xy_); con.append((a, e, (tru(g, sy, sf), (lambda i, a=a: pt(i) * ss((i - a) / 2) * (.35 + .65 * wo(i))), sy)))
        if len(q) > 1: con.append((q[-1], n, ((lambda i, sf=sf: V((FI[sf][0].x, FI[sf][0].y - S, AZ))), 0., (lambda i, sf=sf: FI[sf][1]))))
        feet[sf] = foot_xoay(sh, sf, con, clear, .035, hold=1.); print('CHAN', name, sf, [(round(a, 1), round(b, 1), [round(x, 2) for x in p[0](a)[:2]], round(p[2](a)), round(p[2](b))) for a, b, p in con])
    AA = lambda i: A if i <= win + .01 else I0; ps, drop = settle(n + 1, lambda i, d: body(sh, i, w(i), AA(i), d, feet, W={'hong': 1.}, go=go(i)), lim=lim, fixed=(0, n)); print('LT ha', name, np.round(drop * 100, 1).tolist())
    L0 = L['LB'] if L else LBASE; LS = (16, -15, 5); left_track(ps, sh, w, AA, off=(.10, 0, 0), base=lambda i: L0 if i <= win + .01 else LBASE); LB = lambda i: tuple(c0 + (c1 - c0) * w(i) for c0, c1 in zip(L0 if i <= win else LBASE, LS))
    H_ = [sh.hand(i) for i in range(n + 1)]
    if duoi: H_ = [duoi(i, h) for i, h in enumerate(H_)]
    cl = lambda i: slerpm(A.loc['clavicle_r'] if i <= win + .01 else ICR, clav_of(H_[i][0]), w(i)); clav_r(ps, cl); J = range(3 if L else 4, wout + 1); c_ = cut or (peak[0], peak[1] - 1)
    gk = [(j, H_[j][0]) for j in J] + [(i, g) for i, g, t in back]; tk = [(j, H_[j][1]) for j in J] + [(i, t) for i, g, t in back]; ek = [(j, H_[j][2]) for j in J] + canh_thu(tk, A, H_[wout][2], wout, n, vong); roll = lambda i: 3. if c_[0] <= i <= c_[1] else .3
    CB.Q.K.REACH_F[0] = duoi.tam if duoi else None
    carry_track(ps, gk, tk, ek, A, I0, cl, roll, zmin=.10, el=el_src(sh, ps, lambda i: ss((i - 1) / 3) * (1 - ss((i - wout) / 7)))); print('DUOI TAY %', name, [round((P.P['hand_r'] - P.P['upperarm_r']).length / (UL('_r') + FL('_r')) * 100, 1) for P in ps]); r = ket(name, ps, go, prev, k, feet, sh, LB, T, peak, 4, (-2, 2)); LK[name]['org'] = (sh.org.x, sh.org.y); return r
def duoi_thang(a, b, c, d, huong=(.0, -1., .03), mui=(.02, -1., .02)):
    """cu lao cuoi: tay duoi thang ve truoc, mui kiem noi tiep canh tay. w: 0 -> 1 trong [a, b], giu toi c, ve 0 o d"""
    L_ = (UL('_r') + FL('_r')) + .12   # vuot tam voi mot chut: IK khoa o 99,85% nen khuyu thang han
    W = lambda i: ss((i - a) / (b - a)) * (1 - ss((i - c) / (d - c)))
    def f(i, h):
        w = W(i)
        if w <= 0: return h
        g, t, e = h; q = (g.normalized().lerp(V(huong).normalized(), w)).normalized(); t2 = t.lerp(V(mui).normalized(), w).normalized(); e2 = t.rotation_difference(t2) @ e
        return q * (g.length * (1 - w) + L_ * w), t2, e2
    f.tam = lambda i: (UL('_r') + FL('_r')) * (.985 + .015 * W(i)) + .012 * W(i)
    return f
def thang(*cua, them=.20):
    """tay duoi thang o cac cua so (a, b, c, d): 0 -> 1 trong [a, b], giu toi c, ve 0 o d. Giu nguyen huong tay va huong kiem cua clip nguon, chi keo dai tam voi"""
    L_ = UL('_r') + FL('_r'); W = lambda i: max(ss((i - a) / (b - a)) * (1 - ss((i - c) / (d - c))) for a, b, c, d in cua)
    def f(i, h): w = W(i); g, t, e = h; return (g.normalized() * (g.length * (1 - w) + (L_ + them) * w), t, e) if w > 0 else h
    f.W = W; f.tam = lambda i: L_ * (.985 + .015 * W(i)) + .012 * W(i); return f
def gop(p, q):
    f = lambda i, h: q(i, p(i, h)); f.tam = lambda i: max(p.tam(i), q.tam(i)); return f
# muc luc don 4: he so (don hong, ha hong, cui, van). manh la ban trong game (chot 25-12-2026); vua, rat_manh chi dung cho mockup
LUC = dict(vua=(1., 1., 1., 1.), manh=(1.5, 1.7, 1.35, 1.5), rat_manh=(2., 2.4, 1.7, 1.9))[os.environ.get('DVK_LUC', 'manh')]
def lao(n):
    """cu dam don 4: van vai lay da, roi don hong + nga than theo mui kiem, vuot qua mot chut o khung 16-17 roi yen"""
    k = lambda *q: (lambda i: pchip(list(q), max(0, min(n, i)))); tien = k((0, 0), (6, 0), (11, .045), (12.6, .02), (14.8, -.14), (16.3, -.18), (19, -.157), (n, -.157)); ha = k((0, 0), (8, 0), (12, -.025), (14.8, -.065), (16.3, -.085), (20, -.06), (25, -.055), (34, 0), (n, 0))
    cui = k((0, 0), (5, 0), (11.5, -5), (12.8, 1), (15, 17), (16.5, 18), (20, 14), (25, 12.5), (36, 0), (n, 0)); van = k((0, 0), (5, -2), (11.8, -13), (14.8, 9), (16.5, 9), (20, 6), (25, 5), (36, 0), (n, 0))
    a, b, c, d = LUC; t0, h0, c0, v0 = tien, ha, cui, van; tien, ha, cui, van = (lambda i: a * t0(i)), (lambda i: b * h0(i)), (lambda i: c * c0(i)), (lambda i: d * v0(i))
    C = dict(pelvis=.3, spine_01=.55, spine_02=.8, chest=1., neck=.65, head=.2); Y = dict(pelvis=.25, spine_01=.5, spine_02=.8, chest=1., neck=.5, head=.1)
    return lambda i: V((0, tien(i), ha(i))), lambda b, i: Matrix.Rotation(rad(cui(i) * C[b]), 3, V((1, 0, 0))) @ Matrix.Rotation(rad(van(i) * Y[b]), 3, Z)
def lam():
    m = Mix('LC'); a = V((SRC(.255, -.255) * m.s)[:]); o1 = (FI['_l'][0].x - a.x, FI['_l'][0].y - a.y); print('TI LE', m.s, 'goc', o1, 'Idle chan', FI['_l'][0][:], FI['_r'][0][:])
    don('AS_Light1', None, 36, [(0, 1), (3, 6.5), (6.4, 11.2), (8.4, 16), (10.2, 20), (13, 21.6), (36, 22.6)], .12, 14, 13, (6, 12), {'_l': [0.], '_r': [-.6, (9.5, 0, (-.37, .16), 20), 30]},
        [(19, (.26, -.38, -.34), (.80, -.58, -.10)), (25, (.02, -.50, -.40), (.28, -.95, -.16)), (30, (-.17, -.30, -.50), (-.02, -.93, -.38))], win=3.5, org=o1)
    don('AS_Light2', 'AS_Light1', 38, [(0, 21.55), (4, 27), (8, 33), (9.6, 36), (11.6, 41), (13.5, 43.5), (15.5, 45), (38, 46)], .17, 17, 15, (9, 14), {'_l': [-23., 31], '_r': [22.4, (35.5, 0, (-.30, -.44), 38)]} if 0 else {'_l': [-31., 37], '_r': [22.4, (35.5, 0, (-.30, -.44), 21), 29]},
        [(22, (-.42, -.10, -.22), (-.88, -.32, -.36)), (28, (-.36, -.22, -.42), (-.50, -.75, -.43))], duoi=thang((8.5, 11.5, 17.5, 21.5)))          # het cu quet: khuyu khoa thang, giu qua khung noi 15
    don('AS_Light3', 'AS_Light2', 52, [(0, 44.7), (4, 54), (8, 63), (11.4, 73), (13, 76.5), (15, 81.5), (17, 85), (19, 86.5), (24, 94), (29, 104), (34, 113), (52, 116)], .60, 33, 18, (12, 18), {'_l': [51.5, (61, 0, (.05, -.55), 35), 43], '_r': [61.5, (79, 0, (.12, -.93), 44), 50.5]},
        [(37.5, (-.32, .27, -.05), (-.88, -.47, .06)), (41.5, (-.42, -.03, -.20), (-.62, -.78, -.08)), (46.5, (-.28, -.10, -.45), (-.28, -.92, -.30))], duoi=thang((-2, -1, 5, 10), (12.5, 15.5, 25, 32)))          # duoi don 3 di theo chinh doan lay da cua don 4 roi moi thu ve
    don('AS_Light4', 'AS_Light3', 46, [(0, 85.9), (4, 95), (8, 105), (12.2, 115.3), (13.4, 118.5), (15, 123), (16.8, 125), (24, 130), (46, 150)], .5 + .157 * LUC[0], 24, 24, (12, 18), {'_l': [87.5, (101, 0, (.38, -1.18), 26), 35], '_r': [108, (122.5, 0, (.31, -1.87 - .157 * LUC[0] / m.s), 36), 43.5]},
        [(31, (-.02, -.50, -.30), (.28, -.94, -.18)), (38, (-.17, -.28, -.48), (.0, -.92, -.38))], duoi=gop(duoi_thang(12.7, 15., 40, 50), thang((-2, -1, 1, 7))), luc=lao(46))
if __name__ == '__main__': lam(); bpy.ops.wm.save_as_mainfile(filepath=OUTC, compress=True)
