import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys
from mathutils import Vector as V
ten=sys.argv[-1]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones;R=arm.data.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')):
    o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.color_type='TEXTURE'; sc.view_settings.view_transform='Standard'; sc.render.resolution_x=sc.render.resolution_y=330; sc.render.resolution_percentage=100; sc.render.image_settings.file_format='JPEG'
cc=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',cc); sc.collection.objects.link(C); sc.camera=C; cc.type='ORTHO'; cc.clip_start=.01
for t in(163.5,165,166,167,168,168.5,169,170,176,181.5,182,183,184,186):
    sc.frame_set(int((t-78)*2)); p=(PB['chest'].matrix.translation+PB['hand_l'].matrix.translation)/2; Z=rx.matrix_world.to_3x3()@V((0,0,1)); ih=V((-.5279,-.0,0))
    sc.frame_set(188); ZZ=rx.matrix_world.to_3x3()@V((0,0,1)); ZZ.z=0; ZZ.normalize(); n=ZZ.cross(V((0,0,1))); sc.frame_set(int((t-78)*2))
    for i,(d,s) in enumerate(((ZZ+V((0,0,.2)),2.2),(-n+V((0,0,.15)),2.2),(n+V((0,0,.15)),2.2),(-ZZ+V((0,0,.3)),2.2))):
        d=d.normalized(); cc.ortho_scale=s; C.location=p-V((0,0,.25))+d*5; C.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=DVK+f'/anims/giao/tmp/soi_tay/r/w_{ten}_{t}_{i}.jpg'; bpy.ops.render.render(write_still=True)
print('XONG')
