import sys; sys.path.insert(0,'../../script'); import cv2,numpy as np
z=np.load('xuong_may.npz'); f=list(z['f'])
def go(F,out,C=6,W=400,g=.6):
    Q=[]
    for t in F:
        k=z['k'][f.index(t)]; a=cv2.imread(f'f_{t:03d}.jpg'); c=np.median(k[5:17],0); h=max(300,np.abs(k[5:18]-c).max()+45); a=cv2.copyMakeBorder(a,500,500,500,500,cv2.BORDER_REPLICATE); x,y=int(c[0]+500),int(c[1]+500); h=int(h); a=a[y-h:y+h,x-h:x+h]; a=cv2.resize(cv2.LUT(a,(255*(np.arange(256)/255)**g).astype('uint8')),(W,W),interpolation=cv2.INTER_AREA)
        cv2.putText(a,str(t),(8,38),0,1.2,(0,0,220),3); Q.append(a)
    while len(Q)%C: Q.append(Q[-1]*0)
    cv2.imwrite(out,np.vstack([np.hstack(Q[i:i+C]) for i in range(0,len(Q),C)]),[1,92])
go([32,34,35,37,38,40,41,43,44,46,49,52,53,55,56,58,59,61],'z1.jpg'); go([62,63,65,67,70,72,74,76,77,78,80,83,90,98,99,101,102,104,105,108,109,111,112,114],'z2.jpg')
