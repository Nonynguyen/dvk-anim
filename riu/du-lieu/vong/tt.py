import bpy, numpy as np
a=bpy.data.objects['Armature']; z=[]
for i in range(50,100): bpy.context.scene.frame_set(i); z.append((a.matrix_world@a.pose.bones['pelvis'].head).z)
print('CK v3 trong tam tb',round(np.mean(z),2),np.round(z[::3],2).tolist())
