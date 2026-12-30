"""a10_xem_luoi.py -- xem clip tren mot luoi khac (cung ten xuong). -- <SK.fbx> <clip.fbx> <khung,...> <thu muc anh>"""
import bpy, sys, os
from mathutils import Vector as V, Matrix
sk, cl, fr, out = sys.argv[sys.argv.index('--') + 1:][:4]; os.makedirs(out, exist_ok=True); D = bpy.data.objects; sc = bpy.context.scene
for o in list(D): D.remove(o)
bpy.ops.import_scene.fbx(filepath=sk); A = [o for o in D if o.type == 'ARMATURE'][0]; ms = [o for o in D if o.type == 'MESH']; bpy.ops.import_scene.fbx(filepath=cl); B = [o for o in D if o.type == 'ARMATURE' and o != A][0]
print('XUONG luoi', len(A.data.bones), 'clip', len(B.data.bones), 'thieu', sorted(set(b.name for b in B.data.bones) - set(b.name for b in A.data.bones))[:5], 'scale', tuple(A.scale), tuple(B.scale)); A.animation_data_clear(); d = max((A.matrix_world @ b.head_local - B.matrix_world @ B.data.bones[b.name].head_local).length for b in A.data.bones if b.name in B.data.bones); print('LECH tu the nghi lon nhat m', d)
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.show_cavity = True; sh.color_type = 'MATERIAL'; cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = 1.3; cam.data.clip_end = 1000; sc.render.resolution_x = sc.render.resolution_y = 420
for f in map(int, fr.split(',')):
    sc.frame_set(f); k_ = A.matrix_world.inverted() @ B.matrix_world; P = {b.name: k_ @ b.matrix for b in B.pose.bones}
    for b in [A.pose.bones[x.name] for x in A.data.bones]:                 # cha truoc con sau: chep the xuong clip sang bo xuong cua luoi (tu the nghi cua clip nhap lai khong dung duoc)
        if b.name in P: b.matrix = P[b.name]; bpy.context.view_layer.update()
    s = B.matrix_world @ B.pose.bones['upperarm_r'].head
    for n, dr in (('t', V((-.5, -1, .1))), ('s', V((-.4, 1, .2)))): cam.location = s + dr.normalized() * 8; cam.rotation_euler = (-dr).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = '%s/%s_%s_%03d.png' % (out, os.path.basename(cl)[:-4], n, f); bpy.ops.render.render(write_still=True)
