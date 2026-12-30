# thap.py -- ten : anh toan than 3 goc luc giu the + diem thap nhat tung phan, chan
import bpy,sys,math
from mathutils import Vector as V
ten=sys.argv[-1]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
W=lambda b:arm.matrix_world@PB[b].matrix.translation
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; c.data.lens=50
bpy.ops.mesh.primitive_plane_add(size=30); sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=520; sc.render.resolution_y=360; sc.render.resolution_percentage=100; sc.display.shading.color_type='OBJECT'; sc.render.image_settings.file_format='JPEG'
for f in(180,182,184,188,196,206,208,212):
    sc.frame_set(f); K=lambda s:math.degrees((W('thigh_'+s)-W('calf_'+s)).angle(W('foot_'+s)-W('calf_'+s)))
    print('CK %s t%.0f hong %.2f goi l %.2f r %.2f | gap goi l %.0f r %.0f | co chan l %.2f r %.2f | tay l %.2f r %.2f'%(ten,78+f/2,W('pelvis').z,W('calf_l').z,W('calf_r').z,K('l'),K('r'),W('foot_l').z,W('foot_r').z,W('hand_l').z,W('hand_r').z))
sc.frame_set(196); p=W('pelvis'); p=V((p.x,p.y,.55))
for i,a in enumerate((25,115,200,295)):
    d=V((math.sin(math.radians(a)),-math.cos(math.radians(a)),.18)); c.location=p+d*4.2; c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'//r/tp_{ten}_{i}.jpg'; bpy.ops.render.render(write_still=True)
