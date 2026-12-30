import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys; sys.path.insert(0,'models/giao/script'); import giao_10_painter as P
print(P.L.q('''g=w.grab(); g.save(params["f"]); result=[g.width(),g.height(),w.isVisible(),w.isMinimized()]''',f=DVK+'/anims/giao/tmp/sp_cuaso.png'))
