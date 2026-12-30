"""Ghep video di/chay: lap = video mau | goc giong video | ngang; xem = goc giong video | sau lung. l4_video.py lap|xem. Ra anims/giao/web_ghep/img/dc_*.mp4"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,subprocess,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor as X
R=DVK+'/'; O=R+'anims/giao/tmp/dichay/r/'; FN=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',22); z=np.load(R+'anims/giao/tmp/dichay/lien.npz'); K=np.load(R+'anims/giao/tmp/dichay/kich.npz')
def nhan(d,x,s): d.rectangle((x,0,x+28+d.textlength(s,FN),38),fill=(20,22,28)); d.text((x+14,4),s,font=FN,fill='white')
def mp4(pat,ra,lap): subprocess.run(['ffmpeg','-v','error','-y','-stream_loop',str(lap-1),'-framerate','60','-i',pat,'-c:v','libx264','-crf','19','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-movflags','+faststart',R+'anims/giao/web_ghep/img/'+ra],check=True); print(ra,os.path.getsize(R+'anims/giao/web_ghep/img/'+ra)//1024,'KB')
if sys.argv[1]=='lap':
    for ten,c,n,t0,p,lap in (('di','d',64,90,32,8),('chay','c',46,246,23,11)):
        os.makedirs(O+'g_'+ten,exist_ok=True)
        def x(i):
            T=round(t0+i/n*p); j=T-29; f=T+22 if T>245 else T; q=z['k'][j]; cx=int((q[11,0]+q[12,0])/2)-110; a=Image.open(R+f'anims/giao/tmp/dichay/f{f:03d}.jpg'); s=620; x0=min(max(cx-s//2,0),1210-s); a=a.crop((x0,172,x0+s,792)).resize((640,640)); o=Image.new('RGB',(1920,640)); o.paste(a,(0,0)); o.paste(Image.open(O+f'f_{c}m/{i:04d}.jpg'),(640,0)); o.paste(Image.open(O+f'f_{c}b/{i:04d}.jpg'),(1280,0)); d=ImageDraw.Draw(o); [nhan(d,640*k,s_) for k,s_ in enumerate(('Video mẫu','Nhân vật, góc giống video','Nhân vật, nhìn ngang'))]; o.save(O+f'g_{ten}/{i:04d}.jpg',quality=94)
        with X(6) as e: list(e.map(x,range(n)))
        mp4(O+f'g_{ten}/%04d.jpg',f'dc_{ten}.mp4',lap)
elif sys.argv[1]=='chan':                                        # chan khong vay: di | chay, moi ben tu lap dung nhip
    os.makedirs(O+'g_chan',exist_ok=True)
    def x(i): o=Image.new('RGB',(1280,640)); o.paste(Image.open(O+f'k_d/{i%64:04d}.jpg').resize((640,640)),(0,0)); o.paste(Image.open(O+f'k_c/{i%46:04d}.jpg').resize((640,640)),(640,0)); d=ImageDraw.Draw(o); nhan(d,0,'Đi, ẩn váy'); nhan(d,640,'Chạy, ẩn váy'); o.save(O+f'g_chan/{i:04d}.jpg',quality=94)
    with X(6) as e: list(e.map(x,range(512)))
    mp4(O+'g_chan/%04d.jpg','dc_chan.mp4',1)
else:
    os.makedirs(O+'g_xem',exist_ok=True); w=K['w']; N=len(w)
    def x(i):
        o=Image.new('RGB',(1280,640)); o.paste(Image.open(O+f'f_xm/{i:04d}.jpg'),(0,0)); o.paste(Image.open(O+f'f_xs/{i:04d}.jpg'),(640,0)); d=ImageDraw.Draw(o); g=w[i]; s='Thủ thế' if g[0]>.98 else 'Bắt đầu đi' if g[0]>.02 and i<N/2 else 'Dừng lại' if g[0]>.02 else 'Đi' if g[1]>.98 else 'Chạy' if g[2]>.98 else 'Đi sang chạy'; nhan(d,0,s); nhan(d,640,'Nhìn từ sau'); o.save(O+f'g_xem/{i:04d}.jpg',quality=94)
    with X(6) as e: list(e.map(x,range(N)))
    mp4(O+'g_xem/%04d.jpg','dc_xem_2.mp4',1)
