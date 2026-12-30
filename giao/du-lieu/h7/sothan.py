import bpy,sys,numpy as np
arm=bpy.data.objects['Armature']; sc=bpy.context.scene; B=[b.name for b in arm.pose.bones if not b.name.startswith(('skirt','cape','chain'))]; r=[]
for n in('Chuoi','Ve1','Ve2','Ve3','Vao4','Danh4','Thu'):
    A=bpy.data.actions[n]; arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]
    for f in range(0,int(A.frame_range[1])+1,3): sc.frame_set(f); r+=[np.array(arm.pose.bones[b].matrix) for b in B]
np.save(sys.argv[-1],np.array(r)); open(sys.argv[-1]+'.txt','w').write('\n'.join(B))
