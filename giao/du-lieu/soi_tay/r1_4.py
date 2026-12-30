import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, math, numpy as np, time
from mathutils import Matrix as Mx, Vector as V
R=DVK+"/anims/giao/tmp/soi_tay/"; o_=np.load(R+'out_4.npz')
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; sk=bpy.data.objects['SK_NuHiepSi']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong'))
bpy.data.objects['Toc_xem'].hide_render=True
vg={g.index:g.name for g in sk.vertex_groups}
def col(n):
    if n.startswith('thumb'): return (1,.05,.05,1)
    if n.startswith('pinky'): return (.1,.9,.2,1)
    if n.startswith(('index','middle','ring')): return (1,.6,.15,1)
    if n.startswith('hand'): return (.9,.8,.65,1)
    if n.startswith('lowerarm'): return (.25,.5,1,1)
    if n.startswith('upperarm'): return (.6,.35,.9,1)
    return (.35,.37,.4,1)
def paint(ob,c):
    a=ob.data.color_attributes.new('soi','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.array(c,dtype=np.float32).ravel()); ob.data.color_attributes.active_color=a
    ob.data.color_attributes.render_color_index=ob.data.color_attributes.find('soi')
paint(sk,[col(vg[max(v.groups,key=lambda g:g.weight).group]) if v.groups else (.3,.3,.3,1) for v in sk.data.vertices])
paint(rx,[(1,1,.0,1) if v.co.z>-.4 else (0,1,1,1) if v.co.z<-1.3 else (.95,.95,.95,1) for v in rx.data.vertices])
e=sc.render; e.engine='BLENDER_WORKBENCH'; sh=sc.display.shading; sh.light='STUDIO'; sh.color_type='VERTEX'; sh.show_cavity=True; sc.display.render_aa='5'; w=bpy.data.worlds.new('w'); sc.world=w; w.color=(.02,.025,.03); sh.background_type='WORLD'; sc.view_settings.view_transform='Standard'
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.lens=40; cam.data.clip_start=.25; e.resolution_x=e.resolution_y=320; e.resolution_percentage=100; e.image_settings.file_format='JPEG'
t0=time.time()
for f in list(range(0,217,8))+list(range(20,33))+list(range(52,63))+list(range(96,132))+list(range(140,171,3))+list(range(172,179))+[126,128,144,212]:
    sc.frame_set(f); ne=arm.pose.bones['spine_02'].matrix.translation
    for s in 'rl':
        pass
        h=arm.pose.bones['middle_01_'+s].matrix.translation*.5+arm.pose.bones['hand_'+s].matrix.translation*.5
        ou=(h-ne); ou.z=0; ou.normalize()
        for k,d in enumerate((V((0,-1,.25)), (ou+V((0,0,.35))))):   # goc video, goc tu ngoai vao
            d=d.normalized(); p=h+d*.8; cam.matrix_world=Mx.Translation(p)@(h-p).to_track_quat('-Z','Y').to_matrix().to_4x4(); e.filepath=R+f"r4/{s}{k}_{f:03d}.jpg"; bpy.ops.render.render(write_still=True)
print('time',time.time()-t0)
