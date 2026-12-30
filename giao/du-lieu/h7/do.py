# do: noi khop, giat, van cang tay, ban tay so voi can, chan truot, chan xuyen san, mui giao
import bpy,math
from mathutils import Vector as V
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong')); g=lambda p,q:(lambda x:math.degrees(min(x,2*math.pi-x)))(p.rotation_difference(q).angle)
N=[b.name for b in arm.pose.bones if b.name.split('_')[0] in('pelvis','spine','chest','neck','head','clavicle','upperarm','lowerarm','hand','thigh','calf','foot') and 'twist' not in b.name and 'half' not in b.name]; G={'r':V((-.0524,-.0411,-.0726)),'l':V((.0524,-.0411,-.0726))}; REST=arm.data.bones; DAU={}
for t,a in (('Danh1',78),('Danh2',104),('Danh3',119),('Danh4',142),('Thu',183),('Ve1',0),('Ve2',0),('Ve3',0),('Vao4',0)):
    for o,n in((arm,t),(rx,'Giao_'+t)): A=bpy.data.actions[n]; o.animation_data.action=A; o.animation_data.action_slot=A.slots[0]
    e=int(bpy.data.actions[t].frame_range[1]); P=[]
    for f in range(e+1):
        sc.frame_set(f); B=arm.pose.bones; d={n:B[n].matrix_basis.to_quaternion() for n in N}; Z=rx.rotation_quaternion@V((0,0,1)); O=rx.location.copy(); tay={}
        for s in 'rl':
            H=B['hand_'+s].matrix.to_3x3()@REST['hand_'+s].matrix_local.to_3x3().inverted(); p=B['hand_'+s].head+H@G[s]; tay[s]=((p-O-Z*(p-O).dot(Z)).length*100,(lambda a:min(a,180-a))(math.degrees((H@V((0,-1,0))).angle(Z))),(p-O).dot(Z))
        P.append(dict(q=d,tay=tay,ball={s:B['ball_'+s].head.copy() for s in 'rl'},ft={s:B['foot_'+s].head.z for s in 'rl'},O=O,Z=Z,tip=min((O+Z*1.0016).z,(O-Z*1.8485).z),pel=B['pelvis'].head.copy()))
    DAU[t]=(P[0],P[-1]); T=lambda f:a+f/2
    v=sorted(((g(P[f]['q'][n],P[f+1]['q'][n]),T(f),n) for f in range(e) for n in N),reverse=True); ac=sorted(((abs(g(P[f]['q'][n],P[f+1]['q'][n])-g(P[f+1]['q'][n],P[f+2]['q'][n])),T(f+1),n) for f in range(e-1) for n in N),reverse=True)
    print('CK',t,'| nhanh do/khung',[(round(x),f,n) for x,f,n in v[:4]],'| giat',[(round(x),f,n) for x,f,n in ac[:7]]); vt={s:[] for s in 'rl'}
    for s in 'rl':
        for f in range(e+1): q=P[f]['q']['hand_'+s]; x=(math.degrees(2*math.atan2(q.y,q.w))+180)%360-180; vt[s].append(x)
        sl=[((P[f+1]['ball'][s]-P[f]['ball'][s]).length*100,T(f)) for f in range(e) if P[f]['ball'][s].z<.045 and P[f+1]['ball'][s].z<.045]
        lech=[(round(P[f]['tay'][s][1]),T(f)) for f in range(e+1) if P[f]['tay'][s][0]<2 and P[f]['tay'][s][1]>35]
        print('CK    ',s,'van %.0f..%.0f'%(min(vt[s]),max(vt[s])),'| truot cm/khung >0.4:',[(round(x,1),f) for x,f in sl if x>.4][:14],'| mui thap nhat cm %.1f'%(min(p['ball'][s].z for p in P)*100),'| om can lech >35 do: %d khung'%len(lech),sorted(lech)[-3:],lech[:1],lech[-1:])
    print('CK     tay phai cach can cm, khung >3:',[(round(p['tay']['r'][0],1),T(f)) for f,p in enumerate(P) if p['tay']['r'][0]>3 and p['tay']['l'][0]>3][:10],'| mui giao thap nhat cm %.0f'%(min(p['tip'] for p in P)*100))
for a,b in (('Danh1','Danh2'),('Danh2','Danh3'),('Danh3','Danh4'),('Danh4','Thu'),('Danh1','Ve1'),('Danh2','Ve2'),('Danh3','Ve3'),('Vao4','Danh4')):
    p,q=DAU[a][1],DAU[b][0]; print('CK noi',a,b,'goc max %.1f'%max(g(p['q'][n],q['q'][n]) for n in N),max(N,key=lambda n:g(p['q'][n],q['q'][n])),'giao cm %.1f do %.1f'%((p['O']-q['O']).length*100,math.degrees(p['Z'].angle(q['Z']))),'hong cm %.1f'%((p['pel']-q['pel']).length*100))
p=DAU['Danh1'][0]
for a in('Thu','Ve1','Ve2','Ve3'): q=DAU[a][1]; print('CK ve thu the',a,'goc max %.2f'%max(g(p['q'][n],q['q'][n]) for n in N),max(N,key=lambda n:g(p['q'][n],q['q'][n])),'giao do %.2f'%math.degrees(p['Z'].angle(q['Z'])),'doi cho',[round(x,3) for x in q['pel']-p['pel']])
