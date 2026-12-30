"""Video the nghi: video mau | cung goc | goc sau. r3_video.py vao|lap|vuon|ra|xem|chan"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,os,subprocess
from PIL import Image,ImageDraw,ImageFont
R=DVK+'/'; L=R+'anims/giao/tmp/nghi/'; q=sys.argv[1]; F=ImageFont.truetype('arial.ttf',20); O=L+f'r/g_{q}/'; os.makedirs(O,exist_ok=True); [os.remove(O+x) for x in os.listdir(O)]
T=dict(vao=(31,122,'Cắm giáo'),lap=(91,239,'Đứng nghỉ, lặp'),vuon=(121,106,'Vươn vai'),ra=(189,182,'Đá giáo lên, bắt lại')); im=Image.open; k=0
def vd(t,f): a=T[t][0]; return a+f//2 if t!='lap' else 91+(f//2 if f//2<=30 else 60-f//2 if f//2<=60 else f//2-60 if f//2<=90 else 120-f//2)
def o3(t,f,ch):
    v=im(L+f'f{vd(t,f):03d}.jpg').crop((180,0,1580,950) if t!='ra' else (250,0,1650,950)); v.thumbnail((640,640)); o=Image.new('RGB',(1920,640),(20,22,26)); o.paste(v,(0,(640-v.height)//2)); d=ImageDraw.Draw(o)
    for j,g in enumerate(('mau','sau')): o.paste(im(L+f'r/s_Nghi_{t}_{g}/{f:04d}.jpg').resize((640,640)),(640*(j+1),0))
    for x,s in((0,'Video mẫu'),(640,T[t][2]+(' · chậm 1/3' if ch==3 else '')),(1280,'Góc sau')): d.rectangle((x,0,x+20+d.textlength(s,F),32),fill=(16,18,22)); d.text((x+10,5),s,fill='white',font=F)
    return o
if q=='xem': S=[('vao',f,1) for f in [0]*20+list(range(123))]+[('lap',f,1) for f in range(1,241)]+[('vuon',f,1) for f in range(107)]+[('lap',f,1) for f in range(1,121)]+[('lap',f,1) for f in range(121,241)]+[('ra',f,1) for f in list(range(183))+[182]*30]; S=[(t,min(f,T[t][1]) if t=='lap' else f,c) for t,f,c in S]
elif q=='lap': S=[('lap',f,1) for f in range(240)]
elif q=='chan': S=[(t,f,3) for t in('vao','ra') for f in range(T[t][1]+1) for _ in(0,1)]
else: e=T[q][1]; S=[(q,f,1) for f in [0]*15+list(range(e+1))+[e]*20]+[(q,f,3) for f in range(e+1) for _ in range(3)]+[(q,e,3)]*20
for t,f,c in S:
    if q=='chan':
        o=Image.new('RGB',(1280,640),(20,22,26)); v=im(L+f'f{vd(t,f):03d}.jpg').crop((180,0,1580,950) if t!='ra' else (250,0,1650,950)); v.thumbnail((640,640)); o.paste(v,(0,(640-v.height)//2)); o.paste(im(L+f'r/k_Nghi_{t}_mau/{f:04d}.jpg').resize((640,640)),(640,0)); d=ImageDraw.Draw(o); d.text((10,5),'Video mẫu',fill='white',font=F); d.text((650,5),'Ẩn váy, chậm 1/2',fill='white',font=F)
    else: o=o3(t,f,c)
    o.save(O+f'{k:04d}.jpg',quality=92); k+=1
ra=R+f'anims/giao/web_ghep/img/nghi_{q}.mp4'; subprocess.run(['ffmpeg','-v','error','-y','-framerate','60','-i',O+'%04d.jpg','-c:v','libx264','-crf','19','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart',ra],check=True); print(ra,k,os.path.getsize(ra)//1024,'KB')
