# anvai.py -- ten : dinh vai nam TRONG luoi than that (tung phan), do sau; + do muot. Dung BVH luoi than
import bpy,sys,numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
ten=sys.argv[-1]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; m=bpy.data.objects['SK_NuHiepSi']; me=m.data; G={g.index:g.name for g in m.vertex_groups}
nm=[G[max(v.groups,key=lambda q:q.weight).group] for v in me.vertices]; K=lambda n:'vay' if n.startswith('skirt') else 'khan' if n.startswith('cape') else 'chan' if n.startswith(('thigh','calf','foot','ball')) else 'tay' if n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb')) else 'than' if n.startswith(('pelvis','spine','chest','neck','clavicle','head')) else '-'
kv=np.array([K(n) for n in nm]); mt=[x.name for x in me.materials]; TRI=[]; TK=[]
me.calc_loop_triangles()
for t in me.loop_triangles:
    a=kv[list(t.vertices)]
    if a[0]==a[1]==a[2] and a[0] in('chan','tay','than') : TRI.append(tuple(t.vertices)); TK.append(a[0])
TK=np.array(TK); mv={v for t in me.loop_triangles if mt[t.material_index]=='Cloth' for v in t.vertices}; I={k:np.array([i for i in np.where(kv==k)[0] if i in mv]) for k in('vay','khan')}; I={k:v[::max(1,len(v)//900)] for k,v in I.items()}
P0=np.array([v.co for v in me.vertices]); b0=BVHTree.FromPolygons(P0.tolist(),TRI)
HU=[V(d).normalized() for d in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]+[(x,y,z) for x in(1,-1) for y in(1,-1) for z in(1,-1)]]
def trong(b,q):
    q=V(q.tolist()); c,no,ix,d=b.find_nearest(q,.13)
    if c is None: return None
    s=0
    for k,h in enumerate(HU):
        p,n,_,_=b.ray_cast(q,h,.6); s+=p is not None and n.dot(h)>0
        if s+13-k<10: return None
    return ix,d
I={k:np.array([i for i in v if not trong(b0,P0[i])]) for k,v in I.items()}; print('CK so dinh do',{k:len(v) for k,v in I.items()})
for n in('Chuoi','Ve1','Ve2','Ve3','Vao4'):
    A=bpy.data.actions[n]; arm.animation_data_create(); arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]; H=[]; L=[]
    for f in range(0,int(A.frame_range[1])+1):
        sc.frame_set(f); e=m.evaluated_get(bpy.context.evaluated_depsgraph_get()); a=np.empty(len(me.vertices)*3,np.float32); e.data.vertices.foreach_get('co',a); P=a.reshape(-1,3); t=78+f/2 if n=='Chuoi' else f; L.append(P[np.concatenate([I['vay'],I['khan']])])
        if f%2: continue
        b=BVHTree.FromPolygons(P.tolist(),TRI)
        for k,ii in I.items():
            r={'chan':[], 'tay':[], 'than':[]}
            for q in P[ii]:
                z=trong(b,q)
                if z: r[TK[z[0]]].append(z[1])
            for z,x in r.items(): H.append((k,z,t,100*sum(y>.008 for y in x)/len(ii),100*max(x,default=0)))
    L=np.array(L); g=np.linalg.norm(L[2:]-2*L[1:-1]+L[:-2],axis=2)*100; j=np.linalg.norm(L[3:]-3*L[2:-1]+3*L[1:-2]-L[:-3],axis=2)*100
    for k in I:
        for z in('chan','tay','than'): q=[h for h in H if h[0]==k and h[1]==z]; s=sorted(q,key=lambda h:-h[3])[:4]; print('CK',ten,n,k,'an vao',z,'tb %.1f%% nang'%np.mean([h[3] for h in q]),[(h[2],round(h[3],1),'sau %.1f'%h[4]) for h in s])
    o=np.percentile(g,95,axis=1); w=np.argsort(-o)[:5]; print('CK',ten,n,'giat gia toc p95 tb %.1f'%o.mean(),'| rung (dao ham 3) tb %.1f'%np.percentile(j,95,axis=1).mean(),[(78+(i+1)/2 if n=='Chuoi' else int(i+1),round(float(o[i]),1)) for i in w])
