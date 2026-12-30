"""Dat dang combo 3 don (xem thu). Doc rig kiem, ghi anims/riu/tmp/slash/Combo.blend + riu.npz. Khung t = khung mau - 24."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, math, numpy as np
from mathutils import Matrix as Mx, Vector as V, Quaternion as Q
R = DVK+"/"; T0, T1 = 24, 231; rad = math.radians
arm = bpy.data.objects['Armature']; sk = bpy.data.objects['SK_NuHiepSi']
for o in list(bpy.data.objects):
    if o not in (arm, sk): bpy.data.objects.remove(o)
B = arm.data.bones; REST = {b.name: b.matrix_local.copy() for b in B}; ORD = []
def di(b): ORD.append(b.name); [di(c) for c in b.children]
[di(b) for b in B if not b.parent]
# khung: goc xoay, hong(x,y,z), cui, nghieng, van, tay(truoc,phai,len), can riu, luoi, chan T(phai+,truoc+,nhac), chan P
K = {
 24:(0,(0,0,.90),8,0,0,(.24,.12,.06),(.97,-.10,.10),(0,0,1),(-.32,.05,0),(.32,-.05,0)),
 36:(0,(-.02,0,.95),3,0,-8,(.24,.14,.10),(.97,-.08,.22),(0,.1,1),(-.27,.05,0),(.30,-.05,0)),
 42:(22,(.02,0,.90),10,0,8,(.28,.05,-.02),(.98,-.2,-.05),(.1,-.9,.2),(-.27,.05,0),(.30,-.05,0)),
 46:(55,(.06,0,.80),24,0,12,(.32,0,-.16),(.72,-.35,-.62),(.4,-.2,-.9),(-.25,.16,0),(.26,-.16,0)),
 51:(105,(.05,0,.80),22,0,8,(.32,0,-.05),(.22,-.42,-.88),(-.9,-.3,-.2),(-.22,.16,0),(.22,-.16,0)),
 54:(140,(.0,.02,.88),12,0,0,(.30,0,.05),(-.25,-.35,-.9),(-.95,0,.3),(-.18,.12,0),(.18,-.1,0)),
 57:(185,(-.02,.02,.97),0,0,-8,(.30,0,.10),(-.80,-.05,-.55),(-.55,0,.8),(-.14,.05,0),(.16,.1,.12)),
 60:(225,(-.02,0,1.02),-10,0,-10,(.22,0,.36),(-.98,.05,.18),(.18,0,.98),(-.12,.0,0),(.14,.25,.38)),
 63:(275,(-.04,-.02,.95),0,0,-14,(.20,-.12,.34),(.45,-.15,.88),(.88,-.1,-.45),(-.16,-.1,0),(.18,.25,.10)),
 66:(312,(-.08,-.04,.74),34,0,-26,(.34,-.12,-.12),(.62,-.70,-.36),(-.66,-.70,-.25),(-.22,-.18,0),(.22,.22,0)),
 69:(328,(-.12,-.04,.62),44,0,10,(.40,.06,-.24),(-.90,-.28,-.34),(-.35,.15,-.93),(-.24,-.26,0),(.22,.26,0)),
 72:(331,(-.13,-.04,.60),44,0,16,(.38,.08,-.24),(-.91,-.18,-.38),(-.38,.1,-.92),(-.24,-.26,0),(.22,.26,0)),
 86:(328,(-.11,-.04,.63),40,0,14,(.38,.08,-.22),(-.88,-.24,-.42),(-.4,.1,-.9),(-.24,-.26,0),(.22,.26,0)),
 89:(338,(-.10,-.04,.70),36,0,20,(.38,.10,-.26),(-.74,-.42,-.54),(-.2,-.5,-.8),(-.22,-.2,0),(.22,.22,0)),
 91:(372,(-.04,-.03,.84),18,0,0,(.42,0,-.10),(.12,-.86,-.48),(.95,.1,.2),(-.2,-.14,0),(.2,.18,0)),
 93:(415,(.0,-.02,.98),-4,0,-10,(.36,0,.16),(.80,-.16,.58),(-.55,.1,.8),(-.16,-.05,0),(.18,.2,.10)),
 96:(462,(.02,0,1.0),-10,0,-14,(.28,-.05,.28),(.52,.18,.84),(-.84,.1,.5),(-.14,0,0),(.16,.25,.34)),
 101:(515,(.02,.02,.82),22,0,-6,(.32,-.1,-.05),(.80,.55,.10),(-.1,.2,-.95),(-.2,-.05,.05),(.2,.1,0)),
 106:(533,(.0,.03,.70),34,0,-8,(.32,-.1,-.16),(.78,.60,-.16),(-.1,-.1,-.98),(-.25,0,0),(.25,0,0)),
 114:(538,(-.01,.03,.70),36,0,-6,(.32,-.08,-.18),(.74,.62,-.24),(-.1,-.1,-.98),(-.25,0,0),(.25,0,0)),
 121:(565,(-.04,.02,.80),26,0,0,(.32,0,-.05),(.20,.50,-.84),(-.8,.4,.1),(-.25,0,0),(.22,.05,0)),
 126:(598,(-.05,.0,.90),14,0,0,(.32,0,.02),(-.30,.10,-.95),(-.95,0,.3),(-.2,-.05,0),(.2,.1,0)),
 131:(628,(-.03,0,.97),4,0,0,(.30,0,.10),(-.76,0,-.62),(-.62,0,.76),(-.12,0,0),(.14,.3,.34)),
 136:(652,(.08,0,1.18),-6,0,-6,(.24,0,.22),(-.80,.10,-.55),(-.55,0,.8),(-.12,-.1,.16),(.14,.25,.42)),
 141:(684,(.22,0,1.34),-14,0,-8,(.16,0,.34),(-.88,.15,-.30),(-.3,0,.95),(-.14,-.2,.44),(.14,.25,.50)),
 146:(725,(.36,0,1.30),-16,0,-4,(.12,0,.40),(-.92,.15,.22),(.2,0,.97),(-.14,-.25,.50),(.14,.25,.36)),
 150:(765,(.48,0,1.05),2,0,0,(.18,0,.40),(-.25,.05,.97),(.97,0,.25),(-.16,-.25,.22),(.16,.2,.05)),
 153:(795,(.54,0,.80),34,0,0,(.36,0,.10),(.74,0,.66),(.66,0,-.75),(-.18,-.24,.04),(.18,.2,0)),
 155:(808,(.56,0,.60),62,0,0,(.42,0,-.34),(.92,0,-.40),(-.40,0,-.92),(-.22,-.22,0),(.2,.22,0)),
 158:(810,(.56,0,.57),66,0,0,(.42,0,-.36),(.92,0,-.39),(-.39,0,-.92),(-.22,-.22,0),(.2,.22,0)),
 186:(808,(.56,0,.60),62,0,0,(.42,0,-.35),(.92,0,-.40),(-.40,0,-.92),(-.22,-.22,0),(.2,.22,0)),
 196:(795,(.55,0,.80),34,0,0,(.36,.02,-.20),(.90,-.10,-.42),(-.4,0,-.9),(-.2,-.2,0),(.2,.2,0)),
 206:(752,(.52,0,.92),14,0,0,(.32,.05,-.12),(.80,-.38,-.46),(-.4,-.1,-.9),(-.2,-.1,0),(.22,.1,0)),
 211:(732,(.50,0,.93),6,0,-4,(.30,.10,.0),(.92,-.38,.06),(0,-.6,-.8),(-.24,0,0),(.26,.05,0)),
 216:(726,(.50,0,.95),0,0,-4,(.26,.16,.08),(.80,-.16,.58),(-.5,-.3,.7),(-.27,0,0),(.28,0,0)),
 221:(724,(.50,0,.93),2,0,0,(.24,.18,.08),(.80,.06,.60),(-.6,0,.8),(-.28,0,0),(.30,0,0)),
 231:(724,(.50,0,.91),4,0,0,(.24,.18,.07),(.80,.06,.58),(-.58,0,.8),(-.28,0,0),(.30,0,0))}
ks = sorted(K); T = np.array(ks, float)
def flat(k): a = K[k]; return [a[0], *a[1], a[2], a[3], a[4], *a[5]]
Y = np.array([flat(k) for k in ks], float)
def her(x, xs, ys):                                         # Hermite don dieu: dung im that o doan giu, khong vuot
    i = int(np.clip(np.searchsorted(xs, x, 'right') - 1, 0, len(xs) - 2)); h = np.diff(xs); s = np.diff(ys, axis=0) / h[:, None]
    def m(j):
        if j == 0 or j == len(xs) - 1: return np.zeros(ys.shape[1])
        a, b = s[j - 1], s[j]; return np.where(a * b > 0, 2 * a * b / np.where(a + b == 0, 1, a + b), 0)
    u = np.clip((x - xs[i]) / h[i], 0, 1); return (1 + 2 * u) * (1 - u) ** 2 * ys[i] + u * (1 - u) ** 2 * h[i] * m(i) + u * u * (3 - 2 * u) * ys[i + 1] + u * u * (u - 1) * h[i] * m(i + 1)
def fr(d, b): z = V(d).normalized(); x = -(V(b) - z * V(b).dot(z)).normalized(); y = z.cross(x); return Mx((x, y, z)).transposed()
QK = []
for k in ks:
    q = fr(K[k][6], K[k][7]).to_quaternion()
    if QK and q.dot(QK[-1]) < 0: q.negate()
    QK.append(q)
QA = np.array([list(q) for q in QK]); Rz = lambda a: Mx.Rotation(rad(a), 3, 'Z')
FT = {}
for s, c in ((8, 1), (9, 0)):                                # chan: toa do that tai khung chinh; tat ca tinh theo huong nguoi. cot 8 = chan phai nhan vat (r am trong bang = ben trai man hinh)
    P = []
    for k in ks: a = K[k]; o = Rz(a[0]) @ V((a[s][0], -a[s][1], 0)); P.append([a[1][0] + o.x, a[1][1] + o.y, a[s][2], a[0]])
    FT['r' if c else 'l'] = np.array(P)
def foot(n, t):
    P = FT[n]; i = int(np.clip(np.searchsorted(T, t, 'right') - 1, 0, len(T) - 2)); u = np.clip((t - T[i]) / (T[i + 1] - T[i]), 0, 1); u = u * u * (3 - 2 * u); p = P[i] * (1 - u) + P[i + 1] * u
    d = np.linalg.norm(P[i + 1][:2] - P[i][:2]); p[2] += min(.10, d * .35) * math.sin(math.pi * u); return p
rel = {n: (REST[B[n].parent.name].inverted() @ REST[n] if B[n].parent else REST[n]) for n in ORD}
hd = lambda n: REST[n].translation; tl = lambda n: V(B[n].tail_local)
def aim(M, n, d):                                            # quay xuong n theo huong d, giu goc xoan cua cha
    p = M[n]; r = p.to_3x3(); cur = r @ V((0, 1, 0)); q = cur.rotation_difference(V(d).normalized()).to_matrix(); M[n] = Mx.Translation(p.translation) @ (q @ r).to_4x4()
def ik(S, Tg, a, b, pole):
    v = Tg - S; L = min(v.length, (a + b) * .998); u = v.normalized(); c = (a * a + L * L - b * b) / (2 * a * L); p = pole - u * pole.dot(u); p.normalize(); return S + u * (a * c) + p * (a * math.sqrt(max(0, 1 - c * c)))
LEG = [k for k in ('l', 'r')]; prev = {}
GR = {s: hd('Sword_R') - hd('hand_r') if s == 'r' else V((-(hd('Sword_R') - hd('hand_r')).x, *(hd('Sword_R') - hd('hand_r')).yz)) for s in 'lr'}
SLIDE = {'r': -.78, 'l': -.34}
def solve(t, full=True):
    y = her(t, T, Y); ph, px, py, pz, cu, ng, va, f, r, u = y; M = {}; q = her(t, T, QA); Rx = Q(q).normalized().to_matrix(); Yw = Rz(ph)
    lean = lambda k: Yw @ Mx.Rotation(rad(va * k), 3, 'Z') @ Mx.Rotation(rad(cu * k), 3, 'X') @ Mx.Rotation(rad(ng * k), 3, 'Y')
    TG = {'root': Mx.Identity(3), 'pelvis': lean(.35), 'spine_01': lean(.55), 'spine_02': lean(.8), 'chest': lean(1), 'neck': lean(.75), 'head': Yw @ Mx.Rotation(rad(cu * .35), 3, 'X')}
    def fk(n):
        p = B[n].parent; M[n] = (M[p.name] @ rel[n]) if p else rel[n].copy()
        if n in TG and n != 'root': loc = M[n].translation if n != 'pelvis' else V((px, py, pz)); M[n] = Mx.Translation(loc) @ (TG[n] @ REST[n].to_3x3()).to_4x4()
    for n in ('root', 'pelvis', 'spine_01', 'spine_02', 'chest', 'neck', 'head', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r'): fk(n)
    ch = M['chest'] @ (REST['chest'].inverted() @ V((0, 0, 1.52))); F = Yw @ V((0, -1, 0)); Rg = Yw @ V((-1, 0, 0)); Z = Rx @ V((0, 0, 1))
    mid = ch + F * f + Rg * r + V((0, 0, u)); O = mid - Z * (SLIDE['r'] + SLIDE['l']) / 2
    la, lb = (hd('lowerarm_l') - hd('upperarm_l')).length, (hd('hand_l') - hd('lowerarm_l')).length; W, H = {}, {}
    for it in range(14):
        for s in 'lr':
            S = M['upperarm_' + s].translation; g = O + Z * SLIDE[s]; e = (g - S).normalized() if s not in W else (W[s] - prev_e[s]).normalized()
            fd = (tl('hand_' + s) - hd('hand_' + s)).normalized(); a0 = V((0, -1, 0)); f0 = (fd - a0 * fd.dot(a0)).normalized(); f1 = e - Z * e.dot(Z); f1 = f1.normalized() if f1.length > .05 else F
            H[s] = Mx((Z, f1, Z.cross(f1))).transposed() @ Mx((a0, f0, a0.cross(f0))); W[s] = g - H[s] @ GR[s]
            pole = V((0, 0, -.8)) + (Rg if s == 'r' else -Rg) * .7 - F * .25; prev_e = globals().setdefault('prev_e', {}); prev_e[s] = ik(S, W[s], la, lb, pole)
            v = W[s] - S; ex = v.length - (la + lb) * .985
            if ex > 0: O -= v.normalized() * ex * .75
    A = Mx.Translation(O) @ Rx.to_4x4()
    if not full: return A
    for n in ORD:
        if n in M and not n.startswith('upperarm'): continue
        if n not in M: fk(n)
        s = n[-1]
        if n in ('upperarm_l', 'upperarm_r'): aim(M, n, prev_e[s] - M[n].translation)
        elif n in ('lowerarm_l', 'lowerarm_r'): aim(M, n, W[s] - M[n].translation)
        elif n in ('hand_l', 'hand_r'): M[n] = Mx.Translation(M[n].translation) @ (H[s] @ REST[n].to_3x3()).to_4x4()
        elif n.split('_')[0] in ('index', 'middle', 'ring', 'pinky'):
            fd = (tl('hand_' + s) - hd('hand_' + s)).normalized(); pn = GR[s] - fd * GR[s].dot(fd); ax = fd.cross(pn).normalized(); c = {'01': 48, '02': 62, '03': 45}[n.split('_')[1]]; p = M[n]; axw = H[s] @ ax; M[n] = Mx.Translation(p.translation) @ (Mx.Rotation(rad(c), 3, axw) @ p.to_3x3()).to_4x4()
        elif n in ('thigh_l', 'thigh_r'):
            ft = foot(s, t); an = V((ft[0], ft[1], .125 + ft[2])); hp = M[n].translation; l1, l2 = (hd('calf_l') - hd('thigh_l')).length, (hd('foot_l') - hd('calf_l')).length
            v = an - hp
            if v.length > (l1 + l2) * .995: an = hp + v.normalized() * (l1 + l2) * .995
            kn = ik(hp, an, l1, l2, Rz(ft[3]) @ V((.25 if s == 'l' else -.25, -1, 0))); M['_k' + s] = kn; M['_a' + s] = an; M['_y' + s] = (ft[3], an.z - .125); aim(M, n, kn - hp)
        elif n in ('calf_l', 'calf_r'): aim(M, n, M['_a' + s] - M[n].translation)
        elif n in ('foot_l', 'foot_r'): yw, li = M['_y' + s]; M[n] = Mx.Translation(M[n].translation) @ (Rz(yw + (12 if s == 'l' else -12)) @ Mx.Rotation(rad(min(55, li * 130)), 3, 'X') @ REST[n].to_3x3()).to_4x4()
        elif n.startswith('skirt_'):
            _, w, i = n.split('_'); i = int(i); L = {'l': 'l', 'fl': 'l', 'bl': 'l', 'r': 'r', 'fr': 'r', 'br': 'r', 'b': None}[w]; sd = [L] if L else ['l', 'r']; d = V()
            for x in sd: hp = M['thigh_' + x].translation if 'thigh_' + x in M else M['pelvis'].translation; d += ((KN[x] - hp) if i <= 1 else (AN[x] - KN[x])).normalized() / len(sd)
            rst = (REST[n].to_3x3() @ V((0, 1, 0))); rst = Yw @ rst; k = {'fl': .85, 'fr': .85, 'l': .6, 'r': .6}.get(w, .45); dd = d * k + V((0, 0, -1)) * (1 - k) + V((rst.x, rst.y, 0)) * .6; vz = M[n].translation.z; ln = (tl(n) - hd(n)).length
            dd.normalize()
            if vz + dd.z * ln < .015: dd.z = max(-1, (.015 - vz) / ln); xy = V((dd.x, dd.y, 0)); xy = xy.normalized() if xy.length > .01 else V((rst.x, rst.y, 0)).normalized(); h_ = math.sqrt(max(0, 1 - dd.z ** 2)); dd = V((xy.x * h_, xy.y * h_, dd.z))
            aim(M, n, dd)
        elif n.startswith('cape_') or n.startswith('chain_back'):
            i = int(n[-2:]); base = M[n].to_3x3() @ V((0, 1, 0)); lag = (VEL * -.05); lag = lag if lag.length < .8 else lag.normalized() * .8; dd = (base * .25 + V((0, 0, -1)) + lag * (.5 + .2 * i) - F * .18); aim(M, n, dd)
    return A, M, prev_e
bs = arm.pose.bones; arm.animation_data_clear()
for b in bs: b.rotation_mode = 'QUATERNION'; [b.constraints.remove(c) for c in list(b.constraints)]
with bpy.data.libraries.load(R + "models/riu/blender/Riu.blend") as (a, b): b.objects = ["SM_RiuVong"]
rx = b.objects[0]; bpy.context.scene.collection.objects.link(rx); rx.parent = None; rx.hide_set(False); rx.hide_viewport = rx.hide_render = False; rx.rotation_mode = 'QUATERNION'; sc0 = rx.matrix_world.to_scale()
KN, AN, VEL = {}, {}, V(); last = None; lq = {}
def kneeank(t):                                              # vay can biet goi truoc khi toi luot chan
    y = her(t, T, Y); pz = V((y[1], y[2], y[3])); Rp = Rz(y[0]) @ Mx.Rotation(rad(y[4] * .35), 3, 'X')
    for s in 'lr':
        hp = pz + Rp @ (hd('thigh_' + s) - hd('pelvis')); ft = foot(s, t); an = V((ft[0], ft[1], .125 + ft[2])); l1, l2 = (hd('calf_l') - hd('thigh_l')).length, (hd('foot_l') - hd('calf_l')).length
        if (an - hp).length > (l1 + l2) * .995: an = hp + (an - hp).normalized() * (l1 + l2) * .995
        KN[s] = ik(hp, an, l1, l2, Rz(ft[3]) @ V((.25 if s == 'l' else -.25, -1, 0))); AN[s] = an
bpy.context.view_layer.objects.active = arm; vis = [m for m in sk.modifiers]; [setattr(m, 'show_viewport', False) for m in vis]
for fr_ in range(0, T1 - T0 + 1):
    t = T0 + fr_; kneeank(t); A, M, _ = solve(t); c = M['chest'].translation.copy(); VEL = VEL * .6 + ((c - last) * 30 if last else V()) * .4; last = c
    for n in ORD:
        b_ = bs[n]; bm = rel[n].inverted() @ (M[B[n].parent.name].inverted() @ M[n]) if B[n].parent else rel[n].inverted() @ M[n]; q = bm.to_quaternion()
        if n in lq and q.dot(lq[n]) < 0: q.negate()
        lq[n] = q; b_.rotation_quaternion = q; b_.keyframe_insert('rotation_quaternion', frame=fr_)
        if n == 'pelvis': b_.location = bm.translation; b_.keyframe_insert('location', frame=fr_)
    rx.location = A.translation; q = A.to_quaternion()
    if 'rx' in lq and q.dot(lq['rx']) < 0: q.negate()
    lq['rx'] = q; rx.rotation_quaternion = q; rx.keyframe_insert('location', frame=fr_); rx.keyframe_insert('rotation_quaternion', frame=fr_)
[setattr(m, 'show_viewport', True) for m in vis]
with bpy.data.libraries.load(DVK+"/models/nhan-vat/blender/Knight_Full.blend") as (a, b): b.objects = ["Toc"]
h = b.objects[0]; h.parent = None; h.modifiers.clear(); h.matrix_world = Mx.Identity(4); h.name = "hair_mesh_LOD1"; bpy.context.scene.collection.objects.link(h); h.data.transform(Mx.Scale(.01, 4)); h.data.update(); md = h.modifiers.new("a", 'ARMATURE'); md.object = arm; h.hide_render = h.hide_viewport = False
import bmesh                                                # an da nam duoi vay phia sau (chi ban xem thu)
bi = [i for i, m in enumerate(sk.data.materials) if m.name == 'Body']; bm_ = bmesh.new(); bm_.from_mesh(sk.data); fx_ = [f for f in bm_.faces if f.material_index in bi and .55 < f.calc_center_median().z < 1.07 and f.calc_center_median().y > .02]; print("CK an", len(fx_)); bmesh.ops.delete(bm_, geom=fx_, context='FACES'); bm_.to_mesh(sk.data); bm_.free()
SUB = 14; np.savez(R + "anims/riu/tmp/slash/riu.npz", m=np.array([np.array(solve(T0 + i / SUB, False)) for i in range((T1 - T0) * SUB + 1)]), sub=SUB)
sc = bpy.context.scene; sc.frame_start, sc.frame_end = 0, T1 - T0; sc.render.fps = 30
bpy.ops.wm.save_as_mainfile(filepath=R + "anims/riu/tmp/slash/Combo.blend", copy=True); print("CK xong", rx.scale[:], len(ORD))
