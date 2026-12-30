import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy
for s in bpy.data.scenes: print('SCENE', s.name, [(o.name, len(o.data.polygons)) for o in s.objects if o.type=='MESH'])
d=bpy.data.scenes.get('GIAO')
import numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=DVK+"/models/giao/fbx/SM_GiaoVong.fbx"); o=[q for q in bpy.data.objects if q.type=='MESH'][0]
np.savez(DVK+"/anims/giao/tmp/luoi3d.npz",V=np.array([(o.matrix_world@v.co)[:] for v in o.data.vertices])*100,F=np.array([p.vertices[:] for p in o.data.polygons]))
