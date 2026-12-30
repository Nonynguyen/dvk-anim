import bpy,sys
from mathutils import Vector as V
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; PB=arm.pose.bones; A=bpy.data.actions['Chuoi']; arm.animation_data_create(); arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]
h=V((-.46,-.888,0)).normalized(); l=V((0,0,1)).cross(h); f=lambda v:'(%5.2f %5.2f %5.2f)'%(v.dot(h),v.dot(l),v.z); p=lambda b:PB[b].matrix.translation.copy()
for t in (166,167,167.5,168,168.5,169,170,172,175,178,181,183,185,187,189):
    sc.frame_set(int((t-78)*2)); print('CK ta',t,'hong %.2f'%p('pelvis').z,*['%s dui%s ong%s cao goi %.2f co %.2f'%(s,f(p('calf_'+s)-p('thigh_'+s)),f(p('foot_'+s)-p('calf_'+s)),p('calf_'+s).z,p('foot_'+s).z) for s in 'lr'],'nguc',f(p('neck')-p('pelvis')))
