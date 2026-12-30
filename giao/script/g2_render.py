"""Render xem thu bang Workbench (nhe GPU). -- <khung a-b/buoc | a,b,c> <goc truoc|cheo> <rong> <cao> <thu muc>"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, math, numpy as np
from mathutils import Matrix as Mx, Vector as V
A = sys.argv[sys.argv.index('--') + 1:]; R = DVK+"/"; TX = DVK+"/models/nhan-vat/textures/"
sc = bpy.context.scene; sk = bpy.data.objects['SK_NuHiepSi']; rx = next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); toc = bpy.data.objects['Toc_xem']; root = np.load(R + 'anims/giao/tmp/ghep/root.npy'); VE = np.load(R + 'anims/giao/tmp/ghep/vet.npy')
def mt(n, img=None, col=(.5, .5, .5)):
    m = bpy.data.materials.new(n); m.use_nodes = True; m.diffuse_color = (*col, 1)
    if img: t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); t.image.scale(1024, 1024); m.node_tree.nodes.active = t
    return m
D = dict(ArmorUpper='Knight/T_ArmorUpper', ArmorLower='Knight/T_ArmorLower', Cloth='Knight/T_Cloth', PK='Knight/T_PK', Head='Skin/T_Head', Body='Skin/T_Body', Eye='Skin/T_Eye')
for i, m in enumerate(sk.data.materials): sk.data.materials[i] = mt('x' + m.name, TX + D[m.name] + '_BC.png')
rx.data.materials.clear(); rx.data.materials.append(mt('xg', R + 'models/giao/textures/T_Giao_BC.png')); toc.data.materials.clear(); toc.data.materials.append(mt('xt', None, (.62, .57, .50)))
import bmesh
def luoi(n, v, f, m): e = bpy.data.meshes.new(n); e.from_pydata(v, [], f); e.materials.append(m); o = bpy.data.objects.new(n, e); sc.collection.objects.link(o); return o
a, b = mt('s1', None, (.17, .18, .21)), mt('s2', None, (.21, .22, .255)); S = 6; vs, fs, mi = [], [], []
for x in range(-S, S):
    for y in range(-S, S): k = len(vs); vs += [(x, y, 0), (x + 1, y, 0), (x + 1, y + 1, 0), (x, y + 1, 0)]; fs.append((k, k + 1, k + 2, k + 3)); mi.append((x + y) % 2)
s = luoi('san', vs, fs, a); s.data.materials.append(b); s.data.polygons.foreach_set('material_index', mi)
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'TEXTURE'; sh.show_shadows = True; sh.shadow_intensity = .35; sh.show_cavity = True; sh.cavity_type = 'BOTH'; sh.show_specular_highlight = True; sc.display.light_direction = (.35, .5, .8); sc.display.render_aa = '8'
w = bpy.data.worlds.new('w'); sc.world = w; w.color = (.045, .05, .062); sh.background_type = 'WORLD'; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = .55
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 50; sc.render.resolution_x, sc.render.resolution_y = int(A[2]), int(A[3]); sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 90
fr = [int(x) for x in A[0].split(',')] if '-' not in A[0] else list(range(*[int(x) for x in A[0].split('/')[0].split('-')], int(A[0].split('/')[1]))); mv = mt('vet', None, (.30, .85, .90)); mv.diffuse_color = (.30, .85, .90, .5); vo = None
g = {'truoc': 0, 'cheo': 48, 'sau': 180}[A[1]]
for f in fr:
    sc.frame_set(f); z = np.interp(f, [0, 104, 112, 119, 127, 136, 999], [0, 0, .7, .95, .5, 0, 0]); tg = V((root[f][0] * .5, root[f][1] * .5, 1.15 + z)); e = tg + Mx.Rotation(math.radians(g), 3, 'Z') @ V((0, -float(A[5]) if len(A) > 5 else -6.6, .22)); cam.matrix_world = Mx.Translation(e) @ (tg - e).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
    if vo: bpy.data.objects.remove(vo); vo = None
    j = [q for q in range(max(0, f - 9), f + 1)]; L = sum(np.linalg.norm(VE[b_][:3] - VE[a_][:3]) for a_, b_ in zip(j, j[1:]))
    if L > 1.6:
        P = VE[j].reshape(-1, 2, 3); n = len(j); u = np.linspace(0, n - 1, n * 6); Q_ = np.stack([[np.interp(u, range(n), P[:, k, c]) for c in range(3)] for k in (0, 1)]).transpose(2, 0, 1); k = (u / (n - 1))[:, None]; tip = Q_[:, 0]; d_ = np.gradient(tip, axis=0); c_ = np.cross(d_, np.array(e) - tip); c_ /= np.linalg.norm(c_, axis=1)[:, None] + 1e-9; tr = tip + c_ * k * .13; tip = tip - c_ * k * .02; vv = np.stack([tip, tr], 1).reshape(-1, 3); vo = luoi('v', vv.tolist(), [(2 * q, 2 * q + 1, 2 * q + 3, 2 * q + 2) for q in range(len(u) - 1)], mv)
    sc.render.filepath = f"{R}tmp/ghep/{A[4]}/{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
