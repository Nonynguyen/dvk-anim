import cv2, numpy as np, sys, glob, os
from rtmlib import RTMPose
p, q = int(sys.argv[1]), int(sys.argv[2]); m = RTMPose(glob.glob(os.path.expanduser('~/.cache/rtmlib/hub/checkpoints/rtmpose-x*halpe26*.onnx'))[0], model_input_size=(288, 384), backend='onnxruntime', device='cpu'); D = np.load('D.npy')
U = [i for i in range(174) if i == 0 or D[i, i - 1] >= .25][p::q]; K, S = [], []
for f in U:
    im = cv2.resize(cv2.imread(f'f/{f:03d}.jpg'), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); k_, s_ = [], []
    for g, an in ((.8, 0), (.45, 0), (.5, 28), (.5, -28)):
        c = (600, 400); R = cv2.getRotationMatrix2D(c, an, 1); r = cv2.warpAffine(cv2.LUT(im, (255 * (np.arange(256) / 255) ** g).astype('uint8')), R, (1164, 868), borderValue=(120, 125, 125)); k, s = m(r, bboxes=[[300, 80, 900, 800]]); Ri = cv2.invertAffineTransform(R); k_.append((k[0] @ Ri[:, :2].T + Ri[:, 2]) / 2); s_.append(s[0])
    K.append(k_); S.append(s_)
np.savez(f'n_{p}.npz', f=U, k=K, s=S)
