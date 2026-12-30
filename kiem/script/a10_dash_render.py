"""a10_dash_render.py -- <outdir> <clip> <goc:ten,...> <buoc khung> <rong>x<cao> [scale] : chuoi anh Workbench co kiem that. Khong luu blend."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, math, os
from mathutils import Vector as V
a = sys.argv[sys.argv.index('--') + 1:]; out, clip, views, step, res = a[:5]; osc = float(a[5]) if len(a) > 5 else 2.45; ctr = V([float(x) for x in a[6].split(',')]) if len(a) > 6 else V((-.12, 0, 1.0)); fl = [int(x) for x in a[7].split(',')] if len(a) > 7 else None
D = bpy.data.objects; sc = bpy.context.scene; arm = D['Armature']; vl = bpy.context.view_layer; os.makedirs(out, exist_ok=True)
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.show_cavity = True; sh.color_type = 'MATERIAL'; sc.display.render_aa = '5'; sc.view_settings.view_transform = 'Standard'
sc.world = sc.world or bpy.data.worlds.new('w'); sh.background_type = 'VIEWPORT'; sh.background_color = (.32, .34, .36); arm.hide_render = True
bpy.ops.import_scene.fbx(filepath=DVK+'/models/ban-tho/xuat/Weapons/SM_KiemVong.fbx'); sw = [o for o in bpy.context.selected_objects if o.type == 'MESH'][0]
for m in sw.data.materials: m.diffuse_color = {'M_Gold': (.60, .36, .08, 1), 'M_Silver': (.30, .33, .38, 1)}.get(m.name.split('.')[0], (.42, .47, .55, 1)); m.metallic = .5; m.roughness = .35
for o in D:
    if o.type == 'MESH' and o.parent == arm or o.name == 'SK_NuHiepSi':
        for m in o.data.materials: m.metallic = min(m.metallic, .35)
hair = D.get('SM_HairTemp')
if hair:
    for c in bpy.data.collections:
        if hair.name in c.objects: c.hide_viewport = False; c.hide_render = False
    hair.hide_render = False
g = bpy.data.meshes.new('g'); n = 12; vs = [(-3 + .5 * i, -3 + .5 * j, -.001) for i in range(n + 1) for j in range(n + 1)]; fs = [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)]
g.from_pydata(vs, [], fs); go = bpy.data.objects.new('g', g); sc.collection.objects.link(go)
for k, c in enumerate(((.33, .38, .33, 1), (.28, .33, .29, 1))): gm = bpy.data.materials.new('gm%d' % k); gm.diffuse_color = c; g.materials.append(gm)
for p in g.polygons: p.material_index = (p.index // n + p.index % n) % 2
cam = D.new('c', bpy.data.cameras.new('c')) if hasattr(D, 'new') else None; sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = osc
sc.render.resolution_x, sc.render.resolution_y = map(int, res.split('x')); hb = arm.data.bones['head'].matrix_local
act = bpy.data.actions[clip]; arm.animation_data_create(); arm.animation_data.action = act; arm.data.pose_position = 'POSE'
T_ = lambda f: f / act.frame_end
gd = lambda f: sc[clip + '_D'] * (T_(f)**(sc[clip + '_g'] + 1) if clip == 'AS_IdleToWalk' else 1 - (1 - T_(f))**(sc[clip + '_g'] + 1)) if clip + '_D' in sc else speed * f / 30     # san troi theo toc do capsule
speed = {'AS_Walk': sc.get('AS_Walk_v', 1.8), 'AS_Run': sc.get('AS_Run_v', 4.2)}.get(clip, 0)
sys.path.insert(0, DVK+'/anims/kiem/script'); import a10_tay_kiem as TK; arm.animation_data.action = bpy.data.actions['AS_Idle']; sc.frame_set(0); vl.update(); K_ = TK.hieu_chinh(arm)     # dang trong game = clip + phep chinh tay kiem
for i, f in enumerate(fl or range(int(act.frame_start), int(act.frame_end) + (0 if act.use_cyclic else 1), int(step))):
    arm.animation_data.action = act; sc.frame_set(f); vl.update(); TK.ap(arm, K_, TK.trong_so(arm, K_)); arm.animation_data.action = None; vl.update(); pb = arm.pose.bones; sw.matrix_world = pb['Sword_R'].matrix.copy(); go.location.x = -(act['di'][f]*act['huong'][0]) % 1.0; go.location.y = -(act['di'][f]*act['huong'][1]) % 1.0
    if hair: hair.matrix_world = pb['head'].matrix @ hb.inverted()
    for vw in views.split(','):
        az, nm = vw.split(':'); e = math.radians(4); q = math.radians(float(az)); d = V((math.sin(q) * math.cos(e), -math.cos(q) * math.cos(e), math.sin(e)))
        cam.location = ctr + d * 6; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); sc.render.filepath = '%s/%s_%s_%03d.png' % (out, clip, nm, i); bpy.ops.render.render(write_still=True)
