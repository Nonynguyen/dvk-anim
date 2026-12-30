"""Lay khop clip spear-dash (chay trong anims/giao/tmp/luot): 8 goc xoay, noi Viterbi. n1_nhan.py <phan> <tong> | n1_nhan.py ghep"""
import cv2,numpy as np,sys,glob,os,time
g=lambda f:cv2.imread(f'f{f:03d}.jpg'); SW=np.arange(26)
for a,b in((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14),(15,16),(20,21),(22,23),(24,25)): SW[a],SW[b]=b,a
if sys.argv[1]!='ghep':
    import onnxruntime as ort; t0=time.time(); _S=ort.InferenceSession
    def S5(*a,**k): o=ort.SessionOptions(); o.intra_op_num_threads=4; k['sess_options']=o; return _S(*a,**k)
    ort.InferenceSession=S5
    from rtmlib import RTMPose
    F=list(range(44,212)); s=[cv2.resize(g(f),(415,211)).astype(float) for f in F]; doc=[F[0]]+[F[i] for i in range(1,len(F)) if (np.abs(s[i]-s[i-1]).max(2)>25).sum()>25]
    i,n=int(sys.argv[1]),int(sys.argv[2]); m=RTMPose(glob.glob(os.path.expanduser('~/.cache/rtmlib/hub/checkpoints/rtmpose-x*halpe26*.onnx'))[0],model_input_size=(288,384),backend='onnxruntime',device='cpu'); K,C,X,FF=[],[],[],[]
    for f in doc[i::n]:
        im=g(f); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); y=((h[...,0]>12)&(h[...,0]<32)&(h[...,1]>110)).astype('uint8'); y=cv2.morphologyEx(y,cv2.MORPH_OPEN,np.ones((5,5))); yy,xx=np.where(y)
        if len(xx)<400: print('bo khung',f,len(xx)); continue
        x0,x1=np.percentile(xx,[.2,99.8]); y0,y1=np.percentile(yy,[.2,99.8]); c=((x0+x1)/2,(y0+y1)/2); w,hh=x1-x0+70,y1-y0+60; ks,ss=[],[]
        for an in(0,45,-45,90,-90,135,-135,180):
            R=cv2.getRotationMatrix2D(c,an,1); r=cv2.warpAffine(im,R,(im.shape[1],im.shape[0]),borderValue=(190,190,190)); ca,sa=abs(np.cos(np.radians(an))),abs(np.sin(np.radians(an))); W,H=w*ca+hh*sa,w*sa+hh*ca; k,q=m(r,bboxes=[[c[0]-W*.52,c[1]-H*.52,c[0]+W*.52,c[1]+H*.52]]); Ri=cv2.invertAffineTransform(R); ks.append(k[0]@Ri[:,:2].T+Ri[:,2]); ss.append(q[0])
        K.append(ks); C.append(ss); X.append((x0,y0,x1,y1)); FF.append(f)
    np.savez(f'rt_{i}.npz',k=np.array(K),s=np.array(C),f=FF,x=np.array(X)); print(i,len(K),round(time.time()-t0),'s'); sys.exit()
D=[np.load(f'rt_{i}.npz') for i in range(3)]; f=np.concatenate([d['f'] for d in D]); o=f.argsort(); c=lambda q:np.concatenate([d[q] for d in D])[o]; f=f[o]; K,S,B=c('k'),c('s'),c('x'); K=np.concatenate([K,K[:,:,SW]],1); S=np.concatenate([S,S[:,:,SW]],1); n=len(f); J=list(range(5,18)); U=-4.*S[:,:,J].mean(2); U[0,8:]+=9; C=U[0].copy(); bk=np.zeros((n,16),int)
for i in range(1,n):
    d=np.linalg.norm(K[i][:,None,J]-K[i-1][None][:,:,J],axis=-1); w=np.sqrt(S[i][:,None,J]*S[i-1][None][:,:,J])+1e-3; p=(np.minimum(d/(30*(f[i]-f[i-1])+20),4)*w).sum(-1)/w.sum(-1)*.8; T=C[None]+p; bk[i]=T.argmin(1); C=U[i]+T.min(1)
s=[int(C.argmin())]
for i in range(n-1,0,-1): s.append(int(bk[i][s[-1]]))
s=np.array(s[::-1]); k=K[np.arange(n),s]; q=S[np.arange(n),s]; np.savez('dc.npz',f=f,k=k,s=q,b=B); v=lambda a,b:k[:,b]-k[:,a]; g_=lambda d:np.degrees(np.unwrap(np.arctan2(d[:,0],d[:,1])))
hip=(k[:,11]+k[:,12])/2; th=np.degrees(np.unwrap(np.arctan2((k[:,18]-hip)[:,0],-(k[:,18]-hip)[:,1])))
print('khung  tin  hongx hongy day | than  duiP goiP duiT goiT | bapP cangP bapT cangT')
A=[g_(v(a,b)) for a,b in((12,14),(14,16),(11,13),(13,15),(6,8),(8,10),(5,7),(7,9))]
for i in range(n): print(f'{f[i]:4d} {q[i,5:18].mean():.2f} {hip[i,0]:5.0f} {hip[i,1]:5.0f} {B[i,3]:4.0f} | {th[i]:5.0f} | {A[0][i]:5.0f} {A[0][i]-A[1][i]:5.0f} {A[2][i]:5.0f} {A[2][i]-A[3][i]:5.0f} | '+' '.join(f'{a[i]:5.0f}' for a in A[4:]))
