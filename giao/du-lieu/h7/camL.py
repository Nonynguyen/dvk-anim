import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,math,sys
from mathutils import Vector as V
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones; R=arm.data.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
r=[]
for t in(167,168,168.5,169,169.5,170,171,175,181,182,183):
    sc.frame_set(int((t-78)*2)); Z=rx.rotation_quaternion@V((0,0,1)); H=PB['hand_l'].matrix.to_3x3()@R['hand_l'].matrix_local.to_3x3().inverted(); fd=(R['hand_l'].tail_local-R['hand_l'].head_local).normalized(); a0=V((0,-1,0)); a0=(a0-fd*fd.dot(a0)).normalized()
    S,E,W=(PB[k+'l'].matrix.translation for k in('upperarm_','lowerarm_','hand_')); K=(PB['chest'].matrix.to_3x3()@R['chest'].matrix_local.to_3x3().inverted()).transposed(); k_=K@(E-S); Lq=(PB['lowerarm_l'].matrix.to_3x3()@(R['lowerarm_l'].matrix_local.to_3x3().inverted()@R['hand_l'].matrix_local.to_3x3())).to_quaternion().inverted()@PB['hand_l'].matrix.to_quaternion(); r.append('%s:goc %.0f cang/can %.0f khuyu %.0f'%(t,math.degrees((H@a0).angle(Z)),math.degrees((W-E).angle(Z)),math.degrees((E-S).angle(W-E)))+' k(%.2f %.2f %.2f) co tay %.0f'%(*k_,math.degrees((H@fd).angle(W-E))))
print('CK',' | '.join(r))

ten=sys.argv[-1]; sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=sc.render.resolution_y=330; sc.render.resolution_percentage=100; sc.display.shading.color_type='TEXTURE'
cc=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',cc); sc.collection.objects.link(C); sc.camera=C; cc.type='ORTHO'; sc.render.image_settings.file_format='JPEG'; cc.clip_start=.01
for m in bpy.data.meshes: pass
def ch(i,p,d,s): cc.ortho_scale=s; C.location=p+d*3; C.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=DVK+f'/anims/giao/tmp/h7/r/th_{ten}_{i}.jpg'; bpy.ops.render.render(write_still=True)
sc.frame_set(188); Z=rx.rotation_quaternion@V((0,0,1)); n=Z.cross(V((0,0,1))).normalized(); W=PB['hand_l'].matrix.translation.copy(); Cc=PB['chest'].matrix.translation.copy(); up=V((0,0,1))
ch(0,Cc-up*.1,(Z+up*.45).normalized(),1.3); ch(1,Cc-up*.1,(Z*.5-n+up*.3).normalized(),1.3); ch(2,Cc-up*.1,(Z*.3+n+up*.25).normalized(),1.3); ch(3,W,(Z*.6-n*.6+up*.5).normalized(),.55); ch(4,W,(Z*.5+n*.8+up*.2).normalized(),.55)
