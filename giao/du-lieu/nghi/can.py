import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import subprocess,sys
from PIL import Image,ImageDraw
D=DVK+'/anims/giao/tmp/nghi/'; B=(__import__('os').environ.get('DVK_BLENDER') or 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe'); T0=dict(Nghi_vao=31,Nghi_lap=91,Nghi_vuon=121,Nghi_ra=189)
J=[('Nghi_vao','54,58,62,63',g,k) for g,k in(('mau','[0.85,0.95,2.6,72]'),('truoc','[0.85,0.95,2.6,72]'))]+[('Nghi_lap','91,111',g,'[0.25,0.95,3.2,60]') for g in('mau','sau')]+[('Nghi_ra','224,232,258,266',g,'[0.55,1.15,3.4,60]') for g in('mau','sau')]
O=[]
def chay(q):
    t,ks,g,k=q; ks=[float(x) for x in ks.split(',')]; th=f'can_{t}_{g}'; r=subprocess.run([B,'-b','--factory-startup',D+'Nghi1.blend','--python-exit-code','1','-P',DVK+'/anims/giao/script/r2_render.py','--',','.join(str(round((x-T0[t])*2)) for x in ks),g,'600','600',th,t,k],capture_output=True,text=True,errors='replace'); print(r.stdout[-600:] if r.returncode else '',end=''); return [(D+f'r/{th}/{round((x-T0[t])*2):04d}.jpg',f'{t} {x} {g}') for x in ks]
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(2) as e: O=sum(e.map(chay,J),[])
n=5; m=(len(O)+n-1)//n; o=Image.new('RGB',(n*480,m*480))
for i,(p,c) in enumerate(O): im=Image.open(p).resize((480,480)); ImageDraw.Draw(im).text((5,5),c,fill='yellow',font_size=20); o.paste(im,(i%n*480,i//n*480))
o.save(D+'r/can.jpg',quality=90)
