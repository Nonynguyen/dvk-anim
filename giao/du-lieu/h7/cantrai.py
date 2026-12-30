# can ban tay trai: -- ra.jpg t1,t2,...   (2 hang: nhin tu mu ban tay va tu long ban tay)
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,math,sys
from mathutils import Vector as V
ten,ts=sys.argv[-2:]; ts=[float(x) for x in ts.split(',')]
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones; R=arm.data.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=sc.render.resolution_y=300; sc.render.resolution_percentage=100; sc.display.shading.color_type='TEXTURE'; sc.render.image_settings.file_format='JPEG'
cc=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',cc); sc.collection.objects.link(C); sc.camera=C; cc.type='ORTHO'; cc.ortho_scale=.5; cc.clip_start=.01
for o in bpy.data.objects:
    if o.type=='MESH' and ('Cape' in o.name or 'Skirt' in o.name): o.hide_render=True
for i,t in enumerate(ts):
    sc.frame_set(int(round((t-78)*2))); Z=rx.rotation_quaternion@V((0,0,1)); W=PB['hand_l'].matrix.translation.copy(); E=PB['lowerarm_l'].matrix.translation; e=(W-E).normalized(); H=PB['hand_l'].matrix.to_3x3()@R['hand_l'].matrix_local.to_3x3().inverted(); fd0=(R['hand_l'].tail_local-R['hand_l'].head_local).normalized(); a0=V((0,-1,0)); a0=(a0-fd0*fd0.dot(a0)).normalized(); a=H@a0; fd=H@fd0; n=fd.cross(a).normalized(); p=W+fd*.07
    print('CK',t,'truc nam/can %.0f cang/can %.0f co tay %.0f'%(math.degrees(a.angle(Z)),math.degrees(e.angle(Z)),math.degrees(fd.angle(e))))
    q=p; xs=(V((0,0,1))-Z*Z.z); 
    for j,(d,off,cl) in enumerate(((Z,1.,(.90,1.10)),((n+Z*.0).normalized(),.35,(.01,.6)),((-n).normalized(),.35,(.01,.6)))):
        cc.ortho_scale=.26 if j==0 else .34; cc.clip_start,cc.clip_end=cl; C.location=q+d*off; C.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=DVK+f'/anims/giao/tmp/h7/r/lt_{ten}_{i}_{j}.jpg'; bpy.ops.render.render(write_still=True)
