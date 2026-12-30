"""a10_full_render.py -- nhan vat hoan chinh tren rig cuoi: dung canh, render clip hai goc, kiem so.
  BL="blender.exe -b --factory-startup --disable-autoexec"
  Render: BL Knight_Full.blend --python-exit-code 1 -P a10_full_render.py -- <thu muc clip> <ten clip> <ra.mp4> [res=960x540] [play_rate=1]
  Kiem:   BL Knight_Full.blend --python-exit-code 1 -P a10_full_render.py -- kiem <thu muc clip> <clip,clip,...> <thu muc ra>
  Dung:   BL --python-exit-code 1 -P a10_full_render.py -- dung [SK_NuHiepSi.fbx]      (ghi lai Knight_Full.blend)
  Trai: 3/4 truoc. Phai: camera choi (sau 3,5 m, cao 2 m, FOV ngang 75 do theo phieu A14). play_rate chi doi toc do phat (fps = 30 x rate / buoc).
  Clip lap: render mot vong roi lap lai cho du khoang 3 s (vong dai hon 110 khung thi lay cach khung). Clip khong lap: chieu hai luot, giu khung cuoi 0,4 s.
  San o vuong troi theo ban chan dang chong: clip lap thi toc do deu nen van thay truot chan; clip khong lap thi san bam chan, KHONG dung de xet truot."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, os, math, json, glob, shutil, subprocess, tempfile, time
import numpy as np
from mathutils import Vector as V, Matrix, Quaternion as V4
R = DVK+'/'; T = R + 'models/nhan-vat/textures/'; BL = R + 'models/nhan-vat/blender/'; FULL = BL + 'Knight_Full.blend'
S = V((-5.4277e-05, .306203, -.0027221))                                    # Knight_v004 (m) -> khung rig (m)
D = bpy.data.objects; av = sys.argv[sys.argv.index('--') + 1:]; t00 = time.time()

def imp(p):
    b = set(D); bpy.ops.import_scene.fbx(filepath=p, ignore_leaf_bones=False, automatic_bone_orientation=False); return [o for o in D if o not in b]

# ---------------------------------------------------------------- DUNG
def hx(h): return tuple(((v / 12.92) if v <= .04045 else ((v + .055) / 1.055)**2.4) for v in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)))
def pbr(m, p=None, s=None, col=(.6, .5, .45), met=0, ro=.4, sss=0):         # y nhu a11_full.py, nhung thieu texture la dung han
    m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; L = t.links.new; b = N('ShaderNodeBsdfPrincipled'); L(b.outputs[0], N('ShaderNodeOutputMaterial').inputs[0])
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = met; b.inputs['Roughness'].default_value = ro
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1, .36, .2); b.inputs['Subsurface Scale'].default_value = .006
    if not s: return
    def im(k, cs):
        f = f'{p}T_{s}_{k}.png'
        if not os.path.exists(f): raise SystemExit('THIEU TEXTURE ' + f)
        i = N('ShaderNodeTexImage'); i.image = bpy.data.images.load(f, check_existing=True); i.image.colorspace_settings.name = cs; return i.outputs[0]
    L(im('BC', 'sRGB'), b.inputs['Base Color']); o = N('ShaderNodeSeparateColor'); L(im('ORM', 'Non-Color'), o.inputs[0]); L(o.outputs[1], b.inputs['Roughness']); L(o.outputs[2], b.inputs['Metallic'])
    x = N('ShaderNodeSeparateColor'); L(im('N', 'Non-Color'), x.inputs[0]); v = N('ShaderNodeMath'); v.operation = 'SUBTRACT'; v.inputs[0].default_value = 1; L(x.outputs[1], v.inputs[1])
    y = N('ShaderNodeCombineColor'); L(x.outputs[0], y.inputs[0]); L(v.outputs[0], y.inputs[1]); L(x.outputs[2], y.inputs[2]); n = N('ShaderNodeNormalMap'); L(y.outputs[0], n.inputs[1]); L(n.outputs[0], b.inputs['Normal'])
def world(sc, strength, cam):                                              # HDRI studio, camera chi thay nen tron
    sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; nt = sc.world.node_tree; bg = nt.nodes['Background']; env = nt.nodes.new('ShaderNodeTexEnvironment'); g = glob.glob(bpy.utils.system_resource('DATAFILES') + '/studiolights/world/*.exr')
    env.image = bpy.data.images.load([x for x in g if 'studio' in x or 'interior' in x][0], check_existing=True); nt.links.new(env.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = strength
    lp = nt.nodes.new('ShaderNodeLightPath'); b2 = nt.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value = (*cam, 1); mx = nt.nodes.new('ShaderNodeMixShader')
    for a, b in ((lp.outputs['Is Camera Ray'], mx.inputs[0]), (bg.outputs[0], mx.inputs[1]), (b2.outputs[0], mx.inputs[2]), (mx.outputs[0], nt.nodes['World Output'].inputs[0])): nt.links.new(a, b)
def suns(col, L):
    for r, e, c in L:
        d = bpy.data.lights.new('l', 'SUN'); d.energy = e; d.color = c; d.angle = .08; o = D.new('den', d); o.rotation_euler = [math.radians(x) for x in r]; col.objects.link(o)
def on_bone(o, arm, bone):                                                 # transform 0 tren xuong; o tinh bang m, xuong tinh bang cm
    b = arm.data.bones[bone]; mb = o.matrix_world.copy(); o.parent = arm; o.parent_type = 'BONE'; o.parent_bone = bone; o.matrix_parent_inverse = Matrix.Translation((0, -b.length, 0)); o.matrix_basis = Matrix.Scale(100, 4) @ mb
def build(sk_path):
    [D.remove(o) for o in list(D)]; sc = bpy.context.scene; n = imp(sk_path); arm = next(o for o in n if o.type == 'ARMATURE'); sk = next(o for o in n if o.type == 'MESH'); arm.name = 'Armature'; sk.name = 'SK_NuHiepSi'
    for m in sk.data.materials:
        s = m.name.split('.')[0]; m.name = 'M_' + s
        if s in ('Head', 'Body'): pbr(m, T + 'Skin/', s, sss=.4)
        elif s == 'Eye': pbr(m, T + 'Skin/', s)
        else: pbr(m, T + 'Knight/', s)
    with bpy.data.libraries.load(BL + 'Knight_Hair.blend') as (f, t): t.objects = ['hair_mesh']
    h = t.objects[0]; sc.collection.objects.link(h); h.hide_render = False; h.name = 'Toc'; h.data.transform(Matrix.Scale(100, 4) @ Matrix.Translation(S)); g = h.vertex_groups.new(name='head')
    for v in h.data.vertices: g.add([v.index], max(0, 1 - sum(x.weight for x in v.groups)), 'REPLACE')
    miss = [x.name for x in h.vertex_groups if x.name not in arm.data.bones]
    if miss: raise SystemExit('Rig thieu xuong toc %s' % miss)
    h.parent = arm; h.matrix_parent_inverse = Matrix(); md = h.modifiers.new('Armature', 'ARMATURE'); md.object = arm
    f = [o for o in imp(R + 'models/nhan-vat/fbx/Hair/SM_Hair.fbx') if o.type == 'MESH'][0]; hb = arm.data.bones['head'].matrix_local; A = np.array([hb @ (f.matrix_world @ v.co * 100) for v in f.data.vertices]); B = np.array([v.co for v in h.data.vertices])
    print('TOC so SM_Hair.fbx gan head transform 0, lech mm:', round(float(np.abs(A - B).max() * 10), 4) if len(A) == len(B) else 'khac so dinh'); D.remove(f)
    sw = [o for o in imp(R + 'models/kiem/fbx/Sword/SM_KiemVong.fbx') if o.type == 'MESH'][0]; sw.name = 'SM_KiemVong'; pbr(sw.data.materials[0], R + 'models/kiem/textures/Sword/', 'Sword'); on_bone(sw, arm, 'Sword_R')
    M = {'Silver': ('B9BDC6', 1, .25), 'Gem': ('0E5C8F', 0, .06), 'Feather': ('A9BEDD', 0, .55)}
    for q in ('SM_Crown', 'SM_EarFeather'):
        o = [o for o in imp(R + f'models/nhan-vat/fbx/PhuKien/{q}.fbx') if o.type == 'MESH'][0]; o.name = q; on_bone(o, arm, 'head')
        for s in o.material_slots:
            for k, (c, me, r) in M.items():
                if k in s.material.name: pbr(s.material, col=hx(c), met=me, ro=r)
    world(sc, .65, (.022, .022, .026)); c = bpy.data.collections.new('Den_a11'); sc.collection.children.link(c); suns(c, (((48, 0, 35), 3, (1, .92, .82)), ((55, 0, -70), .9, (.8, .88, 1)), ((60, 0, 165), 2.6, (1, .93, .85))))
    cam = D.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam; sc.render.engine = 'BLENDER_EEVEE'; sc.eevee.taa_render_samples = 48; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.fps = 30
    sc['nguon'] = sk_path; bpy.context.view_layer.update(); print('KIEM GAN', [(o.name, [round(x, 4) for x in o.matrix_world.to_scale()], [round(x, 4) for x in o.matrix_world.translation]) for o in D if o.parent]); print('Sword_R', arm.matrix_world @ arm.data.bones['Sword_R'].head_local)
    bpy.ops.outliner.orphans_purge(do_recursive=True); bpy.ops.wm.save_as_mainfile(filepath=FULL, compress=True); print('DUNG xong', FULL)

# ---------------------------------------------------------------- CLIP
def load(folder, clip):
    arm = D['Armature']; f = next((p for p in (f'{folder}/{clip}.fbx', f'{folder}/AS_{clip}.fbx') if os.path.exists(p)), None)
    if not f: raise SystemExit(f'Khong thay clip {clip} trong {folder}: ' + ', '.join(sorted(os.path.basename(x) for x in glob.glob(folder + '/*.fbx'))))
    # FBX chi co clip khong mang tu the nghi (Blender lay khung dau lam nghi): chep tu the cuc bo so voi xuong cha, nhu UE, roi dat len tu the nghi that cua rig
    a0 = set(bpy.data.actions); n = imp(f); a = next(o for o in n if o.type == 'ARMATURE'); src = a.animation_data.action; bs = list(arm.data.bones); c = a.data.bones; both = [x.name for x in bs if x.name in c]; miss = [x.name for x in bs if x.name not in c]; extra = [x.name for x in c if x.name not in arm.data.bones]
    if 'pelvis' in miss or 'head' in miss: raise SystemExit('Clip khong cung bo xuong voi rig (thieu pelvis/head)')
    if miss: print(f'CANH BAO: clip thieu {len(miss)} xuong, cac xuong nay dung yen theo cha:', miss[:12])
    if extra: print('CANH BAO: clip co xuong la, bo qua:', extra[:12])
    sc = bpy.context.scene; fps = sc.render.fps / sc.render.fps_base; f0, f1 = (int(round(x)) for x in src.frame_range); N = f1 - f0 + 1; W = arm.matrix_world.inverted(); B = {x.name: np.empty((N, 10)) for x in bs}; P = []; lech = {}
    LR = {x.name: (x.parent.matrix_local.inverted() @ x.matrix_local if x.parent else x.matrix_local.copy()) for x in bs}
    for q in range(N):
        sc.frame_set(f0 + q); X = W @ a.matrix_world; M = {}
        for x in bs:
            k, pa = x.name, x.parent
            if k in c: l, r, s_ = (X @ a.pose.bones[k].matrix).decompose(); M[k] = Matrix.LocRotScale(l, r, None)
            else: M[k] = (M[pa.name] if pa else Matrix()) @ LR[k]
            lo = M[pa.name].inverted() @ M[k] if pa else M[k]
            if k in c: lech[k] = max(lech.get(k, 0), (lo.translation - LR[k].translation).length)
            l, r, s_ = (LR[k].inverted() @ lo).decompose(); b = B[k]
            if q and r.dot(V4(b[q - 1, 3:7])) < 0: r.negate()
            b[q] = (*l, *r, 1, 1, 1)
        P.append([list(arm.matrix_world @ M[x].translation) for x in both])
    for o in n: D.remove(o)
    for x in set(bpy.data.actions) - a0: bpy.data.actions.remove(x)
    act = bpy.data.actions.new(os.path.basename(f)[:-4]); ad = arm.animation_data_create(); ad.action = act; fr_ = np.arange(f0, f1 + 1, dtype=float)
    for x in bs:
        arm.pose.bones[x.name].rotation_mode = 'QUATERNION'
        for i in range(7):
            fc = act.fcurve_ensure_for_datablock(arm, f'pose.bones["{x.name}"].' + ('location' if i < 3 else 'rotation_quaternion'), index=i if i < 3 else i - 3); fc.keyframe_points.add(N); fc.keyframe_points.foreach_set('co', np.c_[fr_, B[x.name][:, i]].ravel()); fc.keyframe_points.foreach_set('interpolation', [1] * N); fc.update()
    DICH = ('root', 'pelvis', 'Sword_R', 'chain_back_l_01', 'chain_back_r_01'); xa = sorted(((round(v * 10, 2), k) for k, v in lech.items() if k not in DICH and v > .05), reverse=True)
    if xa: print(f'CANH BAO: {len(xa)} xuong bi doi do dai so voi rig (mm):', xa[:6])
    P = np.array(P); close = float(np.abs(P[0] - P[-1]).max()); nm = os.path.basename(f)[:-4]; loop = close < .002 and not any(k in nm.lower() for k in ('slash', 'attack', 'chem', 'to'))
    I = [both.index(x) for x in ('ball_l', 'ball_r', 'foot_l', 'foot_r')]; Q = P[:, I]; z = np.minimum(Q[:, :2, 2], 9); low = z.argmin(1); d = np.diff(Q[:, :2, 1], axis=0); st = d[np.arange(len(d)), low[:-1]]; ok = z.min(1)[:-1] < z.min() + .015
    if loop: v = float(np.median(st[ok])) if ok.any() else 0; mv = np.full(len(st), v if abs(v) * fps > .15 else 0)
    else: mv = np.where(ok, st, 0); mv = mv if abs(mv.sum()) > .3 else mv * 0
    info = dict(clip=nm, file=f, khung=[f0, f1], fps=fps, lap=loop, ho_dau_cuoi_mm=round(close * 1000, 2), san_m_s=round(float(np.mean(mv)) * fps, 3), xuong_thieu=len(miss), xuong_doi_dai=len(xa)); print('CLIP', json.dumps(info, ensure_ascii=False)); return info, np.r_[0, np.cumsum(mv)]

def aim(cam, loc, tgt, **k):
    cam.location = loc; cam.rotation_euler = (V(tgt) - V(loc)).to_track_quat('-Z', 'Y').to_euler()
    for a, b in k.items(): setattr(cam.data, a, b)
def bright(sc):                                                            # den, HDRI va tone GIU NGUYEN nhu a11_full.py de mau khop; chi doi nen cho thay ro dang
    sc.world.node_tree.nodes['Background.001'].inputs[0].default_value = (.055, .057, .062, 1); sc.eevee.taa_render_samples = 16
def floor(sc, info, trav):
    tot = abs(trav[-1]); cell = tot / max(1, round(tot / .5)) if info['lap'] and tot > .2 else .5           # o chia het quang duong mot vong: noi vong khong nhay
    me = bpy.data.meshes.new('san'); e = 80; me.from_pydata([(-e, -e, 0), (e, -e, 0), (e, e, 0), (-e, e, 0)], [], [(0, 1, 2, 3)]); o = D.new('san', me); sc.collection.objects.link(o); m = bpy.data.materials.new('san'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    c = nt.nodes.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value = 1 / cell; c.inputs['Color1'].default_value = (.085, .088, .094, 1); c.inputs['Color2'].default_value = (.055, .057, .062, 1); t = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (.013, .017, .11)
    nt.links.new(t.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], c.inputs[0]); nt.links.new(c.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .8; me.materials.append(m)
    for i, y in enumerate(trav): o.location.y = float(y) - (0 if info['lap'] else float(trav[-1]) / 2); o.keyframe_insert('location', index=1, frame=info['khung'][0] + i)
def cams(sc):
    c = sc.camera; d = V((-math.sin(math.radians(35)), -math.cos(math.radians(35)), .10)).normalized(); L = 60; c.data.sensor_fit = 'VERTICAL'; c.data.sensor_height = 24; asp = sc.render.resolution_x / sc.render.resolution_y; sw, h = D['SM_KiemVong'], 2.5; rt = d.cross(V((0, 0, 1))).normalized()
    for f in range(sc.frame_start, sc.frame_end + 1):                      # nguoi cao ~80% khung; chi lui ra khi kiem vung khoi khung
        sc.frame_set(f)
        for z in (-.286, 1.274): p = sw.matrix_world @ V((0, 0, z)); h = max(h, p.z * 1.08 + .32, 2 * abs(p.dot(rt)) * 1.08 / asp)
    t = V((0, .03, h / 2 - .20)); aim(c, t + d * h * L / 24, t, lens=L); print(f'KHUNG 3/4: cao {h:.2f} m, nguoi ~{202 / h:.0f}%'); g = D.new('Cam_choi', bpy.data.cameras.new('Cam_choi')); sc.collection.objects.link(g); g.data.sensor_fit = 'HORIZONTAL'; g.data.angle = math.radians(75); aim(g, (0, 3.5, 2.0), (0, 0, 1.25)); return c, g

def render(folder, clip, out, res='960x540', rate=1.0):
    sc = bpy.context.scene; info, trav = load(folder, clip); f0, f1 = info['khung']; bright(sc); floor(sc, info, trav); n = f1 - f0 + (0 if info['lap'] else 1); step = max(1, math.ceil(n / 110)) if info['lap'] else 1
    while n % step: step += 1
    tmp = tempfile.mkdtemp(prefix='a10full_'); r = sc.render; r.resolution_x, r.resolution_y = map(int, res.lower().split('x')) if 'x' in res.lower() else (int(res), int(res) * 9 // 16); r.resolution_percentage = 100; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95; r.use_persistent_data = True
    r.use_stamp = True; r.stamp_font_size = max(12, r.resolution_y // 26); r.stamp_background = (0, 0, 0, .35)
    for k in dir(r):
        if k.startswith('use_stamp_') and k not in ('use_stamp_labels',): setattr(r, k, k in ('use_stamp_frame', 'use_stamp_note'))
    sc.frame_start, sc.frame_end, sc.frame_step = f0, f0 + n - 1, step; fr = list(range(f0, f0 + n, step)); fps = info['fps'] * rate / step
    for k, c in zip('ab', cams(sc)): sc.camera = c; r.stamp_note_text = f"{info['clip']}  {'3/4 truoc' if k == 'a' else 'camera choi'}  x{rate:g}"; r.filepath = f'{tmp}/{k}_####'; bpy.ops.render.render(animation=True)
    seq = fr * max(1, round(3 * fps / len(fr))) if info['lap'] else (fr + [fr[-1]] * round(.4 * fps)) * 2
    for i, f in enumerate(seq):
        for k in 'ab': os.link(f'{tmp}/{k}_{f:04d}.jpg', f'{tmp}/s{k}_{i:05d}.jpg')
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True); ff = shutil.which('ffmpeg')
    if not ff: raise SystemExit('Khong thay ffmpeg; khung hinh o ' + tmp)
    subprocess.run([ff, '-y', '-v', 'error', '-framerate', f'{fps:.5f}', '-i', f'{tmp}/sa_%05d.jpg', '-framerate', f'{fps:.5f}', '-i', f'{tmp}/sb_%05d.jpg', '-filter_complex', 'hstack,scale=trunc(iw/2)*2:trunc(ih/2)*2:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', out], check=True); shutil.rmtree(tmp)
    print(f'RENDER xong {out}: {len(fr)} khung x 2 goc, dai {len(seq) / fps:.2f} s, {fps:g} fps, mat {time.time() - t00:.0f} s')

# ---------------------------------------------------------------- KIEM
def check(folder, clips, out):
    from mathutils.bvhtree import BVHTree
    from mathutils.kdtree import KDTree
    os.makedirs(out, exist_ok=True); sc = bpy.context.scene; arm, sk, h, sw = D['Armature'], D['SK_NuHiepSi'], D['Toc'], D['SM_KiemVong']; res = {}
    img = {i.name: [i.has_data or bool(len(i.pixels)), list(i.size)] for i in bpy.data.images if i.source == 'FILE'}; bad = [m.name for o in D if o.type == 'MESH' for m in o.data.materials if m is None or not m.use_nodes or any(x.type == 'TEX_IMAGE' and (not x.image or not x.image.size[0]) for x in m.node_tree.nodes)]
    res['texture'] = dict(so_anh=len(img), hong=[k for k, x in img.items() if not x[0]], vat_lieu_loi=bad, slot={o.name: [m.name for m in o.data.materials] for o in D if o.type == 'MESH'})
    def dom(o): gn = {g.index: g.name for g in o.vertex_groups}; return [gn[max(v.groups, key=lambda g: g.weight).group] for v in o.data.vertices]
    ds, dh = dom(sk), dom(h); mt = [m.name for m in sk.data.materials]; F = [(tuple(p.vertices), mt[p.material_index]) for p in sk.data.polygons]; hF = [tuple(p.vertices) for p in h.data.polygons]
    NECK = {'neck', 'spine_01', 'spine_02', 'chest', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r', 'upperarm_twist_01_l', 'upperarm_twist_01_r', 'pauldron_r'}
    def cat(f, m):
        b = ds[f[0]]
        if m in ('M_Head', 'M_Body'): return 'mat_tai_da_dau' if b == 'head' else 'co_vai_lung' if b in NECK else None
        if m == 'M_ArmorUpper': return 'co_ao' if b == 'neck' else 'vai_giap' if b in ('pauldron_r', 'clavicle_l', 'clavicle_r', 'upperarm_l', 'upperarm_r', 'upperarm_twist_01_l', 'upperarm_twist_01_r') else 'giap_nguc_lung' if b in NECK else None
        if m == 'M_Cloth' and b.startswith('cape'): return 'khan'
        if m == 'M_PK' and (b in NECK or b.startswith('chain_back')): return 'xich_phu_kien'
    G = {}
    for f, m in F:
        c = cat(f, m)
        if c: G.setdefault(c, []).append(f)
    eye = sorted({i for f, m in F if m == 'M_Eye' for i in f}); rest = np.array([v.co for v in sk.data.vertices])
    with bpy.data.libraries.load(BL + 'Knight_Eyelash.blend') as (a, t): t.objects = ['eyelash_l', 'eyelash_r']
    kd = KDTree(len(rest)); [kd.insert(p, i) for i, p in enumerate(rest)]; kd.balance(); hit = [kd.find((o.matrix_world @ v.co + S) * 100) for o in t.objects for v in o.data.vertices]; lash = sorted({x[1] for x in hit if x[2] < .01}); res['long_mi'] = dict(dinh_nguon=len(hit), khop=sum(x[2] < .01 for x in hit), lech_max_mm=round(max(x[2] for x in hit) * 10, 3))
    hand = np.array([i for i, b in enumerate(ds) if b == 'hand_r' or b in {f'{q}_0{k}_r' for q in ('thumb', 'index', 'middle', 'ring', 'pinky') for k in (1, 2, 3)}]); sT = BVHTree.FromPolygons([v.co * 100 for v in sw.data.vertices], [tuple(p.vertices) for p in sw.data.polygons]); hr = np.array([i for i, b in enumerate(dh)])
    def co(o):
        e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; a = np.empty(len(e.vertices) * 3); e.vertices.foreach_get('co', a); return a.reshape(-1, 3)
    def inv(b): return np.array((arm.pose.bones[b].matrix).inverted())
    def ap(M, p): return p @ M[:3, :3].T + M[:3, 3]
    hd0 = ap(np.array(arm.data.bones['head'].matrix_local.inverted()), rest)
    h0 = np.array([v.co for v in h.data.vertices]); h0 = ap(np.array(arm.data.bones['head'].matrix_local.inverted()), h0)
    def frame(base=None, cung=False):
        P, H = co(sk), ap(np.array(arm.pose.bones['head'].matrix), h0) if cung else co(h); hv = H.tolist(); hT = BVHTree.FromPolygons(hv, hF); r = {}; prs = {}
        for c, fs in G.items():
            T_ = BVHTree.FromPolygons(P.tolist(), fs); ov = {(a, b) for a, b in hT.overlap(T_)}; new = ov - (base[c] if base else set()); prs[c] = ov; dep = 0; w = {}
            for i in {i for a, _ in new for i in hF[a]}:
                x = T_.find_nearest(V(hv[i]), 4)
                if x[0] is not None:
                    q = (x[0] - V(hv[i])).dot(x[1])
                    if q > dep: dep = q
            for a, _ in new: w[dh[hF[a][0]]] = w.get(dh[hF[a][0]], 0) + 1
            r[c] = dict(cap=len(new), sau_mm=round(dep * 10, 1), phan_toc=w)
        if cung: return r, prs
        q = ap(inv('Sword_R'), P[hand]); rr = np.hypot(q[:, 0], q[:, 1]); sd = np.full(len(q), 99.)              # khe tay-can: do theo ban kinh, tia tu ngoai vao truc can (can xoan gom nhieu soi long nhau nen khong dung dau phap tuyen)
        for i in np.where((rr < 5) & (q[:, 2] > -28) & (q[:, 2] < 6))[0]:
            u = V((q[i, 0], q[i, 1], 0)).normalized(); x = sT.ray_cast(V((0, 0, q[i, 2])) + u * 7, -u, 7)
            if x[0] is not None: sd[i] = rr[i] - math.hypot(x[0].x, x[0].y)
        cl = sd < .4; an = np.degrees(np.arctan2(q[cl, 1], q[cl, 0])) // 10; ph = ap(inv('hand_r'), np.array([arm.pose.bones['Sword_R'].head]))[0]
        r['kiem'] = dict(lun_mm=round(float(max(0, -sd.min()) * 10), 1), ho_gan_nhat_mm=round(float(max(0, sd.min()) * 10), 1), om_do=int(len(set(an)) * 10), z_cham_cm=[round(float(x), 1) for x in (q[cl, 2].min(), q[cl, 2].max())] if cl.any() else None, diem_nam_trong_ban_tay_cm=[round(float(x), 2) for x in ph], gan_lech_mm=round(float(np.abs(np.array(sw.matrix_world) - np.array(arm.matrix_world @ arm.pose.bones['Sword_R'].matrix @ Matrix.Scale(100, 4))).max() * 1000), 4))
        wz = ap(np.array(sw.matrix_world), SV)[:, 2]; r['kiem']['cach_san_cm'] = round(float(wz.min()) * 100, 2)
        l = ap(inv('head'), P); r['mat_mi'] = dict(mat_lech_mm=round(float(np.linalg.norm(l[eye] - hd0[eye], axis=1).max() * 10), 3), mi_lech_mm=round(float(np.linalg.norm(l[lash] - hd0[lash], axis=1).max() * 10), 3)); return r, prs
    SV = np.array([v.co for v in sw.data.vertices]); ad = arm.animation_data_create(); ad.action = None
    for pb in arm.pose.bones: pb.matrix_basis.identity()
    bpy.context.view_layer.update(); r0, base = frame(); res['nghi'] = r0; print('NGHI', json.dumps(r0)); bright(sc)
    for c in clips:
        info, _ = load(folder, c); f0, f1 = info['khung']; L, LC = [], []
        st = max(1, (f1 - f0) // 60)
        for f in range(f0, f1 + 1, st): sc.frame_set(f); L.append((f, frame(base)[0])); LC.append(frame(base, True)[0])
        o = {'khung_do': len(L), 'lap': info['lap'], 'san_m_s': info['san_m_s']}
        for g in G: m = max(L, key=lambda x: (x[1][g]['cap'])); o[g] = dict(khung_co_cat=sum(x[1][g]['cap'] > 0 for x in L), xau_nhat=m[0], sau_max_mm=max(x[1][g]['sau_mm'] for x in L), khung_sau_nhat=max(L, key=lambda x: x[1][g]['sau_mm'])[0], **m[1][g], toc_cung_theo_dau=dict(khung_co_cat=sum(x[g]['cap'] > 0 for x in LC), cap_max=max(x[g]['cap'] for x in LC), sau_max_mm=max(x[g]['sau_mm'] for x in LC)))
        k = [x[1]['kiem'] for x in L]; hp = np.array([x['diem_nam_trong_ban_tay_cm'] for x in k]); i = int(np.argmax([x['lun_mm'] for x in k])); j = int(np.argmin([x['om_do'] for x in k]))
        o['kiem'] = dict(lun_max_mm=k[i]['lun_mm'], khung_lun=L[i][0], cach_san_min_cm=min(x['cach_san_cm'] for x in k), khung_gan_san=L[int(np.argmin([x['cach_san_cm'] for x in k]))][0], ho_max_mm=max(x['ho_gan_nhat_mm'] for x in k), om_min_do=k[j]['om_do'], khung_om_duoi_180=[x[0] for x in L if x[1]['kiem']['om_do'] < 180], khung_om=L[j][0], z_cham=[min(x['z_cham_cm'][0] for x in k if x['z_cham_cm']), max(x['z_cham_cm'][1] for x in k if x['z_cham_cm'])], diem_nam_doi_cho_cm=[round(float(x), 2) for x in np.ptp(hp, axis=0)], gan_lech_mm=max(x['gan_lech_mm'] for x in k)); o['mat_mi'] = {q: max(x[1]['mat_mi'][q] for x in L) for q in ('mat_lech_mm', 'mi_lech_mm')}
        res[info['clip']] = o; print('KQ', c, json.dumps(o, ensure_ascii=False)); fh = max(L, key=lambda x: max(x[1][g]['sau_mm'] + x[1][g]['cap'] / 100 for g in G if g != 'mat_tai_da_dau'))[0]; r = sc.render; r.resolution_x = r.resolution_y = 700; r.image_settings.file_format = 'PNG'; cam = sc.camera; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 24
        for nm, f, b, dirs, sz in (('toc', fh, 'head', ((150, .15), (-35, 0), (35, 0), (0, -.1)), .5), ('tay', L[i][0], 'Sword_R', ((-40, .1), (-130, .1), (50, .1), (180, .3)), .45)):
            sc.frame_set(f); c0 = arm.matrix_world @ arm.pose.bones[b].matrix @ V((0, 0, 0)); c0 = c0 + V((0, 0, .02)) if nm == 'toc' else c0; ps = []
            for q, (az, el) in enumerate(dirs): a = math.radians(az); d = V((math.sin(a), -math.cos(a), el)).normalized(); aim(cam, c0 + d * sz * 85 / 24, c0, lens=85); cam.data.clip_start = .02; r.filepath = f"{out}/_{q}.png"; bpy.ops.render.render(write_still=True); ps += ['-i', r.filepath]
            subprocess.run([shutil.which('ffmpeg'), '-y', '-v', 'error', *ps, '-filter_complex', 'hstack=4', f"{out}/{info['clip']}_{nm}_khung{f:03d}.png"], check=True); [os.remove(f'{out}/_{q}.png') for q in range(4)]
    json.dump(res, open(out + '/kiem.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('KIEM xong', f'{time.time() - t00:.0f} s')

if av[0] == 'dung': build(av[1] if len(av) > 1 else R + 'models/nhan-vat/fbx/V3/SK_NuHiepSi.fbx')
else:
    if os.path.normcase(os.path.abspath(bpy.data.filepath or ".")) != os.path.normcase(os.path.abspath(FULL)): bpy.ops.wm.open_mainfile(filepath=FULL); D = bpy.data.objects
    if av[0] == 'kiem': check(av[1], av[2].split(','), av[3])
    else: render(av[0], av[1], av[2], av[3] if len(av) > 3 else '960x540', float(av[4]) if len(av) > 4 else 1.0)
