"""Di va chay: RTMPose-x tren cac khung that (bo khung lap/tam dung) + do cay giao. d1_nhan.py <phan> <tong>. Chay trong anims/giao/tmp/dichay"""
import cv2, numpy as np, sys, glob, os, time
import onnxruntime as ort; t0=time.time(); _S=ort.InferenceSession
def S5(*a,**k): o=ort.SessionOptions(); o.intra_op_num_threads=4; k['sess_options']=o; return _S(*a,**k)
ort.InferenceSession=S5
from rtmlib import RTMPose
g=lambda f: cv2.imread(f'f{f:03d}.jpg'); A,B=29,337; F=list(range(A,B+1))
s=[cv2.resize(g(f),(605,396)).astype(float)[20:] for f in F]
doc=[F[0]]+[F[i] for i in range(1,len(F)) if (np.abs(s[i]-s[i-1]).max(2)>25).sum()>60 and not 246<=F[i]<=262]
i,n=int(sys.argv[1]),int(sys.argv[2]); G=doc[i::n]
m=RTMPose(glob.glob(os.path.expanduser('~/.cache/rtmlib/hub/checkpoints/rtmpose-x*halpe26*.onnx'))[0],model_input_size=(288,384),backend='onnxruntime',device='cpu')
nen=np.median(np.stack([g(f) for f in F[::9]]),0)
K,C,L_=[],[],[]
for f in G:
    im=g(f); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); y=((h[...,0]>12)&(h[...,0]<32)&(h[...,1]>110)).astype('uint8'); y=cv2.morphologyEx(y,cv2.MORPH_OPEN,np.ones((5,5))); yy,xx=np.where(y)
    x0,x1=np.percentile(xx,[.2,99.8]); y0,y1=np.percentile(yy,[.2,99.8]); bb=[x0-35,y0-35,x1+35,y1+25]; ks,ss=[],[]
    for ga in (1,.6):
        l=cv2.LUT(im,(255*(np.arange(256)/255)**ga).astype('uint8')); k,c=m(l,bboxes=[bb]); ks.append(k[0]); ss.append(c[0])
        q=m(l[:,::-1].copy(),bboxes=[[1210-bb[2],bb[1],1210-bb[0],bb[3]]]); k=q[0][0].copy(); c=q[1][0].copy(); k[:,0]=1209-k[:,0]
        SW=np.arange(26)
        for a,b in ((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14),(15,16),(20,21),(22,23),(24,25)): SW[a],SW[b]=b,a
        ks.append(k[SW]); ss.append(c[SW])
    K.append(ks); C.append(ss)
    d=(np.abs(im.astype(float)-nen).max(-1)>18)&(h[...,1]<70); d[:20]=0; d=d.astype('uint8')*255
    H=cv2.HoughLinesP(d,1,np.pi/360,60,minLineLength=90,maxLineGap=60); r=[np.nan]*5; w=np.median([k[10] for k in ks],0)
    if H is not None:
        P=np.argwhere(d)[::3,::-1].astype(float); best=-1e9
        for a,b,c,e in H.reshape(-1,4)[:200]:
            u=np.array([c-a,e-b],float); u/=np.linalg.norm(u); nn=np.array([-u[1],u[0]]); q=P-(a,b); t=(q@u)[np.abs(q@nn)<7]; sp=len(np.unique(t//10)); v=sp-.5*min(abs((w-(a,b))@nn),200)
            if v>best: best=v; lo,hi=np.percentile(t,[.5,99.5]); r=[a+u[0]*lo,b+u[1]*lo,a+u[0]*hi,b+u[1]*hi,sp]
    L_.append(r)
np.savez(f'rt_{i}.npz',k=np.array(K),s=np.array(C),f=G,g=np.array(L_)); print(i,len(G),round(time.time()-t0),'s')
