import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,math,json,numpy as np
from mathutils.bvhtree import BVHTree as T
from mathutils import Vector as V
AC=sys.argv[sys.argv.index('--')+1].split(','); ST=int(sys.argv[sys.argv.index('--')+2])
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; sk=bpy.data.objects['SK_NuHiepSi']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong'))
vg={g.index:g.name for g in sk.vertex_groups}; dom=[max(((w.weight,vg[w.group]) for w in v.groups),default=(0,''))[1] for v in sk.data.vertices]
def loai(n):
    if n.startswith(('neck','head')): return 'head'
    if n.startswith(('pelvis','spine','chest')): return 'torso'
    for p in ('thigh','calf','foot','ball','upperarm','lowerarm','hand'):
        if n.startswith(p): return ('foot' if p=='ball' else p)+'_'+n[-1]
    return ''
lo=[loai(n) for n in dom]; F={}; sk.data.calc_loop_triangles()
for t in sk.data.loop_triangles:
    k=lo[t.vertices[0]]
    if k and all(lo[i]==k for i in t.vertices): F.setdefault(k,[]).append(tuple(t.vertices))
print('PARTS',{k:len(v) for k,v in F.items()}); arr=np.array(lo)
foot=np.isin(arr,['foot_l','foot_r','calf_l','calf_r'])
G={'r':V((-.0524,-.0411,-.0726)),'l':V((.0524,-.0411,-.0726))}; REST=arm.data.bones
DR=[V(x).normalized() for x in((1,.1,.05),(-1,.07,.1),(.1,1,.03),(.05,-1,.1),(.7,.7,.1),(-.7,-.7,.1),(.7,-.7,.1),(-.7,.7,-.1),(.05,.1,1),(.1,.05,-1))]
def depth(bvh,p):
    c,n,i,d=bvh.find_nearest(p)
    if d>.2: return -d*100
    k=0
    for u in DR:
        h=bvh.ray_cast(p,u)
        if h[0] is not None and h[1].dot(u)>0: k+=1
    return d*100 if k>=8 else -d*100
for a in AC:
    for o,n in((arm,a),(rx,'Giao_'+a)): A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
    out=[]
    for f in range(0,int(bpy.data.actions[a].frame_range[1])+1,ST):
        sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); e=sk.evaluated_get(dg); me=e.data; co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); mw=np.array(e.matrix_world); co=co@mw[:3,:3].T+mw[:3,3]; P=[V(c) for c in co]
        B={k:T.FromPolygons(P,t) for k,t in F.items()}; b=arm.pose.bones; W=arm.matrix_world; h={n:W@b[n].head for n in ('pelvis','head','neck_01') if n in b}
        Z=(rx.matrix_world.to_3x3()@V((0,0,1))).normalized(); O=rx.matrix_world.translation.copy(); r=dict(f=f)
        lozz=[v for v in rx.bound_box]; z0=min(v[2] for v in lozz); z1=max(v[2] for v in lozz); r['tipB']=(O+Z*z0).z*100; r['tipT']=(O+Z*z1).z*100; r['O']=list(O); r['Z']=list(Z)
        sp={}
        pts=[(s,O+Z*s) for s in np.arange(z0,z1,.02)]
        for k in B:
            if k.startswith('hand'): continue
            m=max((depth(B[k],p),s) for s,p in pts)
            if m[0]>-1.0: sp[k]=(round(m[0],1),round(m[1],2))
        r['sp']=sp
        def H(n): return W@b[n].head
        aa={}
        for s in 'lr':
            el,wr,sh=H('lowerarm_'+s),H('hand_'+s),H('upperarm_'+s)
            for k in ('torso','head','thigh_l','thigh_r'):
                m=max(depth(B[k],el.lerp(wr,t)) for t in np.linspace(0,1.1,12))
                if m>-2.5: aa[s+k]=round(m,1)
            hd=(W.to_3x3()@b['hand_'+s].matrix.to_3x3()@REST['hand_'+s].matrix_local.to_3x3().inverted()); pl=wr+hd@G[s]
            r['d'+s]=((pl-O)-Z*(pl-O).dot(Z)).length*100; r['s'+s]=(pl-O).dot(Z); x=math.degrees((hd@V((0,-1,0))).angle(Z)); r['g'+s]=min(x,180-x)
            fa=(wr-el).normalized(); mid=H('middle_01_'+s) if 'middle_01_'+s in b else wr+hd@V((0,0,-1)); r['w'+s]=math.degrees((mid-wr).angle(fa)); r['e'+s]=math.degrees((el-sh).angle(fa))
            hp,kn,an,ba=H('thigh_'+s),H('calf_'+s),H('foot_'+s),H('ball_'+s); r['k'+s]=math.degrees((kn-hp).angle(an-kn)); ax=(an-hp).normalized(); bd=(kn-hp)-ax*(kn-hp).dot(ax); ft=ba-an; ft=ft-ax*ft.dot(ax); r['kf'+s]=math.degrees(bd.angle(ft)) if bd.length>.02 else 0; r['ball'+s]=list(ba); r['ank'+s]=list(an); r['kn'+s]=list(kn)
        r['aa']=aa
        # leg-leg: pct of tris overlap
        ll=0
        for x in('thigh','calf','foot'):
            for y in('thigh','calf','foot'):
                if x==y=='thigh': continue
                n=len(B[x+'_l'].overlap(B[y+'_r'])); ll+=n
        r['leg']=ll; r['kd']=max(max(depth(B[q+'_l'],H('calf_r').lerp(H('foot_r'),t)) for t in np.linspace(0,1,10)) for q in('calf','foot','thigh'))
        r['floor']=round(co[foot,2].min()*100,1); r['zl']=round(co[np.isin(arr,['foot_l']),2].min()*100,1); r['zr']=round(co[np.isin(arr,['foot_r']),2].min()*100,1); r['all']=round(co[arr!='',2].min()*100,1)
        r['pel']=list(H('pelvis')); r['pel_']=1; q=lambda n:(b[n].matrix.to_3x3()@REST[n].matrix_local.to_3x3().inverted()).to_quaternion()
        ch=[n for n in b.keys() if n.startswith(('spine','chest'))][-1]; rel=q(ch).inverted()@q('head'); r['headang']=math.degrees(rel.angle if rel.angle<math.pi else 2*math.pi-rel.angle); rel=q('pelvis').inverted()@q(ch); r['spang']=math.degrees(rel.angle if rel.angle<math.pi else 2*math.pi-rel.angle)
        r['headp']=list(H('head')); out.append(r)
    json.dump(out,open(DVK+f'/anims/giao/tmp/moi/soi/ck_{a}.json','w'))
