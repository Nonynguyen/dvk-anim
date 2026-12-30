import numpy as np
X=np.load('do.npz');cao=lambda t:0 if t<=42 or t>=54 else (2.1255*(1-(1-(t-42)/6.5)**2) if t<48.5 else 2.1255 if t<50 else 2.1255*(1-((t-50)/4)**2.2))
for i in list(range(99,110))+list(range(122,135)):
    print(i,'cao %.2f pelvis-cao %.2f  ankz-cao L %.2f R %.2f'%(cao(i/2-10),X['pelz'][i]-cao(i/2-10),X['ankz_l'][i]-cao(i/2-10),X['ankz_r'][i]-cao(i/2-10)),'knee',*[round(X['knee_'+s][i]) for s in 'lr'],'solemin',*[round(X['footmin_'+s][i],1) for s in 'lr'])
for s in 'lr':
    v=X['footmin_'+s];g=[i for i in range(217) if (i<=102 or i>=130)]
    print(s,'frames floating >3cm on ground phase',[(i,round(v[i])) for i in g if v[i]>3][::4], 'min',v.min())
print('both feet >2cm off floor on ground phase',[i for i in range(217) if (i<=102 or i>=130) and min(X['footmin_l'][i],X['footmin_r'][i])>2])
for s in 'lr':
    d=np.hypot(np.diff(X['balx_'+s]),np.diff(X['baly_'+s]))*100;print(s,'ball travel while sole<1.5cm:',[(i+1,round(d[i],1)) for i in range(216) if X['footmin_'+s][i]<1.5 and X['footmin_'+s][i+1]<1.5 and d[i]>2])
