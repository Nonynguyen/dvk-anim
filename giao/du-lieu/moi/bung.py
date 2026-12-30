import bpy,sys,math                                              # do nhay cua hai dau giao, khe tay trai, tay-dau
a=sys.argv[sys.argv.index('--')+1:]
sc=bpy.context.scene; A=bpy.data.objects['Armature']; G=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); z=[v.co.z for v in G.data.vertices]; lo,hi=min(z),max(z)
from mathutils import Vector as V
for n in a:
    A.animation_data.action=bpy.data.actions[n]; G.animation_data.action=bpy.data.actions['Giao_'+n]
    for o in (A,G):
        if not o.animation_data.action_slot: o.animation_data.action_slot=o.animation_data.action.slots[0]
    k0,k1=map(int,bpy.data.actions[n].frame_range); T=[];B=[];H=[]
    for f in range(k0,k1+1):
        sc.frame_set(f); T.append(G.matrix_world@V((0,0,hi))); B.append(G.matrix_world@V((0,0,lo))); H.append(((A.matrix_world@A.pose.bones['head'].matrix)@V((0,.09,0)),[A.matrix_world@A.pose.bones[b].head for b in('lowerarm_l','hand_l','lowerarm_r','hand_r')]))
    jr=[]
    for nm,P in(('mui',T),('chuoi',B)):
        for i in range(1,len(P)-2): jr.append((round((P[i+1]-3*P[i]+3*P[i-1]-P[i-2]).length*100) if i>1 else 0,i,nm))
    d=[]
    for i,(c,h) in enumerate(H):
        for s,(e,w) in(('l',h[:2]),('r',h[2:])): d.append((round(min((e.lerp(w,q/6)-c).length for q in range(7))*100,1),i,s))
    print('CK giat giao',n,sorted(jr)[::-1][:6],'| mui thap',min((round(p.z*100),i) for i,p in enumerate(T)),'| cang tay toi tam dau cm',sorted(d)[:5])
    if n=='Danh3': print('CK mui z k44+',[round(p.z*100) for p in T[44:]])
