import sys,cv2,numpy as np,os
sys.path[:0]=['.','../../script']; from cam2 import *
of=np.load('noi.npz')['of']; ts=[float(t) for t in sys.argv[1].split(',')]; out=sys.argv[2]; N=int(sys.argv[3]) if len(sys.argv)>3 else 10; S=190
def vid(t,v):
    F,k,s=RK[v]; a=int(np.clip(np.searchsorted(F,t+of[v]+.25,side='right')-1,0,len(F)-1)); im=cv2.imread(f'f/f{int(F[a]):04d}.jpg'); g=k[a][ih].mean(0); im=cv2.copyMakeBorder(im,520,520,520,520,cv2.BORDER_REPLICATE); X,Y=int(g[0])+520,int(g[1])+520; h=460; return cv2.resize(im[Y-h:Y+h,X-h:X+h],(S,S),interpolation=cv2.INTER_AREA)
rows=[]
for a in range(0,len(ts),N):
    q=ts[a:a+N]
    for v in range(3):
        A_=[vid(t,v) for t in q]; B_=[cv2.resize(cv2.imread(f'../h7/r/s/{"ABC"[v]}_{int(round((t-78)*2)):04d}.jpg'),(S,S),interpolation=cv2.INTER_AREA) for t in q]
        if v==0: [cv2.putText(m,f'{t:g}',(3,16),0,.55,(0,0,255),2) for m,t in zip(A_,q)]
        for L in(A_,B_): L+=[L[0]*0]*(N-len(L)); rows.append(np.hstack(L))
cv2.imwrite('../h7/'+out,np.vstack(rows))
