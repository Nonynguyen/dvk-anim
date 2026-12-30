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
for x in range(-7, 7):
    for y in range(-9, 9): k = len(vs); vs += [(x, y, 0), (x + 1, y, 0), (x + 1, y + 1, 0), (x, y + 1, 0)]; fs.append((k, k + 1, k + 2, k + 3)); mi.append((x + y) % 2)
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
c = {'mau': (-.766, -.643), 'sau': (.64, .77), 'ben': (-1, 0), 'truoc': (.643, -.766)}[A[1]]; rt = V((.643, -.766, 0)); e1 = int(act.frame_range[1]); s.location.y = 0
KG = json.loads(A[6]) if len(A) > 6 else [.35, 1.0, 6.0, 72]       # tam nhin: x phai anh, cao, khoang cach, tieu cu
tg = rt * KG[0] + V((0, 0, KG[1])); e = tg + V((c[0], c[1], .10)) * KG[2]; cam.data.lens = KG[3]; cam.matrix_world = Mx.Translation(e) @ (tg - e).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
if A[4].startswith('k_'):                                          # an vay va ao choang de soi chan
    import bmesh as bm_; vg = {g.index: g.name for g in sk.vertex_groups}; bad = {v.index for v in sk.data.vertices if max(((w.weight, vg[w.group]) for w in v.groups), default=(0, ''))[1].startswith(('skirt', 'cape'))}; b_ = bm_.new(); b_.from_mesh(sk.data); b_.verts.ensure_lookup_table(); bm_.ops.delete(b_, geom=[v for v in b_.verts if v.index in bad], context='VERTS'); b_.to_mesh(sk.data)
for f in fr:
    f = min(f, e1); sc.frame_set(f); sc.render.filepath = f"{R}tmp/nghi/r/{A[4]}/{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
