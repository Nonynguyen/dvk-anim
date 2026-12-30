import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as X
g=lambda n:cv2.resize(cv2.imread(f'f/f{n:04d}.jpg')[8:1000],(498,248),interpolation=cv2.INTER_AREA).astype(float)
with X(6) as e: S=list(e.map(g,range(558)))
d=np.array([0]+[np.abs(S[i]-S[i-1]).mean() for i in range(1,558)]); mx=np.array([0]+[(np.abs(S[i]-S[i-1]).max(2)>18).sum() for i in range(1,558)])
print('cat canh',[(i,round(d[i],1)) for i in np.argsort(-d)[:12]]); lap=[i for i in range(78,484) if mx[i]<12]; print('khung lap',len(lap),lap[:60])
# mat na nguoi: khac nen xanh
def mask(n):
    im=cv2.cvtColor(np.uint8(S[n]),cv2.COLOR_BGR2HSV); m=((im[...,0]<70)|(im[...,0]>100)|(im[...,2]<45)).astype('uint8'); m[:4]=0; return cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2)))
B=[]
for n in range(78,484):
    y,x=np.where(mask(n)); B.append((n,len(x),*(np.percentile(x,[1,50,99])*4).astype(int),*(np.percentile(y,[1,50,99])*4+8).astype(int)) if len(x)>50 else (n,0,0,0,0,0,0,0))
np.save('bb.npy',np.array(B)); print(B[::12])
