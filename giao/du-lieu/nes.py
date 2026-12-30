import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]

from PIL import Image,ImageDraw
import sys
D=DVK+'/anims/giao/tmp/luot/'
KH=dict(Ne_lui=(47,[47,50,53,54,56,60,65,68,70,72,74,76,78,81,85,89,91,95,101,107]),Ne_toi=(108,[108,111,113,114,115,116,117,119,122,125,126,128,131,136]),Ne_trai=(149,[149,152,156,159,162,164,166,170,175,181]),Ne_phai=(181,[181,184,185,188,190,193,196,201,206,211]))
if __name__=='__main__':
    for t in sys.argv[1:]:
        a,k=KH[t]; n=10; r=(len(k)+n-1)//n; o=Image.new('RGB',(n*230,r*460))
        for i,f in enumerate(k):
            x=(i%n)*230; y=i//n*460; im=Image.open(D+f'f{f:03d}.jpg').crop((330,60,1130,860 if 0 else 844)).resize((230,225)); ImageDraw.Draw(im).text((4,4),str(f),fill='red'); o.paste(im,(x,y)); o.paste(Image.open(D+f'r/s_{t}/{(f-a)*2:04d}.jpg').resize((230,230)),(x,y+227))
        o.save(D+f'r/{t}.jpg',quality=92)
