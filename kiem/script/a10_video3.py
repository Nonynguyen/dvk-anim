"""a10_video3.py -- video 3 hang: khung xuong nguon / ban CMU / ban moi. python a10_video3.py <npz nguon> <clip nguon> <t0 khung 60fps> <so khung 30fps> <lap 0|1> <mau anh CMU hoac -> <mau anh moi> <ra.mp4> <ti le ortho> [tam y,z]"""
import sys, glob, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
npz, clip, t0, n, loop, cmu, new, out, osc = sys.argv[1:10]; TM = [float(x) for x in t0.split(':')] if ':' in t0 else None; t0, n, loop, osc = (TM[0] if TM else float(t0)), int(n), int(loop), float(osc); cy, cz = [float(x) for x in sys.argv[10].split(',')] if len(sys.argv) > 10 else (0, 1.0)
Z = np.load(npz); B = list(Z[clip + '|B']); P = Z[clip + '|P'] * .932; VW = [(-20, 'f'), (-90, 's')]; W, H_ = 640, 480; F = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 22)
S = 'Spine Spine1 Spine2 Neck Head HeadTop_End'.split(); CH = [['Hips'] + S] + [['Spine2', d + 'Shoulder', d + 'Arm', d + 'ForeArm', d + 'Hand', d + 'HandMiddle1', d + 'HandMiddle4'] for d in ('Left', 'Right')] + [['Hips', d + 'UpLeg', d + 'Leg', d + 'Foot', d + 'ToeBase', d + 'Toe_End'] for d in ('Left', 'Right')]
adv = P[-1, 0] - P[0, 0]; adv[2] = 0; travel = np.linspace(0, 1, len(P))[:, None, None] * adv if loop else 0; Q = P - travel; Q[:, :, :2] -= Q[0, 0, :2] if not loop else Q[:, 0].mean(0)[:2]
def skel(t):
    t = t % (len(Q) - 1) if loop else min(t, len(Q) - 1); a = int(t); q = Q[a] + (Q[min(a + 1, len(Q) - 1)] - Q[a]) * (t - a); im = Image.new('RGB', (W * 2, H_), (58, 60, 64)); d = ImageDraw.Draw(im); k = max(W, H_) / osc
    for j, (az, _) in enumerate(VW):
        r = np.radians(az); X = q[:, 0] * np.cos(r) + (q[:, 1] - cy) * np.sin(r); px = lambda i: (W * j + W / 2 + X[i] * k, H_ / 2 - (q[i, 2] - cz) * k); d.line((W * j, H_ / 2 + cz * k, W * (j + 1), H_ / 2 + cz * k), fill=(95, 98, 100), width=2)
        for c in CH: d.line([px(B.index(b)) for b in c], fill=(235, 110, 80) if 'RightHand' in c or 'RightFoot' in c else (215, 220, 225), width=6, joint='curve')
    return im
def tag(im, t): d = ImageDraw.Draw(im); d.rectangle((0, 0, 14 + d.textlength(t, font=F), 32), fill=(20, 20, 20)); d.text((7, 1), t, font=F, fill=(255, 235, 150)); return im
def ld(pat): return None if pat == '-' else [sorted(glob.glob(pat.replace('@', v))) for _, v in VW]
fc, fn = ld(cmu), ld(new); L = n * (4 if loop else 3); rows = 3 if fc else 2; p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W * 2, H_ * rows), '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
def cell(fs, k): im = Image.new('RGB', (W * 2, H_)); [im.paste(Image.open(f[k % len(f)] if loop else f[min(k, len(f) - 1)]).convert('RGB').resize((W, H_)), (W * j, 0)) for j, f in enumerate(fs)]; return im
for i in range(L):
    k = i if loop else i % n; im = Image.new('RGB', (W * 2, H_ * rows)); im.paste(tag(skel(TM[min(k, len(TM) - 1)] if TM else t0 + 2 * k), 'NGUỒN: ' + clip), (0, 0))
    if fc: im.paste(tag(cell(fc, k), 'BẢN CMU'), (0, H_))
    im.paste(tag(cell(fn, k), 'BẢN MỚI'), (0, H_ * (rows - 1))); p.stdin.write(im.tobytes())
p.stdin.close(); assert p.wait() == 0; print(out, L)
