import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,math
from mathutils import Vector as V
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=sc.render.resolution_y=420; sc.render.resolution_percentage=100; sc.display.shading.color_type='TEXTURE'
c=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',c); sc.collection.objects.link(C); sc.camera=C; c.type='ORTHO'; sc.render.image_settings.file_format='JPEG'
def ch(ten,p,d,s): c.ortho_scale=s; C.location=p+d*3; C.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); c.clip_start=.01; sc.render.filepath=DVK+f'/anims/giao/tmp/h7/r/ct_{ten}.jpg'; bpy.ops.render.render(write_still=True)
for t in(169,172):
    sc.frame_set(int((t-78)*2)); Z=rx.rotation_quaternion@V((0,0,1)); O=rx.location; f=Z.cross(V((0,0,1))).normalized(); W=PB['hand_l'].matrix.translation.copy()
    ch(f'{t}_0',W,(V((0,0,1))+Z*.5).normalized(),.55); ch(f'{t}_1',W,(-f+V((0,0,.35))+Z*.5).normalized(),.55); ch(f'{t}_2',O+Z*.75,(-f if t==169 else f)+V((0,0,.02)),.9); ch(f'{t}_3',O-Z*.9,(Z+V((0,0,.25))).normalized(),1.9)
