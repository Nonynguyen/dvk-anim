import cv2,numpy as np,sys,json,os
# out cols tile f:x0:y0:size ... ; env J=json -> draw corrected
out,C,W=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T=[]
J=json.load(open('kiem/b.json')) if os.environ.get('J') else None
k=np.load('xuong.npz')['k'];IX=dict(RA=(6,8,10),LA=(5,7,9),RL=(12,14,16),LL=(11,13,15),T=(17,18,19))
COL=dict(RA=(255,120,20),RL=(255,120,20),LA=(0,140,255),LL=(0,140,255),T=(60,210,60))
g=(255*(np.arange(256)/255)**.45).astype('uint8')
for s in sys.argv[4:]:
    f,x0,y0,n=map(int,s.split(':'));im=cv2.LUT(cv2.imread(f'f/{f:03d}.jpg'),g)
    im=cv2.copyMakeBorder(im,0,max(0,y0+n-im.shape[0]),0,max(0,x0+n-im.shape[1]),cv2.BORDER_CONSTANT)[y0:y0+n,x0:x0+n];q=W/n
    im=cv2.resize(im,(W,W),interpolation=cv2.INTER_AREA if q<1 else cv2.INTER_CUBIC);o=im.copy();P=lambda p:(int((p[0]-x0)*q),int((p[1]-y0)*q))
    for v in range(0,2000,50):
        c=(255,180,0) if v%100 else (0,140,0);cv2.line(o,P((v,-99)),P((v,3000)),c,1);cv2.line(o,P((-99,v)),P((3000,v)),c,1)
    im=cv2.addWeighted(im,.55,o,.45,0)
    for v in range(0,2000,100):
        if x0<=v<x0+n:cv2.putText(im,str(v),(P((v,0))[0]+2,12),0,.45,(200,0,0),1,cv2.LINE_AA)
        if y0<=v<y0+n:cv2.putText(im,str(v),(2,P((0,v))[1]-3),0,.45,(200,0,0),1,cv2.LINE_AA)
    if J:
        e=J[str(f)];a=e['axe'];cv2.line(im,P(a['butt']),P(a['head']),(230,60,200),2,cv2.LINE_AA);cv2.circle(im,P(a['head']),8,(230,60,200),2,cv2.LINE_AA)
        h=np.array(a['head'],float);b=np.array(a['blade'],float);cv2.arrowedLine(im,P(h),P(h+b*110),(0,0,255),2,cv2.LINE_AA)
        for m in IX:
            p=e.get(m) or k[f-24][list(IX[m])];p=[P(z) for z in p]
            for u,v in zip(p,p[1:]):cv2.line(im,u,v,COL[m],4 if m in e else 2,cv2.LINE_AA)
            for u in p:cv2.circle(im,u,5,(255,255,255),-1);cv2.circle(im,u,5,(0,0,0),1)
        for h,c in(('R',(255,120,20)),('L',(0,140,255))):
            t=e['grip'][h]
            if t is not None:z=np.array(a['butt'])*(1-t)+np.array(a['head'])*t;cv2.drawMarker(im,P(z),c,cv2.MARKER_TILTED_CROSS,18,4)
    cv2.putText(im,str(f),(40,48),0,1.2,(0,0,255),3);im[-2:]=0;im[:,-2:]=0;T.append(im)
while len(T)%C:T.append(np.full_like(T[0],255))
cv2.imwrite(out,np.vstack([np.hstack(T[i:i+C]) for i in range(0,len(T),C)]))
