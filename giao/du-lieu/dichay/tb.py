import cv2,sys,numpy as np
a,b,s,c,w=map(int,sys.argv[1:6]); o=[]
for f in range(a,b+1,s):
    i=cv2.imread(f'f{f:03d}.jpg'); i=cv2.resize(i,(w,int(w*792/1210)),interpolation=3)
    cv2.putText(i,str(f),(5,24),0,.8,(0,0,0),4);cv2.putText(i,str(f),(5,24),0,.8,(0,255,255),2);o.append(i)
while len(o)%c:o.append(o[0]*0)
cv2.imwrite(sys.argv[6],np.vstack([np.hstack(o[k:k+c]) for k in range(0,len(o),c)]))
