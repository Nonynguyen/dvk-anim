import bpy, numpy as np, time
from mathutils.bvhtree import BVHTree
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; sk=bpy.data.objects['SK_NuHiepSi']; vg={g.index:g.name for g in sk.vertex_groups}
bpy.data.objects['Toc_xem'].modifiers[0].show_viewport=False
dom=np.array([vg[max(v.groups,key=lambda g:g.weight).group] if v.groups else '' for v in sk.data.vertices])
body=np.isin(dom,['pelvis','spine_01','spine_02','chest']); print('verts',len(dom)); me=sk.data; me.calc_loop_triangles(); T=np.zeros(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('vertices',T); T=T.reshape(-1,3)
mats=[m.name for m in me.materials]; mi=np.zeros(len(me.polygons),int); me.polygons.foreach_get('material_index',mi)
TB=T[body[T].all(1)]
AR={s:T[np.isin(dom,['lowerarm_'+s,'lowerarm_twist_01_'+s,'lowerarm_half_'+s,'hand_'+s]+[f'{f}_0{k}_{s}' for f in('index','middle','ring','pinky','thumb') for k in(1,2,3)])[T].all(1)] for s in 'rl'}
UPd={s:T[np.isin(dom,['upperarm_twist_01_'+s,'upperarm_'+s])[T].all(1)] for s in 'rl'}
rco=np.array([v.co for v in me.vertices]); FA={}
for s in 'rl':
    b=arm.data.bones['lowerarm_'+s]; h=np.array(b.head_local); t=np.array(arm.data.bones['hand_'+s].head_local); a=(t-h); L=np.linalg.norm(a); a/=L; m=np.isin(dom,['lowerarm_'+s,'lowerarm_twist_01_'+s,'lowerarm_half_'+s]); d=(rco-h)@a/L; FA[s]=[np.where(m&(abs(d-k)<.06))[0] for k in (.3,.45,.6,.75,.9)]
def meas(v,s,H,W):
    a=W-H;L=np.linalg.norm(a);a=a/L;o=[]
    for ix in FA[s]:
        p=v[ix]-H;p=p-np.outer(p@a,a);o.append(np.sqrt((p**2).sum(1).mean()))
    return np.array(o)
base={s:meas(rco,s,np.array(arm.data.bones['lowerarm_'+s].head_local),np.array(arm.data.bones['hand_'+s].head_local)) for s in 'rl'}
t0=time.time()
for f in sorted(set(range(0,217,3))|{54,56,57,58,61,15,16,22,23,24,27,55,59,62,134,140,167,174,175}):
    sc.frame_set(f); ob=sk.evaluated_get(bpy.context.evaluated_depsgraph_get()); m=ob.data; v=np.zeros(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',v); v=v.reshape(-1,3).astype(float); vl=v.tolist(); tb=BVHTree.FromPolygons(vl,TB.tolist()); r=[f]
    for s in 'rl':
        H,W=[np.array(arm.pose.bones[n+s].matrix.translation) for n in('lowerarm_','hand_')]
        r+=[s,'radius%',(meas(v,s,H,W)/base[s]*100).round().astype(int).tolist(),'hits fore/upper',len(tb.overlap(BVHTree.FromPolygons(vl,AR[s].tolist()))),len(tb.overlap(BVHTree.FromPolygons(vl,UPd[s].tolist())))]
    print(*r)
print(time.time()-t0)
