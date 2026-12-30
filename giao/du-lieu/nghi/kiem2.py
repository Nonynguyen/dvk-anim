import bpy,math
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; A=bpy.data.actions['Nghi_ra']; arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]
for s in 'rl':
    o=[]
    for f in range(183):
        sc.frame_set(f); q=arm.pose.bones['hand_'+s].matrix_basis.to_quaternion(); a=(math.degrees(2*math.atan2(q.y,q.w))+180)%360-180; o.append((f,round(a),round(math.degrees(2*math.acos(min(1,math.hypot(q.y,q.w)))))))
    print('CK',s,'(khung, van, gap)',[x for x in o if abs(x[1])>85])
