import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import cv2, numpy as np, subprocess, sys
from concurrent.futures import ThreadPoolExecutor as TP
from PIL import Image, ImageDraw, ImageFont
import ve3; from ve3 import k, ax, may, SEG, X, net, anh
S = np.load('so.npz'); lap = np.load('xuong.npz')['lap']; c = np.load('combo.npz'); O = DVK+'/'
PH = [(24,'Thủ thế'),(42,'Lấy đà 1'),(56,'Vung rìu qua đầu'),(63,'Quét thấp'),(67,'TRÚNG 1 · quét thấp'),(70,'Giữ dáng quỳ'),(84,'Lấy đà 2'),(92,'TRÚNG 2 · hất lên'),(95,'Theo đà, xoay người'),(103,'Hạ thấp, kéo rìu'),(126,'Bước lên, nhảy'),(141,'Trên không, giơ rìu'),(151,'Bổ xuống'),(152,'TRÚNG 3 · bổ đất'),(156,'Giữ dáng gập'),(191,'Rút rìu, đứng dậy'),(212,'Về thế thủ')]
ten = lambda f: [t for a, t in PH if a <= f][-1]
F = lambda z, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('segoeuib.ttf' if b else 'segoeui.ttf'), z)
def chu(im, L):
    p = Image.fromarray(im[..., ::-1]); d = ImageDraw.Draw(p); [d.text(xy, t, font=F(z, b), fill=m) for xy, t, z, b, m in L]; return np.array(p)[..., ::-1].copy()
def rieng(im, P, a, o, q, mau=None, w=6, m=None):        # xuong rieng, goc = giua hong
    T = lambda v: tuple(int(round(z)) for z in ((v[0] - P[19][0]) * q + o[0], (v[1] - P[19][1]) * q + o[1]))
    cv2.line(im, T(a[0]), T(a[1]), mau or X, w - 2, cv2.LINE_AA); cv2.circle(im, T(a[1]), 9, mau or X, 3, cv2.LINE_AA)
    for (u, v), cl, b in SEG: cv2.line(im, T(P[u]), T(P[v]), mau or cl, w, cv2.LINE_AA)
    for j in range(5, 20): cv2.circle(im, T(P[j]), w // 2 + 2, mau or (255, 255, 255), -1, cv2.LINE_AA)
def khung(i):
    f = i + 24; a = anh(i); net(a, i); a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA); b = np.full((720, 640, 3), (30, 24, 20), 'uint8'); rieng(b, k[i], ax[i].reshape(2, 2), (320, 400), .52, m=may[i])
    hit = 'TRÚNG' in ten(f); b = chu(b, [((28, 20), f'Khung {f}', 22, False, (160, 170, 185)), ((28, 48), ten(f), 30, True, (255, 190, 90) if hit else (240, 243, 248)),
        ((28, 636), f"Nghiêng thân {abs(S['m_lean'][i]):.0f}° {'phải' if S['m_lean'][i] > 0 else 'trái'}   ·   Hông {S['m_H'][i] * 100:.0f}%", 21, False, (200, 208, 220)), ((28, 668), f"Gối P {S['m_gR'][i]:.0f}°   ·   Gối T {S['m_gL'][i]:.0f}°", 21, False, (200, 208, 220))])
    return np.hstack([a, b])
if __name__ == '__main__':
    out = O + 'anims/riu/video/Phan_tich_xuong_mau.mp4'; p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x720', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '19', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with TP(6) as t: A = list(t.map(khung, range(208)))
    for i in list(range(208)) + [j for j in range(208) for _ in range(3)]: p.stdin.write(A[i].tobytes())
    p.stdin.close(); print('mp4', p.wait())
    KF = [24, 51, 60, 65, 67, 78, 87, 92, 98, 111, 131, 141, 150, 151, 152, 170, 201, 230]; Q = []
    for f in KF: i = f - 24; a = anh(i); net(a, i); x0 = int(np.clip((k[i, 5:20, 0].mean() + ax[i, ::2].mean()) / 2 - 520, 0, 954)); a = cv2.resize(a[0:1040, x0:x0 + 1040], (400, 400), interpolation=cv2.INTER_AREA); Q.append(chu(a, [((10, 366), f'{f} · {ten(f)}', 20, True, (150, 20, 20) if 'TRÚNG' in ten(f) else (20, 20, 20))]))
    cv2.imwrite(O + 'anims/riu/web/img/xuong_dang.jpg', np.vstack([np.hstack(Q[a:a + 6]) for a in (0, 6, 12)]), [1, 88])
    ck = c['k'][..., [0, 2]] * [1, -1]; ca = c['ax'][..., [0, 2]] * [1, -1]; L = lambda P: np.percentile(np.maximum(P[:, 15, 1], P[:, 16, 1]) - P[:, 19, 1], 97); qa, qb = 150 / L(k[..., :2]), 150 / L(ck); Q = []
    for f in (51, 60, 67, 78, 87, 92, 131, 141, 150, 152): i = f - 24; b = np.full((440, 400, 3), (30, 24, 20), 'uint8'); rieng(b, ck[i], ca[i], (200, 235), qb, (120, 115, 110), 5); rieng(b, k[i], ax[i].reshape(2, 2), (200, 235), qa, None, 6); Q.append(chu(b, [((12, 8), f'{f} · {ten(f)}', 20, True, (240, 243, 248)), ((12, 404), f"nghiêng: mẫu {S['m_lean'][i]:.0f}°, xem thử {S['p_lean'][i]:.0f}°", 18, False, (190, 198, 210))]))
    cv2.imwrite(O + 'anims/riu/web/img/xuong_so.jpg', np.vstack([np.hstack(Q[:5]), np.hstack(Q[5:])]), [1, 90])
