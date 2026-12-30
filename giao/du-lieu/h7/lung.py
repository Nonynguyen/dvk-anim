import bpy,math,sys,numpy as np
from mathutils import Matrix as M
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; PB=arm.pose.bones; R=arm.data.bones
arm.animation_data_create(); A=bpy.data.actions['Chuoi']; arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]
K=['pelvis','spine_01','spine_02','chest','neck','head']; L=[]
for f in range(265):
    sc.frame_set(f); W=[PB[k].matrix.to_3x3()@R[k].matrix_local.to_3x3().inverted() for k in K]; L.append([list((W[i].inverted()@W[i+1]).to_quaternion().to_exponential_map()) for i in range(5)])
L=np.degrees(np.array(L)); a=np.linalg.norm(L,axis=2); print('CK gap tung dot tb',a.mean(0).round(1),'max',a.max(0).round(0),'khung',[78+int(i)/2 for i in a.argmax(0)])
d=np.linalg.norm(np.diff(L,axis=0),axis=2); print('CK doi goc moi khung max',d.max(0).round(1),[78+int(i)/2 for i in d.argmax(0)],'tb',d.mean(0).round(2))
x=L[:,:3,0]; print('CK gap truoc/sau bien do',(x.max(0)-x.min(0)).round(0))
v=np.diff(L[:,:3],axis=0); c=lambda a,b,k:np.sum(a[6:-6]*np.roll(b,-k,0)[6:-6]); print('CK lech nhip dot 1 -> nguc (khung 60):',max(range(-6,7),key=lambda k:c(v[:,0],v[:,2],k)))
