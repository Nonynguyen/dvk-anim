"""a10_dash.py -- 8 cu luot AS_Dash_* theo video mau Videos/dash.mp4 (dodge 8 huong, than luon nhin truoc), tay phai cam kiem.
blender -b Knight_Rig.blend -P a10_dash.py -- <blend ra> [F,L,...]      Mau: dap 0-3, bay 3-10, tiep dat 10-11, thap nhat 13, dung day 14-26 (30 fps).
Tinh trong khong gian THE GIOI (nguoi di D met theo huong d), clip luu tai cho: capsule trong game di theo cung duong go(i). Hai dau = AS_Idle khung 0."""
import sys, os
_o = sys.argv[sys.argv.index('--') + 1:]; OUTC = _o[0]; CHON = _o[1].split(',') if len(_o) > 1 else None
sys.argv = sys.argv[:sys.argv.index('--') + 1] + [OUTC]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a10_combo as CB
globals().update({k: v for k, v in CB.__dict__.items() if not k.startswith('__')})
import json
N = 26; f = math.sqrt(.5)
# truoc = -Y, trai nhan vat = +X.  d huong, D met, dan = chan dan, ng = nghieng than (do, huong), yh/yn = xoay hong/nguc, tay = co tay trai so voi vai, g/t = chuoi kiem so voi vai phai / huong mui (luon keo NGUOC huong luot)
BANG = {
 'F':  dict(d=(0, -1), D=3.2, dan='_l', ng=(44, (0, -1)), yh=-10, yn=-22, tay=(.12, -.36, -.24), g=(-.24, .24, -.42), t=(-.58, .80, -.15)),
 'FL': dict(d=(f, -f), D=3.1, dan='_l', ng=(42, (.6, -.8)), yh=28, yn=8, tay=(.16, -.34, -.28), g=(-.28, .18, -.42), t=(-.66, .73, -.17)),
 'FR': dict(d=(-f, -f), D=3.1, dan='_r', ng=(42, (-.6, -.8)), yh=-28, yn=-16, tay=(.40, .20, -.16), g=(-.24, .24, -.42), t=(-.50, .85, -.14)),
 'L':  dict(d=(1, 0), D=2.9, dan='_l', ng=(41, (.90, -.44)), yh=14, yn=2, tay=(.24, -.20, -.43), g=(-.36, .04, -.38), t=(-.94, .22, -.24)),
 'R':  dict(d=(-1, 0), D=2.9, dan='_r', ng=(39, (-.90, -.44)), yh=-14, yn=0, tay=(.50, .06, -.10), g=(-.08, -.34, -.38), t=(.74, -.65, .12)),
 'B':  dict(d=(0, 1), D=2.7, dan='_l', ng=(32, (.1, -1)), yh=12, yn=16, tay=(.36, -.22, -.24), g=(-.16, -.32, -.40), t=(-.06, -.98, .06)),
 'BL': dict(d=(f, f), D=2.7, dan='_l', ng=(30, (.35, -.94)), yh=10, yn=6, tay=(.36, -.16, -.32), g=(-.26, -.26, -.38), t=(-.54, -.84, .04)),
 'BR': dict(d=(-f, f), D=2.7, dan='_r', ng=(30, (-.35, -.94)), yh=-10, yn=0, tay=(.44, -.22, -.12), g=(-.12, -.32, -.40), t=(.40, -.91, .10)),
}
S_ = [(0, 0), (1, .01), (2, .045), (3, .13), (5, .39), (8, .76), (10, .92), (12, .985), (14, 1), (N, 1)]
KHO = {'_l': 1, '_r': -1}
def pc(*k): return lambda i: pchip(list(k), max(0, min(N, i)))
def day(a, b, i): return 0. if i <= a else 1. if i >= b else (lambda u: u**3 * (10 - 15 * u + 6 * u * u))((i - a) / (b - a))
def dash(k):
    q = BANG[k]; ten = 'AS_Dash_' + k; d = V((*q['d'], 0)); go = lambda i: q['D'] * pc(*S_)(i); dan = q['dan']; sau = '_r' if dan == '_l' else '_l'
    ngang = abs(d.x) > .9; lui = d.y > .1; tien = d.y < -.1
    w = pc((0, 0), (3, .85), (6, 1), (11, .95), (14, .88), (20, .30), (N, 0)); wy = pc((0, 0), (3, .9), (6, 1), (13, .8), (21, .15), (N, 0))
    ha = pc((0, 0), (2, .13), (5, .15), (8, .22), (11, .36), (13, .38), (17, .24), (22, .04), (N, 0)); xo = pc((0, 0), (2, .06), (6, .02), (11, .04), (14, .10), (18, .09), (23, .01), (N, 0))
    A0, th = V(q['ng'][1] + (0,)).normalized(), q['ng'][0]; TR = {'pelvis': .40, 'spine_01': .60, 'spine_02': .80, 'chest': 1., 'neck': .62, 'head': .22}; XO = {'pelvis': 0., 'spine_01': .35, 'spine_02': .7, 'chest': 1., 'neck': .6, 'head': 0.}
    # ---- lung deo: hong di truoc, dot song tren tre dan (khung); CO/c = quan tinh: nguc tre lai luc bat, gap theo da luc tiep dat, duoi qua mot chut roi moi yen
    TRE = {'pelvis': 0., 'spine_01': .6, 'spine_02': 1.2, 'chest': 1.9, 'neck': 2.6, 'head': 3.0}; CO = {'pelvis': -.40, 'spine_01': .10, 'spine_02': .60, 'chest': 1., 'neck': 1.15, 'head': .30}
    c = pc((0, 0), (2, -.5), (5, -1), (8, -.35), (11, .45), (14, 1), (17, .55), (20, -.18), (23, -.14), (N, 0)); CU = 17. if tien else 15.; ad_ = Z.cross(d); tr_ = lambda i, b: i - TRE[b] * math.sin(pi * i / N)
    # ---- chan: tru (0, a) tai Idle -> bay -> tru (b, c) -> buoc ve Idle (c, e)
    F0 = {s: FI[s][0].copy() for s in FI}; Y0 = {s: FI[s][1] for s in FI}
    giua = (F0['_l'] + F0['_r']) / 2; ben = V((-d.y, d.x, 0))
    def dat(s, xa): z = giua + d * xa + ben * (F0[s] - giua).dot(ben) * (.9 if not ngang else .8); z.z = AZ; return z
    P1 = {dan: dat(dan, .52 if ngang else .50 if not lui else .52), sau: dat(sau, -.72 if ngang else -.56 if not lui else -.46)}
    y1 = {dan: Y0[dan] + (KHO[dan] * 34 if ngang else (KHO[dan] * 14 if k != 'F' and not lui else (KHO[dan] * 16 if lui else -Y0[dan]))), sau: Y0[sau]}
    g1 = {dan: 0., sau: 38. if tien else 10. if ngang else 0.}
    MOC = {dan: (1.2, 10., 18., 24.), sau: (3.3, 11.2, 13.5, 20.)}; CAO = {dan: .17, sau: .15}
    def chan(s):
        a, b, c, e = MOC[s]
        def fn(i):                                                       # -> co chan (the gioi), goc, yaw, goc mui, dang cham
            gd = d * go(i)
            if i <= a: p = (34. if s == sau else 16.) * ss(i / a)**1.5 * (0 if lui else 1); return ankle(F0[s], p, Y0[s], s), p, Y0[s], 0., True
            if i < b:
                u = (i - a) / (b - a); v = ss(u); pa = (34. if s == sau else 16.) * (0 if lui else 1); r0 = F0[s] - d * go(a); r1 = P1[s] + d * (q['D'] - go(b)); r = r0.lerp(r1, v)
                p = pa * (1 - v) + g1[s] * v + (34 if s == sau else 10) * math.sin(pi * u)**2; y = Y0[s] + (y1[s] - Y0[s]) * v; r.z = AZ + CAO[s] * math.sin(pi * min(1, u * 1.05 if u < .9 else u))**1.1
                return ankle(r + gd, p, y, s), p, y, p * .4 * (1 - v), False
            if i <= c: p = g1[s] + (30. - g1[s]) * ss((i - c + 2.5) / 2.5) if c < N else g1[s]; return ankle(P1[s] + d * q['D'], p, y1[s], s), p, y1[s], 0., True
            if i < e:
                m = day(c, e, i); u = (i - c) / (e - c); r = P1[s].lerp(F0[s], m) + d * q['D']; r.z = AZ + .055 * math.sin(pi * u)**1.2; p = 30. * (1 - m) + 8 * math.sin(pi * u)**2; y = y1[s] + (Y0[s] - y1[s]) * m; return ankle(r, p, y, s), p, y, p * .5, False
            return ankle(F0[s] + d * q['D'], 0., Y0[s], s), 0., Y0[s], 0., True
        return fn
    feet = {s: chan(s) for s in ('_l', '_r')}
    def build(i, drop):
        if i in (0, N): return sao(I0)
        P = Pose(); W = w(i); ax = Z.cross(A0); ab = lambda b: Matrix.Rotation(rad(CU * CO[b] * c(tr_(i, b))), 3, ad_) @ Matrix.Rotation(rad((th - 3) * w(tr_(i, b)) * TR[b]), 3, ax) @ rot(Z, wy(tr_(i, b)) * (q['yh'] * (1 - XO[b]) + q['yn'] * XO[b]) * (1 if b != 'head' else .15)) @ I0.D[b]
        P.fk(['root']); P.loc['pelvis'] = P.D['root'].transposed() @ ab('pelvis'); P.off = I0.off + d * xo(i) - Z * (ha(i) * (1.2 if ngang else 1.) + drop); P.fk(['root', 'pelvis'])
        for b in DEV[1:]: P.setabs(b, ab(b))
        P.fk(['thigh_l', 'thigh_r'])
        for s in ('_l', '_r'):
            a, p, y, toe, ct = feet[s](i); a = a - d * go(i)
            if not ct:                                                   # chan dang vung: khong bao gio dai qua tam voi, keo ve phia hong
                h = P.P['thigh' + s]; r = a - h; L = .955 * LEG
                if r.length > L: a = h + r * (L / r.length)
            po = (IPO[s] * (1 - W) + (rot(Z, y) @ V((0, -1, 0)) + d * (.55 if s == dan and not lui else 0.) + V((KHO[s] * .12, 0, .15))).normalized() * W).normalized(); P.leg(s, a, p, y, toe, po); P.info['ct' + s] = (ct, p)
        return P
    ps, drop = settle(N + 1, build, .985, (0, N)); print('DASH', k, 'ha hong them cm', np.round(drop * 100, 1).tolist())
    # ---- tay trai
    c0 = I0.loc['clavicle_l']; r0 = I0.P['hand_l'] - I0.P['upperarm_l']; e0 = I0.P['lowerarm_l'] - (I0.P['upperarm_l'] + I0.P['hand_l']) / 2; T1 = V(q['tay']); wl = pc((0, 0), (4, .9), (7, 1), (12, .95), (15, .8), (22, .1), (N, 0))
    for i, P in enumerate(ps):
        if i in (0, N): continue
        u = wl(i); P.loc['clavicle_l'] = slerpm(c0, E3(0, -6, 10 * T1.y), u); P.fk(['clavicle_l', 'upperarm_l']); S0 = P.P['upperarm_l']; L_ = r0.length * (1 - u) + T1.length * u; r = (Quaternion().slerp(r0.rotation_difference(T1), u) @ r0).normalized() * L_
        P.arml(S0 + r, e0.normalized().lerp(V((.45, .75, -.25)), u), P.loc['clavicle_l'], LBASE[0] + (26 - LBASE[0]) * u, LBASE[1], LBASE[2])
    # ---- kiem
    G, T1 = V(q['g']), V(q['t']).normalized(); cl = lambda i: slerpm(ICR, clav_of(G), pc((0, 0), (5, 1), (13, 1), (23, 0), (N, 0))(i)); clav_r(ps, cl)
    ta0 = sword_axes(I0)[0]; gi = rel_s(I0); hg = lambda a, b, u: (Quaternion().slerp(a.rotation_difference(b), u) @ a).normalized(); ngoai = V((-.75, 0, .20)) if T1.y > 0 else V((0, -.10, .10))
    tm = (hg(ta0, T1, .5) + ngoai).normalized(); tk = [(3., tm), (6.2, T1), (10, (T1 + Z * .04).normalized()), (14, (T1 - Z * .03).normalized()), (20, (hg(ta0, T1, .42) + ngoai).normalized())]
    gk = [(3., gi.lerp(G, .55)), (6.2, G), (10, G + V((0, 0, .02))), (14, G - V((0, 0, .03))), (20, gi.lerp(G, .40))]
    fx = vk0([(0, ta0)] + tk + [(N, ta0)]); D_ = [fx(i).normalized() for i in range(N + 1)]; ed = [sword_axes(I0)[1]]
    for a, b in zip(D_, D_[1:]): e = a.rotation_difference(b) @ ed[-1]; ed.append((e - b * e.dot(b)).normalized())
    ph = math.atan2(ed[-1].cross(ed[0]).dot(ta0), ed[-1].dot(ed[0])); ek = [(j, Matrix.Rotation(ph * ss((j - 12) / (N - 12)), 3, D_[j]) @ ed[j]) for j in range(1, N)]
    carry_track(ps, gk, tk, ek, I0, I0, cl, lambda i: .3, zmin=.12)
    g = lambda a: tuple(a * x for x in (.7, 1., 1.2, 1.3)); drag = {'cape': g(16 if tien else 3), 'skirt_b': g(18 if tien else 2)[:3], 'skirt_r': g(16 if d.x > .1 else 2)[:3], 'skirt_l': g(16 if d.x < -.1 else 2)[:3], 'skirt_fl': g(12 if lui else 0)[:3], 'skirt_fr': g(12 if lui else 0)[:3]}
    CLOTH[ten] = cloth(ps, False, drag, {}, 0, ends=(C0_, C0_), floor=True); write(ten, ps, False); act = bpy.data.actions[ten]; act['di'] = [round(go(i), 4) for i in range(N + 1)]; act['huong'] = list(q['d']); v = rep('DASH', ten, ps, I0, I0)
    # ---- kiem tra: chan tru truot, mui kiem, luoi kiem cach than
    tr = 0.
    for s in ('_l', '_r'):
        for i in range(1, N + 1):
            if feet[s](i)[4] and feet[s](i - 1)[4] and int(i) - 1 >= 0: m = lambda j: ps[j].P['ball' + s] + d * go(j); tr = max(tr, (m(i) - m(i - 1)).length)
    XG = [('thigh_l', 'calf_l', .10), ('thigh_r', 'calf_r', .10), ('calf_l', 'foot_l', .075), ('calf_r', 'foot_r', .075), ('pelvis', 'chest', .15), ('neck', 'head', .10), ('lowerarm_l', 'hand_l', .05)]; gan = (9, '')
    for i, P in enumerate(ps):
        a = P.P['Sword_R'] + sword_axes(P)[0] * .16; b = P.P['Sword_R'] + sword_axes(P)[0] * SW_TIP
        for x, y, r in XG:
            for t in np.linspace(0, 1, 9):
                c = P.P[x].lerp(P.P[y], float(t)); u = max(0, min(1, (c - a).dot(b - a) / (b - a).length_squared)); m = (a.lerp(b, u) - c).length - r
                if m < gan[0]: gan = (round(m, 3), x, i)
    san = min(min(P.P[b + s].z for b in ('foot', 'ball')) for P in ps for s in ('_l', '_r'))
    kq = dict(D=q['D'], huong=q['d'], truot_cm=round(tr * 100, 2), kiem_cach_than_m=gan, mui_thap_m=round(min(x.z for x in tipv(ps)[0]), 3), mui_nhanh=round(max(v), 1), xoan=[round(min(P.info['tw'] for P in ps)), round(max(P.info['tw'] for P in ps))], gap=round(max(P.info['sw'] for P in ps)), chan_thap=round(san, 3)); print('KIEM', k, json.dumps(kq)); return kq
if __name__ == '__main__':
    import time; KQ = {}
    for k in (CHON or BANG): t0 = time.time(); KQ[k] = dash(k); print('GIAY', k, round(time.time() - t0, 1)); sys.stdout.flush()
    if len(KQ) == 8:
        THU = ['F', 'FR', 'R', 'BR', 'B', 'BL', 'L', 'FL']; L_ = ['// Sinh tu anims/kiem/script/a10_dash.py, khong sua tay. Thu tu: 0 truoc, moi buoc +45 do sang phai. Toc do capsule cm/s theo khung 30 fps.', 'static const TCHAR* DashNames[8] = { %s };' % ', '.join('TEXT("AS_Dash_%s")' % k for k in THU), 'static const float DashSpeed[8][%d] = {' % (N + 1)]
        for k in THU:
            x = np.array(list(bpy.data.actions['AS_Dash_' + k]['di'])) * 100; v = np.gradient(x) * 30; v[0] = 0; v = np.maximum(v, 0); v *= x[-1] / (np.trapezoid(v) / 30); L_.append('\t{ ' + ', '.join('%.1ff' % q for q in v) + ' }, // %s, %d cm' % (k, round(x[-1])))
        open(os.path.splitext(OUTC)[0] + '_DVKDashTable.inl', 'w', encoding='utf8', newline='\n').write('\n'.join(L_ + ['};', '']))
    bpy.ops.wm.save_as_mainfile(filepath=OUTC, compress=False)
