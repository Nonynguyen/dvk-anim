"""Ghep video mau | goc truoc | goc cheo, cung nhip. Ra anims/giao/tmp/ghep/v/*.jpg"""
import json, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ThreadPoolExecutor as X
D = json.load(open('anims/giao/tmp/vid/d.json', encoding='utf-8')); fs = [f for f in D['f'] if f <= 134]; KT = np.array([(-10, 20), (0, 22), (23, 45), (39, 61), (42, 61.7), (46, 66), (51, 70.5), (54, 75), (55, 77), (59, 77.12), (62, 80), (68, 97), (87, 122), (98, 132)], float); F = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 22); os.makedirs('anims/giao/tmp/ghep/v', exist_ok=True)
def x(n):
    t = n / 2 - 10; f = np.interp(t, KT[:, 0], KT[:, 1]); i = max(j for j, q in enumerate(fs) if q <= f + 1e-6); h = np.array(D['k'][i][14]) / 2; w = 518 * 640 / 720; a = Image.open(f'anims/giao/web/f/{fs[i]}.jpg'); x0 = min(max(h[0] - w / 2, 0), 999 - w); a = a.crop((int(x0), 0, int(x0 + w), 518)).resize((640, 720)); o = Image.new('RGB', (1920, 720)); o.paste(a, (0, 0))
    for k, g in enumerate(('truoc', 'cheo')): o.paste(Image.open(f'anims/giao/tmp/ghep/{g}/{n:04d}.jpg'), (640 * (k + 1), 0))
    d = ImageDraw.Draw(o); don = 'Thủ thế' if t < 0 else 'Đòn 1' if t < 23 else 'Đòn 2' if t < 39 else 'Đòn 3' if t < 87 else 'Về thủ thế'
    for k, s in enumerate(('Video mẫu', 'Nhân vật, góc giống video', 'Nhân vật, góc chéo')): d.rectangle((640 * k, 0, 640 * k + 18 + d.textlength(s, F) + 10, 38), fill=(20, 22, 28)); d.text((640 * k + 14, 4), s, font=F, fill='white')
    d.rectangle((640, 684, 860, 720), fill=(20, 22, 28)); d.text((654, 686), don + (', trúng' if any(0 <= t - c <= 3 for c in (15, 34, 55)) else ''), font=F, fill=(255, 190, 150) if any(0 <= t - c <= 3 for c in (15, 34, 55)) else 'white'); o.save(f'anims/giao/tmp/ghep/v/{n:04d}.jpg', quality=93)
with X(8) as e: list(e.map(x, range(217)))
