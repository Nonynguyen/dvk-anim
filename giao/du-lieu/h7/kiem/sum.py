import pickle,sys,numpy as np
ac=sys.argv[1]
R={k:pickle.load(open(f'pen_{k}_{ac}.pkl','rb')) for k in('new','old')}
nm=['skirtV n','skirtV mm','capeV n','capeV mm','poke n','poke mm']
g={'legs':('thigh','calf','foot'),'arms':('uarm','larm','hand'),'torso':('torso',)}
for G,pre in g.items():
  for k in R:
    F=np.array([f for f,_ in R[k]]);A=np.array([[r[x] for x in r if x.startswith(pre)] for _,r in R[k]])
    n=A[:,:,[0,2,4]].sum(1);mm=A[:,:,[1,3,5]].max(1)
    for j,l in enumerate(('skirt verts in','cape verts in','limb thru cloth')):
      o=np.argsort(-n[:,j])[:8];print(f'{G:5} {k} {l:16} mean n {n[:,j].mean():6.1f} frames>5mm {(mm[:,j]>5).mean()*100:3.0f}% >20mm {(mm[:,j]>20).mean()*100:3.0f}% max {mm[:,j].max():5.0f}mm | worst',[(int(F[i]),int(n[i,j]),int(mm[i,j])) for i in o])
