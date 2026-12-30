import cv2,numpy as np
F=list(range(132,367)); s=[cv2.resize(cv2.imread(f'f{f:04d}.jpg'),(480,268)).astype(int) for f in F]
d=[F[0]]+[F[i] for i in range(1,len(F)) if (np.abs(s[i]-s[i-1]).max(2)>25).sum()>25]
print(len(d),d)
n=20
for k in range(0,len(d),n):
    q=[]
    for f in d[k:k+n]:
        im=cv2.imread(f'f{f:04d}.jpg')[:925]; t=cv2.resize(im,(480,248)); cv2.putText(t,str(f),(5,24),0,.8,(0,0,255),2); q.append(t)
    q+=[np.zeros_like(q[0])]*(n-len(q)); cv2.imwrite(f'd{k//n}.jpg',np.vstack([np.hstack(q[r:r+4]) for r in range(0,n,4)]))
