import bpy, collections
a=bpy.data.objects['Armature']; print('CK scale',a.matrix_world.to_scale()[:], 'fps',bpy.context.scene.render.fps, bpy.context.scene.frame_start,bpy.context.scene.frame_end)
for b in a.data.bones:
    if any(k in b.name.lower() for k in ('skirt','cape','cloth','cloak','hair')): print('CK',b.name,'<-',b.parent and b.parent.name,'dau',[round(x,2) for x in a.matrix_world@b.head_local],'cuoi',[round(x,2) for x in a.matrix_world@b.tail_local],'noi',b.use_connect)
for o in bpy.data.objects:
    if o.type=='MESH': print('CK mesh',o.name,len(o.data.vertices),[m.name for m in o.data.materials if m],[ (m.type) for m in o.modifiers])
sk=max((o for o in bpy.data.objects if o.type=='MESH' and any(m.type=='ARMATURE' for m in o.modifiers)),key=lambda o:len(o.data.vertices)); g=[x.name for x in sk.vertex_groups]
c=collections.Counter()
for p in sk.data.polygons:
    if sk.data.materials[p.material_index].name=='Cloth':
        for i in p.vertices:
            v=sk.data.vertices[i]
            for w in v.groups: c[g[w.group]]+=w.weight
print('CK trong so Cloth',[(k,round(v)) for k,v in c.most_common(30)])
act=a.animation_data.action; fc=[f for l in act.layers for st in l.strips for cb in st.channelbags for f in cb.fcurves]; f=next(f for f in fc if 'skirt' in f.data_path); print('CK khoa',f.data_path,len(f.keyframe_points),[k.co.x for k in f.keyframe_points][:6],f.range()[:])
