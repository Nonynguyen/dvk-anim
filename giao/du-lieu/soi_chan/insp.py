import bpy
a=bpy.data.objects['Armature'];sk=bpy.data.objects['SK_NuHiepSi']
print([ (o.name,o.type) for o in bpy.data.objects]); print(a.matrix_world, sk.matrix_world,[ (m.type,m.name) for m in sk.modifiers])
print(len(sk.data.vertices),[m.name for m in sk.data.materials],bpy.context.scene.render.fps)
for b in a.data.bones:
    if not any(x in b.name for x in ('index','middle','ring','pinky','thumb')): print(b.name,b.parent and b.parent.name,[round(v,3) for v in b.head_local],[round(v,3) for v in b.tail_local])
