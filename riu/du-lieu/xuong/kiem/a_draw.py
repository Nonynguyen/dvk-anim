import cv2,json,sys,numpy as np
J=json.load(open('kiem/a.json'));F=sys.argv[1].split(',');C=int(sys.argv[2]);T=[];W=int(sys.argv[4]) if len(sys.argv)>4 else 660
col=dict(RA=(255,120,20),LA=(0,140,255),RL=(255,120,20),LL=(0,140,255),T=(60,210,60))
for f in F:
    e=J[f];im=cv2.imread(f'f/{int(f):03d}.jpg');im=cv2.LUT(im,(255*(np.arange(256)/255)**.5).astype('uint8'));P=lambda p:tuple(int(v) for v in p)
    b,h=np.array(e['axe']['butt']),np.array(e['axe']['head']);cv2.line(im,P(b),P(h),(200,60,230),4,16);cv2.circle(im,P(h),13,(200,60,230),4)
    cv2.arrowedLine(im,P(h),P(h+100*np.array(e['axe']['blade'])),(255,0,255),4,16)
    for s,c in(('R',(255,0,0)),('L',(0,80,255))):
        if e['grip'][s] is not None: cv2.drawMarker(im,P(b+(h-b)*e['grip'][s]),c,cv2.MARKER_CROSS,34,6)
    for l in col:
        q=e[l]
        for i in(0,1):cv2.line(im,P(q[i]),P(q[i+1]),col[l],7,16)
        for p in q:cv2.circle(im,P(p),8,(255,255,255),-1);cv2.circle(im,P(p),8,(0,0,0),2)
    x0=100 if int(f)>=66 else 350 if int(f) in(63,64) else 230
    im=im[:950,x0:x0+1000];cv2.putText(im,f,(15,80),0,2.6,(0,0,255),7);T.append(cv2.resize(im,(W,int(W*.95)),interpolation=3))
while len(T)%C:T.append(np.full_like(T[0],255))
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(T[i:i+C]) for i in range(0,len(T),C)]))
