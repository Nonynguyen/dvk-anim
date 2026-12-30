import sys, numpy as np; sys.path.insert(0, 'models/riu/script')
from PIL import Image
from multiprocessing import Pool
from riu_10_ghep import blur
O = 'anims/riu/tmp/vong/'; f32 = np.float32; rd = lambda p: (np.asarray(Image.open(O + p).convert('RGB')).astype(f32) / 255) ** 2.2
def lam(t):
    a = rd(f'A_{t:03d}.png'); b = rd(f'B_{t:03d}.png'); s, g, v = b[..., 0], b[..., 1], b[..., 2]; cam = np.array([.16, .42, 1.], f32); loi = np.array([.82, .93, 1.], f32)
    hao = blur(s, 2) * 1.3 + blur(s, 7) * 2.0 + blur(s, 30) * 3.2 + blur(g, 4) * .8 + blur(g, 20) * 1.2 + blur(v, 6) * .35 + blur(v, 28) * .55
    c = a + cam * (hao + g * 1.2 + v * 1.0)[..., None] + loi * (s * 1.6 + v ** 2 * 1.2)[..., None]
    p_ = (t - 24) % 50
    if 21 <= p_ <= 23: c = c + cam * [.022, .010, .004][p_ - 21]                                   # chop man hinh luc cham dat
    c = np.where(c > .6, .6 + .4 * (1 - np.exp(-(c - .6) / .4)), c); Image.fromarray((np.clip(c, 0, 1) ** (1 / 2.2) * 255 + .5).astype('uint8')).save(O + f'R_{t:03d}.png')
if __name__ == '__main__':
    fs = [int(x) for x in sys.argv[1].split(',')] if '-' not in sys.argv[1] else range(*[int(x) for x in sys.argv[1].split('-')])
    with Pool(6) as p: p.map(lam, fs)
