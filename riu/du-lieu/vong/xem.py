import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, math
from mathutils import Vector as V, Matrix
a = sys.argv[sys.argv.index('--') + 1:]; sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'; sc.display.shading.light = 'STUDIO'; sc.display.shading.color_type = 'MATERIAL'; sc.display.shading.show_cavity = True
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = 582 / 150
me = bpy.data.meshes.new("s"); me.from_pydata([(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new("s", me); sc.collection.objects.link(o)
for m in bpy.data.materials: m.diffuse_color = {'ArmorUpper': (.6, .6, .65, 1), 'ArmorLower': (.6, .6, .65, 1), 'Cloth': (.12, .15, .35, 1), 'PK': (.6, .45, .2, 1), 'Riu': (.75, .5, .15, 1)}.get(m.name, (.7, .5, .4, 1))
sc.render.resolution_x, sc.render.resolution_y = 582, 434; c, s = math.cos(math.radians(25)), math.sin(math.radians(25))
for v in a[0].split(','):
    if v == 'A': up = V((0, s, c)); tam = V((.04, 0, 0)) + up * ((300 - 217) / 150); d = V((0, -c, s))
    else: tam = V((0, -.1, 1.0)); d = V((1, 0, .12)).normalized()
    cam.matrix_world = Matrix.Translation(tam + d * 8) @ (-d).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
    for p in [int(x) for x in a[1].split(',')]: sc.frame_set(50 + p); sc.render.filepath = DVK+f"/anims/riu/tmp/vong/x{v}_{p:02d}.png"; bpy.ops.render.render(write_still=True)
