import bpy,math,sys,json,numpy as np
from mathutils import Vector as V, Quaternion as Q
from mathutils.bvhtree import BVHTree
acts=sys.argv[sys.argv.index('--')+1].split(','); out=sys.argv[-1]
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; sk=bpy.data.objects['SK_NuHiepSi']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong'))
bpy.data.objects['Toc_xem'].hide_viewport=True
R=arm.data.bones; PB=arm.pose.bones; G={'r':V((-.0524,-.0411,-.0726)),'l':V((.0524,-.0411,-.0726))}
vg={g.index:g.name for g in sk.vertex_groups}; me=sk.data
def grp(n):
    s=n[-1]
    if n.startswith(('hand','thumb','index','middle','ring','pinky')): return 'H'+s
    if n.startswith('lowerarm'): return 'F'+s
    if n.startswith('upperarm'): return 'U'+s
    if n in('head','hair_bun','neck'): return 'head'
    if n in('pelvis','spine_01','spine_02','chest'): return 'torso'
    if n.startswith('thigh'): return 'T'
    if n.startswith('cape') : return 'cape'
    if n.startswith('skirt'): return 'skirt'
    return None
own=[]
for v in me.vertices:
    g=max(v.groups,key=lambda x:x.weight,default=None); own.append(grp(vg[g.group]) if g else None)
me.calc_loop_triangles(); T={}
for t in me.loop_triangles:
    k={own[i] for i in t.vertices}
    if len(k)==1 and None not in k: T.setdefault(k.pop(),[]).append(tuple(t.vertices))
print('CK',{k:len(v) for k,v in T.items()})
VI={k:sorted({i for t in v for i in t}) for k,v in T.items()}
def sub(k,co): ix={a:b for b,a in enumerate(VI[k])}; return [co[i] for i in VI[k]],[tuple(ix[a] for a in t) for t in T[k]]
SUB={k:[tuple({a:b for b,a in enumerate(VI[k])}[x] for x in t) for t in ()] for k in T}
for k in T: d={a:b for b,a in enumerate(VI[k])}; SUB[k]=[tuple(d[x] for x in t) for t in T[k]]
def tw(q,ax=1):
    a=math.degrees(2*math.atan2([q.x,q.y,q.z][ax],q.w)); return (a+180)%360-180
RES={}
for t in acts:
    for o,n in((arm,t),(rx,'Giao_'+t)):
        o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
    rows=[]
    for f in range(int(bpy.data.actions[t].frame_range[1])+1):
        sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); ev=sk.evaluated_get(dg); m=ev.to_mesh(); co=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',co); co=co.reshape(-1,3); ev.to_mesh_clear()
        Z=rx.rotation_quaternion@V((0,0,1)); O=rx.location.copy(); d=dict(f=f); C=PB['chest'].matrix.to_3x3()@R['chest'].matrix_local.to_3x3().inverted()
        PV={k:[V(c) for c in co[VI[k]].tolist()] for k in T}; BV={k:BVHTree.FromPolygons(PV[k],SUB[k]) for k in T}
        def dep(a,b):
            ov=BV[a].overlap(BV[b])
            if not ov: return (0,0)
            vs={i for x,_ in ov for i in SUB[a][x]}; mx=0
            # do sau: dinh nam phia trong gan mat
            for i in vs:
                l,n,_,ds=BV[b].find_nearest(PV[a][i])
                if l and (PV[a][i]-l).dot(n)<0: mx=max(mx,ds)
            return (len(ov),round(mx*100,1))
        for s,z in(('r','l'),('l','r')):
            U,L,H=(PB[k+s].matrix for k in('upperarm_','lowerarm_','hand_')); S,E,W=(x.translation for x in(U,L,H)); u=(E-S).normalized(); v=(W-E).normalized(); q=PB['hand_'+s].matrix_basis.to_quaternion(); 
            y=q@V((0,1,0)); sg=1 if s=='r' else -1
            hh=H.to_3x3()@R['hand_'+s].matrix_local.to_3x3().inverted(); p=W+hh@G[s]; qa=PB['upperarm_'+s].matrix_basis.to_quaternion(); ci=C.transposed()
            e=dict(tw=tw(q),ext=math.degrees(math.asin(max(-1,min(1,y.x*sg)))),rad=math.degrees(math.asin(max(-1,min(1,y.z)))),el=180-math.degrees(u.angle(v)),utw=tw(qa),qh=list(PB['hand_'+s].matrix.to_quaternion()),
              qu=list(PB['upperarm_'+s].matrix.to_quaternion()),ql=list(PB['lowerarm_'+s].matrix.to_quaternion()),u=list(ci@u),v=list(ci@v),dist=((p-O-Z*(p-O).dot(Z)).length*100),pos=(p-O).dot(Z),ang=math.degrees((hh@V((0,-1,0))).angle(Z)),W=list(W),E=list(E),bn=list(ci@(u.cross(v))),palm=list(ci@(H.to_3x3()@V((-sg,0,0)))),
              hov={a+'>'+b:dep(a+s,b if len(b)>1 or b=='T' else b) for a in 'HF' for b in('torso','head','T')},ov2={a+'>'+b+z:dep(a+s,b+z) for a in 'HF' for b in 'HFU'},uh=dep('U'+s,'head'))
            d[s]=e
        sp={}
        for k in('torso','head','Ur','Fr','Ul','Fl','T'):
            hit=0; a=O-Z*1.84; L_=2.4; x=a; n=0
            while True:
                l,nn,i,ds=BV[k].ray_cast(x,Z,L_)
                if l is None: break
                hit+=1; x=l+Z*1e-4; L_-=ds+1e-4
                if hit>12: break
            sp[k]=hit
        d['sp']=sp; d['Z']=list(C.transposed()@Z); rows.append(d)
    RES[t]=rows
json.dump(RES,open(out,'w'))
