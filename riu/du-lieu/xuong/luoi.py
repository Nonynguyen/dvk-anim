import cv2, numpy as np, sys
d = np.load('xuong_tu_dong.npz')['k']; F = [int(x) for x in sys.argv[1].split(',')]; T = []
for f in F:
    im = cv2.imread(f'f/{f:03d}.jpg'); im = cv2.LUT(im, (255 * (np.arange(256) / 255) ** .5).astype('uint8')); x0 = int(np.clip(round((np.nanmean(d[f - 24][:, 0]) - 480) / 100) * 100, 0, 1000)); 
    for x in range(0, 2000, 100): cv2.line(im, (x, 0), (x, 1121), (255, 200, 0), 1); cv2.putText(im, str(x), (x + 3, 95), 0, .8, (200, 0, 0), 2)
    for y in range(100, 1100, 100): cv2.line(im, (0, y), (1993, y), (255, 200, 0), 1); cv2.putText(im, str(y), (x0 + 3, y - 4), 0, .8, (200, 0, 0), 2)
    im = im[60:1000, x0:x0 + 960]; cv2.putText(im, str(f), (120, 110), 0, 2.2, (0, 0, 255), 6); T.append(cv2.resize(im, (640, 627), interpolation=cv2.INTER_AREA))
cv2.imwrite(sys.argv[2], np.vstack([np.hstack(T[i:i + 4]) for i in range(0, len(T), 4)]))
