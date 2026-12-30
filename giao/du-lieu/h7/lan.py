import bpy,math
rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); rx.animation_data_create()
def P(n,f):
    A=bpy.data.actions['Giao_'+n]; rx.animation_data.action=A; rx.animation_data.action_slot=A.slots[0]; bpy.context.scene.frame_set(int(A.frame_range[1]) if f<0 else f); return rx.rotation_quaternion.copy()
g=lambda a,b:(lambda x:min(x,360-x))(math.degrees(a.rotation_difference(b).angle))
for a,b in(('Danh1','Danh2'),('Danh2','Danh3'),('Danh3','Danh4'),('Danh4','Thu'),('Danh1','Ve1'),('Danh2','Ve2'),('Danh3','Ve3'),('Vao4','Danh4'),('Thu','Danh1'),('Ve1','Danh1'),('Ve2','Danh1'),('Ve3','Danh1'),('Ve1','Vao4')): print('CK lan',a,b,'%.1f'%g(P(a,-1),P(b,0)))
