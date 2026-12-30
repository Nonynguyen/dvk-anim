import bpy, numpy as np
from mathutils.bvhtree import BVHTree
sk=bpy.data.objects['SK_NuHiepSi']; me=sk.data; M=[m.name for m in me.materials]; g=[x.name for x in sk.vertex_groups]; dom=[g[max(v.groups,key=lambda w:w.weight).group] if v.groups else '' for v in me.vertices]
vai=[p.vertices[:] for p in me.polygons if M[p.material_index]=='Cloth' and dom[p.vertices[0]].startswith(('cape','skirt'))]; ch=[p.vertices[:] for p in me.polygons if M[p.material_index]!='Cloth' and dom[p.vertices[0]].startswith(('thigh','calf','foot'))]; th=[p.vertices[:] for p in me.polygons if M[p.material_index]!='Cloth' and dom[p.vertices[0]] in ('spine_01','spine_02','chest','pelvis')]
o=[];z=[]
for f in range(50,100,3):
    bpy.context.scene.frame_set(f); e=sk.evaluated_get(bpy.context.evaluated_depsgraph_get()); co=[v.co.copy() for v in e.data.vertices]; B=BVHTree.FromPolygons(co,vai); s=set(i for p in vai for i in p)
    o.append((f-50,len({a for a,_ in B.overlap(BVHTree.FromPolygons(co,ch))}),len({a for a,_ in B.overlap(BVHTree.FromPolygons(co,th))}))); z.append(round(min(co[i].z for i in s)*100,1))
print('CK vai cat (khung, chan, than)',o,'tong',sum(x[1] for x in o),sum(x[2] for x in o),'/',len(vai)); print('CK mep vai thap nhat cm',z)
