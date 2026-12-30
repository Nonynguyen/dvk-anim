import cv2,numpy as np
z=np.load('xuong_may.npz'); f=list(z['f'])
def go(F,out,C=4,W=600):
    Q=[]
    for t in F:
        k=z['k'][f.index(t)]; a=cv2.imread(f'f_{t:03d}.jpg'); x0=int(np.clip(round((np.median(k[5:17,0])-600)/100)*100,0,798)); a=a[0:1060,x0:x0+1200].astype(float); m=np.median(a); a=np.clip((a-m)*1.7+150,0,255).astype('uint8'); q=W/1200; a=cv2.resize(a,(W,530),interpolation=cv2.INTER_AREA)
        for v in range(0,1200,100): cv2.line(a,(int(v*q),0),(int(v*q),530),(200,170,120),1); cv2.putText(a,str(x0+v),(int(v*q)+2,11),0,.36,(0,0,160),1,cv2.LINE_AA)
        for v in range(100,1060,100): cv2.line(a,(0,int(v*q)),(W,int(v*q)),(200,170,120),1); cv2.putText(a,str(v),(2,int(v*q)-2),0,.36,(0,0,160),1,cv2.LINE_AA)
        cv2.putText(a,str(t),(W-80,50),0,1.2,(0,0,220),3); Q.append(a)
    while len(Q)%C: Q.append(Q[-1]*0)
    cv2.imwrite(out,np.vstack([np.hstack(Q[i:i+C]) for i in range(0,len(Q),C)]),[1,92])
go([23,24,25,27,28,35,37,38,40,41,43,44],'g1.jpg'); go([50,52,53,55,56,62,63,65,66,69,72,74],'g2.jpg'); go([76,77,78,80,81,90,98,99,101,102,104,105],'g3.jpg'); go([107,108,109,111,112,114,116,118,119,133,134,136],'g4.jpg')
