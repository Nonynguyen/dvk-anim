# noi vong + giat: goc quay lon nhat moi khung cua tung xuong, lech khung dau/cuoi
import bpy,math
arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); sc=bpy.context.scene
N=[b.name for b in arm.pose.bones if b.name.split('_')[0] in('pelvis','spine','chest','neck','head','clavicle','upperarm','lowerarm','hand','thigh','calf','foot') and 'twist' not in b.name and 'half' not in b.name]
for a in('Nghi_vao','Nghi_lap','Nghi_vuon','Nghi_ra'):
    for o,n in((arm,a),(rx,'Giao_'+a)):
        A=bpy.data.actions[n]; o.animation_data.action=A
        if getattr(o.animation_data,'action_slot',1) is None:o.animation_data.action_slot=A.slots[0]
    e=int(A.frame_range[1]); P=[]
    for f in range(e+1): sc.frame_set(f); d={n:arm.pose.bones[n].matrix_basis.to_quaternion() for n in N}; d['giao']=rx.rotation_quaternion.copy(); P.append((d,arm.pose.bones['pelvis'].head.copy(),rx.location.copy()))
    g=lambda p,q:(lambda x:math.degrees(min(x,2*math.pi-x)))(p.rotation_difference(q).angle)
    v=sorted(((g(P[f][0][n],P[f+1][0][n]),f,n) for f in range(e) for n in P[0][0]),reverse=True); ac=sorted(((abs(g(P[f][0][n],P[f+1][0][n])-g(P[f+1][0][n],P[f+2][0][n])),f+1,n) for f in range(e-1) for n in P[0][0]),reverse=True)
    print('CK',a,'nhanh nhat do/khung',[(round(x),f,n) for x,f,n in v[:4]],'| doi toc dot ngot',[(round(x),f,n) for x,f,n in ac[:8]])
    if 1: print('CK   noi vong: lech goc max %.2f do, hong %.2f cm, giao %.2f cm'%(max(g(P[0][0][n],P[e][0][n]) for n in P[0][0]),(P[0][1]-P[e][1]).length*100,(P[0][2]-P[e][2]).length*100))
