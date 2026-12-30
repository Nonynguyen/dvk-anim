import cv2,numpy as np,sys
# frames cols out x0 y0 w h tilew [gamma]
F=[int(x) for x in sys.argv[1].split(',')];C=int(sys.argv[2]);x0,y0,w,h,W=map(int,sys.argv[4:9]);g=float(sys.argv[9]) if len(sys.argv)>9 else .5
T=[]
for f in F:
    im=cv2.LUT(cv2.imread(f'f/{f:03d}.jpg'),(255*(np.arange(256)/255)**g).astype('uint8'))[y0:y0+h,x0:x0+w]
    s=W/w;im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);o=im.copy()
    for x in range((x0+49)//50*50,x0+w,50):cv2.line(o,(int((x-x0)*s),0),(int((x-x0)*s),9999),(255,180,0) if x%100 else (0,140,0),1)
    for y in range((y0+49)//50*50,y0+h,50):cv2.line(o,(0,int((y-y0)*s)),(9999,int((y-y0)*s)),(255,180,0) if y%100 else (0,140,0),1)
    im=cv2.addWeighted(im,.45,o,.55,0)
    for x in range((x0+99)//100*100,x0+w,100):cv2.putText(im,str(x),(int((x-x0)*s)+2,14),0,.5,(200,0,0),1,cv2.LINE_AA)
    for y in range((y0+99)//100*100,y0+h,100):cv2.putText(im,str(y),(2,int((y-y0)*s)-3),0,.5,(200,0,0),1,cv2.LINE_AA)
    cv2.putText(im,str(f),(40,60),0,1.4,(0,0,255),4);im[-2:]=0;im[:,-2:]=0;T.append(im)
while len(T)%C:T.append(np.full_like(T[0],255))
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(T[i:i+C]) for i in range(0,len(T),C)]))
