import bpy,json
a=bpy.data.objects['Armature'].data.bones
n=['pelvis','spine_01','chest','neck','head','clavicle_r','upperarm_r','lowerarm_r','hand_r','upperarm_l','thigh_r','calf_r','foot_r','thigh_l','Sword_R']
print('XG',json.dumps({k:[round(x,3) for x in a[k].head_local] for k in n}|{'headtop':[round(x,3) for x in a['head'].tail_local]}))
