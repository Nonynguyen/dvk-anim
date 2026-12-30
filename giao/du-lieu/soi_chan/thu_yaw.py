# rebuild LEGD from g4_ghep2 with other pelvis yaw, test leg axis distance. no blender
import json,numpy as np
D=json.load(open('../vid/d.json',encoding='utf-8'));ii=[i for i,f in enumerate(D['f']) if f<=133 and f!=63];F=np.array([D['f'][i] for i in ii],float);K2=np.array(D['k'],float)[ii];Y0=-np.array(D['yaw'],float)[ii];N=len(F)
l1,l2=np.linalg.norm([.043,.015,-.415]),np.linalg.norm([.019,.025,-.41]);P=lambda j:K2[:,j-5];Zw=lambda d:np.c_[d[:,0],np.zeros(len(d)),-d[:,1]]
def rot(v,a):a=np.radians(a);c,s=np.cos(a),np.sin(a);return np.stack([c*v[...,0]-s*v[...,1],s*v[...,0]+c*v[...,1],v[...,2]],-1)
def do(a,b,L):d=Zw(P(b)-P(a))/L;l=np.linalg.norm(d,axis=1);q=np.minimum(1,l*1.03);d=d/np.maximum(l,1e-6)[:,None]*q[:,None];return d,np.sqrt(1-q**2)
def vit(C,X,w):
    a=C[0].copy();bk=[]
    for i in range(1,N):tr=((X[i-1][:,None]-X[i][None])**2).sum((-1,-2))*w/max(1,F[i]-F[i-1]);q=a[:,None]+tr;bk.append(q.argmin(0));a=q.min(0)+C[i]
    o=[int(a.argmin())]
    for b in bk[::-1]:o.append(int(b[o[-1]]))
    return np.array(o[::-1])
def seg(a,b,c,d):s=np.linspace(0,1,41)[:,None];return np.linalg.norm((a+(b-a)*s)[:,None]-(c+(d-c)*s)[None],axis=-1).min()*100
def run(YAW,t):
    fwd=rot(np.tile([0,-1.,0],(N,1)),YAW);right=rot(np.tile([-1.,0,0],(N,1)),YAW);L={}
    for s,h,k,a in(('r',12,14,16),('l',11,13,15)):
        d1,z1=do(h,k,151);d2,z2=do(k,a,139);X=[];C=[];side=right if s=='r' else -right
        for s1 in(1,-1):
            for s2 in(1,-1):
                u,v=d1.copy(),d2.copy();u[:,1],v[:,1]=z1*s1,z2*s2;kn=u*l1;an=kn+v*l2;bend=((kn-an/2)*fwd).sum(1);lat=(an*side).sum(1);back=(u*fwd).sum(1)
                C.append(12*np.maximum(0,.02-bend)+3*np.maximum(0,-.12-lat)+2*np.maximum(0,lat-.55)+1.5*np.maximum(0,-.45-back)+.6*np.maximum(0,-(kn*side).sum(1)-.05));X.append(np.stack([rot(u,-YAW),rot(v,-YAW)],1))
        C,X=np.array(C).T,np.array(X).transpose(1,0,2,3);o=vit(C,X,.5);L[s]=X[np.arange(N),o]
    print(t)
    for i in range(N):
        if 60<=F[i]<=78:
            h={'r':np.array([-.1,0,0]),'l':np.array([.1,0,0])};K={s:h[s]+L[s][i,0]*l1 for s in'lr'};A={s:K[s]+L[s][i,1]*l2 for s in'lr'};m={}
            m=min(seg(p,q,r,w) for p,q in((h['l'],K['l']),(K['l'],A['l'])) for r,w in((h['r'],K['r']),(K['r'],A['r'])))
            g=lambda s:'thigh fwd %4d side %4d | shin fwd %4d side(out+) %4d knee %3d'%tuple([np.degrees(np.arctan2(-L[s][i,0,1],-L[s][i,0,2])),np.degrees(np.arcsin(L[s][i,0,0]*(1 if s=='l' else -1))),np.degrees(np.arcsin(-L[s][i,1,1])),np.degrees(np.arcsin(L[s][i,1,0]*(1 if s=='l' else -1))),np.degrees(np.arccos(np.clip(L[s][i,0]@L[s][i,1],-1,1)))])
            print(int(F[i]),'yaw',round((YAW[i]+180)%360-180),'axis gap cm %.1f'%m,'L',g('l'),'R',g('r'))
run(Y0,'--- current yaw')
Y=Y0.copy();T={62:-95,65:-45,66:5,67:15,69:25,70:25,72:15,74:15,76:35,77:80}
for f,y in T.items():
    i=int(np.where(F==f)[0][0]);Y[i]=Y0[i]+((y-Y0[i]+180)%360-180)
run(Y,'--- pelvis yaw hand-set')
