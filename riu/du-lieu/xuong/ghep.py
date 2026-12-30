import numpy as np
K = np.concatenate([np.load(f'tta_{a}.npz')['k'] for a in (24, 76, 128, 180)]); S = np.concatenate([np.load(f'tta_{a}.npz')['s'] for a in (24, 76, 128, 180)])
SW = np.arange(26); 
for a, b in ((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14),(15,16),(20,21),(22,23),(24,25)): SW[a], SW[b] = b, a
K = np.concatenate([K, K[:, :, SW]], 1); S = np.concatenate([S, S[:, :, SW]], 1); n, q = K.shape[:2]; J = [5,6,7,8,9,10,11,12,13,14,15,16,17]
U = -4.0 * S[:, :, J].mean(2); U[0, 10:] += 9; C = U[0].copy(); bk = np.zeros((n, q), int)      # khung 24 biet chac trai phai
for i in range(1, n):
    d = np.linalg.norm(K[i][:, None, J] - K[i - 1][None][:, :, J], axis=-1); w = np.sqrt(S[i][:, None, J] * S[i - 1][None][:, :, J]); p = (np.minimum(d / 60, 4) * w).sum(-1) / w.sum(-1) * .8
    T = C[None] + p; bk[i] = T.argmin(1); C = U[i] + T.min(1)
s = [int(C.argmin())]
for i in range(n - 1, 0, -1): s.append(int(bk[i][s[-1]]))
s = np.array(s[::-1]); k = K[np.arange(n), s]; c = S[np.arange(n), s]
# dong thuan: trung vi cac cach nhin gan nghiem duoc chon
for i in range(n):
    for j in range(26):
        near = np.linalg.norm(K[i, :, j] - k[i, j], axis=1) < 45; near &= S[i, :, j] > .3
        if near.sum() > 2: k[i, j] = np.average(K[i, near, j], axis=0, weights=S[i, near, j] ** 2)
np.savez('xuong_tu_dong.npz', k=k, s=c, chon=s); print('tin cay tung khung <.4:', [i + 24 for i in range(n) if c[i, J].mean() < .4]); print('chon', s.tolist()); print('khop tb', dict(zip(J, c[:, J].mean(0).round(2))))
