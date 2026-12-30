import cv2,numpy as np
d=np.load('sach.npz');f,k,s=d['f'],d['k'],d['s'];np.save('z.npy',f)
B=((5,7,1),(7,9,1),(6,8,0),(8,10,0),(11,13,1),(13,15,1),(12,14,0),(14,16,0),(5,6,2),(11,12,2),(5,11,2),(6,12,2),(15,20,1),(16,21,0),(18,17,2))
o=[]
for i,x in enumerate(f):
    if x>332: break
    im=cv2.imread(f'f{x:04d}.jpg')
    for a,b,c in B: cv2.line(im,*[tuple(int(v) for v in k[i,j]) for j in(a,b)],((40,40,255),(255,120,0),(0,220,0))[c],8)
    c=np.median(k[i,5:17],0);x0=int(np.clip(c[0]-330,0,1790-660));y0=int(np.clip(c[1]-330,0,1002-660));z=cv2.resize(im[y0:y0+660,x0:x0+660],(240,240));cv2.putText(z,f'{x} {s[i,5:18].mean():.2f}',(4,20),0,.6,(0,0,0),2);o.append(z)
for q in range(0,len(o),48):
    t=o[q:q+48];t+=[o[0]*0]*(48-len(t));cv2.imwrite(f'o{q//48}.jpg',np.vstack([np.hstack(t[r:r+8]) for r in range(0,48,8)]))
print(len(o))
