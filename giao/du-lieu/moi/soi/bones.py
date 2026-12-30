import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,numpy as np
from mathutils import Vector as V
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; sk=bpy.data.objects['SK_NuHiepSi']; sk.hide_viewport=True; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong'))
N=[b.name for b in arm.pose.bones if not b.name.startswith(('skirt','cape'))]; o={'N':np.array(N)}
print('CK scene fps',sc.render.fps,'nbones',len(N),[ (a.name,tuple(a.frame_range)) for a in bpy.data.actions])
for a in ('Chuoi','Danh1','Danh2','Danh3','Mua','Ve1','Ve2','Vao3'):
    for ob,n in((arm,a),(rx,'Giao_'+a)): A=bpy.data.actions[n]; ob.animation_data.action=A; ob.animation_data.action_slot=A.slots[0]
    P=[];S=[]
    for f in range(int(bpy.data.actions[a].frame_range[1])+1):
        sc.frame_set(f); W=arm.matrix_world; P.append([np.array(W@arm.pose.bones[n].matrix) for n in N]); M=rx.matrix_world; S.append([list(M@V((0,0,1.0016))),list(M@V((0,0,-1.8485))),list(M@V((1,0,0))-M.translation)])
    o[a]=np.array(P);o['S'+a]=np.array(S)
np.savez(DVK+'/anims/giao/tmp/moi/soi/b.npz',**o)
