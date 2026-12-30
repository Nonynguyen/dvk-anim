"""Render di/chay bang Workbench. -- <a-b/buoc | a,b,c> <mau|ben|sau|truoc> <rong> <cao> <thu muc> <action> [blend da mo san]. Khung b KHONG tinh"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, math, numpy as np
from mathutils import Matrix as Mx, Vector as V
A = sys.argv[sys.argv.index('--') + 1:]; R = DVK+"/"; TX = DVK+"/models/nhan-vat/textures/"
sc = bpy.context.scene; sk = bpy.data.objects['SK_NuHiepSi']; rx = next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); toc = bpy.data.objects['Toc_xem'];
def mt(n, img=None, col=(.5, .5, .5)):
    m = bpy.data.materials.new(n); m.use_nodes = True; m.diffuse_color = (*col, 1)
    if img: t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); t.image.scale(1024, 1024); m.node_tree.nodes.active = t
    return m
D = dict(ArmorUpper='Knight/T_ArmorUpper', ArmorLower='Knight/T_ArmorLower', Cloth='Knight/T_Cloth', PK='Knight/T_PK', Head='Skin/T_Head', Body='Skin/T_Body', Eye='Skin/T_Eye')
for i, m in enumerate(sk.data.materials): sk.data.materials[i] = mt('x' + m.name, TX + D[m.name] + '_BC.png')
rx.data.materials.clear(); rx.data.materials.append(mt('xg', R + 'models/giao/textures/T_Giao_BC.png')); toc.data.materials.clear(); toc.data.materials.append(mt('xt', None, (.62, .57, .50)))
import bmesh
def luoi(n, v, f, m): e = bpy.data.meshes.new(n); e.from_pydata(v, [], f); e.materials.append(m); o = bpy.data.objects.new(n, e); sc.collection.objects.link(o); return o
a, b = mt('s1', None, (.17, .18, .21)), mt('s2', None, (.21, .22, .255)); vs, fs, mi = [], [], []
for x in range(-8, 8):
    for y in range(-12, 12): k = len(vs); vs += [(x, y, 0), (x + 1, y, 0), (x + 1, y + 1, 0), (x, y + 1, 0)]; fs.append((k, k + 1, k + 2, k + 3)); mi.append((x + y) % 2)
s = luoi('san', vs, fs, a); s.data.materials.append(b); s.data.polygons.foreach_set('material_index', mi)
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'TEXTURE'; sh.show_shadows = True; sh.shadow_intensity = .35; sh.show_cavity = True; sh.cavity_type = 'BOTH'; sh.show_specular_highlight = True; sc.display.light_direction = (.35, .5, .8); sc.display.render_aa = '8'
w = bpy.data.worlds.new('w'); sc.world = w; w.color = (.045, .05, .062); sh.background_type = 'WORLD'; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = .55
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 50; sc.render.resolution_x, sc.render.resolution_y = int(A[2]), int(A[3]); sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 90
fr = [int(x) for x in A[0].split(',')] if '-' not in A[0] else list(range(*[int(x) for x in A[0].split('/')[0].split('-')], int(A[0].split('/')[1])))
import json; act = bpy.data.actions[A[5]]; sk_a = bpy.data.objects['Armature']; sk_a.animation_data.action = act; ga = bpy.data.actions['Giao_' + A[5]]; rx.animation_data.action = ga
for o_, a_ in ((sk_a, act), (rx, ga)):
    if getattr(o_.animation_data, 'action_slot', 1) is None: o_.animation_data.action_slot = a_.slots[0]
if __import__('os').environ.get('ANVAY'):
    import bmesh; vg={v.index:v.name for v in sk.vertex_groups}; bm=bmesh.new(); bm.from_mesh(sk.data); dl=bm.verts.layers.deform.active; bad=[v for v in bm.verts if v[dl] and vg[max(v[dl].items(),key=lambda x:x[1])[0]].startswith(('skirt','cape'))]; bmesh.ops.delete(bm,geom=bad,context='VERTS'); bm.to_mesh(sk.data); bm.free()

import os
act; e1=int(act.frame_range[1]); PB=sk_a.pose.bones; RB=sk_a.data.bones; XA=float(os.environ.get('XA',2.6)); cam.data.lens=50; CH=[];FW=[]
for f in range(e1+1):
    sc.frame_set(f); m=PB['chest'].matrix; CH.append([*(PB['neck'].head*.6+PB['chest'].head*.4)]); FW.append([*(m.to_3x3()@RB['chest'].matrix_local.to_3x3().inverted()@V((0,-1,0)))])
sm=lambda y,n:np.stack([np.convolve(np.pad(y[:,k],n,'edge'),np.ones(2*n+1)/(2*n+1),'valid') for k in range(3)],1)
CH=sm(np.array(CH),2); FW=sm(np.array(FW),3)
def goc(v):
    c_=np.load(R+'anims/giao/tmp/slash/cam.npz')['par']; y,p=math.radians((0,c_[0],c_[1])[v]),math.radians((c_[2],c_[4],c_[5])[v]); r=np.array([math.cos(y),math.sin(y),0]); u=np.array([-math.sin(p)*math.sin(y),math.sin(p)*math.cos(y),math.cos(p)]); ph=math.radians(53.5); W=np.array([[0,1,0],[-1,0,0],[0,0,1.]])@np.array([[math.cos(ph),-math.sin(ph),0],[math.sin(ph),math.cos(ph),0],[0,0,1]]); M=np.stack([W@r,W@u,W@np.cross(r,u)],1); return Mx(M.tolist())
OUT=os.environ.get('OUT','anims/giao/tmp/h7/kiem2/r')
for f in fr:
    f=min(f,e1); sc.frame_set(f); tg=V(CH[f])
    for vw in A[1].split(','):
        if vw in('hrz','hrx','hlz','hlx'):
            q=vw[1]; hb=PB['hand_'+q].matrix; tg=hb.translation.copy(); ax=PB['lowerarm_'+q].matrix.to_3x3().col[2 if vw[2]=='z' else 0]; ax=ax*(1 if vw[2]=='z' or q=='r' else -1); up=PB['lowerarm_'+q].matrix.to_3x3().col[1]; X=up.cross(ax).normalized(); cam.matrix_world=Mx.Translation(tg+ax*.8)@Mx((X,up,ax)).transposed().to_4x4()
        elif vw in 'ABC': M=goc('ABC'.index(vw)); cam.matrix_world=Mx.Translation(tg+M.col[2]*XA)@M.to_4x4()
        else:
            w=FW[f]; y=math.atan2(w[1],w[0])+math.radians({'F':0,'L':60,'R':-60,'K':180,'M':130,'N':-130}[vw]); el=math.radians(20); e=tg+V((math.cos(y)*math.cos(el),math.sin(y)*math.cos(el),math.sin(el)))*XA; cam.matrix_world=Mx.Translation(e)@(tg-e).to_track_quat('-Z','Y').to_matrix().to_4x4()
        sc.render.filepath=f"{R}{OUT}/{A[4]}/{vw}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
