"""Render don vung (vong lap). mo anims/riu/tmp/vong/Combo.blend -- <A|B> <khung,khung | dau-cuoi>   A = canh co den chop; B = R set, G phat sang, B vet chem"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, math, numpy as np
from mathutils import Matrix as Mx, Vector as V
from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index("--") + 1:]; P = a[0]; FS = [int(x) for x in a[1].split(',')] if '-' not in a[1] else list(range(*[int(x) for x in a[1].split('-')])); R = DVK+"/"; O = R + "anims/riu/tmp/vong/"
sc = bpy.context.scene; ax = bpy.data.objects['SM_RiuVong']; z = np.load(O + "riu.npz"); RM, SUB = z['m'], int(z['sub']); T0 = 24
new = lambda n, d: (lambda o: (sc.collection.objects.link(o), o)[1])(bpy.data.objects.new(n, d))
def chinh(t, xs, ys): return float(np.interp(t, xs, ys))
PV = lambda t: (t - T0) % 50
E_ = lambda t: chinh(PV(t), [0, 11, 17, 20, 22.5, 25, 31, 36, 39, 42, 50], [.35, .55, .95, 1.25, 1.25, .75, .45, .6, .8, .5, .35])
TOI = lambda t: chinh(PV(t), [0, 5, 16, 24, 31, 36, 40, 46, 50], [.18, .25, .75, .75, .30, .45, .5, .22, .18])                       # set tu vien da lan ra luoi luc lay da
rg = np.random.default_rng(5)
def nhieu(n, r, amp, d=3):
    s = np.linspace(0, 1, n); o = np.zeros((n, d)); k = 4
    while k < n:
        q = r.normal(size=(k + 1, d))
        for i in range(d): o[:, i] += np.interp(s, np.linspace(0, 1, k + 1), q[:, i]) * amp
        amp *= .56; k *= 2
    return o * np.minimum(1, np.minimum(s, 1 - s) * 9)[:, None]
# ---- mep luoi trong toa do riu
me = ax.data; bv = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices[:] for p in me.polygons]); ZE = np.linspace(-.17, .63, 41)
def mep(zz):
    h = [bv.ray_cast(V((-1, y, zz)), V((1, 0, 0)))[0] for y in (0, .001, -.001)]; h = [q.x for q in h if q is not None and q.x < -.09]; return min(h) if h else np.nan
XE = np.array([mep(q) for q in ZE]); ok = ~np.isnan(XE); XE = np.interp(ZE, ZE[ok], XE[ok])
def mat(x, zz): h = bv.ray_cast(V((x, -1, zz)), V((0, 1, 0)))[0]; return h.y if h is not None else np.nan
# ---- diem cham dat
M155 = RM[int(71.2 * SUB)]; i = int(np.argmin([(M155 @ np.array([x, 0, zz, 1]))[2] for x, zz in zip(XE, ZE)])); HIT = (M155 @ np.array([XE[i], 0, ZE[i], 1]))[:3]; print("CK cham", HIT.round(3)); HX = V((HIT[0], HIT[1], 0))
def pmat(n, col, me_=0, ro=.6, em=None):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = me_; b.inputs['Roughness'].default_value = ro; return m
def emat(n, col):
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0]); return m
den = emat("den", (0, 0, 0)); sk = bpy.data.objects['SK_NuHiepSi']; hair = bpy.data.objects['hair_mesh_LOD1']
g = bpy.data.meshes.new("san"); N = 90; S = 14; vs = [((i / N - .5) * S * 2, (j / N - .35) * S * 2, 0) for j in range(N + 1) for i in range(N + 1)]; g.from_pydata(vs, [], [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(N) for i in range(N)]); san = new("san", g)
# ---- manh dat vo: phien nghieng + manh bay
da_m = pmat("da", (.10, .105, .12), 0, .85); phien = []; manh = []
for k in range(15):
    an = k / 15 * 2 * math.pi + rg.uniform(-.15, .15); r0 = rg.uniform(.16, .30); r1 = r0 + rg.uniform(.18, .38); w = .17; pt = [(r0, -w * .6), (r1, -w), (r1 + .07, 0), (r1, w), (r0, w * .6)]; h = .05
    vs = [(r * math.cos(q), r * math.sin(q), 0) for r, q in pt]; vs += [(x, y, -h) for x, y, _ in vs]; n = 5; m = bpy.data.meshes.new("p"); m.from_pydata(vs, [], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]); m.materials.append(da_m); o = new("p", m); phien.append((o, an, rg.uniform(.12, .38), rg.uniform(.02, .07)))
for k in range(46):
    s_ = rg.uniform(.012, .05); vs = [tuple(rg.uniform(.6, 1.2) * s_ * np.array(c) * (1, 1, .7)) for c in ((-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1))]
    m = bpy.data.meshes.new("m"); m.from_pydata(vs, [], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); m.materials.append(da_m); o = new("m", m); an = rg.uniform(0, 2 * math.pi); vv = rg.uniform(.5, 2.4); manh.append((o, V((math.cos(an) * vv, math.sin(an) * vv, rg.uniform(1.6, 4.6))), V(rg.normal(size=3)).normalized(), rg.uniform(4, 14)))
nut = []                                                  # vet nut toa tia
for k in range(11):
    an = k / 11 * 2 * math.pi + rg.uniform(-.2, .2); L = rg.uniform(.6, 1.45); s = np.linspace(0, 1, 33); q = np.c_[np.cos(an) * s * L, np.sin(an) * s * L] + nhieu(33, rg, .035, 2); nut.append((q, .011 * (1 - .85 * s)))
    for _ in range(2): i0 = int(rg.integers(6, 24)); a2 = an + rg.choice([-1, 1]) * rg.uniform(.5, 1); l2 = rg.uniform(.15, .45); s2 = np.linspace(0, 1, 17); nut.append((q[i0] + np.c_[np.cos(a2) * s2 * l2, np.sin(a2) * s2 * l2] + nhieu(17, rg, .02, 2), .006 * (1 - .85 * s2)))
def duong(n, m): c = bpy.data.curves.new(n, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = 1; c.bevel_resolution = 1; c.materials.append(m); return c, new(n, c)
def ve(c, P_, rad_):
    if len(P_) < 2: return
    s = c.splines.new('POLY'); s.points.add(len(P_) - 1); s.points.foreach_set('co', np.c_[P_, np.ones(len(P_))].ravel()); s.points.foreach_set('radius', np.broadcast_to(rad_, len(P_)).astype(float))
cnut, onut = duong("nut", pmat("nut", (.004, .004, .006), 0, 1) if P == 'A' else emat("nutB", (0, 1, 0)))
for k in (cnut,): k.bevel_resolution = 0
cam = new("cam", bpy.data.cameras.new("cam")); sc.camera = cam; cam.data.lens = 46; sc.render.resolution_x, sc.render.resolution_y = 1280, 720; sc.render.image_settings.file_format = 'PNG'
GOCM = math.radians(17)
def dat_cam(t):                                              # may dung yen, cao nhin xuong nhu video mau
    g_ = V((.02, -.15, float(np.interp(PV(t), [0, 14, 19, 26, 34, 37, 41, 50], [.84, .84, .80, .78, .90, 1.05, 1.05, .84])))); e = g_ + V((0, -math.cos(GOCM), math.sin(GOCM))) * (7.3 - .25 * float(np.interp(PV(t), [0, 12, 18, 21, 30, 50], [0, .3, .4, 1, .4, 0]))); q = PV(t) - 20.5; a_ = .055 * math.exp(-q / 2.6) if q >= 0 else 0; r = np.random.default_rng(int(PV(t))); off = V((r.normal() * a_, 0, r.normal() * a_)); cam.matrix_world = Mx.Translation(e + off) @ (g_ - e).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
for e in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try: sc.render.engine = e; break
    except TypeError: pass
sc.eevee.taa_render_samples = 20 if P == 'A' else 12
if P == 'A':
    sc.view_settings.view_transform = 'AgX'; bg.inputs[0].default_value = (.0004, .0005, .001, 1); g.materials.append(pmat("san", (.075, .08, .095), 0, .55))
    C = dict(ArmorUpper=((.62, .64, .72), 1, .32), ArmorLower=((.62, .64, .72), 1, .32), Cloth=((.030, .045, .15), 0, .75), PK=((.62, .46, .22), 1, .35), Head=((.62, .40, .30), 0, .5), Body=((.62, .40, .30), 0, .5), Eye=((.5, .5, .55), 0, .2))
    for i, s_ in enumerate(sk.material_slots): c = C.get(s_.material.name, ((.4, .4, .4), 0, .5)); s_.material = pmat("k" + s_.material.name, *c)
    hair.data.materials.clear(); hair.data.materials.append(pmat("toc", (.55, .50, .44), 0, .5))
    for n in me.materials[0].node_tree.nodes:
        if n.type == 'TEX_IMAGE': n.image.reload()
    def lamp(loc, t, sx, e, col): l = bpy.data.lights.new("a", 'AREA'); l.size = sx; l.energy = e; l.color = col; o = new("a", l); o.matrix_world = Mx.Translation(loc) @ (V(t) - V(loc)).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
    lamp((-3, -4, 4.2), (0, 0, 1), 3, 300, (1, .94, .86)); lamp((4, 2.5, 3.5), (.3, 0, 1), 2, 520, (.55, .7, 1)); lamp((-4, 3, 2.5), (0, 0, 1.2), 2, 260, (.6, .75, 1)); lamp((1, -6, 1.5), (0, 0, 1), 3, 90, (.9, .95, 1))
    pl = [new("chop", bpy.data.lights.new("chop", 'POINT')) for _ in range(2)]
    for q in pl: q.data.color = (.35, .58, 1); q.data.shadow_soft_size = .15
else:
    sc.view_settings.view_transform = 'Standard'; bg.inputs[0].default_value = (0, 0, 0, 1); g.materials.append(den); da_m.use_nodes = True
    for o in [sk, hair] + [p[0] for p in phien] + [m[0] for m in manh]:
        for s_ in o.material_slots: s_.material = den
    m = bpy.data.materials.new("gl"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); Nn, L = nt.nodes.new, nt.links.new
    def mth(op, x, y, cl=False):
        n = Nn('ShaderNodeMath'); n.operation = op; n.use_clamp = cl
        for i, q in enumerate((x, y)):
            if isinstance(q, (int, float)): n.inputs[i].default_value = q
            else: L(q, n.inputs[i])
        return n.outputs[0]
    def tx(k): n = Nn('ShaderNodeTexImage'); n.image = bpy.data.images.load(R + f"models/riu/painter/mask/m_{k}.png"); n.image.colorspace_settings.name = 'Non-Color'; return n.outputs[0]
    tc = Nn('ShaderNodeTexCoord'); vd = Nn('ShaderNodeVectorMath'); vd.operation = 'DISTANCE'; vd.inputs[1].default_value = (0, 0, .27); L(tc.outputs['Object'], vd.inputs[0]); vr = Nn('ShaderNodeValue'); ve_ = Nn('ShaderNodeValue')
    gt = mth('MULTIPLY', mth('SUBTRACT', vr.outputs[0], vd.outputs['Value']), 14, True); gg = mth('ADD', mth('MULTIPLY', tx('da_quy'), 1.0), mth('MULTIPLY', gt, mth('ADD', mth('MULTIPLY', tx('nen'), .45), mth('MULTIPLY', tx('lam'), .10)))); gg = mth('MULTIPLY', gg, ve_.outputs[0], True)
    cc = Nn('ShaderNodeCombineColor'); L(gg, cc.inputs[1]); em = Nn('ShaderNodeEmission'); L(cc.outputs[0], em.inputs[0]); ou = Nn('ShaderNodeOutputMaterial'); L(em.outputs[0], ou.inputs[0]); me.materials.clear(); me.materials.append(m)
    cs, os_ = duong("set", emat("set", (1, 0, 0))); mv = bpy.data.materials.new("vet"); mv.use_nodes = True; nt = mv.node_tree; nt.nodes.clear(); at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'k'; cc = nt.nodes.new('ShaderNodeCombineColor'); nt.links.new(at.outputs['Fac'], cc.inputs[2]); e = nt.nodes.new('ShaderNodeEmission'); nt.links.new(cc.outputs[0], e.inputs[0]); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); ad = nt.nodes.new('ShaderNodeAddShader'); nt.links.new(e.outputs[0], ad.inputs[0]); nt.links.new(tr.outputs[0], ad.inputs[1]); ou = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(ad.outputs[0], ou.inputs[0])
    try: mv.surface_render_method = 'BLENDED'
    except Exception: pass
    mv.use_backface_culling = False
CUA = [(T0 + 50 * k_ + a_, T0 + 50 * k_ + b_) for k_ in range(3) for a_, b_ in ((18.0, 26.0), (36.2, 41.0))]; SONG = 10.; vet = new("vet", bpy.data.meshes.new("vet")); vo = [new(f"song{i}", bpy.data.meshes.new("s")) for i in range(1)]
soi = np.interp(np.linspace(0, 1, 160), np.linspace(0, 1, 34), np.random.default_rng(3).uniform(.5, 1, 34)) * np.interp(np.linspace(0, 1, 160), np.linspace(0, 1, 90), np.random.default_rng(4).uniform(.7, 1, 90))
def luoi(o, W, k):                                          # luoi vet: W[i,j,3], k[i,j]
    n, m_ = k.shape; f = [(i * m_ + j, i * m_ + j + 1, (i + 1) * m_ + j + 1, (i + 1) * m_ + j) for i in range(n - 1) for j in range(m_ - 1)]; old = o.data; me_ = bpy.data.meshes.new("v"); me_.from_pydata(W.reshape(-1, 3).tolist(), [], f); q = me_.attributes.new('k', 'FLOAT', 'POINT'); q.data.foreach_set('value', k.ravel().astype(np.float32)); me_.materials.append(mv); o.data = me_; bpy.data.meshes.remove(old)
for t in FS:
    nho = P == 'A' and (18 <= PV(t) <= 26 or 36 <= PV(t) <= 42); sc.render.use_motion_blur = nho; sc.render.motion_blur_shutter = .26; sc.eevee.motion_blur_steps = 6 if nho else 1; sc.eevee.taa_render_samples = (32 if nho else 20) if P == 'A' else 12
    sc.frame_set(t - T0); dat_cam(t); A = np.array(ax.matrix_world); e = E_(t); toi = TOI(t); r = np.random.default_rng(1000 + t // 2); q_ = PV(t) - 21; dt = q_ if 0 <= q_ < 22 else -999.; dn = -999.
    for o, an, ti, up in phien:
        k = 0 if dn < 0 else min(1, (dt + 1) / 2.5); o.matrix_world = Mx.Translation(HX + V((0, 0, -.06 + (.062 + up) * k if k else -.3))) @ Mx.Rotation(an, 4, 'Z') @ Mx.Rotation(-ti * k, 4, 'Y')
    for o, v_, x_, sp in manh:
        s_ = max(0, dn) / 30; zt = v_.z * s_ - 4.9 * s_ * s_; tl = v_.z / 4.9; s2 = min(s_, tl); o.matrix_world = Mx.Translation(HX + V((v_.x * s2 * .7, v_.y * s2 * .7, (max(.02, zt) if dn >= 0 else -1)))) @ Mx.Rotation(sp * s2, 4, x_)
    cnut.splines.clear(); dai = 0; nong = 0
    if dn >= 0:
        for q, rr in nut:
            n = max(2, int(len(q) * dai)); ve(cnut, np.c_[HX.x + q[:n, 0], HX.y + q[:n, 1], np.full(n, .003)], rr[:n] * (1 if P == 'A' else .55 * nong * (.7 + .3 * r.random())))
    if P == 'A':
        nh = .55 + .45 * r.random(); c = A @ np.array([-.12, 0, .27, 1])
        pl[0].location = c[:3] + np.array([0, -.35, .05]); pl[0].data.energy = 9 * e ** 1.6 * nh; pl[1].location = HX + V((0, -.25, .45)); pl[1].data.energy = (190 * math.exp(-dt / 2.6) + 22 * nong * nh) if dt >= 0 else 0
    else:
        vr.outputs[0].default_value = toi; ve_.outputs[0].default_value = min(1, .45 + .5 * e); cs.splines.clear(); W3 = lambda q: (A @ np.c_[q, np.ones(len(q))].T).T[:, :3]
        for j in range(12):                                    # set tu vien da lan ra mep luoi, ca hai mat
            if r.random() > .25 + .65 * e: continue
            ze = r.uniform(-.10, .60); xe = np.interp(ze, ZE, XE); s = np.linspace(0, 1, 41)[:, None]; q = (1 - s) ** 2 * np.array([0, .27]) + 2 * s * (1 - s) * np.array([-.13, .27 + (ze - .27) * .3]) + s ** 2 * np.array([xe, ze]); q = q + nhieu(41, r, .017, 2); d = np.hypot(q[:, 0], q[:, 1] - .27); q = q[d < toi]
            if len(q) < 4: continue
            y = np.array([mat(*p) for p in q]); y = np.where(np.isnan(y), -.03, y) - .012; sg = 1 if j % 2 else -1; ve(cs, W3(np.c_[q[:, 0], y * sg, q[:, 1]]), .0021 * (.6 + .5 * min(e, 1)) * np.linspace(1, .5, len(q)))
        for _ in range(int(4.5 * max(0, e - .35) * (toi > .4) + r.random())):                    # tia bat khoi mep
            ze = r.uniform(-.12, .60); p0 = np.array([np.interp(ze, ZE, XE), 0, ze]); d = np.array([-1, r.uniform(-.5, .5), r.uniform(-.8, .8)]); d /= np.linalg.norm(d); s = np.linspace(0, 1, 17); ve(cs, W3(p0 + s[:, None] * d * r.uniform(.05, .22) * e + nhieu(17, r, .012)), .0018 * (1 - .85 * s))
        if 19 <= PV(t) <= 29:                                  # tia lua bat tu mui luoi theo huong quet
            for k_ in range(70):
                rk = np.random.default_rng(700 + k_); b0 = rk.uniform(19.6, 24.0); tu = PV(t) - b0
                if not 0 <= tu < 5: continue
                i_ = int((t - PV(t) - T0 + b0) * SUB); m0, m1 = RM[i_], RM[i_ + 3]; ze = rk.uniform(-.1, .6); q0 = np.array([np.interp(ze, ZE, XE), 0, ze, 1]); p0 = (m0 @ q0)[:3]; v0 = ((m1 @ q0)[:3] - p0) / 3 * SUB * 30; v0 = v0 * rk.uniform(.10, .34) + rk.normal(size=3) * 1.4 + np.array([0, 0, rk.uniform(0, 2.2)]); pos = lambda s_: p0 + v0 * s_ - np.array([0, 0, 4.9]) * s_ ** 2; a0, a1 = max(0, tu - .9) / 30, tu / 30; L3 = np.array([pos(x) for x in np.linspace(a0, a1 + .004, 5)]); L3[:, 2] = np.maximum(L3[:, 2], .01); ve(cs, L3, .0030 * (1 - tu / 5) * np.linspace(.3, 1, 5))
        gom = None
        for t0, t1 in CUA:                                     # vet chem luoi liem + set chay theo vet
            if not (t0 < t < t1 + SONG): continue
            ts = np.arange(max(t0, t - SONG), min(t, t1) + 1e-6, 1 / SUB); 
            if len(ts) < 3: continue
            idx = np.round((ts - T0) * SUB).astype(int); al = 1 - (t - ts) / SONG; vao = np.clip((ts - t0) / 2.2, 0, 1); lo = -.12 + .62 * (1 - al) ** 1.1; s = np.linspace(0, 1, 160); zz = lo[:, None] * (1 - s) + .625 * s; xx = np.interp(zz, ZE, XE) - .004; H = np.stack([xx, np.zeros_like(xx), zz, np.ones_like(xx)], -1); W = np.einsum('nij,nmj->nmi', RM[idx], H)[..., :3]; W[..., 2] = np.maximum(W[..., 2], .006)
            k = (al ** 1.5 * vao)[:, None] * soi[None] * np.minimum(1, s / .25)[None] * (.45 + .75 * s ** 3)[None]; k = np.where(soi[None] * 1.15 < (1 - al)[:, None], k * .15, k); gom = (W, k); L_ = .95 if PV(t0) < 30 else .45; luoi(vet, W, np.clip(k * L_, 0, 1))
            for _ in range(4 if al.max() > .5 else 1):
                j = int(r.integers(60, 158)); n0 = int(r.integers(0, max(1, len(ts) // 2))); q = W[n0:, j]
                if len(q) > 5: q = q + nhieu(len(q), r, .035); ve(cs, q, .0026 * al[n0:] * (.4 + .6 * vao[n0:]))
        if gom is None: luoi(vet, np.zeros((2, 2, 3)) - 5, np.zeros((2, 2)))
        if dt >= 0:
            b = math.exp(-dt / 3.5)
            for _ in range(int(9 * b * (dt < 9))):              # set no tu cho bo
                an = r.uniform(0, 2 * math.pi); el = r.uniform(.02, 1.1) * b; l_ = r.uniform(.3, 1.25) * (.35 + .65 * b); d = np.array([math.cos(an) * math.cos(el), math.sin(an) * math.cos(el), math.sin(el)]); s = np.linspace(0, 1, 41); d = d * np.array([1, 1, r.choice([-1, 1])]); q = np.array([HX.x, HX.y, HIT[2]]) + s[:, None] * d * l_ + nhieu(41, r, .06 * (.4 + .6 * b)); q[:, 2] = np.maximum(q[:, 2], .008); ve(cs, q, (.0036 * b + .0013) * (1 - .8 * s))
            th = np.linspace(0, 2 * math.pi, 97); rr = 2.3 * (1 - math.exp(-dt / 3.2)); s = np.linspace(0, 1, 12); ra = rr * (1 - .30 * (1 - s))[None] * (1 + .03 * np.sin(th * 7))[:, None]; W = np.stack([HX.x + np.cos(th)[:, None] * ra, HX.y + np.sin(th)[:, None] * ra, np.full_like(ra, .01)], -1); luoi(vo[0], W, np.repeat((s ** 3 * .55 * math.exp(-dt / 3.2))[None], 97, 0))
        else: luoi(vo[0], np.zeros((2, 2, 3)) - 5, np.zeros((2, 2)))
    sc.render.filepath = O + f"{P}_{t:03d}.png"; bpy.ops.render.render(write_still=True)
