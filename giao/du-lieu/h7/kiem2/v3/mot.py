from lib import *
B=list(D['new']['bones']);bi={b:i for i,b in enumerate(B)};N=len(D['new']['co']);d0=D['new']
dn=np.array(B)[d0['I'][np.arange(N),d0['W'].argmax(1)]];mv=np.full(N,-1);mv[d0['tri'].ravel()]=np.repeat(d0['mat'],3)
G={'skirt':np.where(np.char.startswith(dn,'skirt')&(mv==2))[0],'cape':np.where(np.char.startswith(dn,'cape')&(mv==2))[0]}
tri=d0['tri'];co=d0['co']
def top(a,n=8,off=0):return [(int(i)+off,round(float(a[i]),2)) for i in np.argsort(-a)[:n]]
for ac in('Chuoi','Ve1','Ve2','Ve3','Vao4'):
  for g,ix in G.items():
    ts=tri[np.isin(tri,ix).all(1)];rm=np.full(N,-1);rm[ix]=np.arange(len(ix));t=rm[ts]
    E=np.unique(np.sort(np.r_[t[:,:2],t[:,1:],t[:,[2,0]]],1),axis=0);rl=np.linalg.norm(co[ix][E[:,0]]-co[ix][E[:,1]],axis=1);E=E[rl>.01];rl=rl[rl>.01]
    for k in('new','old'):
      S=D[k]['S_'+ac];P=D[k]['P_'+ac][:,bi['pelvis'],:3,3];X=np.array([lbs(D[k],s,ix) for s in S]);Q=X-P[:,None]
      a=np.linalg.norm(np.diff(Q,2,axis=0),axis=2)*3600;j=np.linalg.norm(np.diff(Q,3,axis=0),axis=2)*1e3
      p=np.percentile(a,95,axis=1)
      v=np.diff(Q,axis=0);rev=((v[1:]*v[:-1]).sum(2)<0)&(np.linalg.norm(v[1:],axis=2)>.01)&(np.linalg.norm(v[:-1],axis=2)>.01)
      n=np.cross(X[:,t[:,1]]-X[:,t[:,0]],X[:,t[:,2]]-X[:,t[:,0]]);n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-12
      fl=((n[1:]*n[:-1]).sum(2)<.5).mean(1)*100
      st=np.linalg.norm(X[:,E[:,0]]-X[:,E[:,1]],axis=2)/rl;s99=np.percentile(st,99,axis=1)
      z=X[:,:,2].min(1)*1e3
      print(f'{ac} {g} {k}: acc p95 median {np.median(p):.0f} mean {p.mean():.0f} peak {top(p,7,1)}\n   acc max {a.max():.0f}; jerk mean {j.mean():.2f}mm; reversals% {rev.mean()*100:.2f} worst {top(rev.mean(1)*100,5,1)}; tri turn>60deg/frame % {top(fl,6,1)}\n   stretch p99 mean {s99.mean():.2f} worst {top(s99,6)} edges>1.5x mean {(st>1.5).mean()*100:.1f}% <0.5x {(st<.5).mean()*100:.1f}%  minz mm {z.min():.0f} at {z.argmin()} frames<-10: {(z<-10).sum()}')
# joins
for k in D:
  d=D[k];ix=np.r_[G['skirt'],G['cape']]
  def loc(c,f):
    M=d['P_'+c][f,bi['pelvis']];return (np.c_[lbs(d,d['S_'+c][f],ix),np.ones(len(ix))]@np.linalg.inv(M).T)[:,:3]
  for a,b in(('Ve1','Danh1'),('Ve2','Danh1'),('Ve3','Danh1'),('Thu','Danh1'),('Chuoi','Danh1'),('Thu','Vao4')):
    e=np.linalg.norm(loc(a,-1)-loc(b,0),axis=1);print(k,a,'end->',b,'start max mm %.1f'%(e.max()*1e3))
  for a,b in(('Danh1','Ve1'),('Danh2','Ve2'),('Danh3','Ve3'),('Vao4','Danh4'),('Danh4','Thu'),('Danh1','Danh2'),('Danh2','Danh3'),('Danh3','Danh4')):
    q=lambda c,f:lbs(d,d['S_'+c][f],ix)-d['P_'+c][f,bi['pelvis'],:3,3]
    va=q(a,-1)-q(a,-2);vb=q(b,1)-q(b,0);print(k,a,b,'velocity jump p95 %.1f mm/f (speed %.1f)'%(np.percentile(np.linalg.norm(vb-va,axis=1),95)*1e3,np.percentile(np.linalg.norm(va,axis=1),95)*1e3))
