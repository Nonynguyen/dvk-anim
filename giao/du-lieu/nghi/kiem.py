import bpy,math
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; R=arm.data.bones
for t in('Nghi_vao','Nghi_lap','Nghi_vuon','Nghi_ra'):
    A=bpy.data.actions[t]; arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]; e=int(A.frame_range[1]); P={s:[] for s in 'rl'}; T={s:[] for s in 'rl'}
    for f in range(e+1):
        sc.frame_set(f)
        for s in 'rl':
            b=arm.pose.bones['ball_'+s]; P[s].append(b.head.copy())
            q=arm.pose.bones['hand_'+s].matrix_basis.to_quaternion(); a=math.degrees(2*math.atan2(q.y,q.w)); T[s].append((a+180)%360-180)
    z0=min(p.z for s in 'rl' for p in P[s]); o=[]
    for s in 'rl':
        v=[(P[s][i+1]-P[s][i]).length*100 for i in range(e)]; low=[i for i in range(e) if P[s][i].z<z0+.012 and P[s][i+1].z<z0+.012]; sl=[(round(v[i],1),i) for i in low if v[i]>.3]; o.append((s,'khung cham dat',len(low),'truot >3mm/khung',len(sl),sorted(sl)[-3:]))
    print('CK',t,e,o); print('CK    van co tay that',{s:(round(min(T[s])),round(max(T[s])),'khung >110:',sum(abs(x)>110 for x in T[s])) for s in T})
