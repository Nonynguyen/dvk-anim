import bpy,sys,numpy as np
# khoang ho long ban tay - can, ca hai tay, ca chuoi
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); me=bpy.data.objects['SK_NuHiepSi']
for o,n in((arm,'Chuoi'),(rx,'Giao_Chuoi')):
    o.animation_data_create(); A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
gn={g.index:g.name for g in me.vertex_groups}; dom=np.array([gn[max(v.groups,key=lambda g:g.weight).group] if v.groups else '' for v in me.data.vertices])
for t in(78,90,100,110,125,140,150,155,166,167,168,168.5,169,169.5,170,172,176,180,181.5):
    f=int((t-78)*2); sc.frame_set(f); ev=me.evaluated_get(bpy.context.evaluated_depsgraph_get()); m=ev.to_mesh(); co=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',co); co=co.reshape(-1,3); M=np.array(ev.matrix_world); co=co@M[:3,:3].T+M[:3,3]; ev.to_mesh_clear(); G=np.array(rx.matrix_world.inverted()); L=co@G[:3,:3].T+G[:3,3]; r=np.hypot(L[:,0],L[:,1])*1e3; s=''
    for h in 'lr':
        q=dom=='hand_'+h; s+=' | %s long tay %.1f '%(h,r[q].min())
        for fg in('thumb','index','middle','ring','pinky'):
            q=np.char.startswith(dom.astype(str),fg)&np.char.endswith(dom.astype(str),'_'+h); s+='%s:%.0f/%d%% '%(fg[:2],r[q].min(),100*(r[q]<14).mean())
    print('CK',t,s)
