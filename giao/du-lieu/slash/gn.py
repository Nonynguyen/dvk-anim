exec(open('vg.py',encoding='utf-8').read().split("if __name__=='__main__'")[0])
n=len(T); Z=[None]*n
for a in range(5):
    q=np.load(f'gi_{a}.npz')['q']
    for i,z in zip(range(a,n,5),q): Z[i]=z
C=Z[0][:,0]*1.; bk=[]
for i in range(1,n):
    u=Z[i][:,1:4]@Z[i-1][:,1:4].T; an=np.degrees(np.arccos(np.clip(abs(u),0,1))); d_=np.linalg.norm(Z[i][:,None,4:7]-Z[i-1][None,:,4:7],axis=-1); p=C[None]+an/12+(np.maximum(an-60,0)/10)+d_/80; bk.append(p.argmin(1)); C=Z[i][:,0]*1.+p.min(1)
q=[int(C.argmin())]
for b in bk[::-1]: q.append(int(b[q[-1]]))
q=q[::-1]; z=np.array([Z[i][q[i]] for i in range(n)]); z[0,1:4]*=1
def lat(i): z[i,1:4]*=-1; z[i,7]=730-z[i,7]
if z[0,3]>0: lat(0)                                              # dau chuoi: luoi chuc xuong
for i in range(1,n):
    if z[i,1:4]@z[i-1,1:4]<0: lat(i)
a=np.degrees(np.arccos(np.clip((z[1:,1:4]*z[:-1,1:4]).sum(1),-1,1))); print('diem',np.round(z[:,0],0).astype(int).tolist()); print('goc buoc',a.astype(int).tolist()); np.savez('gn.npz',z=z)
def tam(I,ra): 
    o=[cv2.resize(ve(i,z[i],730),(240,480),interpolation=cv2.INTER_AREA) for i in I]; o+=[o[0]*0]*(-len(o)%8); cv2.imwrite(ra,np.vstack([np.hstack(o[k:k+8]) for k in range(0,len(o),8)]))
tam(range(0,64,2),'g1.jpg'); tam(range(64,128,2),'g2.jpg')
