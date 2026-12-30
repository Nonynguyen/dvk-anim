import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]

# dat canh khung video. so.py <ten> <kieu> khung,khung...   (kieu: s thuong, k an vay)
import sys,subprocess,os
from PIL import Image,ImageDraw
D=DVK+'/anims/giao/tmp/nghi/'; T0=dict(Nghi_vao=31,Nghi_lap=91,Nghi_vuon=121,Nghi_ra=189)
t,ki,ks=sys.argv[1:4]; ks=[float(x) for x in ks.split(',')]; goc=sys.argv[4] if len(sys.argv)>4 else 'mau'; a=T0[t]
B=(__import__('os').environ.get('DVK_BLENDER') or 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe'); th=f'{ki}_{t}_{goc}'
r=subprocess.run([B,'-b','--factory-startup',D+'Nghi1.blend','--python-exit-code','1','-P',DVK+'/anims/giao/script/r2_render.py','--',','.join(str(round((k-a)*2)) for k in ks)+(','+str(round((ks[0]-a)*2)) if len(ks)==1 else ''),goc,'600','600',th,t],capture_output=True,text=True,errors='replace')
if r.returncode: print(r.stdout[-1500:],r.stderr[-1500:]); sys.exit(1)
n=6; w=400; m=(len(ks)+n-1)//n; o=Image.new('RGB',(n*w,m*2*w))
for i,k in enumerate(ks):
    im=Image.open(D+f'f{int(k):03d}.jpg').crop((300,0,1250,950) if t!='Nghi_ra' or k<212 or k>222 else (400,0,1350,950)).resize((w,w)); ImageDraw.Draw(im).text((5,5),str(k),fill='red',font_size=28); x,y=i%n*w,i//n*2*w; o.paste(im,(x,y)); o.paste(Image.open(D+f'r/{th}/{round((k-a)*2):04d}.jpg').resize((w,w)),(x,y+w))
o.save(D+f'r/{th}.jpg',quality=88)
