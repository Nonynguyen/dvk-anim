import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy
bpy.context.scene.name='GIAO'
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
exec(open(DVK+"/models/giao/script/giao_02_low.py",encoding='utf-8').read(),{})
exec(open(DVK+"/models/giao/script/giao_06_export.py",encoding='utf-8').read(),{})
