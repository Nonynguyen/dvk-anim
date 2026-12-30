"""Noi thoi gian (bo doan tam dung), lam muot nhe, tim vong lap, do nhip chan. Ra lien.npz + soi.jpg"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np, cv2, sys
sys.path.insert(0,DVK+'/anims/giao/script'); from ve import net
z=np.load('dc.npz'); f,k,s,g=z['f'],z['k'],z['s'],z['g'][:,:4].copy()
DUNG=22; bo=(f>245)&(f<268); f,k,s,g=f[~bo],k[~bo],s[~bo],g[~bo]; t=np.where(f>=268,f-DUNG,f).astype(float)
# giao: goc + 2 dau, loc trung vi 5 khung
q=g.copy()
for i in range(len(f)): a=slice(max(0,i-2),i+3); g[i]=np.median(q[a],0) if np.abs(q[i]-np.median(q[a],0)).max()>40 else q[i]
print('giao sua',[int(f[i]) for i in range(len(f)) if np.abs(q[i]-g[i]).max()>1])
T=np.arange(29,int(t[-1])+1); I=lambda a:np.stack([np.interp(T,t,a[:,j]) for j in range(a.shape[1])],1); k2=I(k.reshape(len(k),-1)).reshape(len(T),26,2); g2=I(g); s2=I(s)
hip=(k2[:,11]+k2[:,12])/2; r=(k2-hip[:,None])[:,5:20].reshape(len(T),-1); gr=(g2.reshape(-1,2,2)-hip[:,None]).reshape(len(T),-1); x=np.c_[r,gr*.5]; i0=lambda a:int(a-29)
for ten,a0,a1,n0,n1 in (('di',70,135,28,37),('chay',222,246,20,26)):
    c=[]
    for a in range(a0,a1):
        for n in range(n0,n1):
            if i0(a+n)+1>=len(T) or a+n>(172 if ten=='di' else 274): continue
            d=np.sqrt(((x[i0(a+n)]-x[i0(a)])**2).reshape(-1,2).sum(1)).mean()+np.sqrt((((x[i0(a+n)+1]-x[i0(a+n)])-(x[i0(a)+1]-x[i0(a)]))**2).reshape(-1,2).sum(1)).mean(); c.append((round(d,1),a,n))
    c.sort(); print(ten,'vong lap (lech px, dau, dai):',c[:6])
cao=k2[0:4,15:17,1].max()-k2[0:4,17,1].mean(); print('cao dung px',cao)
for ten,a,b in (('di',75,163),('chay',229,274)):
    u=slice(i0(a),i0(b)); low=k2[u][:,[15,16],1]; dd=[]
    for j in (15,16):
        y=k2[u][:,j,1]; vx=-np.diff((k2[u][:,j]-hip[u]),axis=0)[:,0]; ok=y[1:]>np.percentile(y,65); dd.append(np.median(vx[ok&(vx>0)]))
    print(ten,'chan tru lui px/khung',np.round(dd,1),'~',np.round(np.mean(dd)*30*1.6/cao,2),'m/s o man hinh (nguoi dung thu the cao ~1.6m)','hong nhun px',round(np.ptp(hip[u][:,1])),'nghieng',np.degrees(np.arctan2((k2[u][:,18]-hip[u])[:,0],-(k2[u][:,18]-hip[u])[:,1])).mean().round())
v=np.load('../vid/xuong.npz') if __import__('os').path.exists('../vid/xuong.npz') else None
if v is not None:
    a=v['k'][0][5:20]; b=k[0][5:20]; n=lambda p:(p-p.mean(0))/np.linalg.norm(p-p.mean(0),axis=1).mean(); w=np.linalg.norm(n(a)-n(b),axis=1); G=v['g'][0]; an=lambda r:np.degrees(np.arctan2(-(r[3]-r[1]),r[2]-r[0]))
    print('the thu so combo: lech TB',w.mean().round(3),'max',w.max().round(3),'goc giao combo',an(G[:4]).round() , 'clip nay (mui trai)',(np.degrees(np.arctan2(g[0,1]-g[0,3],g[0,2]-g[0,0]))).round())
np.savez('lien.npz',T=T,k=k2,s=s2,g=g2,f=f,t=t)
F=[int(a) for a in sys.argv[1:]] or [32,40,48,58,68,75,83,91,99,107,115,123,131,139,155,171,180,190,209,214,220,226,230,235,238,241,244,268,274,280,286,290,293,297,300,304]
o=[]
for a in F:
    i=int(np.abs(f-a).argmin()); im=cv2.imread(f'f{f[i]:03d}.jpg'); net(im,k[i],np.r_[g[i,2:4],g[i,:2]],6); im=cv2.resize(im,(330,216),interpolation=3); cv2.putText(im,str(f[i]),(5,26),0,.8,(0,0,200),2); o.append(im)
while len(o)%6:o.append(o[0]*0)
cv2.imwrite('soi.jpg',np.vstack([np.hstack(o[i:i+6]) for i in range(0,len(o),6)]))
