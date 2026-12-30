from lib import *
n,o=D['new'],D['old'];B=n['bones']
for k in('co','tri','I','W','mat'):print(k,np.abs(n[k]-o[k]).max() if n[k].shape==o[k].shape else 'shape')
al=np.arange(len(n['co']))
for k in D:print(k,'LBS err',np.abs(lbs(D[k],D[k]['S_Chuoi'][180],al)-D[k]['chk']).max())
for a in[x[2:] for x in n if x[:2]=='P_']:
    p,q=n['P_'+a],o['P_'+a]
    if p.shape!=q.shape:print(a,p.shape,q.shape);continue
    e=np.abs(p-q)
    ch=[(b,round(float(np.linalg.norm(p[:,i,:3,3]-q[:,i,:3,3],axis=1).max()),4)) for i,b in enumerate(B) if e[:,i].max()>1e-5]
    print(a,'spear',np.abs(n['G_'+a]-o['G_'+a]).max(),'non-cloth changed',[c for c in ch if not c[0].startswith(('skirt','cape'))],'cloth',max([c[1] for c in ch if c[0].startswith(('skirt','cape'))],default=0))
# compat of clips
cl=np.array([b.startswith(('skirt','cape')) for b in B])
dom=n['I'][al,n['W'].argmax(1)];cv=np.where(cl[dom])[0]
for nm in D:
    d=D[nm];P=lambda c,f:lbs(d,d['S_'+c][f],al)
    def j(a,fa,b,fb):
        e=np.linalg.norm(P(a,fa)-P(b,fb),axis=1);print(nm,a,fa,'->',b,fb,'cloth max mm %.1f body max %.1f'%(e[cv].max()*1e3,np.delete(e,cv).max()*1e3))
    for x in[('Thu',-1,'Thu',0),('Thu',0,'Danh1',0),('Thu',0,'Chuoi',0),('Danh1',-1,'Danh2',0),('Danh2',-1,'Danh3',0),('Danh3',-1,'Danh4',0),('Danh1',-1,'Ve1',0),('Danh2',-1,'Ve2',0),('Danh3',-1,'Ve3',0),('Danh4',-1,'Chuoi',210),('Danh3',-1,'Vao4',0),('Vao4',-1,'Danh4',0),('Thu',0,'Vao4',0),('Ve1',-1,'Thu',0),('Ve2',-1,'Thu',0),('Ve3',-1,'Thu',0),('Chuoi',-1,'Thu',0),('Danh4',-1,'Thu',0),('Chuoi',52,'Danh1',-1),('Chuoi',52,'Danh2',0),('Chuoi',82,'Danh3',0),('Chuoi',128,'Danh4',0)]:j(*x)
