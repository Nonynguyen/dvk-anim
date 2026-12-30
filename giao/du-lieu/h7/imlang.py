# do bo phan dung im: toc do goc (do/s) tung khuc trong he hong/nguc + toc do hong; liet ke doan dung im trong Chuoi
import bpy,sys,numpy as np,math
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; PB=arm.pose.bones; A=bpy.data.actions['Chuoi']; arm.animation_data_create(); arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]
T=np.arange(78,210.1,.5); K=('pelvis','chest','head','clavicle_l','clavicle_r','upperarm_l','upperarm_r'); Q={k:[] for k in K}; H=[]
for t in T:
    sc.frame_set(int(round((t-78)*2))); H.append(list(PB['pelvis'].matrix.translation)); [Q[k].append(PB[k].matrix.to_quaternion()) for k in K]
H=np.array(H); v={k:np.array([math.degrees(2*math.acos(min(1,abs(a.dot(b))))) for a,b in zip(q[1:],q[:-1])])*60 for k,q in Q.items()}; v['hong cm/s']=np.linalg.norm(np.diff(H,axis=0),axis=1)*6000
rel=lambda a,b:np.array([math.degrees(2*math.acos(min(1,abs((a0.inverted()@b0).dot(a1.inverted()@b1))))) for a0,b0,a1,b1 in zip(Q[a][:-1],Q[b][:-1],Q[a][1:],Q[b][1:])])*60
v['hong>nguc']=rel('pelvis','chest'); v['nguc>dau']=rel('chest','head'); v['nguc>vai_l']=rel('chest','clavicle_l'); v['nguc>vai_r']=rel('chest','clavicle_r')
for k in('hong cm/s','pelvis','hong>nguc','nguc>dau','nguc>vai_l','nguc>vai_r'):
    x=np.convolve(v[k],np.ones(3)/3,'same'); print('CK',k,' '.join('%d:%d'%(t,x[int((t-78)*2)]) for t in list(range(80,210,4))),'| giu 4:',' '.join('%d'%x[int((t-78)*2)] for t in range(168,184)))
