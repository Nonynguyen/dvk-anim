import sys,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as TX
from cam2 import *
of=np.load('noi.npz')['of']; x,r=tg(of); AA=np.stack(A); j=J.index
LK=[(6,8,0),(8,10,0),(12,14,0),(14,16,0),(16,21,0),(5,7,1),(7,9,1),(11,13,1),(13,15,1),(15,20,1)]
def o1(t,v):
    i=int(np.where(T==t)[0][0]); F,k,s=RK[v]; a=int(np.clip(np.searchsorted(F,t+of[v]+.25,side='right')-1,0,len(F)-1)); im=cv2.imread(f'f/f{int(F[a]):04d}.jpg'); g=k[a][ih].mean(0); q=lambda p:tuple(int(c) for c in p)
    for a_,b_,c in LK: cv2.line(im,q(k[a][j(a_)]),q(k[a][j(b_)]),((40,40,255),(255,120,0))[c],4)
    for n,c in((10,(40,40,255)),(9,(255,120,0))): cv2.circle(im,q(k[a][j(n)]),13,c,3)
    im=cv2.copyMakeBorder(im,500,500,500,500,cv2.BORDER_REPLICATE); X,Y=int(g[0])+500,int(g[1])+500; R_=430; m=cv2.resize(im[Y-R_:Y+R_,X-R_:X+R_],(260,260),interpolation=cv2.INTER_AREA); cv2.putText(m,f'{t}',(4,22),0,.75,(0,0,0),3); cv2.putText(m,f'{t}',(4,22),0,.75,(255,255,255),1); return m
S_=[range(78,102,3),0]
def tam(L,ra):
    rows=[]
    for k in range(0,len(L),8):
        for v in range(3): c=[o1(t,v) for t in L[k:k+8]]; c+=[c[0]*0]*(8-len(c)); rows.append(np.hstack(c))
    cv2.imwrite(ra,np.vstack(rows))
with TX(5) as e: list(e.map(lambda z:tam(*z),[(list(range(78,102,2))[:0]+[79,81,83,85,87,88,89,90,91,92,93,94,95,96,97,99],'to1.jpg'),([101,103,105,106,107,108,109,110,111,113,116,118,119,120,121,122],'to2.jpg'),([123,124,125,126,127,128,129,130,131,132,133,134,135,136,138,141],'to3.jpg'),([143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158],'to4.jpg'),([159,160,161,162,163,164,165,166,167,168,169,170,176,182,184,186],'to5.jpg'),([188,190,191,192,193,194,195,196,197,198,199,200,202,204,207,210],'to6.jpg')]))
