import bpy,math,numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
sc=bpy.context.scene;arm=bpy.data.objects['Armature'];rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong'));sk=bpy.data.objects['SK_NuHiepSi']
vg={v.index:v.name for v in sk.vertex_groups}
dom=[]
for v in sk.data.vertices:
    dom.append(vg[max(v.groups,key=lambda g:g.weight).group] if v.groups else '')
def grp(n):
    if n.startswith(('skirt','cape','chain','star','hair','Sword','pauldron')):return None
    s=n[-1]
    if n.startswith('lowerarm') and 'half' not in n:return 'fa'+s
    if n.startswith(('hand','thumb','index','middle','ring','pinky')):return 'hd'+s
    if n.startswith('upperarm') or n.startswith('lowerarm_half'):return 'ua'+s
    if n.startswith('thigh') or n.startswith('calf_half'):return 'th'+s
    if n.startswith('calf'):return 'cf'+s
    if n.startswith(('foot','ball')):return 'ft'+s
    if n.startswith(('pelvis','spine','chest')):return 'body'
    if n.startswith(('neck','head')):return 'head'
G=[grp(d) for d in dom]
P={}
for p in sk.data.polygons:
    g={G[i] for i in p.vertices}
    if len(g)==1 and None not in g:P.setdefault(g.pop(),[]).append(tuple(p.vertices))
sole={s:[i for i,g in enumerate(G) if g=='ft'+s] for s in 'lr'}
RP=[tuple(p.vertices) for p in rx.data.polygons];RV=[v.co.copy() for v in rx.data.vertices]
pairs=[('fal','body'),('far','body'),('hdl','body'),('hdr','body'),('hdl','head'),('hdr','head'),('fal','head'),('far','head'),('fal','far'),('hdl','fa'+'r'),('hdr','fal'),('fal','thl'),('fal','thr'),('far','thl'),('far','thr'),('hdl','thl'),('hdr','thr'),('hdl','thr'),('hdr','thl'),('cfl','cfr'),('ftl','ftr'),('cfl','ftr'),('ftl','cfr'),('cfl','thr'),('thl','cfr'),('ftl','thr'),('ftr','thl')]
def ang(a,b):return math.degrees(a.angle(b))
for name in ['Chuoi','Ve1','Ve2','Ve3','Vao4']:
    for o,n in((arm,name),(rx,'Giao_'+name)):
        A=bpy.data.actions[n];o.animation_data.action=A;o.animation_data.action_slot=A.slots[0]
    e=int(A.frame_range[1]);prev=None
    for f in range(e+1):
        sc.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();ev=sk.evaluated_get(dg);me=ev.to_mesh();M=ev.matrix_world;n=len(me.vertices);co=np.empty(n*3,np.float32);me.vertices.foreach_get('co',co);co=(co.reshape(-1,3)@np.array(M.to_3x3()).T+np.array(M.translation));ev.to_mesh_clear()
        assert n==len(G)
        L=[tuple(x) for x in co.tolist()];T={g:BVHTree.FromPolygons(L,p) for g,p in P.items()}
        rm=rx.evaluated_get(dg).matrix_world;S=BVHTree.FromPolygons([rm@v for v in RV],RP)
        hit=[f'{a}x{b}:{len(o)}' for a,b in pairs if a in T and b in T for o in [T[a].overlap(T[b])] if len(o)>8]
        hit+=[f'SPEARx{g}:{len(o)}' for g in T if g[:2]!='hd' for o in [S.overlap(T[g])] if len(o)>4]
        B=arm.pose.bones;Z=(rm.to_3x3()@V((0,0,1))).normalized();O=rm.translation;R=[]
        for s in 'rl':
            h=B['hand_'+s];l=B['lowerarm_'+s];u=B['upperarm_'+s]
            q=h.matrix_basis.to_quaternion();sw=ang(h.y_axis,l.y_axis);tw=(math.degrees(2*math.atan2(q.y,q.w))+180)%360-180
            k=(h.matrix@V((0,.07,0)));d=k-O;t=d.dot(Z);R.append(f'{s} wr{sw:.0f} x{math.degrees(q.to_euler().x):.0f} z{math.degrees(q.to_euler().z):.0f} tw{tw:.0f} el{180-ang(u.y_axis,l.y_axis):.0f} d{(d-Z*t).length*100:.0f} at{t*100:.0f}')
        F=[]
        cur={}
        for s in 'lr':
            c=co[sole[s]];mz=c[:,2].min()*100;cur[s]=c;sl=0
            if prev is not None:
                m=(c[:,2]<.02)&(prev[s][:,2]<.02)
                sl=np.linalg.norm((c-prev[s])[m][:,:2],axis=1).mean()*100 if m.any() else -1
            F.append(f'{s} z{mz:.1f} sl{sl:.1f}')
        prev=cur;tip=[(rm@V((0,0,z))).z*100 for z in(1.0016,-1.8485)]
        print('M',name,f,(78+f/2 if name=='Chuoi' else ''),'|',' '.join(R),'|',' '.join(F),f'low{co[:,2].min()*100:.1f} pel{[round(x*100) for x in B["pelvis"].head]} | tips',[round(x) for x in tip],'|',' '.join(hit),flush=True)
