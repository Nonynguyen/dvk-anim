from lib import *
B=D['new']['bones'];d0=D['new'];N=len(d0['co']);dn=B[d0['I'][np.arange(N),d0['W'].argmax(1)]]
for ac,g in(('Chuoi','skirt'),('Chuoi','cape'),('Vao4','cape'),('Ve3','cape'),('Ve2','skirt')):
  ix=np.where(np.char.startswith(dn,g))[0]
  for k in('new','old'):
    d=D[k];Q=np.array([lbs(d,s,ix) for s in d['S_'+ac]])-d['P_'+ac][:,list(B).index('pelvis'),:3,3][:,None]
    v=np.linalg.norm(np.diff(Q,axis=0),axis=2)*1e3;a=np.linalg.norm(np.diff(Q,2,axis=0),axis=2)*3600
    f=a.max(1);t=np.argsort(-f)[:6];p=np.percentile(v,95,axis=1);u=np.argsort(-p)[:6]
    print(ac,g,k,'maxacc',[(int(i)+1,int(f[i]),dn[ix[a[i].argmax()]],int((a[i]>1500).sum())) for i in t],'step p95 mm',[(f'{i}>{i+1}',int(p[i])) for i in u])
