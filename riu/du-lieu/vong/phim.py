import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import subprocess, numpy as np, sys, os
from PIL import Image, ImageDraw, ImageFont
R=DVK+'/'; sys.path.insert(0,R+'anims/riu/tmp/xuong_b'); os.chdir(R+'anims/riu/tmp/xuong_b'); import sua
D=np.load('D.npy'); C={44:24.3,59:39.6,**sua.CHINH}; U=[(C.get(f,sua.pha(f)),f) for f in range(1,174) if D[f,f-1]>=.25]; ft=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',24)
K=[Image.open(R+f'anims/riu/tmp/vong/R_{74+p if p>=0 else 0:03d}.png').convert('RGB') for p in range(50)]      # khung 74 = nhip 0
def ghep(p):
    f=min(U,key=lambda q:min(abs(q[0]-p*sua.T/50),sua.T-abs(q[0]-p*sua.T/50)))[1]; o=Image.new('RGB',(1920,720),(14,16,22)); a=Image.open(f'f/{f:03d}.jpg').crop((0,0,520,434)); o.paste(a.resize((862,720),Image.LANCZOS),(0,0)); o.paste(K[p].crop((111,0,1169,720)),(862,0)); d=ImageDraw.Draw(o); d.text((18,12),'Video gốc',font=ft,fill=(255,255,255)); d.text((880,12),'Nhân vật cầm rìu',font=ft,fill=(255,255,255)); return o
G=[ghep(p) for p in range(50)]
def xuat(A,ten,seq):
    w,h=A[0].size; q=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',ten],stdin=subprocess.PIPE); [q.stdin.write(A[i].tobytes()) for i in seq]; q.stdin.close(); print(ten,q.wait(),len(seq)/30)
S=list(range(50))*4+[j for _ in range(1) for j in range(50) for _ in range(4)]
xuat(K,R+'anims/riu/video/Don_vung_riu_set_v7.mp4',S); xuat(G,R+'anims/riu/video/Don_vung_so_voi_mau_v7.mp4',S)
import shutil; shutil.copy(R+'anims/riu/video/Don_vung_riu_set_v7.mp4',R+'anims/riu/web/img/b_don7.mp4'); shutil.copy(R+'anims/riu/video/Don_vung_so_voi_mau_v7.mp4',R+'anims/riu/web/img/b_so7.mp4')
o=Image.new('RGB',(1920*1,720*4//2)); L=[0,10,18,21,23,26,32,40]
for i,p in enumerate(L): o.paste(G[p].resize((960,360)),(i%2*960,i//2*360))
o.save(R+'anims/riu/tmp/vong/cuoi.jpg',quality=88)
