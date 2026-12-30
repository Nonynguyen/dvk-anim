import numpy as np, sua
z=np.load('x3d.npz'); P,pr,pt,T=z['P'],z['pr'],z['pt'],float(z['T']); N=50
import cv2
from ve import net, anh
fr = [19, 24, 82, 34, 36, 38, 88, 39, 90, 41, 42, 143, 49, 51, 54, 56, 57, 107, 58, 61]; Q = []; tp = lambda q: (q[[2, 1, 0]], q[3:6], q[6:9], q[9:12], q[12:15])
for f in fr:
    i = int(round(sua.pk[sua.fk.index(f)] / T * N)) % N; im = anh(f); net(im, tp(pr[i]), pr[i, 15:].ravel()); im = im[:800, :1100]; b = np.full((800, 700, 3), 30, 'uint8'); q = np.stack([P[i, :, 1] * 170 + 230, 330 - P[i, :, 2] * 150], -1); net(b, tp(q), q[15:].ravel()); im = np.hstack([im, b]); cv2.putText(im, f'{f} p{pt[i]:.0f}', (10, 50), 0, 1.6, (0, 0, 255), 4); Q.append(cv2.resize(im, (540, 240), interpolation=cv2.INTER_AREA))
cv2.imwrite('v3d.jpg', np.vstack([np.hstack(Q[i:i + 4]) for i in range(0, 20, 4)]))
