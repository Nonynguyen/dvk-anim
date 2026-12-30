"""a10_lib.py -- khung xuong, FK/IK hai khuc, vai so bo, ghi key. Tach tu mock_knight_03_anim.py, them xuong twist cua A09 va bo qua xuong la.
Huong truoc = -Y, met, root dung yen. Can mot blend co object 'Armature' chua it nhat 74 xuong v3 (Knight_mock.blend hoac Knight_Rig.blend)."""
import bpy, math, json, sys
from mathutils import Vector as V, Matrix, Quaternion
arm = bpy.data.objects['Armature']; ad = arm.data; sc = bpy.context.scene
arm.animation_data_clear()
BN = [b.name for b in ad.bones]                                    # cha truoc con
PAR = {b.name: (b.parent.name if b.parent else None) for b in ad.bones}
H = {b.name: b.head_local.copy() for b in ad.bones}; TL = {b.name: b.tail_local.copy() for b in ad.bones}
RR = {b.name: b.matrix_local.to_3x3() for b in ad.bones}
I3 = Matrix.Identity(3); rad = math.radians; deg = math.degrees; pi = math.pi
def rot(ax, d): return Matrix.Rotation(rad(d), 3, V(ax))
X, Y, Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))
def frame(d, h):
    d = d.normalized(); h = (h - d * h.dot(d)).normalized(); return Matrix((d, h, d.cross(h))).transposed()
def align(d0, h0, d1, h1): return frame(d1, h1) @ frame(d0, h0).transposed()
def two(S, T, a, b, pole):
    d = T - S; L = d.length; over = max(0, L - (a + b) * .9985); L = min(L, (a + b) * .9985); u = d.normalized(); T = S + u * L
    x = (a * a - b * b + L * L) / (2 * L); y = math.sqrt(max(0, a * a - x * x)); p = (pole - u * pole.dot(u)).normalized()
    return S + u * x + p * y, T, p.cross(u).normalized(), over
def twist(D, ax):                                                  # goc xoan cua D quanh ax (do), va goc nghieng con lai
    q = D.to_quaternion(); t = 2 * math.atan2(V((q.x, q.y, q.z)).dot(ax), q.w); t = (t + pi) % (2 * pi) - pi
    sw = q @ Quaternion(ax, -t); return deg(t), min(deg(sw.angle), 360 - deg(sw.angle))
def ss(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
SW0 = RR['Sword_R']; STAT = {}
KN = [H[n + '_01_r'] for n in ('index', 'middle', 'ring', 'pinky')]
LAT = (H['index_01_r'] - H['pinky_01_r']).normalized(); FWD = sum(KN, V()) / 4 - H['hand_r']; FWD = (FWD - LAT * FWD.dot(LAT)).normalized(); PALM = SW0.col[1].copy()
MIR = Matrix.Diagonal((-1, 1, 1))

GRIP = {'index': (43, 102, 172), 'middle': (71, 119, 195), 'ring': (81, 117, 180), 'pinky': (61, 171, 222)}   # goc tuyet doi so voi huong ban tay, khop theo can that 3,57 cm
def fingers_r(P, g=1.0, grip=None):
    ax = FWD.cross(PALM)
    for n, tgt in (grip or GRIP).items():
        pr = 0
        for k in range(3):
            b = '%s_0%d_r' % (n, k + 1); d = TL[b] - H[b]; a0 = deg(math.atan2(d.dot(PALM), d.dot(FWD))); need = (tgt[k] - a0) * g
            P.loc[b] = Matrix.Rotation(rad(need - pr), 3, ax); pr = need
    # ngon cai: khep vao can roi gap om
    b = 'thumb_01_r'; d = (TL['thumb_03_r'] - H[b]).normalized(); goal = (H['Sword_R'] + LAT * .040 + PALM * .018 + FWD * .034 - H[b]).normalized()
    ax1 = d.cross(goal).normalized(); P.loc[b] = Matrix.Rotation(d.angle(goal) * .9 * g, 3, ax1)
    ax2 = goal.cross(-PALM + FWD * .2).normalized()
    P.loc['thumb_02_r'] = Matrix.Rotation(rad(34 * g), 3, ax2); P.loc['thumb_03_r'] = Matrix.Rotation(rad(28 * g), 3, ax2)
def fingers_l(P, c):
    ax = MIR @ FWD.cross(PALM); ax = -ax                            # guong: truc quay dao dau
    for i, n in enumerate(('index', 'middle', 'ring', 'pinky')):
        for k in range(3): P.loc['%s_0%d_l' % (n, k + 1)] = Matrix.Rotation(rad(c * (.8 + .15 * i)), 3, ax)

class Pose:
    def __init__(s): s.loc = {}; s.lo = {}; s.D = {}; s.P = {}; s.off = V(); s.info = {}
    def fk(s, names):
        for b in names:
            p = PAR[b]
            if p is None: s.D[b] = I3.copy(); s.P[b] = V(); continue
            s.D[b] = s.D[p] @ s.loc.get(b, I3); s.P[b] = s.P[p] + s.D[p] @ (H[b] - H[p] + s.lo.get(b, V()))
            if b == 'pelvis': s.P[b] = H[b] + s.off
    def setabs(s, b, D): s.loc[b] = s.D[PAR[b]].transposed() @ D; s.fk([b])
    def trunk(s, pelvis, sp1, sp2, ch, neck, head, off):
        s.off = V(off); s.loc.update(pelvis=pelvis, spine_01=sp1, spine_02=sp2, chest=ch); s.fk(['root', 'pelvis', 'spine_01', 'spine_02', 'chest'])
        s.loc['neck'] = neck; s.fk(['neck']); s.setabs('head', head)
    def leg(s, sf, ank, pitch, yaw, toe, pole):
        t, c, f, bl = ('thigh' + sf, 'calf' + sf, 'foot' + sf, 'ball' + sf); s.fk([t])
        a = (H[c] - H[t]); b = (H[f] - H[c]); K, A, h, over = two(s.P[t], ank, a.length, b.length, pole)
        s.setabs(t, align(a, X, K - s.P[t], h)); s.setabs(c, align(b, X, A - K, h))
        Yw = rot(Z, yaw); s.setabs(f, Yw @ rot(X, pitch)); s.setabs(bl, Yw @ rot(X, toe)); s.info['over' + sf] = over
    def armr(s, grip, tip, pole, clav=I3):
        s.loc['clavicle_r'] = clav; s.fk(['clavicle_r', 'upperarm_r']); S = s.P['upperarm_r']
        u0 = H['lowerarm_r'] - H['upperarm_r']; f0 = H['hand_r'] - H['lowerarm_r']; h0 = u0.cross(f0).normalized()
        t = tip.normalized(); w = grip - (grip - S).normalized() * .09; g0 = H['Sword_R'] - H['hand_r']
        for _ in range(25):
            E, T, h, over = two(S, w, u0.length, f0.length, pole); f = (T - E).normalized()
            x = f - t * f.dot(t); x.normalize(); Dh = Matrix((x, t.cross(x), t)).transposed() @ SW0.transposed(); w = w.lerp(grip - Dh @ g0, .6)
        s.setabs('upperarm_r', align(u0, h0, E - S, h)); Df = align(f0, h0, T - E, h)
        tw, sw = twist(Df.transposed() @ Dh, f0.normalized())
        s.fore('_r', Df, tw, f0.normalized()); s.setabs('hand_r', Dh); fingers_r(s)
        s.loc['pauldron_r'] = I3.slerp_to(s.loc['upperarm_r'], .38) if hasattr(I3, 'slerp_to') else Quaternion().slerp(s.loc['upperarm_r'].to_quaternion(), .38).to_matrix()
        s.info.update(tw=tw, sw=sw, overr=over, goc=deg(f.angle(t)))
    def armh(s, hp, Dh, sp, Ds, pole, clav=I3, g=1.0, grip=None):       # dat co tay hp/Dh va kiem sp/Ds doc lap: Sword_R truot trong ban tay
        s.loc['clavicle_r'] = clav; s.fk(['clavicle_r', 'upperarm_r']); S = s.P['upperarm_r']
        u0 = H['lowerarm_r'] - H['upperarm_r']; f0 = H['hand_r'] - H['lowerarm_r']; h0 = u0.cross(f0).normalized()
        E, T, h, over = two(S, hp, u0.length, f0.length, pole)
        s.setabs('upperarm_r', align(u0, h0, E - S, h)); Df = align(f0, h0, T - E, h); tw, sw = twist(Df.transposed() @ Dh, f0.normalized())
        s.fore('_r', Df, tw, f0.normalized()); s.setabs('hand_r', Dh); fingers_r(s, g, grip)
        s.loc['Sword_R'] = Dh.transposed() @ Ds; s.lo['Sword_R'] = Dh.transposed() @ (sp - s.P['hand_r']) - (H['Sword_R'] - H['hand_r']); s.fk(['Sword_R'])
        s.loc['pauldron_r'] = s.pauldron(); s.info.update(tw=tw, sw=sw, overr=over, goc=deg((T - E).normalized().angle(Ds @ SW0.col[2])))
    def arml(s, wrist, pole, clav=I3, curl=9, tw=0, flex=0):
        s.loc['clavicle_l'] = clav; s.fk(['clavicle_l', 'upperarm_l']); S = s.P['upperarm_l']
        u0 = H['lowerarm_l'] - H['upperarm_l']; f0 = H['hand_l'] - H['lowerarm_l']; h0 = u0.cross(f0).normalized()
        E, T, h, over = two(S, wrist, u0.length, f0.length, pole); s.setabs('upperarm_l', align(u0, h0, E - S, h)); Df = align(f0, h0, T - E, h); ax = f0.normalized()
        s.fore('_l', Df, tw, ax); s.setabs('hand_l', Df @ Matrix.Rotation(rad(tw), 3, ax) @ Matrix.Rotation(rad(flex), 3, -(MIR @ FWD.cross(PALM)))); fingers_l(s, curl); s.info['overl'] = over
    def pauldron(s):                                                   # giap vai theo 38% phan NGHIENG cua bap tay, bo phan xoan nen khong lat
        u = (H['lowerarm_r'] - H['upperarm_r']).normalized(); return Quaternion().slerp(u.rotation_difference(s.loc['upperarm_r'] @ u), .38).to_matrix()
    def fore(s, sf, Df, tw, ax):                                       # xoan cang tay: co xuong twist cua A09 thi don vao do, khong thi vao lowerarm
        t = 'lowerarm_twist_01' + sf
        if t in PAR: s.setabs('lowerarm' + sf, Df); s.loc[t] = Matrix.Rotation(rad(tw * .85), 3, ax)
        else: s.setabs('lowerarm' + sf, Df @ Matrix.Rotation(rad(tw * .65), 3, ax))
    def done(s):
        for t, a, c in (('upperarm_twist_01', 'upperarm', 'lowerarm'), ('thigh_twist_01', 'thigh', 'calf')):      # nua tren tra bot xoan ve phia goc
            for sf in ('_l', '_r'):
                if t + sf in PAR and a + sf in s.loc:
                    ax = (H[c + sf] - H[a + sf]).normalized(); s.loc[t + sf] = Matrix.Rotation(rad(-.5 * twist(s.loc[a + sf], ax)[0]), 3, ax)
        s.fk(BN)

# ---------- chuoi vay / khan: moi dot mot goc vuon ra ngoai (tuyet doi) + mot goc bay ra sau ----------
LEGPT = [('thigh', 'calf', .45, .085), ('thigh', 'calf', .75, .08), ('thigh', 'calf', 1.0, .08), ('calf', 'foot', .3, .078), ('calf', 'foot', .65, .07), ('calf', 'foot', 1.0, .075), ('foot', 'heel', 1.0, .075)]
def legpts(P, sf):
    r = []
    for a, b, t, rd in LEGPT:
        pa = P.P[a + sf]; pb = P.P[b + sf] if b != 'heel' else pa + P.D[a + sf] @ V((0, .065, -.115)); r.append((pa.lerp(pb, t), rd))
    return r
CH = {'skirt_b': (Y, '_l_r', 1), 'skirt_fl': (V((.42, -.91, 0)), '_l', .62), 'skirt_fr': (V((-.42, -.91, 0)), '_r', .62), 'skirt_l': (X, '_l', .5), 'skirt_r': (-X, '_r', .5), 'cape': (Y, '_r', .8)}
TAIL = {'skirt_b': V((0, .36, -.35)), 'skirt_l': V((.26, .10, -.35)), 'skirt_r': V((-.26, .10, -.35))}
IDLE0 = {}
def cloth(poses, loop, drag, back, sway, margin=.02, ends=None, blend=(4, 6), backends=None, floor=False):
    """ends = (goc dau, goc cuoi) {chuoi: [do]}: neo hai dau clip khong lap. Tra ve goc tung khung."""
    N = len(poses); dt = 1 / 30; RES = {}
    for c, (n, legs, k_) in CH.items():
        bs = ['%s_%02d' % (c, k + 1) for k in range(4 if c == 'cape' else 3)]; axo = (-Z).cross(n); m = len(bs); lows = []
        # gioi han duoi de vai nam ngoai chan
        low = [[-60.0] * N for _ in bs]; base = []
        for i, P in enumerate(poses):
            P.fk([bs[0]]); D0 = P.D['pelvis'] if c != 'cape' else P.D['chest']; D0 = Quaternion().slerp(D0.to_quaternion(), .55).to_matrix(); base.append(D0)
        zf = [.02] * m
        def solve(i, th, side, clampit):
            P = poses[i]; j = P.P[bs[0]].copy(); out = []
            pts = [q for sf in ('_l', '_r') if sf in legs for q in legpts(P, sf)]
            for k, b in enumerate(bs):
                a = th[k]
                seg = TL[b] - H[b]; L = seg.length; so = math.atan2(seg.dot(n), -seg.z)
                if clampit:
                    need = -60
                    for p, rd in pts:
                        r = p - j; dep = -r.z; s_ = r.dot(n) + rd + (margin if c != 'skirt_b' else .06)
                        if dep < .03 or s_ < -.05: continue
                        dist = math.hypot(dep, s_)
                        if k < m - 1 and dist > L * 1.08: continue
                        need = max(need, deg(math.atan2(s_, dep) - so))
                    need = max(need, th[k] if need < -59 else need); a = max(a, min(need, 75) * (k_ if k_ < 1 else 1)); 
                if floor:                                               # khong cho dot vai nao xuong duoi san: xoe them ra ngoai
                    R_ = math.hypot(seg.dot(n), seg.z); q_ = (j.z - zf[k]) / R_
                    if q_ < 1 and 0 < i < N - 1: a = max(a, min(100, deg(math.acos(max(-.2, q_)) - so)))
                D = rot(axo, a) @ rot(X, side[k]) @ base[i]; out.append((a, D)); j = j + D @ seg
                if k == m - 2 and c in TAIL: poses[i].info['z3' + c] = j.z
            return out
        if floor and ends:                                      # muc san = .02, hoac thap hon neu dang o khung noi von da thap hon
            for e_, i_ in ((ends[0], 0), (ends[1], N - 1)):
                P_ = poses[i_]; j_ = P_.P[bs[0]].copy()
                for k in range(m): j_ = j_ + rot(axo, e_[c][k]) @ base[i_] @ (TL[bs[k]] - H[bs[k]]); zf[k] = min(zf[k], j_.z)
        dg = drag.get(c, (0, 0, 0, 0)); sd = back.get(c, (0,) * 4); ba, bb = [(d or {}).get(c, (0,) * 4) for d in (backends or (back, back))]; sdf = (lambda i: [x + (y - x) * ss(i / max(1, N - 1)) for x, y in zip(ba, bb)]) if backends else (lambda i: sd)
        th = list(dg[:m]); vel = [0.0] * m; rec = None
        reps = 8 if loop else 1
        for rep in range(reps):
            rec = []
            for i in range(N):
                ph = i / N if loop else 0
                tg = []
                for k in range(m):
                    t = dg[k] + (sway * math.sin(4 * pi * ph - .9 * k + (.5 if c != 'cape' else 0)) if loop else 0)
                    if k: t += .35 * (th[k - 1] - dg[k - 1])
                    if k == m - 1 and c in TAIL:                    # duoi vay: tu roi xuong san neu toi duoc
                        z3 = poses[i].info.get('z3' + c, .36); q = TAIL[c]; o = q.dot(n)
                        R_ = math.hypot(o, q.z); v = (.02 - z3) / R_; a0 = math.atan2(o, -q.z)
                        need = deg(math.asin(max(-1, min(1, 0 + v + 0))) + 0) if False else deg(-math.acos(max(-1, min(1, -v))) + 0) if False else None
                        # z(a) = z3 + o*sin(a) + q.z*cos(a)
                        best = min(range(-22, int(max(dg[k], -21)) + 1), key=lambda A: abs(z3 + o * math.sin(rad(A)) + q.z * math.cos(rad(A)) - .015)); t = best
                    tg.append(t)
                for _ in range(4):
                    for k in range(m):
                        w = (11, 9, 8, 7)[k]; acc = w * w * (tg[k] - th[k]) - 2 * .55 * w * vel[k]; vel[k] += acc * dt / 4; th[k] += vel[k] * dt / 4
                sol = solve(i, th, sdf(i), True)
                for k in range(m):
                    if sol[k][0] > th[k] + 1e-6: vel[k] = max(vel[k], 0) * .5 + .5 * (sol[k][0] - th[k]) / dt * .3; th[k] = sol[k][0]
                rec.append(list(th))
        # noi rong + lam muot tuan hoan
        g = (.06, .24, .4, .24, .06)
        def at(i, k): return rec[i % N][k] if loop else rec[max(0, min(N - 1, i))][k]
        mx = [[max(at(i - 1, k), at(i, k), at(i + 1, k)) for k in range(m)] for i in range(N)]
        def am(i, k): return mx[i % N][k] if loop else mx[max(0, min(N - 1, i))][k]
        sm = [[sum(g[q + 2] * am(i + q, k) for q in range(-2, 3)) for k in range(m)] for i in range(N)]
        if ends:
            for i in range(N):
                a, z = 1 - ss(i / blend[0]), 1 - ss((N - 1 - i) / blend[1]); sm[i] = [(sm[i][k] * (1 - a) + ends[0][c][k] * a) * (1 - z) + ends[1][c][k] * z for k in range(m)]
        RES[c] = [list(x) for x in sm]
        STAT.setdefault('cloth', {})[c] = [(round(min(s[k] for s in sm)), round(max(s[k] for s in sm))) for k in range(m)]
        for i, P in enumerate(poses): P.ch = getattr(P, 'ch', {}); P.ch[c] = (sm[i], [D for _, D in solve(i, sm[i], sdf(i), False)], bs)
    for P in poses:
        for c, (_, Ds, bs) in P.ch.items():
            for b, D in zip(bs, Ds): P.setabs(b, D)
        P.done()
    return RES

def write(name, poses, loop):
    if name in bpy.data.actions: bpy.data.actions.remove(bpy.data.actions[name])
    act = bpy.data.actions.new(name); act.use_fake_user = True
    arm.animation_data_create(); arm.animation_data.action = act; seq = poses + ([poses[0]] if loop else []); prev = {}
    for pb in arm.pose.bones: pb.rotation_mode = 'QUATERNION'
    for i, P in enumerate(seq):
        for pb in arm.pose.bones:
            b = pb.name; p = PAR[b]; d = (P.D[p].transposed() @ P.D[b]) if p else I3; q = (RR[b].transposed() @ d @ RR[b]).to_quaternion()
            if b in prev and prev[b].dot(q) < 0: q.negate()
            prev[b] = q; pb.rotation_quaternion = q; pb.keyframe_insert('rotation_quaternion', frame=i, group=b)
            pb.location = RR[b].transposed() @ P.off if b == 'pelvis' else (0, 0, 0)
            if b == 'Sword_R': pb.location = RR[b].transposed() @ P.lo.get(b, V())
            if b in ('root', 'pelvis', 'Sword_R'): pb.keyframe_insert('location', frame=i, group=b)
    act.use_frame_range = True; act.frame_start = 0; act.frame_end = len(seq) - 1; act.use_cyclic = loop
    ov = {k: round(max(P.info.get(k, 0) for P in poses), 4) for k in ('over_l', 'over_r', 'overr', 'overl')}
    print('CLIP', name, 'khung 0..%d' % (len(seq) - 1), 'vuot tam voi (m)', ov, 'co tay phai xoan %.0f..%.0f nghieng max %.0f' % (min(P.info['tw'] for P in poses), max(P.info['tw'] for P in poses), max(P.info['sw'] for P in poses)), STAT.get('cloth'))

def hermite(keys, u, m0=None, m1=None):                            # keys [(u,val)], spline bac ba khong deu
    n = len(keys); T = []
    for i in range(n):
        if i == 0: T.append(m0 if m0 is not None else (keys[1][1] - keys[0][1]) / (keys[1][0] - keys[0][0]))
        elif i == n - 1: T.append(m1 if m1 is not None else (keys[-1][1] - keys[-2][1]) / (keys[-1][0] - keys[-2][0]))
        else: T.append((keys[i + 1][1] - keys[i - 1][1]) / (keys[i + 1][0] - keys[i - 1][0]))
    for i in range(n - 1):
        if u <= keys[i + 1][0] or i == n - 2:
            h = keys[i + 1][0] - keys[i][0]; t = (u - keys[i][0]) / h
            return (2 * t**3 - 3 * t**2 + 1) * keys[i][1] + (t**3 - 2 * t**2 + t) * h * T[i] + (-2 * t**3 + 3 * t**2) * keys[i + 1][1] + (t**3 - t**2) * h * T[i + 1]
def pchip(keys, u):
    n = len(keys); d = [(keys[i + 1][1] - keys[i][1]) / (keys[i + 1][0] - keys[i][0]) for i in range(n - 1)]; T = [0] * n
    for i in range(1, n - 1): T[i] = 0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i])
    for i in range(n - 1):
        if u <= keys[i + 1][0] or i == n - 2:
            h = keys[i + 1][0] - keys[i][0]; t = min(1, max(0, (u - keys[i][0]) / h))
            return (2 * t**3 - 3 * t**2 + 1) * keys[i][1] + (t**3 - 2 * t**2 + t) * h * T[i] + (-2 * t**3 + 3 * t**2) * keys[i + 1][1] + (t**3 - t**2) * h * T[i + 1]
AZ = H['foot_l'].z; HEEL = V((0, .065, -AZ)); BALL = V((0, H['ball_l'].y - H['foot_l'].y, -AZ))
BALLZ = H['ball_l'].z
SW_TIP, SW_END = 1.274, -.286
def E3(x=0, y=0, z=0): return rot(Z, z) @ rot(Y, y) @ rot(X, x)
def slerpm(a, b, t): return a.to_quaternion().slerp(b.to_quaternion(), t).to_matrix()
