import numpy as np
A=np.load('do3.npz');X=np.load('do4.npz');T={'3':np.load('tw3.npy'),'4':np.load('tw4.npy')}
cao=lambda t:0 if t<=42 or t>=54 else (2.1255*(1-(1-(t-42)/6.5)**2) if t<48.5 else 2.1255 if t<50 else 2.1255*(1-((t-50)/4)**2.2))
for n,Z in(('3',A),('4',X)):
  print('=====',n);S=np.min([Z[k] for k in Z if k.startswith('seg_')],0);print('depth',max(Z[k].max() for k in Z if k.startswith('D_')),'bvh',Z['bvh'].max(),[i for i in range(217) if Z['bvh'][i]>0],'axis min',S.min().round(1),S.argmin())
  print('jump',[(i,*[round(float(Z[k][i])-cao(i/2-10),2) for k in('pelz','ankz_l','ankz_r')],int(Z['knee_l'][i]),int(Z['knee_r'][i])) for i in(102,103,104,105,106,125,126,127,128,129,130,131,132)])
  print('stance f,ank,flexL,R,abdL,R,kneeL,R,soleL,R',[(i,*[int(round(Z[k][i])) for k in('ankles','hipflex_l','hipflex_r','hipabd_l','hipabd_r','knee_l','knee_r','footmin_l','footmin_r')]) for i in range(130,184,4)])
  g=[i for i in range(217) if i<=102 or i>=130]
  for s in'lr':
    for a,b in((44,66),(74,86),(86,98),(136,180),(180,216)):
      x,y=Z['ankx_'+s],Z['anky_'+s];st=np.hypot(np.diff(x[a:b+1]),np.diff(y[a:b+1]))*100;f=Z['footmin_'+s];lo=(f[a:b]<1.5)&(f[a+1:b+1]<1.5);print(s,a,b,'path',st.sum().round(),'net',round(100*float(np.hypot(x[b]-x[a],y[b]-y[a]))),'lift',f[a:b+1].max().round(1),'path grounded',st[lo].sum().round(),'max step',st.max().round(1))
    print(s,'sum slide',Z['slide_'+s][g].sum().round(),'dr_foot 78-84',Z['dr_foot_'+s][78:85].round(),'dr_foot 126-132',Z['dr_foot_'+s][126:133].round(),'103-106',Z['dr_foot_'+s][103:107].round(),'ankle max',Z['ankle_tot_'+s].max().round(),Z['ankle_tot_'+s].argmax(),'ktw',np.abs(Z['kneetwist_'+s]).max().round(1),'minsole',Z['footmin_'+s].min().round(2),'abd max',Z['hipabd_'+s].max().round(),Z['hipabd_'+s].argmax(),'min',Z['hipabd_'+s].min().round(),Z['hipabd_'+s].argmin(),'torso',Z['torso_'+s].max())
    big=[(i,int(Z['dr_foot_'+s][i]),int(Z['dr_thigh_'+s][i])) for i in range(1,217) if Z['dr_foot_'+s][i]>25 or Z['dr_thigh_'+s][i]>25];print('  bigrot',big)
    kj=np.diff(Z['knee_'+s]);print('  knee jumps>12',[(i+1,int(kj[i])) for i in range(216) if abs(kj[i])>12]); print('  kneemax',Z['knee_'+s].max().round(),Z['knee_'+s].argmax())
  m=np.minimum(Z['footmin_l'],Z['footmin_r']);print('both off',[(i,round(float(m[i]),1)) for i in g if m[i]>1]);t=T[n];print('twist',np.abs(t[:,0]).max().round(),np.abs(t[:,0]).argmax(),'frames>45',[i for i in range(217) if abs(t[i,0])>45], 'pelyaw step max',np.abs((np.diff(t[:,4])+180)%360-180).max().round(),'pelz min',Z['pelz'].min().round(2))
