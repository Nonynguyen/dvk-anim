"""Ghep 8 cach nhin x 2 (doi trai/phai) thanh mot chuoi xuong lien mach (Viterbi) + do cay giao theo mau xam. Ra xuong_may.npz"""
import numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor as X
D = [np.load(f'rt_{i}.npz') for i in range(3)]; f = np.concatenate([d['f'] for d in D]); o = f.argsort(); f = f[o]; K = np.concatenate([d['k'] for d in D])[o]; S = np.concatenate([d['s'] for d in D])[o]; SW = np.arange(26)
for a, b in ((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14),(15,16),(20,21),(22,23),(24,25)): SW[a], SW[b] = b, a
K = np.concatenate([K, K[:, :, SW]], 1); S = np.concatenate([S, S[:, :, SW]], 1); n, q = K.shape[:2]; J = list(range(5, 18)); U = -4. * S[:, :, J].mean(2); U[0, 8:] += 9; U[-1, 8:] += 0; C = U[0].copy(); bk = np.zeros((n, q), int)
for i in range(1, n):
    d = np.linalg.norm(K[i][:, None, J] - K[i - 1][None][:, :, J], axis=-1); w = np.sqrt(S[i][:, None, J] * S[i - 1][None][:, :, J]) + 1e-3; p = (np.minimum(d / (30 * (f[i] - f[i - 1]) + 20), 4) * w).sum(-1) / w.sum(-1) * .8; T = C[None] + p; bk[i] = T.argmin(1); C = U[i] + T.min(1)
s = [int(C.argmin())]
for i in range(n - 1, 0, -1): s.append(int(bk[i][s[-1]]))
s = np.array(s[::-1]); k = K[np.arange(n), s].copy(); c = S[np.arange(n), s].copy()
for i in range(n):
    for j in range(26):
        e = (np.linalg.norm(K[i, :, j] - k[i, j], axis=1) < 35) & (S[i, :, j] > .3)
        if e.sum() > 2: k[i, j] = np.average(K[i, e, j], axis=0, weights=S[i, e, j] ** 2)
im = lambda a: cv2.imread(f'f_{a:03d}.jpg'); nen = np.median(np.stack([im(a) for a in range(1, 138, 6)]), 0).astype('uint8')
def giao(i):
    a = im(f[i]); h = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); m = (np.abs(a.astype(int) - nen).max(-1) > 16) & (h[..., 1] < 60); m[1035:] = 0; m[430:680, 940:1060] = 0; m = m.astype('uint8') * 255; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), 'uint8'))
    L = cv2.HoughLinesP(m, 1, np.pi / 360, 60, minLineLength=110, maxLineGap=90)
    if L is None: return [np.nan] * 5
    W = [k[i, 9], k[i, 10]]; best = None; ys, xs = np.where(m); P = np.c_[xs, ys][::3].astype(float)
    for x0, y0, x1, y1 in L.reshape(-1, 4)[:150]:
        u = np.array([x1 - x0, y1 - y0], float); u /= np.linalg.norm(u); nn = np.array([-u[1], u[0]]); d = np.abs((P - (x0, y0)) @ nn); t = ((P - (x0, y0)) @ u)[d < 9]; sp = len(np.unique((t // 12))); dw = min(abs((w - (x0, y0)) @ nn) for w in W); v = sp - .12 * min(dw, 200)
        if best is None or v > best[0]: best = (v, x0 + u[0] * np.percentile(t, 1), y0 + u[1] * np.percentile(t, 1), x0 + u[0] * np.percentile(t, 99), y0 + u[1] * np.percentile(t, 99))
    return [*best[1:], best[0]]
with X(8) as e: G = np.array(list(e.map(giao, range(n))))
np.savez('xuong_may.npz', f=f, k=k, s=c, g=G); print(n, 'yeu <.45:', [int(f[i]) for i in range(n) if c[i, J].mean() < .45]); print('chon', s.tolist())
