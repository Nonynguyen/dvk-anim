import numpy as np
D=np.load('d_3.npz');N=list(D['names']);P=D['P'];S=D['S'];R=D['rest'];o=np.load('out_3.npz');u=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True);h=lambda n:P[:,N.index(n),:3,3]
def rod(v,k,t):return v*np.cos(t)[:,None]+np.cross(k,v)*np.sin(t)[:,None]+k*((k*v).sum(1)*(1-np.cos(t)))[:,None]
Z=S[:,:3,2];O=S[:,:3,3]
for s in 'rl':
    H,E,U=h('hand_'+s),h('lowerarm_'+s),h('upperarm_'+s);a=u(H-E);f=u(h('middle_01_'+s)-H);t=h('index_01_'+s)-h('pinky_01_'+s);t=u(t-f*(t*f).sum(1)[:,None]);p=np.cross(t,f) if s=='r' else np.cross(f,t)
    pr=lambda v:u(v-Z*(v*Z).sum(1)[:,None]);x,y=pr(f),pr(a);th=np.arctan2((np.cross(x,y)*Z).sum(1),(x*y).sum(1))
    rel=H-O;rel=rel-Z*(rel*Z).sum(1)[:,None];sh=np.linalg.norm(rod(rel,Z,th)-rel,axis=1)*100
    f2,p2,t2=[rod(v,Z,th) for v in(f,p,t)];tot=np.degrees(np.arccos(np.clip((f2*a).sum(1),-1,1)))
    k=np.cross(f2,a);n=np.linalg.norm(k,axis=1);k=k/n[:,None];q=np.arctan2(n,(f2*a).sum(1));g=U-E;g=u(g-a*(g*a).sum(1)[:,None]);sup=np.degrees(np.arctan2((rod(p2,k,q)*g).sum(1),(rod(t2,k,q)*g).sum(1)))
    print(s,'frame: hand off forearm about shaft, tot now->after, forearm roll now->after, wrist shift cm')
    for i in ([22,23,24,25,26,27,28,30,46,55,60,96,100,104,106,109,112,115,118,122,126,128,129,130,131] if s=='r' else [146,148,150,152,162,164,165,166,167,168]): print('  ',i,int(np.degrees(th[i])),int(o[s+'tot'][i]),'->',int(tot[i]),'|',int(o[s+'sup'][i]),'->',int(sup[i]),'|',round(float(sh[i]),1))
A=P[:,:,:3,:3]
for n in ('upperarm_r','lowerarm_r','hand_r','upperarm_l','hand_l','chest'):
    i=N.index(n)
    for v,X in (('old',np.load('d.npz')['P']),('new',P)):
        d=X[0,i,:3,:3].T@X[216,i,:3,:3];print(n,v,'frame0 vs 216 deg',int(np.degrees(np.arccos((np.trace(d)-1)/2))),'cm',round(float(np.linalg.norm((X[0,i,:3,3]-X[0,1,:3,3])-(X[216,i,:3,3]-X[216,1,:3,3]))*100),1))
