import cv2, numpy as np, time
from rtmlib import BodyWithFeet
b = BodyWithFeet(mode='performance', backend='onnxruntime', device='cpu'); K, S, BB = [], [], []; t0 = time.time()
for i in range(24, 232):
    im = cv2.imread(f'f/{i:03d}.jpg'); bb = b.det_model(im); bb = np.asarray(bb).reshape(-1, np.asarray(bb).shape[-1] if len(bb) else 4)[:, :4]
    bb = [x for x in bb if (x[2] - x[0]) * (x[3] - x[1]) > 2e4]
    x = max(bb, key=lambda x: (x[2] - x[0]) * (x[3] - x[1])) if bb else None
    if x is None: K.append(np.full((26, 2), np.nan)); S.append(np.zeros(26)); BB.append([np.nan] * 4); continue
    k, s = b.pose_model(im, bboxes=[x]); K.append(k[0]); S.append(s[0]); BB.append(x)
np.savez('rt.npz', k=np.array(K), s=np.array(S), b=np.array(BB)); print('RT', round(time.time() - t0), 's thieu', int(np.isnan(np.array(BB)[:, 0]).sum()), 'tin cay tb', np.nanmean(S).round(2))
