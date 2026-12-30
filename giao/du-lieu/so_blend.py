import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,hashlib,numpy as np
for f in ('models/giao/blender/Giao.blend','models/giao/blender/Giao_phien_0618.blend','models/giao/blender/Giao_Mau.blend','anims/giao/tmp/Giao_Mau_autosave_0631.blend'):
    bpy.ops.wm.open_mainfile(filepath=DVK+'/'+f); print('SO',f,bpy.data.filepath)
    for o in sorted(bpy.data.objects,key=lambda o:o.name):
        h=''
        if o.type=='MESH': a=np.empty(len(o.data.vertices)*3,'f'); o.data.vertices.foreach_get('co',a); u=np.empty(len(o.data.loops)*2,'f'); o.data.uv_layers[0].uv.foreach_get('vector',u) if o.data.uv_layers else 0; h=(len(a)//3,len(o.data.polygons),hashlib.md5(a.tobytes()).hexdigest()[:8],hashlib.md5(u.tobytes()).hexdigest()[:8])
        print('SO  ',o.name,o.type,h,[round(v,3) for r in o.matrix_world for v in r][3::4],o.hide_get() if o.name in bpy.context.view_layer.objects else '-',[m.name for m in o.data.materials] if h else '')
