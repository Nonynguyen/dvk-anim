"""Legs close-up. blender -b --factory-startup FILE -P ren.py -- frames prefix ; writes sheet jpgs"""
import bpy, sys, os, math, numpy as np
from mathutils import Matrix as Mx, Vector as V
A=sys.argv[sys.argv.index('--')+1:];HERE=os.path.dirname(os.path.abspath(__file__));sc=bpy.context.scene;arm=bpy.data.objects['Armature'];sk=bpy.data.objects['SK_NuHiepSi']
for o in bpy.data.objects:
    if o not in (arm,sk): o.hide_render=o.hide_viewport=True
nm=[g.name for g in sk.vertex_groups];dm=[]
for v in sk.data.vertices:
    g=max(v.groups,key=lambda g:g.weight,default=None);dm.append(nm[g.group] if g else '')
mats=[m.name for m in sk.data.materials];sk.data.materials.clear()
def mt(n,c): m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);sk.data.materials.append(m)
[mt(*x) for x in (('L',(.85,.25,.2)),('Lk',(1,.65,.25)),('R',(.15,.35,.85)),('Rk',(.3,.8,.95)),('T',(.6,.6,.6)))]
import bmesh
idx=[];kill=[]
for p in sk.data.polygons:
    n=dm[p.vertices[0]];m=mats[p.material_index];s=n[-1:]
    leg=n.startswith(('thigh','calf','foot','ball'))
    if m in('Cloth','PK') or n.startswith(('skirt','cape','chain','star')): kill.append(p.index)
    idx.append({'l':0,'r':2}[s]+(1 if n.startswith(('foot','ball')) else 0) if leg else 4)
sk.data.polygons.foreach_set('material_index',idx)
bm=bmesh.new();bm.from_mesh(sk.data);bm.faces.ensure_lookup_table();bmesh.ops.delete(bm,geom=[bm.faces[i] for i in kill],context='FACES');bm.to_mesh(sk.data);bm.free()
pl=bpy.data.meshes.new('p');pl.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]);po=bpy.data.objects.new('p',pl);sc.collection.objects.link(po);pm=bpy.data.materials.new('g');pm.diffuse_color=(.22,.23,.25,1);pl.materials.append(pm)
sc.render.engine='BLENDER_WORKBENCH';sh=sc.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_shadows=False;sh.show_cavity=True;sc.display.render_aa='5'
w=bpy.data.worlds.new('w');sc.world=w;w.color=(.05,.05,.06);sh.background_type='WORLD';sc.view_settings.view_transform='Standard'
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=1.55
sc.render.resolution_x,sc.render.resolution_y=320,360;sc.render.image_settings.file_format='JPEG';os.makedirs(HERE+'/r3',exist_ok=True)
a,b,st=[int(x) for x in A[0].split('-')]
for f in range(a,b+1,st):
    sc.frame_set(f);pb=arm.pose.bones;fw=(pb['pelvis'].matrix.to_3x3()@arm.data.bones['pelvis'].matrix_local.to_3x3().inverted())@V((0,-1,0));fw.z=0;fw.normalize()
    c=pb['pelvis'].matrix.translation.copy();c.z=max(c.z-.42,.62)
    for n,g in (('0truoc',0),('1phai',-90),('2sau',180),('3trai',90),('4video',None)):
        d=Mx.Rotation(math.radians(g),3,'Z')@fw if g is not None else V((0,-1,0));e=c+d*4+V((0,0,.25));cam.matrix_world=Mx.Translation(e)@(c-e).to_track_quat('-Z','Y').to_matrix().to_4x4()
        sc.render.filepath=f'{HERE}/r3/{f:04d}_{n}.jpg';bpy.ops.render.render(write_still=True)
