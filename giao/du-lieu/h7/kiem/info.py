import bpy
from collections import Counter
a=bpy.data.objects['Armature'];m=bpy.data.objects['SK_NuHiepSi']
print('ACT',[(x.name,tuple(x.frame_range)) for x in bpy.data.actions])
print('OBJ',[(o.name,o.type,len(o.data.vertices) if o.type=='MESH' else '',o.hide_render) for o in bpy.data.objects])
print('SC',a.matrix_world, m.matrix_world, bpy.context.scene.unit_settings.scale_length)
print('MOD',[(x.name,x.type) for x in m.modifiers],m.data.shape_keys)
c=Counter();n=[g.name for g in m.vertex_groups]
for v in m.data.vertices:
  if v.groups:c[n[max(v.groups,key=lambda g:g.weight).group]]+=1
print('DOM',sorted(c.items()))
print('MATS',[x.name for x in m.data.materials],Counter(p.material_index for p in m.data.polygons))
print('BONES',[(b.name,b.parent.name if b.parent else None,tuple(round(x,3) for x in b.head_local)) for b in a.data.bones])
