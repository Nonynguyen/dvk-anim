import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,math,sys
import numpy as np
from mathutils import Vector as V
ten=sys.argv[-1]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); me=bpy.data.objects['SK_NuHiepSi']; PB=arm.pose.bones;R=arm.data.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')):
    o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
gn={g.index:g.name for g in me.vertex_groups}
def keep(v):
    n=gn[max(v.groups,key=lambda g:g.weight).group] if v.groups else ''
    return n.endswith('_l') and n.startswith(('hand','thumb','index','middle','ring','pinky','lowerarm'))
kv=[keep(v) for v in me.data.vertices]; idx=[i for i,k in enumerate(kv) if k]; mp={j:i for i,j in enumerate(idx)}
F=[[mp[i] for i in p.vertices] for p in me.data.polygons if all(kv[i] for i in p.vertices)]; idx=np.array(idx)
hm=bpy.data.meshes.new('h'); hm.from_pydata([(0,0,0)]*len(idx),[],F); h=bpy.data.objects.new('h',hm); sc.collection.objects.link(h); h.color=(.75,.72,.68,1); rx.color=(.95,.35,.05,1)
sc.render.engine='BLENDER_WORKBENCH'; S=sc.display.shading; S.light='STUDIO'; S.color_type='OBJECT'; S.show_cavity=True; S.show_object_outline=True; sc.render.resolution_x=sc.render.resolution_y=280; sc.render.resolution_percentage=100; sc.render.image_settings.file_format='JPEG'; sc.view_settings.view_transform='Standard'
cc=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',cc); sc.collection.objects.link(C); sc.camera=C; cc.type='ORTHO'
def sh(nm,p,d,up,s,c0=.01,c1=5):
    d=d.normalized(); x=up.cross(d).normalized(); y=d.cross(x); 
    from mathutils import Matrix
    C.matrix_world=Matrix(((x.x,y.x,d.x,p.x+d.x),(x.y,y.y,d.y,p.y+d.y),(x.z,y.z,d.z,p.z+d.z),(0,0,0,1))); cc.ortho_scale=s; cc.clip_start=1-c1; cc.clip_end=1+c1+3 if 0 else 1+.35; 
    if cc.clip_start<.001: cc.clip_start=.001
    sc.render.filepath=DVK+f'/anims/giao/tmp/soi_tay/r/{nm}.jpg'; bpy.ops.render.render(write_still=True)
for t in(164,165,166,167,168,168.5,169,169.5,170,172,176,180,181,181.5,182,183):
    sc.frame_set(int(round((t-78)*2))); dg=bpy.context.evaluated_depsgraph_get(); ev=me.evaluated_get(dg); m=ev.to_mesh(); co=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',co); co=co.reshape(-1,3)[idx]; M=np.array(ev.matrix_world); co=co@M[:3,:3].T+M[:3,3]; hm.vertices.foreach_set('co',co.ravel()); hm.update(); ev.to_mesh_clear()
    for o in bpy.data.objects:
        if o.type=='MESH': o.hide_render=o not in(h,rx)
    H=PB['hand_l'].matrix.to_3x3()@R['hand_l'].matrix_local.to_3x3().inverted(); fd0=(R['hand_l'].tail_local-R['hand_l'].head_local).normalized(); a0=V((0,-1,0)); a0=(a0-fd0*fd0.dot(a0)).normalized(); a=H@a0; fd=H@fd0; n=fd.cross(a).normalized()
    p=arm.matrix_world@((PB['middle_01_l'].head+PB['ring_02_l'].head)/2); Z=(rx.matrix_world.to_3x3()@V((0,0,1))).normalized(); O=rx.matrix_world.translation; q=O+Z*(p-O).dot(Z)
    # diem giua ban tay chieu len can
    sh(f'{ten}_{t}_0',p,n,fd,.26); sh(f'{ten}_{t}_1',p,-n,fd,.26); sh(f'{ten}_{t}_2',p,a,fd,.26); 
    if (p-q).length>.12: q=p
    zi=(arm.matrix_world@PB['index_02_l'].head-O).dot(Z); zr=(arm.matrix_world@PB['ring_02_l'].head-O).dot(Z)
    up=-n
    sh(f'{ten}_{t}_3',q,Z,fd,.2,c1=.1); sh(f'{ten}_{t}_4',q+Z*(zi-(q-O).dot(Z)),Z,fd,.2,c1=.0); sh(f'{ten}_{t}_5',q+Z*(zr-(q-O).dot(Z)),Z,fd,.2,c1=.0); sh(f'{ten}_{t}_6',q,-Z,fd,.2,c1=.08)
print('XONG')
