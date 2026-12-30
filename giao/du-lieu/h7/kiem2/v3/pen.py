# in blender python for BVH. penetration by rays from limb axis
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys;sys.path.insert(0,DVK+'/anims/giao/tmp/h7/kiem2/v3')
from lib import *
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
import pickle
nm,ac=sys.argv[-2:];d=D[nm];B=list(d['bones']);bi={b:i for i,b in enumerate(B)}
N=len(d['co']);dom=d['I'][np.arange(N),d['W'].argmax(1)];dn=np.array(B)[dom]
tri=d['tri'];mat=d['mat'];matv=np.full(N,-1);matv[tri.ravel()]=np.repeat(mat,3)
def grp(pre):return np.array([x.startswith(pre) for x in dn])
sk=grp('skirt')&(matv==2);cp=grp('cape')&(matv==2)
cloth=sk|cp
print('cloth verts',sk.sum(),cp.sum(),'skirt nonCloth',(grp('skirt')&(matv!=2)).sum(),'cape nonCloth',(grp('cape')&(matv!=2)).sum())
# free = weight on cape/skirt high enough
cb=np.array([b.startswith(('skirt','cape')) for b in B]);cw=(d['W']*cb[d['I']]).sum(1)
limbs={}
for s in'lr':
    limbs['thigh_'+s]=(('thigh_twist_01_'+s,'thigh_half_'+s,'thigh_'+s,'calf_half_'+s,'calf_'+s),'thigh_'+s,'calf_'+s)
    limbs['calf_'+s]=(('thigh_'+s,'calf_'+s,'calf_half_'+s,'foot_'+s),'calf_'+s,'foot_'+s)
    limbs['foot_'+s]=(('foot_'+s,'ball_'+s,'calf_'+s),'foot_'+s,'ball_'+s)
    limbs['uarm_'+s]=(('upperarm_'+s,'upperarm_twist_01_'+s,'lowerarm_half_'+s,'lowerarm_'+s),'upperarm_'+s,'lowerarm_'+s)
    limbs['larm_'+s]=(('lowerarm_'+s,'lowerarm_half_'+s,'lowerarm_twist_01_'+s,'hand_'+s),'lowerarm_'+s,'hand_'+s)
    limbs['hand_'+s]=(('hand_'+s,)+tuple(f'{x}_0{i}_{s}' for x in('index','middle','ring','pinky') for i in(1,2,3)),'hand_'+s,'middle_02_'+s)
limbs['torso']=(('pelvis','spine_01','spine_02','chest'),'pelvis','neck')
al=np.arange(N)
ctri=tri[cloth[tri].all(1)];cset=np.unique(ctri)
ltri={};lset={}
for k,(bs,a,b) in limbs.items():
    q=np.isin(dn,bs)&~cloth;ltri[k]=tri[q[tri].all(1)]
    main=np.isin(dn,bs[:2] if k[0]!='t' or k=='torso' else bs[:3])
    lset[k]=np.unique(ltri[k])
use=np.unique(np.concatenate([cset]+list(lset.values())));rm=np.full(N,-1);rm[use]=np.arange(len(use))
def pose(S):return lbs(d,S,use)
def heads(P):return {b:P[bi[b],:3,3] for b in B}
def meas(X,H):
    r={}
    ct=BVHTree.FromPolygons(X.tolist(),rm[ctri].tolist())
    for k,(bs,a,b) in limbs.items():
        A,Bb=H[a],H[b]
        if k[:4]=='foot':Bb=Bb+(Bb-A)*.6
        ax=Bb-A;L=ax@ax
        lt=BVHTree.FromPolygons(X.tolist(),rm[ltri[k]].tolist())
        # 1 cloth vertices inside
        cid=rm[cset];Y=X[cid];t=(Y-A)@ax/L;foot=A+np.clip(t,0,1)[:,None]*ax;rad=np.linalg.norm(Y-foot,axis=1)
        R0=.35 if k=='torso' else .16
        ok=(t>.02)&(t<.98)&(rad<R0)&(rad>1e-4);out=np.zeros(N)
        for i in np.where(ok)[0]:
            u=(Y[i]-foot[i])/rad[i]
            h=lt.ray_cast(V(foot[i]+u*R0),V(-u),R0-rad[i])
            if h[0] is not None:out[cset[i]]=R0-h[3]-rad[i]
        # 2 limb verts poking through cloth
        lid=rm[lset[k]];Y=X[lid];t=(Y-A)@ax/L;foot=A+np.clip(t,0,1)[:,None]*ax;rad=np.linalg.norm(Y-foot,axis=1);ok=(t>0)&(t<1)&(rad>1e-3);o2=np.zeros(N)
        for i in np.where(ok)[0]:
            u=(Y[i]-foot[i])/rad[i];h=ct.ray_cast(V(foot[i]),V(u),float(rad[i]))
            if h[0] is not None:o2[lset[k][i]]=rad[i]-h[3]
        r[k]=(out,o2)
    return r
Hr={b:np.linalg.inv(np.array(d['P_Chuoi'][0][bi[b]]))for b in[]}
# rest: heads from S^-1 P
R=np.linalg.inv(np.linalg.inv(d['P_Chuoi'][0])@d['S_Chuoi'][0]);X0=d['co'][use];H0={b:R[bi[b],:3,3] for b in B}
rest=meas(X0,H0);print('rest',{k:(int((v[0]>.005).sum()),int((v[1]>.005).sum())) for k,v in rest.items()})
res=[]
st=2 if ac=='Chuoi' else 1
for f in range(0,len(d['S_'+ac]),st):
    m=meas(pose(d['S_'+ac][f]),heads(d['P_'+ac][f]));row={}
    for k,(o1,o2) in m.items():
        e1=np.where(rest[k][0]>.003,0,o1);e2=np.where(rest[k][1]>.003,0,o2)
        s1=e1*sk;c1=e1*cp
        row[k]=(int((s1>.005).sum()),s1.max()*1e3,int((c1>.005).sum()),c1.max()*1e3,int((e2>.005).sum()),e2.max()*1e3)
    res.append((f,row))
pickle.dump(res,open(DVK+f'/anims/giao/tmp/h7/kiem2/v3/pen_{nm}_{ac}.pkl','wb'))
