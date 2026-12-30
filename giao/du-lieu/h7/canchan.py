# canchan.py -- ten t1,t2,.. [action] : anh can hai ban chan, 2 goc
import bpy,sys,math
from mathutils import Vector as V
a=sys.argv[sys.argv.index('--')+1:]; ten=a[0]; TS=[float(x) for x in a[1].split(',')]; act=a[2] if len(a)>2 else 'Chuoi'; t0=78 if act=='Chuoi' else 0
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; PB=arm.pose.bones; A=bpy.data.actions[act]; arm.animation_data_create(); arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]
for o in bpy.data.objects:
    if o.type=='MESH' and any(k in o.name.lower() for k in('skirt','cape','cloak','vay','choang','giao')): o.hide_render=True
m_=bpy.data.objects['SK_NuHiepSi']; gx={g.index for g in m_.vertex_groups if any(k in g.name for k in('skirt','cape','chain'))}
g_=m_.vertex_groups.new(name='an_vay'); g_.add([v.index for v in m_.data.vertices if sum(q.weight for q in v.groups if q.group in gx)>.3],1,'REPLACE'); k_=m_.modifiers.new('an','MASK'); k_.vertex_group='an_vay'; k_.invert_vertex_group=True
print('CK mesh',[o.name for o in bpy.data.objects if o.type=='MESH' and not o.hide_render])
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; c.data.type='ORTHO'; c.data.ortho_scale=1.35
bpy.ops.mesh.primitive_plane_add(size=60); sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.color_type='MATERIAL'; sc.render.resolution_x=sc.render.resolution_y=300; sc.render.resolution_percentage=100; sc.render.image_settings.file_format='JPEG'
W=lambda b:arm.matrix_world@PB[b].matrix.translation
for t in TS:
    sc.frame_set(int(round((t-t0)*2))); p=(W('foot_l')+W('foot_r')+W('calf_l')+W('calf_r'))/4; F=arm.matrix_world.to_3x3()@PB['pelvis'].matrix.to_3x3()@arm.data.bones['pelvis'].matrix_local.to_3x3().inverted()@V((0,-1,0)); y=math.atan2(F.x,-F.y)
    for i,(g,h) in enumerate(((30,.35),(-60,.35))):
        q=y+math.radians(g); d=V((math.sin(q),-math.cos(q),h)).normalized(); c.location=p+d*6; c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'//r/cc_{ten}_{t:g}_{i}.jpg'; bpy.ops.render.render(write_still=True)
