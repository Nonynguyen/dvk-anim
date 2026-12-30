import numpy as np
for n in ('riu_v3','riu'):
    z=np.load(f'anims/riu/tmp/vong/{n}.npz'); M=z['m']; S=int(z['sub']); H=np.array([(M[int((50+t)*S)]@np.array([0,0,.63,1]))[:3] for t in np.arange(17.5,25.6,.25)]); L=np.linalg.norm(np.diff(H,axis=0),axis=1).sum(); c=np.array([.15,-.2]); print(n,'quang duong mui riu',L.round(2),'tam xa nhat',np.linalg.norm(H[:,:2]-c,axis=1).max().round(2),'be ngang',np.ptp(H[:,0]).round(2),'cao tb/min',H[6:26,2].mean().round(2),H[6:26,2].min().round(2))
