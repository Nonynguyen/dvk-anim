import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys;sys.path.insert(0,DVK+'/anims/giao/tmp/h7/kiem2/v3')
from lib import *
from mathutils.bvhtree import BVHTree
nm=sys.argv[-1];d=D[nm];B=d['bones'];N=len(d['co']);dn=B[d['I'][np.arange(N),d['W'].argmax(1)]];mv=np.full(N,-1);mv[d['tri'].ravel()]=np.repeat(d['mat'],3)
q=lambda p:np.any([np.char.startswith(dn,x) for x in p],axis=0)
g={'cape':q(['cape'])&(mv==2),'skirt':q(['skirt'])&(mv==2),'calffootL':q(['calf_l','foot_l','ball_l']),'calffootR':q(['calf_r','foot_r','ball_r'])}
T={k:d['tri'][v[d['tri']].all(1)] for k,v in g.items()};use=np.unique(np.concatenate(list(T.values())));rm=np.full(N,-1);rm[use]=np.arange(len(use))
for ac in('Chuoi','Ve1','Ve2','Ve3','Vao4'):
    o=[]
    for f in range(0,len(d['S_'+ac]),2 if ac=='Chuoi' else 1):
        X=lbs(d,d['S_'+ac][f],use).tolist();b={k:BVHTree.FromPolygons(X,rm[t].tolist()) for k,t in T.items()}
        # number of distinct skirt/cape tris hit
        o.append((f,len({j for _,j in b['cape'].overlap(b['skirt'])}),*[len({j for _,j in b[l].overlap(b[c])}) for c in('skirt','cape') for l in('calffootL','calffootR')]))
    o=np.array(o)
    for i,l in enumerate(('cape-skirt','Lfoot-skirt','Rfoot-skirt','Lfoot-cape','Rfoot-cape'),1):
        w=np.argsort(-o[:,i])[:12];print(nm,ac,l,'mean %.1f frames hit %.0f%%'%(o[:,i].mean(),(o[:,i]>0).mean()*100),[(int(o[j,0]),int(o[j,i])) for j in w])
