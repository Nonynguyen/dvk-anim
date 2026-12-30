import cv2, numpy as np, sys, os
d = np.load('xuong.npz'); k, s, ax, may = d['k'], d['s'], d['ax'], d['may']; R, L, T, X = (255, 120, 20), (0, 140, 255), (60, 210, 60), (200, 60, 230)
SEG = [((12,14),R,2),((14,16),R,2),((11,13),L,3),((13,15),L,3),((17,18),T,4),((18,19),T,4),((5,18),T,4),((6,18),T,4),((11,19),T,4),((12,19),T,4),((6,8),R,0),((8,10),R,0),((5,7),L,1),((7,9),L,1)]
def net(im, i, w=9):
    a = ax[i].astype(int); cv2.line(im, tuple(a[:2]), tuple(a[2:]), X, w - 2, cv2.LINE_AA); cv2.circle(im, tuple(a[2:]), 15, X, 4, cv2.LINE_AA)
    for (p, q), c, m in SEG:
        A, B = k[i, p], k[i, q]
        if may[i, m] == 0:
            for u in np.arange(0, 1, .2): cv2.line(im, tuple((A + (B - A) * u).astype(int)), tuple((A + (B - A) * (u + .11)).astype(int)), c, w - 3, cv2.LINE_AA)
        else: cv2.line(im, tuple(A.astype(int)), tuple(B.astype(int)), c, w, cv2.LINE_AA)
    for p in range(5, 20): cv2.circle(im, tuple(k[i, p].astype(int)), 8, (255, 255, 255), -1, cv2.LINE_AA); cv2.circle(im, tuple(k[i, p].astype(int)), 8, (40, 40, 40), 2, cv2.LINE_AA)
def anh(i, g=.6): return cv2.LUT(cv2.imread(f'f/{i + 24:03d}.jpg'), (255 * (np.arange(256) / 255) ** g).astype('uint8'))
if __name__ == '__main__':
    F = [int(x) for x in sys.argv[1].split(',')]; C = int(sys.argv[2]); W = int(sys.argv[4]); Q = []
    for f in F: im = anh(f - 24); net(im, f - 24); x0 = int(np.clip((k[f - 24, 5:20, 0].mean() + ax[f - 24, ::2].mean()) / 2 - 520, 0, 1994 - 1040)); im = im[0:1080, x0:x0 + 1040]; cv2.putText(im, str(f), (12, 80), 0, 2.8, (0, 0, 255), 7); Q.append(cv2.resize(im, (W, int(W * 1080 / 1040)), interpolation=cv2.INTER_AREA))
    while len(Q) % C: Q.append(np.full_like(Q[0], 255))
    cv2.imwrite(sys.argv[3], np.vstack([np.hstack(Q[i:i + C]) for i in range(0, len(Q), C)]))
