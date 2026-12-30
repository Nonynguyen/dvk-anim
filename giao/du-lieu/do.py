from PIL import Image
import numpy as np, math
im=Image.open('models/giao/ref/concept.jpg').convert('RGB'); print(im.size)
# truc: mui (651,28) -> chan (67,1170) theo anh hien thi 674x1200
W,H=im.size; k=W/674
a=np.array([651,28.])*k; b=np.array([68,1171.])*k
d=a-b; L=np.hypot(*d); ang=math.degrees(math.atan2(d[0],-d[1])); print('L',L,'goc',ang)
S=3; u=-d/L; v=np.array([-u[1],u[0]])   # u: mui->chan ; v: ngang
v=np.array([-u[1],u[0]]); v = v if v[0]>0 else -v
hw=90; w,h=int(2*hw*S),int((L+20)*S)
o=a-u*10-v*hw
r=im.transform((w,h),Image.AFFINE,(v[0]/S,u[0]/S,o[0],v[1]/S,u[1]/S,o[1]),Image.BICUBIC); r.save('models/giao/ref/thang.png'); print(r.size)
g=lambda im,G=1.6: im.point([min(255,int(255*(i/255)**(1/G)*1.15)) for i in range(256)]*3)
r=g(r)
r.crop((0,0,540,1320)).save('anims/giao/tmp/c1.png'); r.crop((90,820,450,1960)).resize((720,2280)).save('anims/giao/tmp/c2.png'); r.crop((90,h-900,450,h)).resize((720,1800)).save('anims/giao/tmp/c3.png')
