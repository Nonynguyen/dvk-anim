"""Ghep video + anh cho index tu anims/giao/tmp/moi/r. m6_video.py"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import os,subprocess,shutil
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
R=DVK+'/';L=R+'anims/giao/tmp/moi/';W=R+'anims/giao/web/moi/nv/';F=ImageFont.truetype('arial.ttf',20);shutil.rmtree(W,ignore_errors=True);os.makedirs(W)
def cat(a,b): im=Image.open(a).convert('RGB'); w,h=im.size; im=im.crop((0,0,w,round(h*.95))); im=im.resize((round(im.width*462/im.height),462),Image.LANCZOS); o=Image.new('RGB',(895,462),(35,38,45)); o.paste(im,((895-im.width)//2,0)); o.save(b,quality=86)   # giu tron khung, khong cat dau
J=[(L+f'r/w_vay/{i:04d}.jpg',W+f'c{i:04d}.jpg') for i in range(343)]+[(L+f'r/w_{t}/{i:04d}.jpg',W+f'{t}_{i:04d}.jpg') for t,n in (('Ve1',35),('Ve2',31),('Vao3',17)) for i in range(n)]
with X(6) as e: list(e.map(lambda q:cat(*q),J))
TEN=[(0,54,'Đòn 1'),(54,146,'Đòn 2'),(146,220,'Đòn 3'),(220,343,'Múa giáo về thế')]
def khung(a):
    f,ch,k,kieu=a; t=next(n for x,y,n in TEN if x<=f<y)+(' · chậm 1/3' if ch==3 else ' · tốc độ thật')
    if kieu=='so':
        o=Image.new('RGB',(1920,640),(20,22,26)); v=Image.open(L+f'f{160+f//2:04d}.jpg').crop((140,0,1370,925)); v.thumbnail((640,640)); o.paste(v,(0,(640-v.height)//2)); P=[(640,'w_vay',t),(1280,'w_an','Ẩn váy, soi chân')]; d=ImageDraw.Draw(o); P0=[(0,'Video mẫu, khung %d'%(160+f//2))]
    else: o=Image.new('RGB',(1280,640),(20,22,26)); P=[(0,'w_vay',t),(640,'w_cheo','Góc chéo')]; P0=[]; d=ImageDraw.Draw(o)
    for x,th,s in P: o.paste(Image.open(L+f'r/{th}/{f:04d}.jpg'),(x,0))
    for x,s in P0+[(x,s) for x,_,s in P]: d.rectangle((x,0,x+20+d.textlength(s,F),32),fill=(16,18,22)); d.text((x+10,5),s,fill='white',font=F)
    o.save(L+f'r/g_{kieu}/{k:04d}.jpg',quality=90)
SEQ=[(0,1)]*12+[(f,1) for f in range(343)]+[(342,1)]*15+[(f,3) for f in range(343) for _ in range(3)]
for kieu,ra in (('so','danh_1.mp4'),('cheo','danh_1_cheo.mp4')):
    shutil.rmtree(L+f'r/g_{kieu}',ignore_errors=True); os.makedirs(L+f'r/g_{kieu}'); uni={}
    for f,ch in SEQ: uni.setdefault((f,ch),len(uni))
    with X(6) as e: list(e.map(khung,[(f,ch,k,kieu) for (f,ch),k in uni.items()]))
    ds=L+f'r/g_{kieu}/ds.txt'; open(ds,'w').write(''.join(f"file '{uni[q]:04d}.jpg'\nduration {1/60:.6f}\n" for q in SEQ))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',ds,'-r','60','-c:v','libx264','-crf','20','-preset','veryfast','-threads','6','-pix_fmt','yuv420p','-movflags','+faststart',R+'anims/giao/web_ghep/img/'+ra],check=True); print(ra,os.path.getsize(R+'anims/giao/web_ghep/img/'+ra)//1024,'KB')
