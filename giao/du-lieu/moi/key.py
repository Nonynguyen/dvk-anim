import cv2,numpy as np
o=[]
for x in(156,163,168,174,184,191,196,202,205,213,219,228,239,248,254,262,276,296,320,350):
    im=cv2.imread(f'f{x:04d}.jpg')[:925];t=cv2.resize(im,(640,331));cv2.putText(t,str(x),(5,28),0,1,(0,0,255),2);o.append(t)
cv2.imwrite('key.jpg',np.vstack([np.hstack(o[r:r+4]) for r in range(0,20,4)]))
c=cv2.VideoCapture('../../web_ghep/img/ne_lui_2.mp4');ok,im=c.read();cv2.imwrite('thu_cu.jpg',im)
