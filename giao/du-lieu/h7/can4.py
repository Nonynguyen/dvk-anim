# can4.py -- khung,.. ra.jpg : dang don 4 bo vay, 4 goc
import bpy,sys,math,os
from mathutils import Vector as V
a=sys.argv[sys.argv.index('--')+1:]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; gi=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); PB=arm.pose.bones
for o,n in((arm,'Chuoi'),(gi,'Giao_Chuoi')): o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
m_=bpy.data.objects['SK_NuHiepSi']; gx={g.index for g in m_.vertex_groups if any(k in g.name for k in('skirt','cape','chain'))}
if len(a)<3:
    g_=m_.vertex_groups.new(name='an_vay'); g_.add([v.index for v in m_.data.vertices if sum(q.weight for q in v.groups if q.group in gx)>.3],1,'REPLACE'); k_=m_.modifiers.new('an','MASK'); k_.vertex_group='an_vay'; k_.invert_vertex_group=True
bpy.ops.mesh.primitive_plane_add(size=60); c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; c.data.type='ORTHO'; c.data.ortho_scale=1.75; sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.color_type='MATERIAL'; sc.display.shading.show_cavity=True; sc.render.resolution_x=sc.render.resolution_y=420; sc.render.image_settings.file_format='JPEG'
h=V((-.46,-.888,0)).normalized(); l=V((0,0,1)).cross(h)
for t in a[0].split(','):
    sc.frame_set(int((float(t)-78)*2)); p=PB['pelvis'].matrix.translation.copy(); p.z=.55
    for i,(x,y,z) in enumerate(((1,.25,.25),(.3,1,.25),(-.6,.8,.35),(.2,-1,.25))): d=(h*x+l*y+V((0,0,z))).normalized(); c.location=p+d*8; c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'//r/{a[1]}_{t}_{i}.jpg'; bpy.ops.render.render(write_still=True)
