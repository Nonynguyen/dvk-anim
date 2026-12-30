import cv2, numpy as np
T=[]
for f in (113,115,166,69,19,22,24,27,30,82,143,49,51,54,56,106):
    im=cv2.imread(f'f/{f:03d}.jpg')[110:310,170:430]; im=cv2.resize(im,None,fx=2.3,fy=2.3,interpolation=cv2.INTER_CUBIC); im=cv2.LUT(im,(255*(np.arange(256)/255)**.4).astype('uint8')); cv2.putText(im,str(f),(5,30),0,1,(0,0,255),2); T.append(im)
cv2.imwrite('z.jpg',np.vstack([np.hstack(T[i:i+4]) for i in range(0,16,4)]))
