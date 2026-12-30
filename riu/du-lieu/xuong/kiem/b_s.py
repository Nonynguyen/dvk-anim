import cv2,json,numpy as np
D=json.load(open('kiem/b.json'));T=[]
for f in D:
    a=D[f]['axe'];b=np.array(a['butt'],float);h=np.array(a['head'],float);u=(h-b)/np.hypot(*(h-b));n=np.array([-u[1],u[0]]);L=np.hypot(*(h-b))
    s=np.linspace(-.08,1.08,560)[None,:]*L;w=np.linspace(-45,45,90)[:,None]
    im=cv2.LUT(cv2.imread(f'f/{int(f):03d}.jpg'),(255*(np.arange(256)/255)**.45).astype('uint8'))
    m=cv2.remap(im,(b[0]+u[0]*s+n[0]*w).astype('float32'),(b[1]+u[1]*s+n[1]*w).astype('float32'),1)
    m[45,::6]=(255,0,255);m[[25,65],::12]=(0,160,0)
    for t in(0,1):m[:,int((t+.08)/1.16*560)]=(0,0,255)
    cv2.putText(m,f,(3,14),0,.5,(0,0,255),1);m[-1]=0;T.append(m)
while len(T)%3:T.append(np.full_like(T[0],255))
n=len(T)//3;cv2.imwrite('kiem/b_s.jpg',np.hstack([np.vstack(T[i*n:(i+1)*n]) for i in range(3)]))
