import sys,os
from PIL import Image,ImageDraw
def sh(fr,out,cols=2):
    V=['0truoc','1phai','2sau','3trai','4video'];rows=-(-len(fr)//cols);w,h=192,216;W=w*5+8;o=Image.new('RGB',(W*cols,h*rows))
    for i,f in enumerate(fr):
        for j,v in enumerate(V):
            p=f'rv4/{f:04d}_{v}.jpg'
            if not os.path.exists(p):continue
            im=Image.open(p).resize((w,h));d=ImageDraw.Draw(im);d.text((4,2),f"{f} {['FRONT','from R side','BACK','from L side','VIDEO CAM'][j]}",fill='white');o.paste(im,(i%cols*W+j*w,i//cols*h))
    o.save(out)
sh([78,82,86,94,106,110,114,118,122,126,130,134,142,150],"s4_vay.jpg")
