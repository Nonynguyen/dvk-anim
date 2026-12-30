import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import cv2, numpy as np, subprocess, sua
from ve import net, anh
from PIL import Image, ImageDraw, ImageFont
O = DVK+'/'; F_ = lambda z, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('segoeuib.ttf' if b else 'segoeui.ttf'), z)
PH = [(0, 'Thủ thế, lấy đà'), (12, 'Dồn lực, xoay hông'), (18, 'QUÉT ngang trước mặt'), (21, 'TRÚNG'), (23, 'Theo đà ra sau lưng'), (25, 'Hạ gối, giữ rìu sau lưng'), (31, 'Đứng dậy, kéo rìu'), (36, 'Quay rìu qua đầu'), (40.5, 'Hạ rìu về thế thủ')]; ten = lambda p: [t for a, t in PH if a <= p][-1]
D = np.load('D.npy'); SUA = {44: 24.3, 59: 39.6, **sua.CHINH}; SEQ = []; last = None
for f in range(19, 69):
    if D[f, f - 1] >= .25 or last is None: last = SUA.get(f, sua.pha(f))
    SEQ.append((f, last))
def tach(p): r = sua.lay(p); return r[:30].reshape(5, 3, 2), r[30:]
def do(P):
    g = lambda a, b, c: np.degrees(np.arccos(np.clip(np.dot(a - b, c - b) / np.linalg.norm(a - b) / np.linalg.norm(c - b), -1, 1))); t = P[0][1] - P[0][2]
    return dict(ng=np.degrees(np.arctan2(t[0], -t[1])), gP=g(*P[3]), gT=g(*P[4]), kP=g(*P[1]), kT=g(*P[2]))
def chu(im, L): q = Image.fromarray(im[..., ::-1]); d = ImageDraw.Draw(q); [d.text(xy, t, font=F_(z, b), fill=c) for xy, t, z, b, c in L]; return np.array(q)[..., ::-1].copy()
def khung(f, p):
    P, X = tach(p); a = anh(f); net(a, P, X); a = cv2.resize(a, (964, 720), interpolation=cv2.INTER_AREA); b = np.full((720, 716, 3), (30, 24, 20), 'uint8'); net(b, P, X, 1.5, ox=-45, oy=35, w=5); m = do(P); h = 'TRÚNG' in ten(p) or 'QUÉT' in ten(p)
    b = chu(b, [((28, 18), f'Nhịp {p:.0f}/50', 22, False, (160, 170, 185)), ((28, 46), ten(p), 30, True, (255, 190, 90) if h else (240, 243, 248)), ((28, 642), f"Nghiêng thân {abs(m['ng']):.0f}° {'phải' if m['ng'] > 0 else 'trái'}   ·   Gối P {m['gP']:.0f}°   ·   Gối T {m['gT']:.0f}°", 21, False, (200, 208, 220))])
    return np.hstack([a, b])
A = [khung(f, p) for f, p in SEQ]; out = O + 'anims/riu/video/Phan_tich_xuong_axe.mp4'
w = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1680x720', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
for i in list(range(50)) * 3 + [j for _ in range(2) for j in range(50) for _ in range(4)]: w.stdin.write(A[i].tobytes())
w.stdin.close(); print('mp4', w.wait())
Q = []
for f in (19, 30, 34, 36, 88, 90, 41, 143, 49, 51, 54, 106, 107, 58, 61, 115):
    a = sua.fk.index(f); im = anh(f); net(im, sua.P[a], sua.X[a]); im = cv2.resize(im[:800, :1120], (560, 400), interpolation=cv2.INTER_AREA); p = sua.pk[a]; Q.append(chu(im, [((12, 6), f'{p:.0f} · {ten(p)}', 23, True, (255, 120, 90) if 'TRÚNG' in ten(p) else (255, 255, 255))]))
cv2.imwrite(O + 'anims/riu/web/img/b_dang.jpg', np.vstack([np.hstack(Q[i:i + 4]) for i in range(0, 16, 4)]), [1, 88])
v = np.array([np.subtract(tach(p)[1][2:], tach(p)[1][:2]) for p in np.arange(0, 50)]); hd = np.array([tach(p)[1][2:] for p in np.arange(50)]); sp = np.linalg.norm(np.diff(hd, axis=0), axis=1); print('dau riu px/khung', sp.round().astype(int).tolist())
for p in (0, 5, 11, 15, 17, 20, 21.3, 23, 25.3, 30, 33.7, 35, 38, 39.6, 42, 46): print(p, ten(p), {a: int(round(b)) for a, b in do(tach(p)[0]).items()})
