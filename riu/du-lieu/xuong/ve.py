import cv2, numpy as np, sys
r = np.load('rt.npz'); m = np.load('mp.npz'); F = [int(x) for x in sys.argv[1].split(',')]; C = int(sys.argv[2]); w = 660; h = 371
H26 = [(5,7),(7,9),(6,8),(8,10),(5,6),(11,12),(18,19),(11,13),(13,15),(12,14),(14,16),(17,18),(15,24),(16,25),(15,20),(16,21)]; M33 = [(11,13),(13,15),(12,14),(14,16),(11,12),(23,24),(11,23),(12,24),(23,25),(25,27),(24,26),(26,28),(0,11),(0,12)]
o = np.zeros((h * -(-len(F) // C), w * C, 3), np.uint8)
for i, f in enumerate(F):
    im = cv2.imread(f'f/{f:03d}.jpg'); H, W = im.shape[:2]; j = f - 24; k = r['k'][j]; s = r['s'][j]
    for a, b in H26:
        if min(s[a], s[b]) > .3: c = (0, 160, 255) if a % 2 else (255, 120, 0); cv2.line(im, tuple(map(int, k[a])), tuple(map(int, k[b])), c if a < 17 else (0, 220, 0), 9)
    a_ = m['a'][j]
    if not np.isnan(a_[0, 0]):
        for a, b in M33: cv2.line(im, (int(a_[a, 0] * W), int(a_[a, 1] * H)), (int(a_[b, 0] * W), int(a_[b, 1] * H)), (255, 0, 255), 4)
    cv2.putText(im, str(f), (15, 80), 0, 2.8, (0, 0, 255), 7); o[i // C * h:(i // C + 1) * h, i % C * w:(i % C + 1) * w] = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
cv2.imwrite('ve.jpg', o)
