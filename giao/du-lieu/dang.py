import sys; sys.path.insert(0,'models/giao/script'); import giao_shape as s, numpy as np
from PIL import Image, ImageDraw
im=Image.open('models/giao/ref/thang.png'); im=im.point([min(255,int(255*(i/255)**.6*1.2)) for i in range(256)]*3); d=ImageDraw.Draw(im); cx=272
def P(x,z,c): d.line([(cx+a/s.PX, s.CY-b/s.PX) for a,b in zip(x,z)],fill=c,width=1)
u=np.linspace(0,1,600); c=np.arange(5.)
def gr(f,cols=5,col=(255,60,160)):
    x,y,z=f
    for j in range(x.shape[1]): P(x[:,j],z[:,j],col)
    for i in np.linspace(0,x.shape[0]-1,24).astype(int): P(x[i],z[i],(90,200,255))
gr(s.blade(u,c)); gr(s.blade(np.linspace(0,s.UA,300),c,-1,'A')); gr(s.blade(np.linspace(s.UB,1,300),c,-1,'B'))
for sd in (1,-1):
    gr(s.foot(u,c,sd)); 
    for T in (s.WING,s.FWING,s.FIN): gr(s.plate(T,u,np.arange(4.),sd))
    gr(s.strand(s.FS,np.linspace(0,1,100),[-1,1],sd,True),col=(80,255,80))
for T in (s.ST1,s.ST2): gr(s.strand(T,np.linspace(0,1,100),np.array([-1,1.])),col=(80,255,80))
for T in (s.BODY,s.FBODY):
    y=np.linspace(T[0,0],T[-1,0],80); e=s.ell(T,y)
    for q in (1,-1): P(q*e[:,0]*s.PX,s.wz(y),(255,220,0))
for T in (s.BEAK,s.FBEAK): y=np.linspace(T[0,0],T[-1,0],60); x,_,z=s.beak(T,y,np.array([-1,1.])); P(x[:,0],z[:,0],(255,120,0)); P(x[:,1],z[:,1],(255,120,0))
for _,_,T in s.LATHE:
    for q in (1,-1): P(np.array([t[1] for t in T])*q*s.PX,s.wz([t[0] for t in T]),(255,220,0))
im.save('anims/giao/tmp/khop.png')
a=im.crop((80,0,460,700)); b=im.crop((80,650,460,1350)); c_=im.crop((80,3230,460,3909)).resize((380,679)); e=im.crop((80,1300,460,2050)).resize((355,700))
o=Image.new('RGB',(1495,700)); o.paste(a,(0,0)); o.paste(b,(380,0)); o.paste(c_,(760,0)); o.paste(e,(1140,0)); o.resize((2242,1050)).save('anims/giao/tmp/khop_s.png')
