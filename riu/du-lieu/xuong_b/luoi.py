import cv2, numpy as np, sys
F = [int(x) for x in sys.argv[1].split(',')]; T = []
for f in F:
    im = cv2.resize(cv2.imread(f'f/{f:03d}.jpg'), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); im = cv2.LUT(im, (255 * (np.arange(256) / 255) ** .5).astype('uint8'))
    for x in range(0, 582, 50): cv2.line(im, (2 * x, 0), (2 * x, 867), (255, 200, 0), 1); cv2.putText(im, str(x), (2 * x + 3, 18), 0, .6, (200, 0, 0), 2)
    for y in range(50, 434, 50): cv2.line(im, (0, 2 * y), (1163, 2 * y), (255, 200, 0), 1); cv2.putText(im, str(y), (3, 2 * y - 4), 0, .6, (200, 0, 0), 2)
    im = im[:820]; cv2.putText(im, f'{f} p{(f - 19) % 49.67:.1f}', (60, 70), 0, 1.6, (0, 0, 255), 4); T.append(cv2.resize(im, (800, int(800 * 820 / 1164)), interpolation=cv2.INTER_AREA))
while len(T) % 3: T.append(np.zeros_like(T[0]))
cv2.imwrite(sys.argv[2], np.vstack([np.hstack(T[i:i + 3]) for i in range(0, len(T), 3)]))
