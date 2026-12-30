import cv2, numpy as np, sys
d = np.load(sys.argv[1]); F = [int(x) for x in sys.argv[2].split(',')]; C = int(sys.argv[3]); out = sys.argv[4]; w, h = int(sys.argv[5]), 0; B = [(5,7),(7,9),(6,8),(8,10),(5,6),(11,12),(18,19),(17,18),(11,13),(13,15),(12,14),(14,16),(15,20),(16,21)]; T = []
for f in F:
    im = cv2.imread(f'f/{f:03d}.jpg'); im = cv2.LUT(im, (255 * (np.arange(256) / 255) ** .6).astype('uint8')); k, s = d['k'][f - 24], d['s'][f - 24]; x0 = int(np.clip(np.nanmean(k[:, 0]) - 480, 0, 1994 - 960)); im = im.copy()
    for a, b in B:
        c = (0, 220, 0) if max(a, b) > 16 and a > 16 else ((0, 140, 255) if a % 2 else (255, 110, 0)); lo = min(s[a], s[b]) < .3; cv2.line(im, tuple(map(int, k[a])), tuple(map(int, k[b])), c, 3 if lo else 9)
    for j in list(range(5, 21)): cv2.circle(im, tuple(map(int, k[j])), 7, (255, 255, 255), -1)
    im = im[60:1080, x0:x0 + 960]; cv2.putText(im, str(f), (12, 80), 0, 2.8, (0, 0, 255), 7); T.append(cv2.resize(im, (w, int(w * 1020 / 960)), interpolation=cv2.INTER_AREA))
while len(T) % C: T.append(np.zeros_like(T[0]))
cv2.imwrite(out, np.vstack([np.hstack(T[i:i + C]) for i in range(0, len(T), C)]))
