import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, math
from mathutils import Vector as V, Matrix
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.light='STUDIO'; sc.display.shading.color_type='MATERIAL'; sc.display.shading.show_cavity=True
for m in bpy.data.materials: m.diffuse_color={'ArmorUpper':(.6,.6,.65,1),'ArmorLower':(.5,.7,.5,1),'Cloth':(.12,.15,.35,1),'PK':(.6,.45,.2,1),'Riu':(.75,.5,.15,1)}.get(m.name,(.7,.5,.4,1))
cam=bpy.data.objects.new("c",bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'; cam.data.ortho_scale=1.3; sc.render.resolution_x=sc.render.resolution_y=560; arm=bpy.data.objects['Armature']
for f in (30,24,35):
    sc.frame_set(50+f); c=arm.matrix_world@arm.pose.bones['spine_02'].head
    for k,a in enumerate((70,20,-20)): d=V((math.sin(math.radians(a)),-math.cos(math.radians(a)),.35)).normalized(); cam.matrix_world=Matrix.Translation(c+d*4)@(-d).to_track_quat('-Z','Y').to_matrix().to_4x4(); sc.render.filepath=DVK+f"/anims/riu/tmp/vong/c{f}_{k}.png"; bpy.ops.render.render(write_still=True)
