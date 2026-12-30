import numpy as np
D=np.load('d.npz');N=list(D['names']);P=D['P'];S=D['S'];rest=D['rest'];tail=D['tail'];o=np.load('out.npz')
u=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9); dt=lambda a,b:(a*b).sum(-1); dg=np.degrees
h=lambda n:P[:,N.index(n),:3,3]; r0=lambda n:rest[N.index(n),:3,3]
CR=P[:,N.index('chest'),:3,:3]@rest[N.index('chest'),:3,:3].T   # chest rot from rest; body axes: -X right, -Y fwd, Z up
pe=h('pelvis');ne=h('neck'); ax=u(ne-pe); aL=np.linalg.norm(ne-pe,axis=1)
RI=u(np.einsum('nij,j->ni',CR,[-1.,0,0])); RI=u(RI-ax*dt(RI,ax)[:,None]); FW=np.cross(ax,RI); FW*=np.sign(dt(FW,np.einsum('nij,j->ni',CR,[0,-1.,0])))[:,None]
def rodr(v,k,th): return v*np.cos(th)[...,None]+np.cross(k,v)*np.sin(th)[...,None]+k*(dt(k,v)*(1-np.cos(th)))[...,None]
def ell(X,i):
    r=X-pe[i];hh=dt(r,ax[i]);d=r-ax[i]*np.clip(hh,-.1,aL[i])[...,None];q=np.sqrt((dt(d,RI[i])/.19)**2+(dt(d,FW[i])/.175)**2);return np.where((hh<aL[i]-.02)&(hh>-.2),q,9)
def shtw(uv,g,i,s):   # humeral rotation: minimal swing from rest upperarm dir, then angle of actual flexion dir vs swung rest flexion dir. uv,g world -> body
    U0=u(r0('lowerarm_'+s)-r0('upperarm_'+s)); f0=u(r0('hand_'+s)-r0('lowerarm_'+s)); q0=np.array([0,-1.,0]); q0=u(q0-U0*dt(q0,U0))
    a=uv@CR[i]; b=g@CR[i]; k=np.cross(np.broadcast_to(U0,a.shape),a); sn=np.linalg.norm(k,axis=-1); k=k/np.maximum(sn,1e-9)[...,None]; q=rodr(np.broadcast_to(q0,a.shape),k,np.arctan2(sn,dt(a,U0))); b=u(b-a*dt(b,a)[...,None])
    return dg(np.arctan2(dt(np.cross(q,b),a),dt(q,b)))*(1 if s=='r' else -1)   # + : see sign note
res={}
for s,DX in [('r',d) for d in (.0,.1,.2,.3)]:
    print('SHIFT fwd',DX)
    U,E,H=h('upperarm_'+s),h('lowerarm_'+s),h('hand_'+s); la=np.linalg.norm(E-U,axis=1).mean(); lb=np.linalg.norm(H-E,axis=1).mean()
    a=u(H-E); uv=u(E-U); g=u(a-uv*dt(a,uv)[:,None]); hold=o[s+'dist']<6
    cur=np.array([shtw(uv[i],g[i],i,s) for i in range(217)])
    cr=u(E-(U+u(H-U)*dt(E-U,u(H-U))[:,None])); print(s,'f, humeral rot, elbow dir (right,fwd,up in torso), wrist pos rel shoulder(right,fwd,up)')
    for i in []:
        if hold[i]:
            c=CR[i].T@cr[i]; w=CR[i].T@(H-U)[i]; print('  ',i,int(cur[i]),(-c[0].round(1),-c[1].round(1),c[2].round(1)),(-w[0].round(2),-w[1].round(2),w[2].round(2)), 'inside torso q elbow..wrist',[float(ell(E[i]*(1-k)+H[i]*k,i).round(2)) for k in (0,.33,.66,1)])
    print(' torso penetration forearm q<.8',[i for i in range(217) if min(ell(E[i]*(1-k)+H[i]*k,i) for k in (0,.2,.4,.6,.8,1))<.8]); print(' upperarm distal q<.8',[i for i in range(217) if min(ell(E[i]*(1-k)+U[i]*k,i) for k in (0,.2,.4))<.8])
    # search
    G_=(np.array([-0.6674251,-0.0961316,1.1994239])-r0('hand_r')); G_=G_*np.array([1 if s=='r' else -1,1,1]); fd=u(r0('middle_01_'+s)*0+tail[N.index('hand_'+s)]-r0('hand_'+s)); a0=np.array([0,-1.,0]); a0=u(a0-fd*dt(a0,fd)); Rn=np.stack([a0,fd,np.cross(a0,fd)],1)
    HR=np.einsum('nij,kj->nik',P[:,N.index('hand_'+s),:3,:3],rest[N.index('hand_'+s),:3,:3]); gp=H+np.einsum('nij,j->ni',HR,G_); Z=S[:,:3,2];O=S[:,:3,3]; gp=O+Z*dt(gp-O,Z)[:,None]+np.einsum('nij,j->ni',CR,[0,-1.,0])*DX; H=H+np.einsum('nij,j->ni',CR,[0,-1.,0])*DX
    p0=u(np.cross(a0,fd)*(1 if s=='r' else -1)); 
    ph=np.radians(np.arange(0,360,10)); out=[]
    for i in range(217):
        if not hold[i]: out.append(None);continue
        rr=[]
        for sg in (1,-1):
            z=Z[i]*sg
            fl=np.repeat(np.radians([-45,-25,0,25,45]),36); sw=np.tile(ph,5); W=np.repeat(H[i][None],180,0)
            for it in range(12):
                v=W-U[i];L=np.linalg.norm(v,axis=1);n=v/L[:,None];Lc=np.minimum(L,(la+lb)*.995); Wc=U[i]+n*Lc[:,None]; k=(la*la+Lc*Lc-lb*lb)/(2*la*Lc); hh=la*np.sqrt(np.maximum(0,1-np.clip(k,-1,1)**2)); x=u(np.cross(n,[0,0,1.]));y=np.cross(x,n); El=U[i]+n*(la*k)[:,None]+hh[:,None]*(x*np.cos(sw)[:,None]+y*np.sin(sw)[:,None])
                e=u(Wc-El); f1=u(e-z*dt(e,z)[:,None]); f1=rodr(f1,np.broadcast_to(z,f1.shape),fl); 
                Hm=np.stack([np.broadcast_to(z,f1.shape),f1,np.cross(np.broadcast_to(z,f1.shape),f1)],2)@Rn.T
                Wn=gp[i]-np.einsum('nij,j->ni',Hm,G_); W=.5*W+.5*Wn
            miss=np.linalg.norm(Wn-Wc,axis=1)
            f=np.einsum('nij,j->ni',Hm,fd); t=np.einsum('nij,j->ni',Hm,a0); p=np.einsum('nij,j->ni',Hm,p0)
            # palm sign: p0 should point like GR
            if G_@p0<0: p=-p
            flx=dg(np.arctan2(-dt(e,p),dt(e,f))); rd=dg(np.arcsin(-dt(e,t))); kk=np.cross(f,e);sn=np.linalg.norm(kk,axis=1);kk=kk/np.maximum(sn,1e-9)[:,None];th=np.arctan2(sn,dt(f,e)); p2,t2=rodr(p,kk,th),rodr(t,kk,th)
            g=u((U[i]-El)-e*dt(U[i]-El,e)[:,None]); sup=dg(np.arctan2(dt(p2,g),dt(t2,g))); hu=u(El-U[i]); gg=u(e-hu*dt(e,hu)[:,None]); ht=np.array(shtw(hu,gg,i,s))
            pen=np.min([ell(El*(1-q)+Wc*q,i) for q in (0,.33,.66,1)],0)
            ex=lambda v,lo,hi:np.maximum(0,v-hi)+np.maximum(0,lo-v)
            c=ex(sup,-85,90)+ex(flx,-60,70)+ex(rd,-55,40)+ex(ht,-90,90)*.7+np.maximum(0,.95-pen)*150+np.maximum(0,miss-.02)*400+.05*abs(sup)+.04*abs(ht)+.05*abs(flx)+.05*abs(rd)
            j=c.argmin(); rr.append((round(float(c[j]),1),int(sup[j]),int(flx[j]),int(rd[j]),int(ht[j]),round(float(pen[j]),2),round(float(miss[j]*100),1),np.round(np.r_[dt(u(El[j]-(U[i]+Wc[j])/2),RI[i]),dt(u(El[j]-(U[i]+Wc[j])/2),FW[i]),dt(u(El[j]-(U[i]+Wc[j])/2),ax[i])],1).tolist(),float(c[abs(fl)<.01].min().round(1))))
        out.append(rr)
    res[s]=out
    print(' best over elbow swivel: cost,sup,flex,rad,humeral,torso q,miss cm,elbowdir(R,F,U)  | THUMB->TIP || THUMB->BUTT')
    for i in (36,78,120):
        if out[i]: print('  ',i,out[i][0],'||',out[i][1])
    ct=np.array([r[0][0] if r else np.nan for r in out]); cb=np.array([r[1][0] if r else np.nan for r in out]); 0
    print('frames>15 tip',[int((ct[a:b]>15).sum()) for a,b in((30,48),(70,86),(100,128))],'butt',[int((cb[a:b]>15).sum()) for a,b in((30,48),(70,86),(100,128))])
    for a_,b_ in [(0,20),(20,30),(30,48),(48,60),(60,70),(70,86),(86,92),(92,100),(100,128),(128,141),(141,165),(165,172),(170,180),(180,192),(192,217)]:
        if np.isfinite(ct[a_:b_]).sum()>2: print('  mean cost',a_,b_-1,'tip %.0f max %.0f | butt %.0f max %.0f'%(np.nanmean(ct[a_:b_]),np.nanmax(ct[a_:b_]),np.nanmean(cb[a_:b_]),np.nanmax(cb[a_:b_])))
