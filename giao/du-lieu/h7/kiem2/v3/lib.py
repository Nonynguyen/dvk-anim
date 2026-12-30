import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np
D={k:dict(np.load(DVK+f'/anims/giao/tmp/h7/kiem2/v3/{k}.npz')) for k in('new','old')}
def lbs(d,S,idx):
    c=np.c_[d['co'][idx],np.ones(len(idx))];I=d['I'][idx];W=d['W'][idx]
    M=np.einsum('vk,vkij->vij',W,S[I]);return np.einsum('vij,vj->vi',M,c)[:,:3]
