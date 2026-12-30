import bpy
for o in bpy.data.objects:
    print("OBJ",o.name,o.type,o.parent and o.parent.name,o.parent_type,o.hide_render,[m.type for m in o.modifiers],len(o.data.vertices) if o.type=='MESH' else '',[c.type for c in o.constraints], tuple(round(x,3) for x in o.dimensions))
a=bpy.data.objects['Armature']
for b in a.data.bones: print("B",b.name,b.parent and b.parent.name,[round(x,3) for x in b.head_local],round(b.length,3))
for A in bpy.data.actions: print("ACT",A.name,A.frame_range[:],[s.name_display for s in A.slots])
print(bpy.context.scene.render.fps)
