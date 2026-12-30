import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys
from mathutils import Vector as V
ten,F=sys.argv[-2],[int(x) for x in sys.argv[-1].split(',')]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; A=bpy.data.actions['Chuoi']; arm.animation_data_create(); arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]
c=bpy.data.objects.new('cg',bpy.data.cameras.new('cg')); sc.collection.objects.link(c); sc.camera=c; c.data.lens=50; sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.color_type='TEXTURE'; sc.display.shading.light='STUDIO'; sc.render.resolution_x=480; sc.render.resolution_y=480; sc.render.resolution_percentage=100; sc.render.image_settings.file_format='JPEG'
for f in F:
    sc.frame_set(f); p=arm.matrix_world@arm.pose.bones['pelvis'].head; f_=arm.pose.bones['pelvis'].matrix.to_3x3(); q=f_@arm.data.bones['pelvis'].matrix_local.to_3x3().inverted()
    for n,d in(('t',(0,-1,0)),('s',(0,1,0)),('l',(1,0,0))):
        e=q@V(d); e.z=0; e.normalize(); c.location=V((p.x,p.y,.65))+e*2.6+V((0,0,.25)); c.rotation_euler=(V((p.x,p.y,.6))-c.location).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=DVK+f'/anims/giao/tmp/h7/r/g_{ten}_{f}_{n}.jpg'; bpy.ops.render.render(write_still=True)
