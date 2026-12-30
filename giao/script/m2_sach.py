"""Lam sach khop clip spear new (chay trong anims/giao/tmp/moi): doi trai/phai, bo khop vang -> sach.npz, in so do dang"""
import numpy as np
d=np.load('dc.npz'); m=d['f']>=138; f,k,s=d['f'][m],d['k'][m].copy(),d['s'][m].copy(); SW=np.arange(26)
for a,b in((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14),(15,16),(20,21),(22,23),(24,25)): SW[a],SW[b]=b,a
w=((f>=174)&(f<=195))|((f>=253)&(f<=254)); k[w]=k[w][:,SW]; s[w]=s[w][:,SW]
MU=np.isin(f,[247,248,250,251]); L=[(11,13),(13,15),(12,14),(14,16),(5,7),(7,9),(6,8),(8,10)]; sua=0
# khop vang: lech xa trung vi 5 khung quanh no trong khi hai ben dung yen
for _ in range(2):
    for i in range(len(f)):
        if MU[i]: continue
        for j in range(5,17):
            t=[q for q in range(i-2,i+3) if q!=i and 0<=q<len(f) and not MU[q] and abs(f[q]-f[i])<=4]
            if len(t)<3: continue
            p=k[t,j]; md=np.median(p,0); sp=np.median(np.linalg.norm(p-md,axis=1)); e=np.linalg.norm(k[i,j]-md)
            if e>60+3*sp:
                a=max([q for q in t if q<i],default=None); b=min([q for q in t if q>i],default=None)
                k[i,j]=k[a if b is None else b,j] if a is None or b is None else k[a,j]+(k[b,j]-k[a,j])*(f[i]-f[a])/(f[b]-f[a]); sua+=1
np.savez('sach.npz',f=f,k=k,s=s,mu=MU); print('khung',len(f),'khop da sua',sua)
def goc(a,b,c): u,v=a-b,c-b; return np.degrees(np.arccos(u@v/np.linalg.norm(u)/np.linalg.norm(v)))
for ten,a,b in(('thu dau',148,158),('dam cheo',181,187),('dung mot chan',212,219),('chom dam',229,233),('bo xuong',260,268),('gio giao',318,323),('thu cuoi',340,365)):
    q=np.median(k[(f>=a)&(f<=b)],0); hip=(q[11]+q[12])/2; sh=(q[5]+q[6])/2; leg=np.mean([np.linalg.norm(q[11+o]-q[13+o])+np.linalg.norm(q[13+o]-q[15+o]) for o in(0,1)])
    print(f'{ten:14s} goi P {goc(q[12],q[14],q[16]):4.0f} T {goc(q[11],q[13],q[15]):4.0f} | hai co chan cach {np.linalg.norm(q[15]-q[16])/leg:.2f} dai chan | than nghieng {np.degrees(np.arctan2(sh[0]-hip[0],hip[1]-sh[1])):4.0f} | doc vai {np.degrees(np.arctan2(*(q[5]-q[6])[::-1])):4.0f} doc hong {np.degrees(np.arctan2(*(q[11]-q[12])[::-1])):4.0f}')
