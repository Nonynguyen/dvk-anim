import bpy,sys,numpy as np
ten=sys.argv[-1]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; m=bpy.data.objects['SK_NuHiepSi']
for x in list(m.modifiers):
    if x.type!='ARMATURE': m.modifiers.remove(x)
G={g.index:g.name for g in m.vertex_groups}; ID={s:np.array([v.index for v in m.data.vertices if sum(q.weight for q in v.groups if G[q.group] in('foot_'+s,'ball_'+s))>.8]) for s in'lr'}
for n in('Chuoi','Ve1','Ve2','Ve3','Vao4'):
    A=bpy.data.actions[n]; arm.animation_data_create(); arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]; f0,f1=map(int,A.frame_range); L={'l':[],'r':[]}; T={'l':[],'r':[]}; cu={}
    for f in range(f0,f1+1):
        sc.frame_set(f); e=m.evaluated_get(bpy.context.evaluated_depsgraph_get()); d=np.empty(len(e.data.vertices)*3,np.float32); e.data.vertices.foreach_get('co',d); M=np.array(m.matrix_world); P=d.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        for s in'lr':
            q=P[ID[s]]; z=q[:,2].min(); t=78+f/2 if n=='Chuoi' else f; L[s].append((round(float(z)*100,1),t)); g=q[:,2]<z+.012
            if s in cu and z<.03: T[s].append((round(float(np.linalg.norm(q[g][:,:2]-cu[s][g][:,:2],axis=1).min())*100,1),t))
            cu[s]=q
    for s in'lr': lo=[x for x in L[s] if x[0]<-2]; print('CK',ten,n,s,'thap nhat',sorted(L[s])[:3],'so khung lun>2cm',len(lo),'| truot nhieu nhat cm/khung',sorted(T[s])[::-1][:4],'so khung truot>2',sum(x[0]>2 for x in T[s]))
