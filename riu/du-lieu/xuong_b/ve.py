import cv2, numpy as np, sys, sua
RC, LC, TC, XC = (255, 130, 30), (0, 150, 255), (70, 220, 70), (210, 70, 240)
def net(im, P, X, k=2, ox=0, oy=0, w=4, mau=None):
    t = lambda q: (int(round((q[0] + ox) * k)), int(round((q[1] + oy) * k))); cv2.line(im, t(X[:2]), t(X[2:]), mau or XC, w - 1, cv2.LINE_AA); cv2.circle(im, t(X[2:]), 3 * w, mau or XC, 3, cv2.LINE_AA)
    B = [(P[0][0], P[0][1], TC), (P[0][1], P[0][2], TC), (P[0][1], P[1][0], TC), (P[0][1], P[2][0], TC), (P[0][2], P[3][0], TC), (P[0][2], P[4][0], TC)]
    for c, m in ((4, LC), (3, RC), (2, LC), (1, RC)): B += [(P[c][0], P[c][1], m), (P[c][1], P[c][2], m)]
    for a, b, m in B: cv2.line(im, t(a), t(b), mau or m, w, cv2.LINE_AA)
    for c in range(5):
        for j in range(3): cv2.circle(im, t(P[c][j]), w, (255, 255, 255), -1, cv2.LINE_AA)
def anh(f, k=2, g=.6): return cv2.LUT(cv2.resize(cv2.imread(f'f/{f:03d}.jpg'), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC), (255 * (np.arange(256) / 255) ** g).astype('uint8'))
if __name__ == '__main__':
    T = []
    for a, f in enumerate(sua.fk): im = anh(f); net(im, sua.P[a], sua.X[a]); im = im[:780, :1060]; cv2.putText(im, f'{f} p{sua.pk[a]:.0f}', (10, 50), 0, 1.6, (0, 0, 255), 4); T.append(cv2.resize(im, (470, 346), interpolation=cv2.INTER_AREA))
    while len(T) % 5: T.append(np.zeros_like(T[0]))
    cv2.imwrite('v1.jpg', np.vstack([np.hstack(T[i:i + 5]) for i in range(0, len(T), 5)]))
