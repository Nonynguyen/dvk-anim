import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, math, sys
from mathutils import Vector as V, Matrix
s='r' if len(sys.argv)<1 else sys.argv[-1]; F=[0,12,17,20,21,22,23,24,25,26,27,28,30,33,35,36,37,38,39,40,41,43]
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.light='STUDIO'; sc.display.shading.color_type='MATERIAL'; sc.display.shading.show_cavity=True; sc.render.resolution_percentage=100
for m in bpy.data.materials: m.diffuse_color={'ArmorUpper':(.6,.6,.65,1),'ArmorLower':(.5,.7,.5,1),'Cloth':(.12,.15,.35,1),'PK':(.6,.45,.2,1),'Riu':(.75,.5,.15,1)}.get(m.name,(.7,.5,.4,1))
cam=bpy.data.objects.new("c",bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'; cam.data.ortho_scale=.62; sc.render.resolution_x=sc.render.resolution_y=260; arm=bpy.data.objects['Armature']
for f in F:
    sc.frame_set(50+f); P=lambda n:arm.matrix_world@arm.pose.bones[n].head; h=P('hand_'+s); e=P('lowerarm_'+s); c=h*.65+e*.35; o=(h-P('spine_02')); o.z=0; o.normalize()
    for k,d in enumerate((o+V((0,0,.5)), o.cross(V((0,0,1)))*(1 if s=='l' else -1)+V((0,0,.9)))): d.normalize(); cam.matrix_world=Matrix.Translation(c+d*3)@(-d).to_track_quat('-Z','Y').to_matrix().to_4x4(); cam.data.clip_start=2.55; sc.render.filepath=DVK+f"/anims/riu/tmp/vong/ct/{s}{f:02d}_{k}.png"; bpy.ops.render.render(write_still=True)
