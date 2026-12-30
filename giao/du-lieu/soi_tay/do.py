import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,math,sys,json
import numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
ten=sys.argv[-1]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); me=bpy.data.objects['SK_NuHiepSi']; PB=arm.pose.bones;R=arm.data.bones
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')):
    o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
# shaft profile
gv=np.array([v.co for v in rx.data.vertices]); gr=np.hypot(gv[:,0],gv[:,1])
if ten=='moi':
    for z in np.arange(-1.85,1.0,.1):
        m=(gv[:,2]>=z)&(gv[:,2]<z+.1); print('PROF %.2f n%d r %.4f..%.4f'%(z,m.sum(),gr[m].min() if m.any() else 0,gr[m].max() if m.any() else 0))
gn={g.index:g.name for g in me.vertex_groups}
dom=[]
for v in me.data.vertices:
    dom.append(gn[max(v.groups,key=lambda g:g.weight).group] if v.groups else '')
fin=('thumb','index','middle','ring','pinky','hand')
def cl(n):
    if n.startswith(fin): return 'H'+n[-1]
    if 'arm' in n and 'half' not in n or 'lowerarm' in n: return 'A'+n[-1]
    if n.startswith(('skirt','cape','chain','star')): return 'S'
    if n.startswith('hair'): return 'x'
    return 'T'
c=np.array([cl(n) for n in dom]); dom=np.array(dom)
pol=[tuple(p.vertices) for p in me.data.polygons]; fc=[c[p[0]] for p in pol]
grp={'T':[p for p,k in zip(pol,fc) if k=='T'],'S':[p for p,k in zip(pol,fc) if k=='S'],'Hl':[p for p,k in zip(pol,fc) if k=='Hl'],'Hr':[p for p,k in zip(pol,fc) if k=='Hr']}
polT=grp['T']; 
def hits(b,a,e):
    d=e-a; L=d.length; d.normalize(); o=a.copy(); r=[]; s=0
    while len(r)<30:
        h=b.ray_cast(o,d,L-s)
        if h[0] is None: break
        s+=h[3]+1e-4; r.append((s,h[2])); o=a+d*s
        if s>=L: break
    return r
out=[]
for f in range(160,218):
    sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); ev=me.evaluated_get(dg); m=ev.to_mesh(); co=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',co); co=co.reshape(-1,3); MW=np.array(ev.matrix_world); co=co@MW[:3,:3].T+MW[:3,3]; ev.to_mesh_clear()
    G=rx.matrix_world; Gi=np.array(G.inverted()); L=co@Gi[:3,:3].T+Gi[:3,3]; rr=np.hypot(L[:,0],L[:,1])
    row={'t':78+f/2,'f':f}
    AM=arm.matrix_world; gi=G.inverted()
    for s in 'lr':
        J={}
        for fg in('thumb','index','middle','ring','pinky'):
            for k in('01','02','03'):
                b=PB[f'{fg}_{k}_{s}']; J[fg+k]=[*(gi@(AM@b.head))]
            J[fg+'T']=[*(gi@(AM@b.tail))]
        J['hand']=[*(gi@(AM@PB['hand_'+s].head))]; row['J'+s]=J
        h=c=='H'+s; lz=L[h]; rh=rr[h]; near=rh<.05
        row['zh'+s]=float(np.median(lz[near,2])) if near.any() else None
        row['rmin'+s]=float(rh.min()); row['nin'+s]=int((rh<.011).sum())
        # which bones penetrate
        q=h&(rr<.011); u,ct=np.unique(dom[q],return_counts=True); row['pen'+s]={a:(int(b),round(float(.0+rr[q&(dom==a)].min()),4)) for a,b in zip(u,ct)}
        # ang coverage of mesh within r<.035
        rows=[]
        for z0 in np.arange(-.05,.051,.02):
            zc=row['zh'+s]
            if zc is None: break
            q=h&(rr<.035)&(abs(L[:,2]-zc-z0)<.01); an=np.degrees(np.arctan2(L[q,1],L[q,0])); hs=np.zeros(36); 
            for a in an: hs[int((a+180)//10)%36]=1
            rows.append(int(hs.sum()*10))
        row['cov'+s]=rows
        S,E,W=(AM@PB[k+s].head for k in('upperarm_','lowerarm_','hand_')); K=(PB['chest'].matrix.to_3x3()@R['chest'].matrix_local.to_3x3().inverted()).transposed()
        row['E'+s]=[*(K@(E-S).normalized())]; row['bend'+s]=math.degrees((E-S).angle(W-E)); row['W'+s]=[*W]; row['El'+s]=[*E]
        H=PB['hand_'+s].matrix.to_3x3()@R['hand_'+s].matrix_local.to_3x3().inverted(); fd=(R['hand_'+s].tail_local-R['hand_'+s].head_local).normalized(); row['wrist'+s]=math.degrees((H@fd).angle(W-E)); Zz=(G.to_3x3()@V((0,0,1))).normalized(); row['foreZ'+s]=math.degrees((W-E).angle(Zz))
        row['q'+s]=[*PB['hand_'+s].matrix.to_quaternion()]
    vt=[V(x) for x in co]; bT=BVHTree.FromPolygons(vt,polT); bS=BVHTree.FromPolygons(vt,grp['S']); O=G.translation; a,b=O-Zz*1.85,O+Zz*1.0
    def nm(b,P): 
        return [(round(s-1.85,2),dom[P[i][0]]) for s,i in b]
    row['shaftT']=nm(hits(bT,a,b),polT); row['shaftS']=nm(hits(bS,a,b),grp['S'])
    q=(c=='T')&(rr<.013)&(L[:,2]>-1.85)&(L[:,2]<.55); u,ct=np.unique(dom[q],return_counts=True); row['shaftTv']={x:int(y) for x,y in zip(u,ct)}
    for s in 'lr':
        E=V(row['El'+s]);W=V(row['W'+s]); row['armT'+s]=[(round(x,2),dom[polT[i][0]]) for x,i in hits(bT,E,W+(W-E).normalized()*.08)]
    X=G.to_3x3()@V((1,0,0)); fw=PB['chest'].matrix.to_3x3()@R['chest'].matrix_local.to_3x3().inverted()@V((0,-1,0)); tip=O+Zz; d=tip-PB['chest'].head
    row['Xz']=X.z;row['Zz']=[*Zz];row['X']=[*X];row['tip']=[*tip];row['O']=[*O]
    row['yaw']=math.degrees(math.atan2(fw.x*d.y-fw.y*d.x,fw.x*d.x+fw.y*d.y)); row['yawZ']=math.degrees(math.atan2(fw.x*Zz.y-fw.y*Zz.x,fw.x*Zz.x+fw.y*Zz.y)); out.append(row)
json.dump(out,open(DVK+f'/anims/giao/tmp/soi_tay/{ten}.json','w')); print('XONG')
