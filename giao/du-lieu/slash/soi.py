import json
from PIL import Image,ImageDraw
import numpy as np
D=json.loads(open('../../web_anim/slash/du_lieu.js').read()[13:-1]); I=D['dj']; ix=I.index; B=[(5,7,1),(7,9,1),(6,8,0),(8,10,0),(11,13,1),(13,15,1),(15,20,1),(12,14,0),(14,16,0),(16,21,0),(5,6,2),(11,12,2),(5,11,2),(6,12,2),(18,17,2)]; C=['#1878ff','#ff5a00','#3fbf8a']
c=np.load('cam.npz')['par']; ya=np.radians([0,c[0],c[1]]); T=[79,85,95,103,108,114,128,134,140,146,156,164,174,192,205]; o=Image.new('RGB',(5*380,3*3*160+0),(35,38,45))
for q,t in enumerate(T):
    k=t-78
    for v in range(2):
        f,p=D['fr'][k][v]; im=Image.open(f'../../web_anim/slash/{f}.jpg'); d=ImageDraw.Draw(im)
        for a,b,cc in B:
            a,b=p[ix(a)],p[ix(b)]
            if a and b: d.line((*a,*b),fill=C[cc],width=6)
        o.paste(im.resize((190,119)),(q%5*380+v*190,q//5*480))
        g=Image.new('RGB',(560,350),(35,38,45)); d=ImageDraw.Draw(g); X=np.array(D['x'][k]); pp=np.stack([280+(X[:,0]*np.cos(ya[v])+X[:,1]*np.sin(ya[v]))*.5,175-X[:,2]*.5],1)
        for a,b,cc in B: d.line((*pp[ix(a)],*pp[ix(b)]),fill=C[cc],width=6)
        d.text((5,5),f'{t} kho{D["xau"][k]}',fill='white',font_size=40); o.paste(g.resize((190,119)),(q%5*380+v*190,q//5*480+122))
    f,p=D['fr'][k][2]; im=Image.open(f'../../web_anim/slash/{f}.jpg').resize((190,119)); o.paste(im,(q%5*380,q//5*480+244)); v=2
    g=Image.new('RGB',(560,350),(35,38,45)); d=ImageDraw.Draw(g); pp=np.stack([280+(X[:,0]*np.cos(ya[v])+X[:,1]*np.sin(ya[v]))*.5,175-X[:,2]*.5],1)
    for a,b,cc in B: d.line((*pp[ix(a)],*pp[ix(b)]),fill=C[cc],width=6)
    o.paste(g.resize((190,119)),(q%5*380+190,q//5*480+244))
o.save('soi.jpg',quality=90)
