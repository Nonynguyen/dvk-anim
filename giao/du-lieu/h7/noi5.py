import bpy,math
arm=bpy.data.objects['Armature']; arm.animation_data_create()
def P(n,f):
    A=bpy.data.actions[n]; arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]
    f=int(A.frame_range[1]) if f<0 else f; bpy.context.scene.frame_set(f); return {b.name:b.matrix_basis.to_quaternion() for b in arm.pose.bones}
for a,b in(('Vao4','Danh4'),('Danh3','Ve3'),('Danh3','Danh4')):
    x,y=P(a,-1),P(b,0); r=sorted(((min(math.degrees(x[k].rotation_difference(y[k]).angle),360-math.degrees(x[k].rotation_difference(y[k]).angle)),k) for k in x),reverse=True)[:5]; print('CK',a,b,[(round(d,1),k) for d,k in r])
for n in('Danh3','Danh4','Vao4','Ve3'):
    e=int(bpy.data.actions[n].frame_range[1]); q=[P(n,f) for f in range(e+1)]; r=sorted(((math.degrees(q[i][k].rotation_difference(q[i-1][k]).angle)%360,i,k) for i in range(1,e+1) for k in('thigh_r','thigh_l','upperarm_r','upperarm_l','lowerarm_l','lowerarm_r','hand_l','hand_r')),reverse=True)[:5]; print('CK nhanh',n,[(round(d if d<180 else 360-d),i,k) for d,i,k in r])
