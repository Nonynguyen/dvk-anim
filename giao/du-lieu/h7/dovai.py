import bpy,sys,math,numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
ten=sys.argv[-1]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; m=bpy.data.objects['SK_NuHiepSi']; PB=arm.pose.bones
G={g.index:g.name for g in m.vertex_groups}; d=[max(v.groups,key=lambda q:q.weight).group for v in m.data.vertices]; nm=[G[k] for k in d]
vai={k:np.array([i for i,n in enumerate(nm) if n.startswith(k)]) for k in('skirt','cape')}
VC=[('thigh_l','calf_l',.062,.045),('thigh_r','calf_r',.062,.045),('calf_l','foot_l',.045,.035),('calf_r','foot_r',.045,.035),('pelvis','spine_01',.10,.09),('spine_01','chest',.09,.09)]
CL=[b.name for b in PB if b.name.startswith(('skirt','cape','chain'))]
for n in('Chuoi','Ve1','Ve2','Ve3','Vao4'):
    A=bpy.data.actions[n]; arm.animation_data_create(); arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]; f1=int(A.frame_range[1]); X={k:[] for k in vai}; S=[]; cu=None; cu2=None; J=[]
    for f in range(f1+1):
        sc.frame_set(f); e=m.evaluated_get(bpy.context.evaluated_depsgraph_get()); a=np.empty(len(m.data.vertices)*3,np.float32); e.data.vertices.foreach_get('co',a); P=a.reshape(-1,3); t=78+f/2 if n=='Chuoi' else f
        for k,I in vai.items():
            H=P[I]; s=np.zeros(len(I),bool)
            for p,q,ra,rb in VC: p,q=np.array(PB[p].head),np.array(PB[q].head); w=q-p; u=np.clip((H-p)@w/(w@w),0,1); s|=np.linalg.norm(H-p-u[:,None]*w,axis=1)<ra+(rb-ra)*u
            X[k].append((round(100*s.mean(),1),t)); S.append((round(100*float((H[:,2]<-.02).mean()),1),t,k))
        q={b:PB[b].matrix_basis.to_quaternion() for b in CL}
        Y=P[np.concatenate(list(vai.values()))]
        if cu is not None and cu2 is not None: J.append((round(float(np.percentile(np.linalg.norm(Y-2*cu+cu2,axis=1),95))*100,1),t))
        cu2=cu; cu=Y
    print('CK',ten,n,*['%s: %% dinh trong chan/than tb %.1f, nang nhat %s'%(k,np.mean([x[0] for x in v]),sorted(v)[::-1][:4]) for k,v in X.items()],'| %% dinh lun san>2cm tb %.1f, nang nhat'%np.mean([x[0] for x in S]),sorted(S)[::-1][:3],'| giat cm/khung2',sorted(J)[::-1][:5])
