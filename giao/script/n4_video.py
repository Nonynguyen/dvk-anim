"""Ghep video 4 cu ne: video mau | nhan vat cung goc | goc khac. Chay that roi cham 1/3. n4_video.py <ten>"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,os,subprocess
from PIL import Image,ImageDraw,ImageFont
R=DVK+'/'; L=R+'anims/giao/tmp/luot/'; t=sys.argv[1]; T=dict(Ne_lui=(47,126,'Lộn lui','ben'),Ne_toi=(108,80,'Lộn tới','ben'),Ne_trai=(149,66,'Nhảy né trái','mau'),Ne_phai=(181,62,'Nhảy né phải','mau'))
a,e,ten,goc=T[t]; F=ImageFont.truetype('arial.ttf',20); O=L+f'r/g_{t}/'; os.makedirs(O,exist_ok=True)
for x in os.listdir(O): os.remove(O+x)
im=lambda p:Image.open(p); k=0; seq=[(f,1) for f in [0]*20+list(range(e+1))+[e]*20]+[(f,3) for f in range(e+1) for _ in range(3)]+[(e,3)]*20
for f,ch in seq:
    o=Image.new('RGB',(1920,640),(20,22,26)); v=im(L+f'f{min(a+f//2,a+e//2):03d}.jpg').crop((230,0,1430,844)); v.thumbnail((640,640)); o.paste(v,(0,(640-v.height)//2)); o.paste(im(L+f'r/w_{t}_vay/{f:04d}.jpg'),(640,0)); o.paste(im(L+f'r/w_{t}_an/{f:04d}.jpg'),(1280,0)); d=ImageDraw.Draw(o)
    for x,s in((0,'Video mẫu'),(640,ten+(' · chậm 1/3' if ch==3 else ' · tốc độ thật')),(1280,'Ẩn váy, soi chân')): d.rectangle((x,0,x+20+d.textlength(s,F),32),fill=(16,18,22)); d.text((x+10,5),s,fill='white',font=F)
    o.save(O+f'{k:04d}.jpg',quality=92); k+=1
ra=R+f'anims/giao/web_ghep/img/{t.lower()}_2.mp4'; subprocess.run(['ffmpeg','-v','error','-y','-framerate','60','-i',O+'%04d.jpg','-c:v','libx264','-crf','19','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart',ra],check=True); print(ra,k,os.path.getsize(ra)//1024,'KB')
