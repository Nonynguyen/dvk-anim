import numpy as np
from collections import OrderedDict
def runs(m):
    j=np.where(m)[0];o=[]
    for k in j:
        if o and k==o[-1][1]+1:o[-1][1]=int(k)
        else:o.append([int(k),int(k)])
    return ' '.join(f'{a}-{b}' for a,b in o)
A={}
for v in ('_3','_4'):
    o=np.load(f'out{v}.npz');D=np.load(f'd{v}.npz');N=list(D['names']);P=D['P'];print('=====',v or 'old')
    for s in 'rl':
        q=lambda k:o[s+k]; H=q('dist')<6; print('--',s,'held',runs(H),H.sum())
        print('  |sup|>90',int((abs(q('sup'))>90)[H].sum()),runs(H&(abs(q('sup'))>90)),'max',int(abs(q('sup'))[H].max()),'| >110',runs(H&(abs(q('sup'))>110)))
        print('  humeral>90 all',runs(abs(q('ht'))>90),'max',int(abs(q('ht')).max()),'>110',runs(abs(q('ht'))>110))
        print('  ext>60',runs(H&(q('fl')<-60)),'flex>70',runs(H&(q('fl')>70)),'fl range',int(q('fl')[H].min()),int(q('fl')[H].max()),'rad>20',runs(H&(q('rd')>20)),'rad>30',runs(H&(q('rd')>30)),'uln>35',runs(H&(q('rd')<-35)),'rd range',int(q('rd')[H].min()),int(q('rd')[H].max()),'med',round(float(np.median(q('rd')[H])),1),'tot>45',runs(H&(q('tot')>45)))
        tb=q('twb'); print('  twist bone jump>60 (rotation wrap-free angle)',[(int(i)+1,int(abs((np.diff(tb)[i]+180)%360-180))) for i in range(216) if abs((np.diff(tb)[i]+180)%360-180)>40])
        print('  fingertip in shaft',int((q('tipd')[H]<1.5).sum()),'/',int(H.sum()),'min',q('tipd')[H].min().round(2),'med',np.median(q('tipd')[H]).round(2),'max',q('tipd')[H].max().round(1),'thumb med',np.median(q('thd')[H]).round(2),'palmF min',q('pf')[H].min().round(2),'palm-shaft cm',q('dist')[H].min().round(1),q('dist')[H].max().round(1), 'thumb-tip min',q('tt')[H].min().round(2))
        def w(a,b=None):
            X=P[:,N.index(a+s),:3,:3]
            if b: X=np.einsum('nji,njk->nik',P[:,N.index(b+s),:3,:3],X)
            d=np.einsum('nji,njk->nik',X[:-1],X[1:]);return np.degrees(np.arccos(np.clip((np.trace(d,axis1=1,axis2=2)-1)/2,-1,1)))
        for n,x in (('hand/forearm',w('hand_','lowerarm_')),('forearm world',w('lowerarm_')),('upperarm world',w('upperarm_')),('hand world',w('hand_'))): print('  ',n,'>40:',[(i+1,int(x[i])) for i in np.where(x>40)[0]])
        C=P[:,N.index('chest'),:3,:3]@np.swapaxes(D['rest'][N.index('chest'),:3,:3],0,1);U,E,W=[P[:,N.index(n+s),:3,3] for n in('upperarm_','lowerarm_','hand_')];n=(W-U);n/=np.linalg.norm(n,axis=1)[:,None];c=(E-U);c=c-n*(c*n).sum(1)[:,None];c/=np.linalg.norm(c,axis=1)[:,None];c=np.einsum('nji,nj->ni',C,c)*[-1,-1,1]
        print('  elbow (right,fwd,up)',[(k,c[k].round(1).tolist()) for k in list(range(0,28,4))+list(range(180,217,6))]); print('  elbow fwd>.5',runs(c[:,1]>.5))
