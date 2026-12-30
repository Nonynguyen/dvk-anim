import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,numpy as np
bpy.ops.wm.open_mainfile(filepath=DVK+'/models/giao/blender/Giao_Mau.blend')
for n in ('SM_GiaoVong','SM_GiaoVong_LOD1','SM_GiaoVong_LOD2'):
    o=bpy.data.objects[n]; a=np.empty(len(o.data.vertices)*3,'f'); o.data.vertices.foreach_get('co',a); a=a.reshape(-1,3); r=np.hypot(a[:,0],a[:,1]); u=1 if np.ptp(a[:,2])>10 else 100; a=a*u; r=r*u
    m=(a[:,2]<-15)&(a[:,2]>-118); print('ZZ',n,'don vi',u,a[:,2].min().round(2),a[:,2].max().round(2),sorted({(round(float(z),1),round(float(q),2)) for z,q in zip(a[m,2],r[m])})[:90])
