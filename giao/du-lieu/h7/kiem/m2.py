import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,math,numpy as np
exec(open(DVK+'/anims/giao/tmp/h7/kiem/m.py').read().split('pairs=')[0])
solid=[i for i,g in enumerate(G) if g]
kn=[i for i,g in enumerate(G) if g and g[:2] in('th','cf')]
nm=[b.name for b in arm.pose.bones if b.name in 'pelvis chest head clavicle_l clavicle_r upperarm_l lowerarm_l hand_l upperarm_r lowerarm_r hand_r thigh_l calf_l foot_l thigh_r calf_r foot_r'.split()]
for name in ['Chuoi','Ve1','Ve2','Ve3','Vao4']:
    for o,n in((arm,name),(rx,'Giao_'+name)):
        A=bpy.data.actions[n];o.animation_data.action=A;o.animation_data.action_slot=A.slots[0]
    e=int(A.frame_range[1]);W=[];X=[]
    for f in range(e+1):
        sc.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();ev=sk.evaluated_get(dg);me=ev.to_mesh();co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);ev.to_mesh_clear()
        B=arm.pose.bones;W.append({n:B[n].matrix.to_quaternion() for n in nm});X.append([[*B['foot_'+s].head]+[*B['ball_'+s].head] for s in 'lr'])
        i=solid[int(co[solid,2].argmin())];lz=co[i,2]*100
        T=f'{78+f/2:g}' if name=='Chuoi' else f
        x=np.array(X[-1])*100
        if lz<-1.5: print('LOW',name,T,dom[i],round(float(lz),1))
        def yaw(q):
            return q
        jerk=''
        if f>=1:
            w={n:math.degrees(W[-1][n].rotation_difference(W[-2][n]).angle) for n in nm};w={n:min(v,360-v) for n,v in w.items()}
            if f>=2:
                pass
            top=sorted(w.items(),key=lambda t:-t[1])[:3];jerk=' '.join(f'{n}:{v:.0f}' for n,v in top)
        print('F',name,T,'ballL',x[0,3:].round().tolist(),'ballR',x[1,3:].round().tolist(),jerk)
