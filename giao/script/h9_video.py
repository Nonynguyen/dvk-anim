"""Anh nhan vat 3 goc cho index + video so sanh, tu anims/giao/tmp/h7/r/w_*. (venv python co PIL). Chay o dau cung duoc"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import os,sys,subprocess,shutil,numpy as np
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw,ImageFont
R=DVK+'/'; L=R+'anims/giao/tmp/h7/r/'; W=R+'anims/giao/web/slash_nv/'; F=ImageFont.truetype('arial.ttf',20); os.makedirs(W,exist_ok=True)
D=[np.load(R+f'anims/giao/tmp/slash/rt_{i}.npz')['f'] for i in range(3)]; fu=np.sort(np.concatenate(D)); V=[(78,212),(212,347),(347,482)]; of=np.load(R+'anims/giao/tmp/slash/noi.npz')['of']; FV=[fu[(fu>=a)&(fu<b)] for a,b in V]
def clip(t,v): i=int(np.clip(np.searchsorted(FV[v],t+of[v]+.25,side='right')-1,0,len(FV[v])-1)); return Image.open(R+f'anims/giao/tmp/slash/f/f{int(FV[v][i]):04d}.jpg').crop((150,30,1750,1030)).resize((640,400),Image.BILINEAR)
def nho(q): Image.open(q[0]).resize((560,350),Image.LANCZOS).save(q[1],quality=82)
J=[(L+f'w_{a}/{f}',W+f'{f[0]}_{a}_{f[2:]}') for a in('Chuoi','Ve1','Ve2','Ve3','Vao4') for f in os.listdir(L+'w_'+a)]
TEN=[(78,104,'Đòn 1: Lộn đá, quét giáo'),(104,119,'Đòn 2: Quỳ xoay quét'),(119,142,'Đòn 3: Nhảy xoay chém'),(142,183,'Đòn 4: Bật cao bổ vỡ đất'),(183,211,'Thu giáo')]
G=L+'g/'
def khung(a):
    f,ch,k=a; t=78+f/2; o=Image.new('RGB',(1920,800)); d=ImageDraw.Draw(o); n=next(z for x,y,z in TEN if x<=t<y)+(' · chậm 1/3' if ch==3 else ' · tốc độ thật')
    for v in range(3): o.paste(clip(t,v),(640*v,0)); o.paste(Image.open(L+f'w_Chuoi/{"ABC"[v]}_{f:04d}.jpg'),(640*v,400))
    for x,y,s in [(640*v,0,'Clip mẫu, '+g) for v,g in enumerate(('góc trước','góc bên','góc sau'))]+[(0,400,n)]: d.rectangle((x,y,x+20+d.textlength(s,F),y+32),fill=(16,18,22)); d.text((x+10,y+5),s,fill='white',font=F)
    o.save(G+f'{k:04d}.jpg',quality=90)
if __name__=='__main__':
    with X(6) as e: list(e.map(nho,J))
    shutil.rmtree(G,ignore_errors=True); os.makedirs(G); N=265; SEQ=[(0,1)]*12+[(f,1) for f in range(N)]+[(N-1,1)]*12+[(f,3) for f in range(N) for _ in range(3)]; uni={}
    for q in SEQ: uni.setdefault(q,len(uni))
    with X(6) as e: list(e.map(khung,[(f,c,k) for (f,c),k in uni.items()]))
    open(G+'ds.txt','w').write(''.join(f"file '{uni[q]:04d}.jpg'\nduration {1/60:.6f}\n" for q in SEQ)); ra=R+'anims/giao/web_ghep/img/danh_2.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',G+'ds.txt','-r','60','-c:v','libx264','-crf','20','-preset','veryfast','-threads','6','-pix_fmt','yuv420p','-movflags','+faststart',ra],check=True); print(len(J),'anh',sum(os.path.getsize(W+x) for x in os.listdir(W))//1024,'KB | video',os.path.getsize(ra)//1024,'KB')
