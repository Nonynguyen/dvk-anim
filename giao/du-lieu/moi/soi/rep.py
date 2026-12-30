import json,numpy as np
S=dict(Danh1=160,Danh2=187,Danh3=233,Mua=270,Ve1=0,Ve2=0,Vao3=0)
def runs(D,fn,a):
    o=[];
    for d in D:
        v=fn(d)
        if v: 
            if o and o[-1][1]==d['f']-1: o[-1][1]=d['f']; o[-1][2].append(v)
            else: o.append([d['f'],d['f'],[v]])
    return [f"{a+x[0]/2}-{a+x[1]/2}:{max(x[2]) if not isinstance(x[2][0],str) else x[2][len(x[2])//2]}" for x in o]
for n,a in S.items():
    D=json.load(open(f'ck_{n}.json')); print('=====',n)
    for k in('torso','head','thigh_l','thigh_r','calf_l','calf_r','foot_l','foot_r','upperarm_l','upperarm_r','lowerarm_l','lowerarm_r'):
        r=runs(D,lambda d:k in d['sp'] and d['sp'][k][0]>0 and d['sp'][k][0],a)
        if r: print(' spear in',k,r)
    for k in sorted({k for d in D for k in d['aa']}):
        r=runs(D,lambda d:k in d['aa'] and d['aa'][k]>0 and d['aa'][k],a)
        if r: print(' forearm in',k,r)
    print(' tipfloor',runs(D,lambda d:min(d['tipB'],d['tipT'])<1 and round(-min(d['tipB'],d['tipT']),1)+.01,a))
    print(' feet floor',runs(D,lambda d:d['all']<-.5 and -d['all'],a),'min',min(d['all'] for d in D))
    for s in'lr':
        print('',s,'wrist>65',runs(D,lambda d:d['w'+s]>65 and round(d['w'+s]),a),'| elbow>140',runs(D,lambda d:d['e'+s]>140 and round(d['e'+s]),a))
        print('',s,'grip off 1.5-9cm',runs(D,lambda d:1.5<d['d'+s]<9 and round(d['d'+s],1),a),'\n    hold(<1.5)',runs(D,lambda d:d['d'+s]<1.5 and round(d['g'+s])+.1,a))
        sl=[(round(abs(D[i+1]['s'+s]-D[i]['s'+s])*100,1),a+i/2) for i in range(len(D)-1) if D[i]['d'+s]<1.5 and D[i+1]['d'+s]<1.5]; print('    slide along shaft top',sorted(sl)[::-1][:5])
        print('  knee dir off foot>60',runs(D,lambda d:d['kf'+s]>60 and round(d['kf'+s]),a),'kneebend',round(min(d['k'+s] for d in D)),round(max(d['k'+s] for d in D)))
        kk=[(round(abs(D[i+1]['k'+s]-D[i]['k'+s])),a+i/2) for i in range(len(D)-1)]; print('  kneevel',sorted(kk)[::-1][:4])
        z='z'+s; fs=[(round(np.linalg.norm(np.array(D[i+1]['ball'+s][:2])-D[i]['ball'+s][:2])*100,1),a+i/2) for i in range(len(D)-1) if D[i][z]<1.2 and D[i+1][z]<1.2]; print('  foot slide (mesh<1.2cm) sum',round(sum(x for x,_ in fs),1),[x for x in fs if x[0]>.35])
    print(' leg shin in other',runs(D,lambda d:d['kd']>0 and round(d['kd'],1),a),'tri',runs(D,lambda d:d['leg']>20 and d['leg'],a))
    print(' head rel chest max',sorted((round(d['headang']),a+d['f']/2) for d in D)[::-3][:4],'spine',sorted((round(d['spang']),a+d['f']/2) for d in D)[::-3][:3])
    O=np.array([d['O'] for d in D]);Z=np.array([d['Z'] for d in D]);w=np.degrees(np.arccos(np.clip((Z[1:]*Z[:-1]).sum(1),-1,1)));mid=O; 
    print(' spear deg/f top',sorted((round(x),a+i/2) for i,x in enumerate(w))[::-1][:6],'accel',sorted((round(abs(x)),a+i/2) for i,x in enumerate(np.diff(w)))[::-1][:6])
    p=np.array([d['pel'] for d in D]);v=np.linalg.norm(np.diff(p,axis=0),axis=1)*100;ac=np.linalg.norm(np.diff(p,2,axis=0),axis=1)*100; print(' pelvis cm/f top',sorted((round(x,1),a+i/2) for i,x in enumerate(v))[::-1][:5],'acc',sorted((round(x,1),a+i/2) for i,x in enumerate(ac))[::-1][:6])
    if n=='Danh3':
        for d in D[:50]: print(a+d['f']/2,'pel z %.2f y %.2f x %.2f'%(d['pel'][2],d['pel'][1],d['pel'][0]),'head z %.2f'%d['headp'][2],'tipB %.0f tipT %.0f'%(d['tipB'],d['tipT']),'feet z',d['zl'],d['zr'],'hold',round(d['dl'],1),round(d['dr'],1),'knee',round(d['kl']),round(d['kr']))
