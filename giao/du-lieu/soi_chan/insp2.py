import bpy,collections
a=bpy.data.objects['Armature']
for b in a.pose.bones:
    if b.constraints: print('CON',b.name,[(c.type,getattr(c,'subtarget',''),round(c.influence,2)) for c in b.constraints])
print('DRV',a.animation_data and [d.data_path for d in a.animation_data.drivers][:40])
sk=bpy.data.objects['SK_NuHiepSi'];c=collections.Counter();mats=collections.defaultdict(collections.Counter)
nm=[g.name for g in sk.vertex_groups]; dom=[]
for v in sk.data.vertices:
    g=max(v.groups,key=lambda g:g.weight,default=None); dom.append(nm[g.group] if g else None); c[dom[-1]]+=1
for p in sk.data.polygons: mats[dom[p.vertices[0]]][sk.data.materials[p.material_index].name]+=1
for k in c:
    if k and any(x in k for x in ('thigh','calf','foot','ball','pelvis')): print(k,c[k],dict(mats[k]))
