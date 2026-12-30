import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
from PIL import Image,ImageDraw
import glob,numpy as np
z=np.load(DVK+'/anims/giao/tmp/dichay/lien.npz'); O=DVK+'/anims/giao/tmp/dichay/r/'; o=Image.new('RGB',(12*200,800))
for r,(d,t0,p) in enumerate((('k_d',90,32),('k_c',246,23))):
    for i,a in enumerate(sorted(glob.glob(O+d+'/*.jpg'))[:12]):
        T=round(t0+i/12*p); f=T+22 if T>245 else T; q=z['k'][T-29]; x=int((q[11,0]+q[12,0])/2); y=int((q[11,1]+q[12,1])/2); b=Image.open(O+f'../f{f:03d}.jpg').crop((x-210,y-100,x+210,y+320)).resize((200,200)); ImageDraw.Draw(b).text((3,3),f'{i/12:.2f}',fill='red'); o.paste(b,(i*200,r*400)); o.paste(Image.open(a).resize((200,200)),(i*200,r*400+200))
o.save(O+'chan.jpg',quality=92)
