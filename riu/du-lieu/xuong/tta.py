import cv2, numpy as np, sys, glob, os, time
from rtmlib import RTMPose
a, b = int(sys.argv[1]), int(sys.argv[2]); m = RTMPose(glob.glob(os.path.expanduser('~/.cache/rtmlib/hub/checkpoints/rtmpose-x*halpe26*.onnx'))[0], model_input_size=(288, 384), backend='onnxruntime', device='cpu')
B = np.load('rt.npz')['b'].copy(); t = np.arange(208); ok = ~np.isnan(B[:, 0])
for c in range(4): B[:, c] = np.interp(t, t[ok], B[ok, c])
P = np.pad(B, ((3, 3), (0, 0)), 'edge'); W = np.stack([P[i:i + 7] for i in range(208)]); B = np.c_[W[..., 0].min(1), W[..., 1].min(1), W[..., 2].max(1), W[..., 3].max(1)]
lut = lambda g: (255 * (np.arange(256) / 255) ** g).astype('uint8'); K = np.full((b - a, 10, 26, 2), np.nan); S = np.zeros((b - a, 10, 26)); t0 = time.time()
for f in range(a, b):
    im = cv2.imread(f'f/{f:03d}.jpg'); x0, y0, x1, y1 = B[f - 24]; c = ((x0 + x1) / 2, (y0 + y1) / 2); w, h = x1 - x0, y1 - y0
    for q, (g, an) in enumerate([(1, 0), (.55, 0), (.55, 30), (.55, -30), (.55, 60), (.55, -60), (.55, 100), (.55, -100), (.4, 0), (.75, 180)]):
        R = cv2.getRotationMatrix2D(c, an, 1); r = cv2.warpAffine(cv2.LUT(im, lut(g)), R, (im.shape[1], im.shape[0]), borderValue=(190, 190, 190)); ca, sa = abs(np.cos(np.radians(an))), abs(np.sin(np.radians(an))); ww, hh = w * ca + h * sa, w * sa + h * ca; e = .54
        k, s = m(r, bboxes=[[c[0] - ww * e, c[1] - hh * e, c[0] + ww * e, c[1] + hh * e]]); Ri = cv2.invertAffineTransform(R); K[f - a, q] = k[0] @ Ri[:, :2].T + Ri[:, 2]; S[f - a, q] = s[0]
np.savez(f'tta_{a}.npz', k=K, s=S); print(a, b, round(time.time() - t0), 's')
