import numpy as np
d=np.load('b.npz');N=list(d['N']);S=dict(Danh1=160,Danh2=187,Danh3=233,Mua=270,Ve1=0,Ve2=0,Vao3=0)
for n,a in S.items():
    if a: 
        i=(a-160)*2; L=len(d[n]); P,Q=d[n][:,:,:3,3],d['Chuoi'][i:i+L,:,:3,3]; m=min(len(P),len(Q));print(n,'vs Chuoi max diff cm (shape incl offset)',np.abs((P[:m]-P[:1,[0]])-(Q[:m]-Q[:1,[0]])).max().round(4)*100)
    r=[]
    X=d['S'+n]
    J=dict(tip=X[:,0],butt=X[:,1]); 
    for b in ('pelvis','head','hand_l','hand_r','lowerarm_l','lowerarm_r','calf_l','calf_r','foot_l','foot_r','ball_l','ball_r','middle_01_l','middle_01_r'): J[b]=d[n][:,N.index(b),:3,3]
    for k,p in J.items():
        # jerk-like glitch: velocity sign reversal
        v=np.diff(p,axis=0)*100
        for i in range(1,len(p)-1):
            s=np.linalg.norm(v[i]-v[i-1])
            r.append((s,np.linalg.norm(v[i-1]),np.linalg.norm(v[i]),a+i/2,k))
    r.sort(reverse=True); seen=set();o=[]
    for s,u,w,t,k in r:
        if (k,round(t)) in seen: continue
        seen.add((k,round(t)));o.append(f'{k}@{t}: dv{s:.0f} ({u:.0f}>{w:.0f})')
        if len(o)==26:break
    print('==',n,'\n  '.join([' | '.join(o[i:i+7]) for i in range(0,26,7)]))
