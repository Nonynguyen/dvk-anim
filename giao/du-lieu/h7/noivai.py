import bpy,math
arm=bpy.data.objects['Armature']; PB=arm.pose.bones; CL=[b.name for b in PB if b.name.startswith(('skirt','cape','chain'))]; sc=bpy.context.scene
def q(n,f): A=bpy.data.actions[n]; arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]; f=int(A.frame_range[1]) if f<0 else f; sc.frame_set(f); return {b:PB[b].rotation_quaternion.copy() for b in CL}
for a,b in(('Danh1','Danh2'),('Danh2','Danh3'),('Danh3','Danh4'),('Danh4','Thu'),('Danh1','Ve1'),('Danh2','Ve2'),('Danh3','Ve3'),('Vao4','Danh4'),('Ve1','Danh1'),('Ve2','Danh1'),('Ve3','Vao4'),('Thu','Danh1')):
    x,y=q(a,-1),q(b,0); r=max((math.degrees(2*math.acos(min(1,abs(x[k].dot(y[k]))))),k) for k in CL); print('CK noi vai',a,b,'%.1f %s'%r)
