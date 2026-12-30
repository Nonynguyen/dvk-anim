import bpy
from collections import defaultdict
arm=bpy.data.objects['Armature']
for o in bpy.data.objects: print('CK',o.name,o.type,o.hide_render,len(o.data.vertices) if o.type=='MESH' else '',[m.type for m in o.modifiers],[m.name for m in o.data.materials] if o.type=='MESH' else '')
B=arm.data.bones; d=defaultdict(list)
for b in B:
    if any(k in b.name for k in('skirt','cape','chain','hair','cloth','ribbon')): d[b.parent.name if b.parent else '-'].append((b.name,tuple(round(x,2) for x in b.head_local),tuple(round(x,2) for x in b.tail_local)))
for k,v in d.items(): print('CK',k,'->',v)
m=bpy.data.objects['SK_NuHiepSi']; me=m.data
import numpy as np
G={g.index:g.name for g in m.vertex_groups}
# manh roi
import bmesh; bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); seen=[-1]*len(bm.verts); c=0; R=[]
for v in bm.verts:
    if seen[v.index]>=0: continue
    st=[v]; seen[v.index]=c; L=[]
    while st:
        q=st.pop(); L.append(q.index)
        for e in q.link_edges:
            w=e.other_vert(q)
            if seen[w.index]<0: seen[w.index]=c; st.append(w)
    P=np.array([me.vertices[i].co for i in L]); W=defaultdict(float)
    for i in L:
        for g in me.vertices[i].groups: W[G[g.group]]+=g.weight
    s=sum(W.values()); R.append((len(L),P.min(0).round(2).tolist(),P.max(0).round(2).tolist(),[(k,round(x/s,2)) for k,x in sorted(W.items(),key=lambda q:-q[1])[:5]],me.materials[bm.verts[L[0]].link_faces[0].material_index].name if bm.verts[L[0]].link_faces else '')); c+=1
print('CK manh',len(R)); [print('CK',r) for r in sorted(R,key=lambda r:-r[0])[:45]]
