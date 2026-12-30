"""Render di/chay bang Workbench. -- <a-b/buoc | a,b,c> <mau|ben|sau|truoc> <rong> <cao> <thu muc> <action> [blend da mo san]. Khung b KHONG tinh"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, math, numpy as np
from mathutils import Matrix as Mx, Vector as V
A = sys.argv[sys.argv.index('--') + 1:]; R = DVK+"/"; TX = DVK+"/models/nhan-vat/textures/"
sc = bpy.context.scene; sk = bpy.data.objects['SK_NuHiepSi']; rx = next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); toc = bpy.data.objects['Toc_xem'];
def mt(n, img=None, col=(.5, .5, .5)):
    m = bpy.data.materials.new(n); m.use_nodes = True; m.diffuse_color = (*col, 1)
    if img: t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); t.image.scale(1024, 1024); m.node_tree.nodes.active = t
    return m
D = dict(ArmorUpper='Knight/T_ArmorUpper', ArmorLower='Knight/T_ArmorLower', Cloth='Knight/T_Cloth', PK='Knight/T_PK', Head='Skin/T_Head', Body='Skin/T_Body', Eye='Skin/T_Eye')
for i, m in enumerate(sk.data.materials): sk.data.materials[i] = mt('x' + m.name, TX + D[m.name] + '_BC.png')
rx.data.materials.clear(); rx.data.materials.append(mt('xg', R + 'models/giao/textures/T_Giao_BC.png')); toc.data.materials.clear(); toc.data.materials.append(mt('xt', None, (.62, .57, .50)))
import bmesh
def luoi(n, v, f, m): e = bpy.data.meshes.new(n); e.from_pydata(v, [], f); e.materials.append(m); o = bpy.data.objects.new(n, e); sc.collection.objects.link(o); return o
a, b = mt('s1', None, (.17, .18, .21)), mt('s2', None, (.21, .22, .255)); vs, fs, mi = [], [], []
for x in range(-8, 8):
    for y in range(-12, 12): k = len(vs); vs += [(x, y, 0), (x + 1, y, 0), (x + 1, y + 1, 0), (x, y + 1, 0)]; fs.append((k, k + 1, k + 2, k + 3)); mi.append((x + y) % 2)
s = luoi('san', vs, fs, a); s.data.materials.append(b); s.data.polygons.foreach_set('material_index', mi)
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'TEXTURE'; sh.show_shadows = True; sh.shadow_intensity = .35; sh.show_cavity = True; sh.cavity_type = 'BOTH'; sh.show_specular_highlight = True; sc.display.light_direction = (.35, .5, .8); sc.display.render_aa = '8'
w = bpy.data.worlds.new('w'); sc.world = w; w.color = (.045, .05, .062); sh.background_type = 'WORLD'; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = .55
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 50; sc.render.resolution_x, sc.render.resolution_y = int(A[2]), int(A[3]); sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 90
fr = [int(x) for x in A[0].split(',')] if '-' not in A[0] else list(range(*[int(x) for x in A[0].split('/')[0].split('-')], int(A[0].split('/')[1])))
import json; act = bpy.data.actions[A[5]]; sk_a = bpy.data.objects['Armature']; sk_a.animation_data.action = act; ga = bpy.data.actions['Giao_' + A[5]]; rx.animation_data.action = ga
for o_, a_ in ((sk_a, act), (rx, ga)):
    if getattr(o_.animation_data, 'action_slot', 1) is None: o_.animation_data.action_slot = a_.slots[0]
if __import__('os').environ.get('ANVAY'):
    import bmesh; vg={v.index:v.name for v in sk.vertex_groups}; bm=bmesh.new(); bm.from_mesh(sk.data); dl=bm.verts.layers.deform.active; bad=[v for v in bm.verts if v[dl] and vg[max(v[dl].items(),key=lambda x:x[1])[0]].startswith(('skirt','cape'))]; bmesh.ops.delete(bm,geom=bad,context='VERTS'); bm.to_mesh(sk.data); bm.free()
c = {'ben': (-1, 0), 'mau': (-.766, -.643), 'sau': (.64, .77)}.get(A[1].split(',')[0]); e1 = int(act.frame_range[1]); PB = sk_a.pose.bones; H_ = []
for f in range(e1 + 1): sc.frame_set(f); H_.append([*PB['pelvis'].head])
VO = None                                                        # nen vo + da vang TAM (chi de xem luc giang don 4, khong nam trong file anim)
F0 = {'Chuoi': 182, 'Danh4': 54}.get(A[5]) if 'h7' in bpy.data.filepath else None
if F0 is not None:
    import random; rn = random.Random(4); sc.frame_set(F0 + 6); Zr = rx.rotation_quaternion @ V((0, 0, 1)); zt = max(v.co.z for v in rx.data.vertices); Pt = rx.location + Zr * zt; Pt = Pt - Zr * (Pt.z / Zr.z); hg = math.atan2(Zr.y, Zr.x); md = mt('da', None, (.13, .135, .155)); mh = mt('ho', None, (.035, .038, .045)); VO = []
    for i in range(46):
        tam = i < 24; an = hg + (i / 24 * 2 * math.pi + rn.uniform(-.1, .1) if tam else rn.uniform(-1.9, 1.9)); r = rn.uniform(.20, .30) + (.22 if i % 2 else 0) if tam else .12; sz = rn.uniform(.10, .19) if tam else rn.uniform(.018, .055); vs = [V((rn.uniform(.7, 1.1) * x * sz, rn.uniform(.7, 1.2) * y * sz, z * sz * (.32 if tam else .8))) for z in (-1, 1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        o = luoi('da%d' % i, vs, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], md); o.rotation_mode = 'XYZ'; VO.append((o, tam, an, r, rn.uniform(.25, .75), rn.uniform(1.2, 3.4), rn.uniform(1.6, 3.8), rn.uniform(-9, 9)))
    ho = luoi('ho', [V((Pt.x, Pt.y, .004))] + [V((Pt.x + math.cos(k / 22 * 2 * math.pi) * q_, Pt.y + math.sin(k / 22 * 2 * math.pi) * q_, .004)) for k in range(22) for q_ in [(.52 if k % 2 else .27) * rn.uniform(.8, 1.2)]], [(0, k + 1, (k + 1) % 22 + 1) for k in range(22)], mh)
def vo(f):
    if VO is None: return
    s_ = (f - F0) / 60; ho.hide_render = s_ < 0; lan = max(0, min(1, (f - F0 - 32) / 14))
    for o, tam, an, r, ng, vx, vz, xo in VO:
        o.hide_render = s_ < 0 or (not tam and s_ > 1.1)
        if s_ < 0: continue
        if tam: u = min(1, (f - F0 + 1) / 3); h = (.075 + .025 * math.sin(math.pi * min(1, (f - F0) / 8))) * u - .16 * lan; q_ = r * (.75 + .25 * u); o.location = (Pt.x + math.cos(an) * q_, Pt.y + math.sin(an) * q_, h - .02); o.rotation_euler = Mx.Rotation(an, 3, 'Z').to_4x4().to_3x3().__matmul__(Mx.Rotation(-ng * u, 3, 'Y')).to_euler()
        else: z = max(.015, .05 + vz * s_ - 4.9 * s_ * s_); tt = min(s_, (vz + math.sqrt(vz * vz + 1)) / 9.8); o.location = (Pt.x + math.cos(an) * vx * tt, Pt.y + math.sin(an) * vx * tt, z); o.rotation_euler = (xo * tt, xo * .7 * tt, an)
H_ = np.array(H_); H_ = np.stack([np.convolve(np.pad(H_[:, k], 15, 'edge'), np.ones(31) / 31, 'valid') for k in range(3)], 1); cam.data.lens = 50; XA = float(__import__('os').environ.get('XA', 6.2))
OUT = __import__('os').environ.get('OUT', 'anims/giao/tmp/moi/r'); LEN = float(__import__('os').environ.get('ONG', 50)); cam.data.lens = LEN
def goc(v):                                                      # 'A','B','C': dung ba goc may cua clip
    c_ = np.load(R + 'anims/giao/tmp/slash/cam.npz')['par']; y, p = math.radians((0, c_[0], c_[1])[v]), math.radians((c_[2], c_[4], c_[5])[v]); r = np.array([math.cos(y), math.sin(y), 0]); u = np.array([-math.sin(p) * math.sin(y), math.sin(p) * math.cos(y), math.cos(p)]); ph = math.radians(53.5); W = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1.]]) @ np.array([[math.cos(ph), -math.sin(ph), 0], [math.sin(ph), math.cos(ph), 0], [0, 0, 1]]); M = np.stack([W @ r, W @ u, W @ np.cross(r, u)], 1); return Mx(M.tolist())
for f in fr:
    f = min(f, e1); sc.frame_set(f); vo(f)
    for vw in A[1].split(','):
        zc = .95 + max(0, H_[f][2] - 1.1) * .75; tg = V((H_[f][0], H_[f][1] - (.35 if vw == 'ben' else 0), zc))
        if vw in 'ABC': tg = V((H_[f][0], H_[f][1], .92 + max(0, H_[f][2] - .95) * .8)) if __import__('os').environ.get('THEO') else PB['pelvis'].head.copy(); M = goc('ABC'.index(vw)); cam.matrix_world = Mx.Translation(tg + M.col[2] * XA) @ M.to_4x4()
        else: c = {'ben': (-1, 0), 'mau': (-.766, -.643), 'sau': (.64, .77)}[vw]; e = tg + V((c[0], c[1], .12)) * XA; cam.matrix_world = Mx.Translation(e) @ (tg - e).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
        sc.render.filepath = f"{R}{OUT}/{A[4]}/{vw + '_' if ',' in A[1] else ''}{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
