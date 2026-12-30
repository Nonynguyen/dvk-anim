import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,cv2,numpy as np,os
os.chdir(DVK+'/anims/giao/tmp/slash'); sys.path[:0]=['.','../../script']
def go(a,fs,vs,out,S=230,N=8,vid=True,sub='r'):
    if vid and a=='Chuoi':
        global RK,ih,of
        if 'RK' not in globals():
            import cam2; RK,ih,of=cam2.RK,cam2.ih,np.load('noi.npz')['of']
    rows=[]
    for q in [fs[i:i+N] for i in range(0,len(fs),N)]:
        if vid and a=='Chuoi':
            for v in range(3):
                L=[]
                for f in q:
                    t=78+f/2; F,k,s=RK[v]; b=int(np.clip(np.searchsorted(F,t+of[v]+.25,side='right')-1,0,len(F)-1)); im=cv2.imread(f'f/f{int(F[b]):04d}.jpg'); g=k[b][ih].mean(0); g=(g+k[b][5 if False else ih].mean(0))/2; im=cv2.copyMakeBorder(im,520,520,520,520,cv2.BORDER_REPLICATE); X,Y=int(g[0])+520,int(g[1])+520-70; h=300; L.append(cv2.resize(im[max(0,Y-h):Y+h,max(0,X-h):X+h],(S,S),interpolation=cv2.INTER_AREA)); 
                    if v==0: cv2.putText(L[-1],f'{t:g}',(3,18),0,.6,(0,0,255),2)
                rows.append(np.hstack(L+[L[0]*0]*(N-len(L))))
        for w in vs:
            L=[]
            for f in q:
                m=cv2.resize(cv2.imread(f'../h7/kiem2/{sub}/{a}/{w}_{f:04d}.jpg'),(S,S),interpolation=cv2.INTER_AREA); cv2.putText(m,f'{w}{78+f/2:g}' if a=='Chuoi' else f'{w}{f}',(3,16),0,.5,(0,255,255),1); L.append(m)
            rows.append(np.hstack(L+[L[0]*0]*(N-len(L))))
    cv2.imwrite('../h7/kiem2/'+out,np.vstack(rows))
if __name__=='__main__':
    a,k,vs,out=sys.argv[1:5]; N=int(sys.argv[5]) if len(sys.argv)>5 else 8; S=int(sys.argv[6]) if len(sys.argv)>6 else 230
    if a=='Chuoi': fs=[int(round((float(x)-78)*2)) for x in k.split(',')] if ',' in k else [int(round((x-78)*2)) for x in np.arange(*map(float,k.split(':')))]
    else: fs=list(range(*map(int,k.split(':'))))
    go(a,fs,vs.split('+')[0].split(','),out,S,N,'+v' in vs,sys.argv[7] if len(sys.argv)>7 else 'r')
