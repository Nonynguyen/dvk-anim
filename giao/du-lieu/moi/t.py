import cv2,numpy as np
c=cv2.VideoCapture('v.mp4');print(c.get(5),c.get(7),c.get(3),c.get(4));i=0;p=None;D=[];T=[]
while 1:
    ok,im=c.read()
    if not ok:break
    cv2.imwrite(f'f{i:04d}.jpg',im,[1,92]);s=cv2.resize(im,(480,int(480*im.shape[0]/im.shape[1])))
    D.append(0 if p is None else int((np.abs(s.astype(int)-p).max(2)>25).sum()));p=s.astype(int)
    if i%12==0:
        t=s.copy();cv2.putText(t,f'{i} {c.get(0)/1000:.2f}s',(6,22),0,.7,(0,0,255),2);T.append(t)
    i+=1
print(i,'trung',sum(d<=25 for d in D));print(D)
for k in range(0,len(T),24):
    q=T[k:k+24];q+=[np.zeros_like(q[0])]*(24-len(q));cv2.imwrite(f's{k//24}.jpg',np.vstack([np.hstack(q[r:r+4]) for r in range(0,24,4)]))
