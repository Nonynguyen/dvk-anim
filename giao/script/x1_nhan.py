"""Nhan xuong: RTMPose-x (26 khop) voi 8 cach nhin moi khung; mp = MediaPipe 3D. Chay bang venv: x1_nhan.py <phan> <tong> | x1_nhan.py mp"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import cv2, numpy as np, sys, glob, os, time
A, B = 18, 138; t0 = time.time(); F = list(range(A, B + 1)); g = lambda f: cv2.imread(f'f_{f:03d}.jpg')
s = [cv2.resize(g(f), (500, 280)).astype(float)[:250] for f in F]; doc = [F[0]] + [F[i] for i in range(1, len(F)) if np.abs(s[i] - s[i - 1]).mean() >= .15]      # khung that, bo khung lap
lut = lambda im, q: cv2.LUT(im, (255 * (np.arange(256) / 255) ** q).astype('uint8'))
if sys.argv[1] == 'mp':
    import mediapipe as mp; from mediapipe.tasks import python as P; from mediapipe.tasks.python import vision as v
    d = v.PoseLandmarker.create_from_options(v.PoseLandmarkerOptions(base_options=P.BaseOptions(model_asset_path=DVK+'/anims/riu/tmp/xuong/pose_heavy.task'), running_mode=v.RunningMode.IMAGE, min_pose_detection_confidence=.15, min_pose_presence_confidence=.15)); a, w = [], []
    for f in doc:
        im = g(f); r = d.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(im[..., ::-1])))
        if r.pose_landmarks: a.append([(p.x * im.shape[1], p.y * im.shape[0], p.visibility) for p in r.pose_landmarks[0]]); w.append([(p.x, p.y, p.z) for p in r.pose_world_landmarks[0]])
        else: a.append(np.full((33, 3), np.nan)); w.append(np.full((33, 3), np.nan))
    np.savez('mp.npz', a=np.array(a), w=np.array(w), f=doc); print('MP', len(doc), 'thieu', [f for f, x in zip(doc, a) if np.isnan(np.array(x)[0, 0])], round(time.time() - t0), 's'); sys.exit()
import onnxruntime as ort; _S = ort.InferenceSession
def S5(*a, **k): o = ort.SessionOptions(); o.intra_op_num_threads = 5; k['sess_options'] = o; return _S(*a, **k)
ort.InferenceSession = S5
from rtmlib import RTMPose; i, n = int(sys.argv[1]), int(sys.argv[2]); m = RTMPose(glob.glob(os.path.expanduser('~/.cache/rtmlib/hub/checkpoints/rtmpose-x*halpe26*.onnx'))[0], model_input_size=(288, 384), backend='onnxruntime', device='cpu')
nen = np.median(np.stack([cv2.resize(g(f), (999, 560)) for f in F[::5]]), 0); K, C, G = [], [], doc[i::n]
for f in G:
    im = g(f); q = cv2.resize(im, (999, 560)); h = cv2.cvtColor(q, cv2.COLOR_BGR2HSV); y = ((h[..., 0] > 12) & (h[..., 0] < 32) & (h[..., 1] > 90)).astype('uint8'); y[525:] = 0; y = cv2.morphologyEx(y, cv2.MORPH_OPEN, np.ones((3, 3))); yy, xx = np.where(y)      # than nguoi mau vang
    x0, x1, y0, y1 = [2 * v for v in (*np.percentile(xx, [.3, 99.7]), *np.percentile(yy, [.3, 99.7]))]; x0 -= 40; x1 += 40; y0 -= 45; y1 += 30; c = ((x0 + x1) / 2, (y0 + y1) / 2); w, hh = x1 - x0, y1 - y0; k_, s_ = [], []
    for ga, an in ((1, 0), (.6, 0), (.6, 30), (.6, -30), (.6, 60), (.6, -60), (.6, 90), (.6, -90)):
        R = cv2.getRotationMatrix2D(c, an, 1); r = cv2.warpAffine(lut(im, ga), R, (im.shape[1], im.shape[0]), borderValue=(190, 190, 190)); ca, sa = abs(np.cos(np.radians(an))), abs(np.sin(np.radians(an))); ww, h2 = w * ca + hh * sa, w * sa + hh * ca
        k, s = m(r, bboxes=[[c[0] - ww * .52, c[1] - h2 * .52, c[0] + ww * .52, c[1] + h2 * .52]]); Ri = cv2.invertAffineTransform(R); k_.append(k[0] @ Ri[:, :2].T + Ri[:, 2]); s_.append(s[0])
    K.append(k_); C.append(s_)
np.savez(f'rt_{i}.npz', k=np.array(K), s=np.array(C), f=G); print('RT', i, len(G), 'khung', round(time.time() - t0), 's')
