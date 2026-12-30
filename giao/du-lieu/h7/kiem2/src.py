import numpy as np
D=np.load('../../slash/dl.npz'); print(D.files)
q=lambda n,i:D[n][i]
def M(k):
    w,x,y,z=k; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
for s,ts in(('l',(101,102,103,104,110,111,178,179,180,120,121)),('r',(110,111,112,113,152,153,154,155,156,102,103,161,162))):
    for t in ts: i=int((t-78)*2); C=M(D['q_chest'][i]).T; print(s,t,np.round(C@D['bt_'+s][i],2),np.round(C@D['ct_'+s][i],2))
