import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,numpy as np
from mathutils import Vector as V
nm,ac,fr=sys.argv[-3:];sc=bpy.context.scene;arm=bpy.data.objects['Armature'];m=bpy.data.objects['SK_NuHiepSi'];me=m.data
def st(n):x=bpy.data.actions[n];arm.animation_data.action=x;arm.animation_data.action_slot=x.slots[0]
st(ac)
d=np.load(DVK+f'/anims/giao/tmp/h7/kiem2/v3/{nm}.npz');dn=d['bones'][d['I'][np.arange(len(d['co'])),d['W'].argmax(1)]]
col=np.tile([.5,.5,.5,1.],(len(dn),1));mv=np.full(len(dn),-1);mv[d['tri'].ravel()]=np.repeat(d['mat'],3)
def C(q,c):col[q]=(*c,1)
s=lambda p:np.char.startswith(dn,p)
C(s('skirt')&(mv==2),(.08,.3,.85));C(s('cape')&(mv==2),(.05,.6,.35));C(s('thigh')|s('calf')|s('foot')|s('ball'),(.95,.35,.1));C(s('upperarm')|s('lowerarm')|s('hand')|s('thumb')|s('index')|s('middle')|s('ring')|s('pinky'),(.95,.75,.05))
at=me.color_attributes.new('kk','FLOAT_COLOR','POINT');at.data.foreach_set('color',col.ravel());me.color_attributes.active_color=at
for o in bpy.data.objects:
    if o.name=='Toc_xem' or o.name.startswith('SM_G'):o.hide_render=True
c=bpy.data.objects.new('cg',bpy.data.cameras.new('cg'));sc.collection.objects.link(c);sc.camera=c;c.data.lens=50
sc.render.engine='BLENDER_WORKBENCH';h=sc.display.shading;h.color_type='VERTEX';h.light='STUDIO';h.show_cavity=True;h.show_backface_culling=False
sc.render.resolution_x=sc.render.resolution_y=420;sc.render.resolution_percentage=100;sc.render.image_settings.file_format='JPEG'
for f in map(int,fr.split(',')):
    sc.frame_set(f);pb=arm.pose.bones['pelvis'];p=pb.head;q=pb.matrix.to_3x3()@arm.data.bones['pelvis'].matrix_local.to_3x3().inverted()
    e0=q@V((0,-1,0));e0.z=0
    if e0.length<.3:e0=V((0,-1,0))
    e0.normalize();r=V((-e0.y,e0.x,0))
    for n,e in(('f',e0),('b',-e0),('l',r),('r',-r)):
        t=V((p.x,p.y,max(.6,p.z-.15)));c.location=t+e*3.3+V((0,0,.5));c.rotation_euler=(t-c.location).to_track_quat('-Z','Y').to_euler()
        sc.render.filepath=DVK+f'/anims/giao/tmp/h7/kiem2/v3/c/{nm}_{ac}_{n}_{f:04d}.jpg';bpy.ops.render.render(write_still=True)
