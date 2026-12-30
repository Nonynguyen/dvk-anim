import bpy,sys,numpy as np
o=sys.argv[-1];a=bpy.data.objects['Armature'];m=bpy.data.objects['SK_NuHiepSi'];sc=bpy.context.scene;me=m.data
print('PV',m.modifiers[0].use_deform_preserve_volume)
def setA(n):
    x=bpy.data.actions[n];a.animation_data.action=x;a.animation_data.action_slot=x.slots[0]
B=[b.name for b in a.data.bones];d={'bones':np.array(B)}
co=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',co);d['co']=co.reshape(-1,3)
me.calc_loop_triangles();t=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('vertices',t);d['tri']=t.reshape(-1,3)
mi=np.empty(len(me.loop_triangles),int);me.loop_triangles.foreach_get('material_index',mi);d['mat']=mi
bi={b:i for i,b in enumerate(B)};g=[bi.get(x.name,-1) for x in m.vertex_groups]
I=np.zeros((len(co)//3,8),int);W=np.zeros((len(co)//3,8))
for v in me.vertices:
    L=sorted([(e.weight,g[e.group]) for e in v.groups if g[e.group]>=0 and e.weight>0],reverse=True)[:8]
    for k,(w,i) in enumerate(L):I[v.index,k]=i;W[v.index,k]=w
W/=np.maximum(W.sum(1,keepdims=True),1e-9);d['I']=I;d['W']=W
R=np.array([np.array(b.matrix_local.inverted()) for b in a.data.bones])
for n in ['Chuoi','Danh1','Danh2','Danh3','Danh4','Thu','Ve1','Ve2','Ve3','Vao4']:
    setA(n);e=int(bpy.data.actions[n].frame_range[1]);M=[]
    for f in range(e+1):
        sc.frame_set(f);M.append([np.array(a.pose.bones[b].matrix) for b in B])
    M=np.array(M);d['P_'+n]=M;d['S_'+n]=M@R
    g_=bpy.data.actions['Giao_'+n];s=next(x for x in bpy.data.objects if x.name.startswith('SM_GiaoVong'));s.animation_data.action=g_;s.animation_data.action_slot=g_.slots[0];Q=[]
    for f in range(e+1):sc.frame_set(f);Q.append(np.array(s.matrix_world))
    d['G_'+n]=np.array(Q)
setA('Chuoi');sc.frame_set(180);ev=m.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;c=np.empty(len(ev.vertices)*3);ev.vertices.foreach_get('co',c);d['chk']=c.reshape(-1,3)
np.savez(o,**d)
