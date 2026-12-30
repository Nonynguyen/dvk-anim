import cv2,numpy as np,sys
# frames cols out x0 y0 x1 y1 tileW [grid] [g]
F=[int(x) for x in sys.argv[1].split(',')];C=int(sys.argv[2]);x0,y0,x1,y1,W=map(int,sys.argv[4:9]);G=int(sys.argv[9]) if len(sys.argv)>9 else 100
T=[]
for f in F:
    im=cv2.imread(f'f/{f:03d}.jpg');im=cv2.LUT(im,(255*(np.arange(256)/255)**.5).astype('uint8'))[y0:y1,x0:x1]
    s=W/(x1-x0);im=cv2.resize(im,(W,int((y1-y0)*s)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    for x in range((x0+G-1)//G*G,x1,G):
        X=int((x-x0)*s);cv2.line(im,(X,0),(X,im.shape[0]),(255,200,0),1);cv2.putText(im,str(x),(X+2,14),0,.45,(0,0,200),1,cv2.LINE_AA)
    for y in range((y0+G-1)//G*G,y1,G):
        Y=int((y-y0)*s);cv2.line(im,(0,Y),(W,Y),(255,200,0),1);cv2.putText(im,str(y),(2,Y-3),0,.45,(0,0,200),1,cv2.LINE_AA)
    cv2.putText(im,str(f),(40,60),0,1.4,(0,0,255),4);T.append(im)
while len(T)%C:T.append(np.full_like(T[0],255))
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(T[i:i+C]) for i in range(0,len(T),C)]))
