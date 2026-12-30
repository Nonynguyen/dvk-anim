import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, os
R=DVK+"/"
with bpy.data.libraries.load(R+"models/giao/blender/Giao_Low.blend") as (a,b): b.scenes=['GIAO']
g=b.scenes[0]; bpy.context.window.scene=g
for s in list(bpy.data.scenes):
    if s!=g: bpy.data.scenes.remove(s)
g.name='GIAO'; g.use_fake_user=False
m=bpy.data.materials['Giao']; m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
o=N('ShaderNodeOutputMaterial'); p=N('ShaderNodeBsdfPrincipled'); L(p.outputs[0],o.inputs[0]); T=R+"models/giao/textures/T_Giao_"
if all(os.path.exists(T+k+".png") for k in ('BC','N','ORM')):
    def tex(k,cs): t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(T+k+".png"); t.image.colorspace_settings.name=cs; return t.outputs[0]
    s=N('ShaderNodeSeparateColor'); L(tex('ORM','Non-Color'),s.inputs[0]); L(tex('BC','sRGB'),p.inputs['Base Color']); L(s.outputs[1],p.inputs['Roughness']); L(s.outputs[2],p.inputs['Metallic'])
    q=N('ShaderNodeSeparateColor'); L(tex('N','Non-Color'),q.inputs[0]); iv=N('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; L(q.outputs[1],iv.inputs[1]); c=N('ShaderNodeCombineColor'); L(q.outputs[0],c.inputs[0]); L(iv.outputs[0],c.inputs[1]); L(q.outputs[2],c.inputs[2]); n=N('ShaderNodeNormalMap'); L(c.outputs[0],n.inputs['Color']); L(n.outputs[0],p.inputs['Normal']); print('co texture')
else: p.inputs['Base Color'].default_value=(.35,.36,.4,1); p.inputs['Roughness'].default_value=.45; print('chua co texture')
vl=g.view_layers[0]
for c in vl.layer_collection.children: c.hide_viewport=(c.name=='GIAO_PARTS')
for x in g.objects:
    if x.name.startswith('LOW_'): continue
    x.hide_set(x.name!='SM_GiaoVong',view_layer=vl)
print([(x.name,x.visible_get(view_layer=vl)) for x in g.objects]); bpy.ops.wm.save_as_mainfile(filepath=R+"models/giao/blender/Giao_Mau.blend")
