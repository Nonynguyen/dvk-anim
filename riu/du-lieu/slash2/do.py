import numpy as np, json
c=np.load('anims/riu/tmp/slash2/xuong3d.npz'); k,ax=c['k'],c['ax']; J={}
for q in 'abc':
    for f,v in json.load(open(f'anims/riu/tmp/xuong/kiem/{q}.json',encoding='utf8')).items(): J[int(f)]=v
z=np.load('anims/riu/tmp/xuong/xuong.npz'); L=dict(RA=(6,8,10),LA=(5,7,9),RL=(12,14,16),LL=(11,13,15)); E={}
def an(v,w): return abs((np.degrees(np.arctan2(v[1],v[0])-np.arctan2(w[1],w[0]))+180)%360-180)
for f,v in sorted(J.items()):
    i=f-24; a=v['axe']; r=np.subtract(a['head'],a['butt'])*[1,-1]; m=(ax[i,1]-ax[i,0])[[0,2]]; E.setdefault('riu',[]).append((an(r,m),f))
    for n,t in L.items():
        P=np.array(v[n],float) if v.get(n) else z['k'][i,list(t)]
        for u in (0,1):
            r=(P[u+1]-P[u])*[1,-1]
            if np.linalg.norm(r)>60: E.setdefault(n+'01'[u],[]).append((an(r,(k[i,t[u+1]]-k[i,t[u]])[[0,2]]),f))
    P=np.array(v['T'],float) if v.get('T') else z['k'][i,[17,18,19]]; E.setdefault('than',[]).append((an((P[1]-P[2])*[1,-1],(k[i,18]-k[i,19])[[0,2]]),f))
for n,e in E.items(): q=np.array(e); print(f"{n:5} TB {q[:,0].mean():.0f} do, trung vi {np.median(q[:,0]):.0f}; te nhat", [(int(b),int(a)) for a,b in sorted(e,reverse=True)[:5]])
lo=np.minimum(k[:,15,2],k[:,16,2]); print('nhay: co chan thap nhat', {f:round(float(lo[f-24]),2) for f in (131,136,139,142,145,148,150)}); print('duoi san', round(float(min(lo.min(),k[:,13:15,2].min())),2))
v=np.linalg.norm(np.diff(k[:,15:17,:2],axis=0),axis=-1); st=(k[1:,15:17,2]<.14)&(k[:-1,15:17,2]<.14); print('truot chan tru: TB %.1f cm/khung, khung >4cm:'%(100*v[st].mean()), [i+25 for i in range(207) if (v[i]*st[i]).max()>.04])
