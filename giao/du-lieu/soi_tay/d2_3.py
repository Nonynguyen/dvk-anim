import numpy as np
D=np.load('d_3.npz'); N=list(D['names']); P=D['P']; S=D['S']; rest=D['rest']; tail=D['tail']
u=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9); dt=lambda a,b:(a*b).sum(-1); dg=np.degrees
PP=np.concatenate([rest[None],P]); SS=np.concatenate([np.eye(4)[None],S])
h=lambda n:PP[:,N.index(n),:3,3]
def tl(n):
    i=N.index(n); L=(np.linalg.inv(rest[i])@np.r_[tail[i],1]); return (PP[:,i]@L)[:,:3]
out={}
def blocks(m):
    r=[];k=None
    for i,x in enumerate(m):
        if x and k is None:k=i
        if not x and k is not None:r.append((k,i-1));k=None
    if k is not None:r.append((k,len(m)-1))
    return r
for s in 'rl':
    U,E,H=h('upperarm_'+s),h('lowerarm_'+s),h('hand_'+s); a=u(H-E); f=u(h('middle_01_'+s)-H); t=h('index_01_'+s)-h('pinky_01_'+s); t=u(t-f*dt(t,f)[:,None]); p=np.cross(t,f) if s=='r' else np.cross(f,t)
    # check palm sign with curl of fingers in rest
    if s=='r' or 1: print(s,'palm rest',p[0].round(2),'curl check',dt(u(tl('middle_03_'+s)-h('middle_01_'+s))[0],p[0]).round(2),'thumb rest',t[0].round(2), 'thumbbone side',dt(u(tl('thumb_03_'+s)-H)[0],t[0]).round(2))
    fl=dg(np.arctan2(-dt(a,p),dt(a,f))); rd=dg(np.arcsin(-dt(a,t))); tot=dg(np.arccos(np.clip(dt(a,f),-1,1)))
    # swing-free hand
    def sw(v):
        ax=np.cross(f,a); si=np.linalg.norm(ax,axis=1); k=ax/np.maximum(si,1e-9)[:,None]; th=np.arctan2(si,dt(f,a)); return v*np.cos(th)[:,None]+np.cross(k,v)*np.sin(th)[:,None]+k*(dt(k,v)*(1-np.cos(th)))[:,None]
    g=U-E; bend=180-dg(np.arccos(np.clip(dt(u(g),a),-1,1))); g=u(g-a*dt(g,a)[:,None]); sup=dg(np.arctan2(dt(sw(p),g),dt(sw(t),g)))
    # rig twist hand vs lowerarm relative to rest
    def tw(ch,pa,ax):
        i,j=N.index(ch),N.index(pa); L=np.linalg.inv(PP[:,j,:3,:3])@PP[:,i,:3,:3]; r0=L[0]; Rr=L@r0.T; q0=1+np.trace(Rr,axis1=1,axis2=2); v=np.stack([Rr[:,2,1]-Rr[:,1,2],Rr[:,0,2]-Rr[:,2,0],Rr[:,1,0]-Rr[:,0,1]],1); 
        return dg(2*np.arctan2(v@ax,q0)+np.pi)%360-180
    la0=np.linalg.inv(rest[N.index('lowerarm_'+s),:3,:3])@a[0]; tws=tw('hand_'+s,'lowerarm_'+s,la0); twb=tw('lowerarm_twist_01_'+s,'lowerarm_'+s,la0); el=tw('lowerarm_'+s,'upperarm_'+s,la0)
    ua0=np.linalg.inv(rest[N.index('chest'),:3,:3])@u(E-U)[0]; ht=tw('upperarm_'+s,'chest',ua0)
    # hinge: flexion dir in lowerarm local versus rest
    gl=np.einsum('nji,nj->ni',PP[:,N.index('lowerarm_'+s),:3,:3],g); hinge=dg(np.arccos(np.clip(gl@gl[0],-1,1)))
    # shaft
    Z=SS[:,:3,2]; O=SS[:,:3,3]; T=(h('index_01_'+s)+h('pinky_01_'+s)+H)/3; r=O-T; r=r-Z*dt(r,Z)[:,None]; dist=np.linalg.norm(r,axis=1); pf=dt(u(r),p); tt=dt(t,Z); gp=dt(T-O,Z)
    # wrap angle for middle & index
    def ang(X):
        q=X-O; q=q-Z*dt(q,Z)[:,None]; return q
    seq=[ang(h('middle_0%d_'%k+s)) for k in (1,2,3)]+[ang(tl('middle_03_'+s))]
    wr=np.zeros(len(PP))
    for x,y in zip(seq,seq[1:]): wr+=dg(np.arctan2(dt(np.cross(x,y),Z),dt(x,y)))
    fmin=np.min([np.linalg.norm(x,axis=1) for x in seq],0); tipd=np.linalg.norm(seq[-1],axis=1)
    thq=ang(tl('thumb_03_'+s)); thd=np.linalg.norm(thq,axis=1)
    out[s]=dict(fl=fl,rd=rd,tot=tot,sup=sup,tws=tws,twb=twb,bend=bend,ht=ht,hinge=hinge,dist=dist*100,pf=pf,tt=tt,gp=gp,wr=wr,tipd=tipd*100,thd=thd*100)
    q=out[s]; print('REST',{k:round(float(v[0]),1) for k,v in q.items()}); q={k:v[1:] for k,v in q.items()}; out[s]=q; hold=(q['dist']<6)
    print('hold',blocks(hold)); print('  f  flex  rad  tot  sup twist twB bend shTw hinge dist palmF thumbTip gpos wrap tipD thD')
    for i in range(0,217,4): print('%3d %5.0f %4.0f %4.0f %5.0f %5.0f %4.0f %4.0f %5.0f %4.0f %5.1f %5.2f %5.2f %6.2f %5.0f %4.1f %4.1f'%(i,*[q[k][i] for k in ('fl','rd','tot','sup','tws','twb','bend','ht','hinge','dist','pf','tt','gp','wr','tipd','thd')]), '' if hold[i] else 'free')
    for nm,m in dict(ext65=q['fl']<-65,ext45=q['fl']<-45,flex75=q['fl']>75,rad20=q['rd']>20,rad35=q['rd']>35,uln35=q['rd']<-35,sup90=q['sup']>90,pron90=q['sup']<-90,twist90=abs(q['tws'])>90,sh90=abs(q['ht'])>90,hinge=q['hinge']>10,palmaway=(q['pf']<.5)&hold,bend_lt=q['bend']<8).items():
        print(nm,[(b,'H' if hold[b[0]:b[1]+1].mean()>.5 else 'free', {k:(int(q[k][b[0]:b[1]+1].min()),int(q[k][b[0]:b[1]+1].max())) for k in (['rd'] if 'rad' in nm or 'uln' in nm else ['fl'] if 'ext' in nm or 'flex' in nm else ['sup','tws','bend'] if '90' in nm else ['pf'])}) for b in blocks(m)])
    HR=np.einsum('nji,njk->nik',P[:,N.index('lowerarm_'+s),:3,:3],P[:,N.index('hand_'+s),:3,:3]); d=np.einsum('nji,njk->nik',HR[:-1],HR[1:]); w=dg(np.arccos(np.clip((np.trace(d,axis1=1,axis2=2)-1)/2,-1,1))); wl={}
    print('hand-vs-forearm deg/frame >12',[(i,i+1,int(w[i])) for i in np.where(w>12)[0]],'median',np.median(w).round(1))
    for n in('lowerarm_','upperarm_','hand_'):
        X=P[:,N.index(n+s),:3,:3]; d=np.einsum('nji,njk->nik',X[:-1],X[1:]); w=dg(np.arccos(np.clip((np.trace(d,axis1=1,axis2=2)-1)/2,-1,1))); print(n,'world >20',[(i+1,int(w[i])) for i in np.where(w>20)[0]])
np.savez('out_3.npz',**{s+k:v for s in out for k,v in out[s].items()})
