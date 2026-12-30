"""Doc khop clip 'spear slash new' (3 goc may, chay trong anims/giao/tmp/slash). h1_nhan.py <phan> <tong>"""
import cv2,numpy as np,sys,glob,os,time
import onnxruntime as ort; t0=time.time(); _S=ort.InferenceSession
def S5(*a,**k): o=ort.SessionOptions(); o.intra_op_num_threads=4; k['sess_options']=o; return _S(*a,**k)
ort.InferenceSession=S5
from rtmlib import RTMPose
g=lambda f:cv2.imread(f'f/f{f:04d}.jpg'); F=list(range(77,484)); s=[cv2.resize(g(f)[8:1000],(498,248),interpolation=cv2.INTER_AREA).astype(float) for f in F]
doc=[F[i] for i in range(1,len(F)-1) if (np.abs(s[i]-s[i-1]).max(2)>18).sum()>=12]; i,n=int(sys.argv[1]),int(sys.argv[2]); del s
m=RTMPose(glob.glob(os.path.expanduser('~/.cache/rtmlib/hub/checkpoints/rtmpose-x*halpe26*.onnx'))[0],model_input_size=(288,384),backend='onnxruntime',device='cpu'); K,C,X,FF=[],[],[],[]
for f in doc[i::n]:
    im=g(f); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); y=((h[...,0]<68)|(h[...,0]>102)|(h[...,2]<42)).astype('uint8'); y[:14]=0; y[1010:]=0; y=cv2.morphologyEx(y,cv2.MORPH_OPEN,np.ones((19,19))); q,lb,st,_=cv2.connectedComponentsWithStats(cv2.dilate(y,np.ones((61,61))))
    if q<2: print('bo khung',f); continue
    j=1+max(range(q-1),key=lambda a:(y*(lb==a+1)).sum()); yy,xx=np.where(y*(lb==j)); x0,x1=np.percentile(xx,[.2,99.8]); y0,y1=np.percentile(yy,[.2,99.8]); c=((x0+x1)/2,(y0+y1)/2); w,hh=x1-x0+110,y1-y0+110; ks,ss=[],[]
    for an in(0,45,-45,90,-90,135,-135,180):
        R=cv2.getRotationMatrix2D(c,an,1); r=cv2.warpAffine(im,R,(im.shape[1],im.shape[0]),borderValue=(150,165,125)); ca,sa=abs(np.cos(np.radians(an))),abs(np.sin(np.radians(an))); W,H=w*ca+hh*sa,w*sa+hh*ca; k,sc=m(r,bboxes=[[c[0]-W*.52,c[1]-H*.52,c[0]+W*.52,c[1]+H*.52]]); Ri=cv2.invertAffineTransform(R); ks.append(k[0]@Ri[:,:2].T+Ri[:,2]); ss.append(sc[0])
    K.append(ks); C.append(ss); X.append((x0,y0,x1,y1)); FF.append(f)
np.savez(f'rt_{i}.npz',k=np.array(K),s=np.array(C),f=FF,x=np.array(X)); print(i,len(K),'khung',round(time.time()-t0),'s')
