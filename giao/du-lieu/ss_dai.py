import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
R=DVK+"/"; s=open(R+'models/giao/script/giao_08_render.py',encoding='utf-8').read(); import sys; sys.argv=['x','--','tex','khong','dai']
exec(s)
moi=[o for o in obs]; old=set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=R+"models/giao/fbx/cu_247/SM_GiaoVong.fbx"); cu=[o for o in set(bpy.data.objects)-old if o.type=='MESH']
for o in cu: o.data.materials.clear(); o.data.materials.append(m)
for o in moi: o.matrix_world=Matrix.Translation((.30,0,0))@o.matrix_world
for o in cu: o.matrix_world=Matrix.Translation((-.05,0,-.381))@o.matrix_world
g=bpy.data.materials.new('n'); g.use_nodes=True; next(n for n in g.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Base Color'].default_value=(.25,.27,.32,1)
def kh(f,**k): f(**k); q=bpy.context.object; q.data.materials.append(g); return q
f0=-1.4675-.381; bx=-.62
for z,r,h in ((.45,.13,.9),(1.2,.2,.62)): q=kh(bpy.ops.mesh.primitive_cylinder_add,radius=r,depth=h,location=(bx,0,f0+z)); q.scale=(1,.6,1)
kh(bpy.ops.mesh.primitive_uv_sphere_add,radius=.135,location=(bx,0,f0+1.97-.135)); kh(bpy.ops.mesh.primitive_cylinder_add,radius=.06,depth=.3,location=(bx,0,f0+1.6))
shot('duo',(-.15,-5,-.42),(-.15,0,-.42),(1000,2000),3.0); z=(-.24-1.5)/2; shot('than',(.30,-3,-.86),(.30,0,-.86),(260,1500),1.5)
