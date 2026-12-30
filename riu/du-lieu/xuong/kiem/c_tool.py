import cv2,numpy as np,sys,json,os
# frames cols out tilew mode x0,y0,w,h [grid] [gamma]
F=[int(x) for x in sys.argv[1].split(',')];C=int(sys.argv[2]);W=int(sys.argv[4]);m=sys.argv[5]
x0,y0,w,h=map(int,sys.argv[6].split(','));G=int(sys.argv[7]) if len(sys.argv)>7 else 100;g=float(sys.argv[8]) if len(sys.argv)>8 else .5
d=np.load('xuong.npz');k=d['k'];ax=d['ax']
J=json.load(open('kiem/c.json')) if os.path.exists('kiem/c.json') else {}
L={'RA':(6,8,10),'LA':(5,7,9),'RL':(12,14,16),'LL':(11,13,15),'T':(17,18,19)}
CO={'RA':(255,120,20),'LA':(0,140,255),'RL':(255,200,60),'LL':(0,80,255),'T':(60,210,60)};Q=[]
for f in F:
    im=cv2.LUT(cv2.imread(f'f/{f:03d}.jpg'),(255*(np.arange(256)/255)**g).astype('uint8'))[y0:y0+h,x0:x0+w]
    s=W/w;im=cv2.resize(im,(W,int(im.shape[0]*s)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    P=lambda p:(int(np.clip((p[0]-x0)*s,-9999,9999)),int(np.clip((p[1]-y0)*s,-9999,9999)))
    if G:
        for x in range((x0+G-1)//G*G,x0+w,G):
            cv2.line(im,P((x,y0)),P((x,y0+h)),(200,160,0),1);cv2.putText(im,str(x),(P((x,0))[0]+2,12),0,.42,(0,0,200),1,cv2.LINE_AA)
        for y in range((y0+G-1)//G*G,y0+h,G):
            cv2.line(im,P((x0,y)),P((x0+w,y)),(200,160,0),1);cv2.putText(im,str(y),(2,P((0,y))[1]-2),0,.42,(0,0,200),1,cv2.LINE_AA)
    if m!='raw':
        e=J.get(str(f),{}) if m=='new' else {}
        a=e.get('axe');A,B=(a['butt'],a['head']) if a else (ax[f-24][:2],ax[f-24][2:])
        cv2.line(im,P(A),P(B),(200,60,230),2,cv2.LINE_AA);cv2.circle(im,P(B),8,(200,60,230),2)
        if a:
            b=np.array(B)+np.array(a['blade'])*110;cv2.line(im,P(B),P(b),(255,0,255),2)
            for H,c in(('R',CO['RA']),('L',CO['LA'])):
                t=e['grip'][H]
                if t is not None: cv2.drawMarker(im,P(np.array(A)+(np.array(B)-np.array(A))*t),c,cv2.MARKER_TILTED_CROSS,16,3)
        for n,ix in L.items():
            p=e.get(n) or [k[f-24][j] for j in ix]
            for a_,b_ in zip(p,p[1:]): cv2.line(im,P(a_),P(b_),CO[n],3 if n in e or m=='old' else 2,cv2.LINE_AA)
            for q in p: cv2.circle(im,P(q),4,(255,255,255),-1);cv2.circle(im,P(q),4,(0,0,0),1)
    cv2.putText(im,str(f),(W-85,32),0,1,(0,0,255),3);Q.append(im)
while len(Q)%C:Q.append(np.full_like(Q[0],255))
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(Q[i:i+C]) for i in range(0,len(Q),C)]))
