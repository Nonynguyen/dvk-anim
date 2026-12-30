import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys;from PIL import Image,ImageDraw,ImageFont
import os
R=DVK+'/anims/giao/tmp/moi/';act,a,ks,out=sys.argv[1],float(sys.argv[2]),[float(x) for x in sys.argv[3].split(',')],sys.argv[4];F=ImageFont.truetype('arial.ttf',18);o=[]
have=sorted(int(x[1:5]) for x in os.listdir(R) if x[0]=='f' and x[1:5].isdigit())
for t in ks:
    f=int(round((t-a)*2)); q=Image.new('RGB',(320,500)); v=Image.open(R+f'f{int(t):04d}.jpg').crop((0,0,1790,925)).resize((464,240)).crop((60,0,380,240)); q.paste(v,(0,0)); r=Image.open(R+f'r/s_{act}/{f:04d}.jpg').resize((320,260)); q.paste(r,(0,240)); ImageDraw.Draw(q).text((5,3),str(t),fill='red',font=F); o.append(q)
n=6;S=Image.new('RGB',(320*n,500*((len(o)+n-1)//n)))
for i,x in enumerate(o): S.paste(x,(320*(i%n),500*(i//n)))
S.save(R+out)
