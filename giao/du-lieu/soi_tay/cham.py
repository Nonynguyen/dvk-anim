import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from collections import Counter
ten=sys.argv[-1]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); me=bpy.data.objects['SK_NuHiepSi']; PB=arm.pose.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')):
    o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
gn={g.index:g.name for g in me.vertex_groups}; dom=[gn[max(v.groups,key=lambda g:g.weight).group] if v.groups else '' for v in me.data.vertices]
def cl(n):
    if n.startswith(('thumb','index','middle','ring','pinky','hand','lowerarm_l','lowerarm_r','lowerarm_twist')): return 'A'+n[-1]
    if n.startswith(('skirt','cape')): return 'S'
    if n.startswith(('chain','star','hair','upperarm','lowerarm','clav','pauld')): return 'x'
    return 'T'
P={}
for p in me.data.polygons: P.setdefault(cl(dom[p.vertices[0]]),[]).append(tuple(p.vertices))
gp=[tuple(p.vertices) for p in rx.data.polygons]
for f in range(168,218):
    sc.frame_set(f); ev=me.evaluated_get(bpy.context.evaluated_depsgraph_get()); m=ev.to_mesh(); co=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',co); co=co.reshape(-1,3); M=np.array(ev.matrix_world); co=co@M[:3,:3].T+M[:3,3]; ev.to_mesh_clear(); vt=[V(x) for x in co]
    B={k:BVHTree.FromPolygons(vt,p) for k,p in P.items()}; gz=[v.co.z for v in rx.data.vertices]; G=BVHTree.FromPolygons([rx.matrix_world@v.co for v in rx.data.vertices],gp); s=''
    for k in 'TS':
        ov=G.overlap(B[k]); 
        if ov: s+=f' GIAO-{k}:{len(ov)} z{min(gz[gp[i][0]] for i,_ in ov):.2f}..{max(gz[gp[i][0]] for i,_ in ov):.2f} {Counter(dom[P[k][j][0]] for _,j in ov).most_common(2)}'
        for a in('Al','Ar'):
            ov=B[a].overlap(B[k])
            if ov: s+=f' {a}-{k}:{len(ov)} {Counter(dom[P[a][i][0]] for i,_ in ov).most_common(1)}{Counter(dom[P[k][j][0]] for _,j in ov).most_common(1)}'
    ov=G.overlap(B['Al']); 
    print('CK',78+f/2,s,'| giao-tay trai:',Counter(dom[P['Al'][j][0]] for _,j in ov if 'arm' in dom[P['Al'][j][0]]).most_common(2))
if 1:
    sc.render.engine='BLENDER_WORKBENCH'; S=sc.display.shading; S.color_type='OBJECT'; S.show_cavity=True; rx.color=(1,.35,.05,1); me.color=(.7,.7,.7,1); sc.view_settings.view_transform='Standard'; sc.render.resolution_x=sc.render.resolution_y=400; sc.render.resolution_percentage=100; sc.render.image_settings.file_format='JPEG'
    cc=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',cc); sc.collection.objects.link(C); sc.camera=C; cc.type='ORTHO'; cc.ortho_scale=1.; cc.clip_start=.01
    for t in(169,170,176,182):
        sc.frame_set(int((t-78)*2)); Z=rx.matrix_world.to_3x3()@V((0,0,1)); Z.z=0; Z.normalize(); n=Z.cross(V((0,0,1))); p=PB['lowerarm_l'].matrix.translation
        for i,d in enumerate((Z+V((0,0,.25)),-n+V((0,0,.3)),-Z+V((0,0,.3)),V((0,0,1))+Z*.01)):
            d=d.normalized(); C.location=p+d*4; C.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=DVK+f'/anims/giao/tmp/soi_tay/r/e_{ten}_{t}_{i}.jpg'; bpy.ops.render.render(write_still=True)
print('XONG')
