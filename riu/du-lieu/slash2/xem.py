import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys
from mathutils import Vector as V, Matrix
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.light='STUDIO'; sc.display.shading.color_type='MATERIAL'; sc.display.shading.show_cavity=True
cam=bpy.data.objects.new("c",bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera=cam; e,t=V((.35,-6.6,1.35)),V((.35,0,1.0)); cam.matrix_world=Matrix.Translation(e)@(t-e).to_track_quat('-Z','Y').to_matrix().to_4x4(); cam.data.lens=46
me=bpy.data.meshes.new("s"); me.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]); o=bpy.data.objects.new("s",me); sc.collection.objects.link(o)
for m in bpy.data.materials: m.diffuse_color={'ArmorUpper':(.6,.6,.65,1),'ArmorLower':(.6,.6,.65,1),'Cloth':(.12,.15,.35,1),'PK':(.6,.45,.2,1),'Riu':(.75,.5,.15,1)}.get(m.name,(.7,.5,.4,1))
sc.render.resolution_x,sc.render.resolution_y=500,300
for r in [int(x) for x in sys.argv[sys.argv.index('--')+1].split(',')]: sc.frame_set(r-24); sc.render.filepath=DVK+f"/anims/riu/tmp/slash2/x_{r:03d}.png"; bpy.ops.render.render(write_still=True)
