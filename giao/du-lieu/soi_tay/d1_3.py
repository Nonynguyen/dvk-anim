import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, numpy as np, json
R=DVK+"/anims/giao/tmp/soi_tay/"
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; sk=bpy.data.objects['SK_NuHiepSi']; rx=next(o for o in bpy.data.objects if o.name.startswith('SM_GiaoVong'))
for o in bpy.data.objects: print(o.name,o.type,o.parent and o.parent.name,[(m.type,m.show_viewport) for m in o.modifiers])
B=arm.data.bones; print([b.name for b in B])
names=[b.name for b in B]
print('rest', {n:[tuple(round(x,3) for x in B[n].head_local),tuple(round(x,3) for x in B[n].tail_local)] for n in names if n.endswith(('_r')) and not n.startswith(('skirt','thigh','calf','foot'))})
print('Sword',[(n,tuple(B[n].head_local),tuple(B[n].tail_local)) for n in names if 'word' in n])
rest=np.array([np.array(B[n].matrix_local) for n in names]); tail=np.array([list(B[n].tail_local) for n in names])
co=np.array([v.co for v in rx.data.vertices]); print('spear bounds',co.min(0),co.max(0))
for z in np.arange(-1.8,1,.2):
    m=abs(co[:,2]-z)<.06; 
    if m.any(): print(round(z,2),'r',np.hypot(co[m,0],co[m,1]).max().round(4))
for o in bpy.data.objects:
    for m in o.modifiers: m.show_viewport=False
P=[];S=[]
for f in range(sc.frame_start,sc.frame_end+1):
    sc.frame_set(f); P.append([np.array(arm.matrix_world@arm.pose.bones[n].matrix) for n in names]); S.append(np.array(rx.matrix_world))
np.savez(R+'d_3.npz',names=names,rest=rest,tail=tail,P=np.array(P),S=np.array(S)); print(np.array(P).shape, np.array(arm.matrix_world))
# mesh verts in rest of each hand
vg={g.index:g.name for g in sk.vertex_groups}; 
co=np.array([v.co for v in sk.data.vertices]); W={}
dom=[ (vg[max(v.groups,key=lambda g:g.weight).group] if v.groups else '') for v in sk.data.vertices]; np.savez(R+'m_3.npz',co=co,dom=dom); print(sk.matrix_world)
