import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
from PIL import Image,ImageDraw
import glob,os
V=DVK+'/anims/giao/tmp/ghep/v/%04d.jpg'
fr=list(range(0,217,8))
for k in range(0,len(fr),9):
    im=Image.new('RGB',(9*213,240+0))
im=Image.new('RGB',(7*320,4*360))
for i,f in enumerate(fr[:28]):
    q=Image.open(V%f).crop((0,0,640,720)).resize((320,360)); ImageDraw.Draw(q).text((5,20),str(f),fill='red'); im.paste(q,(i%7*320,i//7*360))
im.save('video.jpg')
