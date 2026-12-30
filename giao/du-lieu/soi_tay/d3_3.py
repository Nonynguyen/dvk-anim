import numpy as np
o=np.load('out_3.npz'); D=np.load('d_3.npz'); N=list(D['names']);P=D['P'];S=D['S']
h=lambda n:P[:,N.index(n),:3,3]
u=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
def runs(m):
    r=[];k=None
    for i,x in enumerate(list(m)+[False]):
        if x and k is None:k=i
        if not x and k is not None:r.append((k,i-1));k=None
    return r
for s in 'rl':
    a=u(h('hand_'+s)-h('lowerarm_'+s)); th=np.degrees(np.arcsin((a*S[:,:3,2]).sum(1))); hold=o[s+'dist']<6; sup=o[s+'sup']; fl=(sup+360)%360-180
    print(s,'forearm elevation toward tip (deg)',[(i,int(th[i])) for i in range(0,217,4) if hold[i]])
    print(' present |sup|>90 % of hold',(abs(sup[hold])>90).mean().round(2),'flipped >90',(abs(fl[hold])>90).mean().round(2)); print(' flipped-bad runs',[(b,int(fl[b[0]]),int(fl[b[1]]),int(abs(fl[b[0]:b[1]+1]).max())) for b in runs((abs(fl)>90)&hold)]); print(' present-bad runs',[(b,int(sup[b[0]]),int(sup[b[1]]),int(abs(sup[b[0]:b[1]+1]).max())) for b in runs((abs(sup)>90)&hold)])
    tb=o[s+'twb']; print(' twist bone pops',[(i,i+1,int(tb[i]),int(tb[i+1])) for i in np.where(abs(np.diff(tb))>60)[0]])
    print(' rd: median hold',np.median(o[s+'rd'][hold]), 'palm face med',np.median(o[s+'pf'][hold]),'rest gap')
    for r in [(20,29),(48,66),(128,146),(164,183)]: print(' detail',[(i,*[int(o[s+k][i]) for k in('fl','rd','sup','ht')],int(th[i])) for i in range(*r)])
# penetration: distance of elbow, mid upperarm/forearm, wrist to torso capsule in ellipse body frame
pe=h('pelvis');ne=h('neck');
