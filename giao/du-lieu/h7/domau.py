# dang chan mau (khung 3D cua clip) theo truc huong giao: truoc = theo giao, trai, cao
import numpy as np,math
from mathutils import Vector as V
exec(open(R+'anims/giao/script/h7_chan.py',encoding='utf-8').read()) if 0 else None
h=CAMh.normalized(); l=V((0,0,1)).cross(h); f=lambda v:'(%5.2f %5.2f %5.2f)'%(v.dot(h),v.dot(l),v.z)
for t in (166,167,167.5,168,168.5,169,170,172,175,178,181,183,185,187,189):
    e=nguon(t)['v']; print('CK mau',t,*['%s dui%s ong%s co%s'%(s,f(e['du_'+s]),f(e['on_'+s]),f(e['ak_'+s])) for s in 'lr'])
