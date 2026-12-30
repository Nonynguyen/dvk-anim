import numpy as np
d=np.load('xuong.npz');k,ax,lap,may=d['k'],d['ax'],d['lap'],d['may']
for f in range(24,77):
    i=f-24
    if lap[i]: print(f,'lap');continue
    g=lambda s:' '.join('%d,%d'%tuple(k[i,j]) for j in s)
    print(f,may[i],'RA',g((6,8,10)),'LA',g((5,7,9)),'RL',g((12,14,16)),'LL',g((11,13,15)),'T',g((17,18,19)),'AX',ax[i].round())
