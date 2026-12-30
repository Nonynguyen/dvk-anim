import cv2,sys,numpy as np
L=[int(x) for x in sys.argv[2].split(',')]; o=[]
for f in L:
    i=cv2.imread(f'f{f:03d}.jpg')[40:844,60:1160]; i=cv2.resize(i,(330,241),interpolation=3); cv2.putText(i,str(f),(5,24),0,.8,(0,0,0),4);cv2.putText(i,str(f),(5,24),0,.8,(0,255,255),2);o.append(i)
while len(o)%7:o.append(o[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[k:k+7]) for k in range(0,len(o),7)]))
