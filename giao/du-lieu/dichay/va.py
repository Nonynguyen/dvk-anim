# do va cham: giao voi than, tay phai voi than, dui/ong cat nhau, chan xuyen san, giat khop. -- <action> <a> <b> <buoc>
import bpy,sys,math,numpy as np
from mathutils.bvhtree import BVHTree as T
from mathutils import Vector as V
A=sys.argv[sys.argv.index('--')+1:]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; sk=bpy.data.objects['SK_NuHiepSi']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong'))
for o,n in((arm,A[0]),(rx,'Giao_'+A[0])):
    a=bpy.data.actions[n]; o.animation_data.action=a
    if getattr(o.animation_data,'action_slot',1) is None:o.animation_data.action_slot=a.slots[0]
vg={g.index:g.name for g in sk.vertex_groups}; dom=[max(((w.weight,vg[w.group]) for w in v.groups),default=(0,''))[1] for v in sk.data.vertices]
def loai(n):
    if n.startswith(('lowerarm','hand')) and n.endswith('_r'): return 'cangP'
    if n.startswith(('pelvis','spine','chest','neck','head')): return 'than'
    if n.startswith('cape') : return 'choang'
    if n.startswith('skirt'): return 'vay'
    if n.startswith(('thigh','calf','foot','ball')): return 'chan'+n[-1]
    if n.startswith(('lowerarm','hand')) and n.endswith('_l'): return 'cangT'
    return ''
lo=[loai(n) for n in dom]; F={}
sk.data.calc_loop_triangles()
for t in sk.data.loop_triangles:
    k=lo[t.vertices[0]]
    if k and all(lo[i]==k for i in t.vertices): F.setdefault(k,[]).append(tuple(t.vertices))
rx.data.calc_loop_triangles(); gt=[tuple(t.vertices) for t in rx.data.loop_triangles]; res={}; san=[]; 
for f in range(int(A[1]),int(A[2]),int(A[3])):
    sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); e=sk.evaluated_get(dg); me=e.data; co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); mw=np.array(e.matrix_world); co=co@mw[:3,:3].T+mw[:3,3]; P=[V(c) for c in co]
    if len(P)!=len(dom): print('CK lech so dinh',len(P),len(dom)); break
    gm=rx.matrix_world; gp=[gm@v.co for v in rx.data.vertices]; B={k:T.FromPolygons(P,t) for k,t in F.items()}; B['giao']=T.FromPolygons(gp,gt)
    for a,b in(('giao','than'),('giao','choang'),('giao','vay'),('giao','chanl'),('giao','chanr'),('cangP','than'),('cangT','than'),('cangT','vay'),('chanl','chanr'),('chanl','vay'),('chanr','vay')):
        n=len(B[a].overlap(B[b])); 
        if n: res.setdefault(a+'x'+b,{})[f]=n
    c=[i for i,k in enumerate(lo) if k in('chanl','chanr')]; san.append((round(co[c,2].min()*100,1),f))
print('CK',A[0],A[1:3],'day thap nhat cm',min(san),'cao nhat (hai chan roi dat)',max(san))
for k,v in res.items(): print('CK  ',k,'khung',len(v),'max',max(v.values()),dict(sorted(v.items(),key=lambda x:-x[1])[:6]))
