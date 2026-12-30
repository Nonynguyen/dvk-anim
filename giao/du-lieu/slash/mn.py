import cv2,numpy as np
o=[]
for f in (78,104,114,140,205,236,246,340,371,380,407,474):
    im=cv2.imread(f'f/f{f:04d}.jpg'); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(int); H,S,V=h[...,0],h[...,1],h[...,2]
    trang=(S<48)&(V>165); vang=(H>20)&(H<36)&(S>105)&(V>130); m=im//3; m[trang]=(255,255,255); m[vang]=(0,255,255); m[((H<9)|(H>172))&(S>150)&(V>150)]=(0,0,255)
    m=np.vstack([im[30:1030,250:1750],m[30:1030,250:1750]]); m=cv2.resize(m,(375,500),interpolation=cv2.INTER_AREA); cv2.putText(m,str(f),(5,25),0,.8,(0,0,255),2); o.append(m)
cv2.imwrite('mn.jpg',np.vstack([np.hstack(o[:6]),np.hstack(o[6:])]))
print([ (f,cv2.cvtColor(cv2.imread(f'f/f{f:04d}.jpg'),cv2.COLOR_BGR2HSV)[60:200,300:500].reshape(-1,3).mean(0).round()) for f in(78,140,340)])
