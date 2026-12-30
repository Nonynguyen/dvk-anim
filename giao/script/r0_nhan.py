"""Lay khop clip spear-relaxing (chay trong anims/giao/tmp/nghi). r0_nhan.py <phan 0..3> | r0_nhan.py ghep"""
import cv2,numpy as np,sys,glob,os,time
SW=np.arange(26)
for a,b in((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14),(15,16),(20,21),(22,23),(24,25)): SW[a],SW[b]=b,a
PH=[(30,92),(92,196),(196,238),(238,284)]
if sys.argv[1]!='ghep':
    import onnxruntime as ort; t0=time.time(); _S=ort.InferenceSession
    def S5(*a,**k): o=ort.SessionOptions(); o.intra_op_num_threads=4; k['sess_options']=o; return _S(*a,**k)
    ort.InferenceSession=S5
    from rtmlib import RTMPose
    m=RTMPose(glob.glob(os.path.expanduser('~/.cache/rtmlib/hub/checkpoints/rtmpose-x*halpe26*.onnx'))[0],model_input_size=(288,384),backend='onnxruntime',device='cpu'); i=int(sys.argv[1]); a,b=PH[i]; box=None; K,C,FF=[],[],[]; s0=None
    for f in range(a,b):
        im=cv2.imread(f'f{f:03d}.jpg'); s=cv2.resize(im,(448,238)).astype(float)
        if s0 is not None and (np.abs(s-s0).max(2)>25).sum()<20: continue
        s0=s
        if box is None:
            h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); y=((h[...,0]>12)&(h[...,0]<32)&(h[...,1]>110)).astype('uint8'); y=cv2.morphologyEx(y,cv2.MORPH_OPEN,np.ones((5,5))); yy,xx=np.where(y); box=[xx.min()-60,yy.min()-60,xx.max()+60,yy.max()+50]
        c=((box[0]+box[2])/2,(box[1]+box[3])/2); w,hh=box[2]-box[0],box[3]-box[1]; ks,ss=[],[]
        for an in(0,30,-30):
            R=cv2.getRotationMatrix2D(c,an,1); r=cv2.warpAffine(im,R,(im.shape[1],im.shape[0]),borderValue=(190,190,190)); W=w*(1+.3*(an!=0)); H=hh*(1+.15*(an!=0)); k,q=m(r,bboxes=[[c[0]-W/2,c[1]-H/2,c[0]+W/2,c[1]+H/2]]); Ri=cv2.invertAffineTransform(R); ks.append(k[0]@Ri[:,:2].T+Ri[:,2]); ss.append(q[0])
        K.append(ks); C.append(ss); FF.append(f); k=ks[int(np.argmax([s_[5:18].mean() for s_ in ss]))]; box=[k[:,0].min()-90,k[:,1].min()-80,k[:,0].max()+90,k[:,1].max()+60]
    np.savez(f'rt_{i}.npz',k=np.array(K),s=np.array(C),f=FF); print(i,len(K),round(time.time()-t0),'s'); sys.exit()
D=[np.load(f'rt_{i}.npz') for i in range(4)]; f=np.concatenate([d['f'] for d in D]); K=np.concatenate([d['k'] for d in D]); S=np.concatenate([d['s'] for d in D]); K=np.concatenate([K,K[:,:,SW]],1); S=np.concatenate([S,S[:,:,SW]],1); n=len(f); J=list(range(5,18)); U=-4.*S[:,:,J].mean(2); U[0,3:]+=9; C=U[0].copy(); bk=np.zeros((n,6),int)
for i in range(1,n):
    d=np.linalg.norm(K[i][:,None,J]-K[i-1][None][:,:,J],axis=-1); w=np.sqrt(S[i][:,None,J]*S[i-1][None][:,:,J])+1e-3; p=(np.minimum(d/(30*(f[i]-f[i-1])+20),4)*w).sum(-1)/w.sum(-1)*.8; T=C[None]+p; bk[i]=T.argmin(1); C=U[i]+T.min(1)
s=[int(C.argmin())]
for i in range(n-1,0,-1): s.append(int(bk[i][s[-1]]))
s=np.array(s[::-1]); k=K[np.arange(n),s]; q=S[np.arange(n),s]; np.savez('dc.npz',f=f,k=k,s=q)
import cv2
def ve(fs,out,n_=8):
    o=[]
    for x in fs:
        i=int(np.argmin(abs(f-x))); im=cv2.imread(f'f{f[i]:03d}.jpg'); p=k[i].astype(int)
        for a,b,c in((5,7,1),(7,9,1),(6,8,0),(8,10,0),(11,13,1),(13,15,1),(12,14,0),(14,16,0),(5,6,2),(11,12,2),(5,11,1),(6,12,0),(15,20,1),(16,21,0)): cv2.line(im,tuple(map(int,p[a])),tuple(map(int,p[b])),((40,40,255),(255,120,0),(0,200,0))[c],7)
        x0=int(np.clip(k[i][11:13,0].mean()-430,0,1792-860)); z=cv2.resize(im[60:950,x0:x0+860],(290,300)); cv2.putText(z,str(f[i]),(5,25),0,.8,(0,0,255),2); o.append(z)
    while len(o)%n_: o.append(o[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(o[i:i+n_]) for i in range(0,len(o),n_)]))
ve([31,36,42,48,50,51,54,62,65,68,70,74,79,91,120,129,133,141,146,157,170,191,194,197],'x1.jpg'); ve([200,204,206,207,208,210,211,212,214,215,217,218,219,221,222,223,224,228,232,234,235,238,241,245,249,251,254,258,261,265,268,275],'x2.jpg')
g_=lambda d:np.degrees(np.unwrap(np.arctan2(d[:,0],d[:,1]))); v=lambda a,b:k[:,b]-k[:,a]; hip=(k[:,11]+k[:,12])/2; sh=(k[:,5]+k[:,6])/2; A=[g_(v(a,b)) for a,b in((12,14),(14,16),(11,13),(13,15),(6,8),(8,10),(5,7),(7,9))]; th=np.degrees(np.arctan2((sh-hip)[:,0],-(sh-hip)[:,1]))
print('khung tin hongx hongy cochanP(x,y) cochanT(x,y) | than | duiP ongP duiT ongT | bapP cangP bapT cangT | rongvai')
for i in range(n): print(f'{f[i]:4d} {q[i,5:18].mean():.2f} {hip[i,0]:5.0f}{hip[i,1]:5.0f} | {k[i,16,0]:5.0f}{k[i,16,1]:5.0f} {k[i,15,0]:5.0f}{k[i,15,1]:5.0f} |{th[i]:5.0f} |'+''.join(f'{a[i]:5.0f}' for a in A[:4])+' |'+''.join(f'{a[i]:5.0f}' for a in A[4:])+f' |{(k[i,5]-k[i,6])[0]:5.0f}')
