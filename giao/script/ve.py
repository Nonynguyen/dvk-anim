import cv2, numpy as np, sys, os
R, L, T, X = (255, 120, 20), (0, 90, 255), (60, 210, 60), (220, 40, 220); SEG = [(12,14,R),(14,16,R),(11,13,L),(13,15,L),(17,18,T),(18,19,T),(5,18,T),(6,18,T),(11,19,T),(12,19,T),(6,8,R),(8,10,R),(5,7,L),(7,9,L)]
def net(a, k, g, w=6, yeu=()):
    if g is not None and not np.isnan(g[0]): p = tuple(int(v) for v in g[:4]); cv2.line(a, p[:2], p[2:], X, max(2, w - 3), cv2.LINE_AA); cv2.circle(a, p[2:], w * 2, X, 3, cv2.LINE_AA)
    for i, j, c in SEG:
        A, B = k[i], k[j]
        if j in yeu or i in yeu:
            for u in np.arange(0, 1, .25): cv2.line(a, tuple((A + (B - A) * u).astype(int)), tuple((A + (B - A) * (u + .13)).astype(int)), c, w - 1, cv2.LINE_AA)
        else: cv2.line(a, tuple(A.astype(int)), tuple(B.astype(int)), c, w, cv2.LINE_AA)
    for i in range(5, 20): cv2.circle(a, tuple(k[i].astype(int)), w - 1, (255, 255, 255), -1, cv2.LINE_AA); cv2.circle(a, tuple(k[i].astype(int)), w - 1, (30, 30, 30), 1, cv2.LINE_AA)
def tam(z, F, out, C=5, W=480, luoi=True, xuong=True):     # o anh 1100x880 px goc, co vach toa do
    f = list(z['f']); Q = []
    for t in F:
        i = f.index(t); a = cv2.imread(f'f_{t:03d}.jpg'); k = z['k'][i]; x0 = int(np.clip(round((np.median(k[5:17, 0]) - 550) / 100) * 100, 0, 898)); y0 = int(np.clip(round((np.median(k[5:17, 1]) - 470) / 100) * 100, 0, 240))
        if xuong: net(a, k, z['g'][i], 5)
        a = cv2.resize(a[y0:y0 + 880, x0:x0 + 1100], (W, int(W * .8)), interpolation=cv2.INTER_AREA); q = W / 1100
        if luoi:
            for v in range(0, 1100, 100): cv2.line(a, (int(v * q), 0), (int(v * q), 6), (0, 0, 0), 1); (v % 200 == 0) and cv2.putText(a, str(x0 + v), (int(v * q) + 2, 14), 0, .36, (0, 0, 0), 1, cv2.LINE_AA)
            for v in range(100, 880, 100): cv2.line(a, (0, int(v * q)), (6, int(v * q)), (0, 0, 0), 1); cv2.putText(a, str(y0 + v), (8, int(v * q) + 4), 0, .36, (0, 0, 0), 1, cv2.LINE_AA)
        cv2.putText(a, str(t), (W - 62, 34), 0, .95, (0, 0, 200), 2, cv2.LINE_AA); Q.append(a)
    while len(Q) % C: Q.append(np.full_like(Q[0], 255))
    cv2.imwrite(out, np.vstack([np.hstack(Q[i:i + C]) for i in range(0, len(Q), C)]), [1, 90])
if __name__ == '__main__':
    z = np.load(sys.argv[1]); f = [int(v) for v in z['f']]
    for p in range(0, len(f), 20): tam(z, f[p:p + 20], f'{sys.argv[2]}{p // 20}.jpg')
