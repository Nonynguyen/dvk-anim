"""Xuong 2D (mot vong, may cao) -> 3D theo kich thuoc nhan vat. x phai man hinh, y ra xa may, z len. Ra x3d.npz"""
import numpy as np, sua
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
N = 50; T = sua.T; pt = np.arange(N) * T / N; PH = np.radians(25); S, U0, V0 = 150., 285., 300.; c_, s_ = np.cos(PH), np.sin(PH)
R2 = np.array([sua.lay(p) for p in pt]); D2 = R2[:, :30].reshape(N, 5, 3, 2); X2 = R2[:, 30:].reshape(N, 2, 2)
def kn(d, x=pt):
    k = sorted(d); a = np.array([d[i] for i in k], float); return np.interp(x, np.r_[k, k[0] + T], np.r_[a, a[:1]])
yawC = kn({0:-5,5:0,11:-10,13:-28,15:-42,17:-40,18.4:5,19.3:28,20:42,21.3:55,22:65,23:68,24.3:60,30:60,31.3:64,33.7:66,35:58,36.2:45,37.1:32,37.8:20,38.6:8,39.6:-2,41:-10,44:-10,46:-6})
yawP = kn({0:0,11:0,13:-10,15:-25,17:-8,18.4:22,19.3:36,20:48,21.3:60,23:68,30:68,32:60,33.7:52,35:35,37:16,38.6:8,41:3,46:0})
ay = kn({0:.6,5:.45,11:.5,13:.4,15:.3,17:0,18.4:-.15,19.3:-.3,20:-.5,21.3:-.85,22:-.6,23:.7,24.3:.5,25.3:.35,30:.3,33.7:.25,35:.4,36.2:.9,37.1:.3,37.8:-.3,38.6:-.35,39.6:-.15,41:.45,42:.6,46:.6})
gR = kn({0:.52,5:.66,11:.64,15:.61,17:.58,18.4:.5,20:.46,22:.46,24.3:.52,30:.52,33.7:.55,36.2:.58,37.8:.56,39.6:.48,41:.58,44:.6,46:.57}); gL = kn({0:.14,5:.42,11:.32,17:.26,19:.18,21:.20,22:.26,23:.31,24.3:.35,27:.40,31:.40,35:.46,36.6:.46,37.5:.40,45:.05,46:.05})
onL = kn({0:1,36.8:1,37.7:0,44.8:0,46:1}); plR = kn({0:1,12:1,14:0,18:0,18.8:1,21.8:1,22.6:0,23.4:1,30:1,31:.3,34:.3,36:1,49:1}); plL = kn({0:1,11.5:1,13:0,18.6:0,20:1,30:1,31.5:0,34:0,35.4:1,49:1})
# diem: 0 hong 1 co 2 dinh 3-5 tay P 6-8 tay T 9-11 chan P 12-14 chan T 15 chuoi 16 dau riu
OB = np.stack([D2[:, 0, 2], D2[:, 0, 1], D2[:, 0, 0], *[D2[:, 1, j] for j in range(3)], *[D2[:, 2, j] for j in range(3)], *[D2[:, 3, j] for j in range(3)], *[D2[:, 4, j] for j in range(3)], X2[:, 0], X2[:, 1]], 1)
WO = np.array([1, 1, .6, .5, .5, .5, .5, .5, .5, .5, .8, 1.2, .5, .8, 1.2, .5, .6])
BL = [(0, 1, .60), (1, 2, .30), (3, 4, .284), (4, 5, .285), (6, 7, .284), (7, 8, .285), (9, 10, .417), (10, 11, .411), (12, 13, .417), (13, 14, .411), (15, 16, 1.54), (3, 6, .32), (9, 12, .20), (1, 3, .18), (1, 6, .18), (0, 9, .12), (0, 12, .12)]
def hv(y): y = np.radians(y); return np.stack([np.sin(y), -np.cos(y), 0 * y], -1), np.stack([-np.cos(y), -np.sin(y), 0 * y], -1)
fC, rC = hv(yawC); fP, rP = hv(yawP)
u = (OB[..., 0] - U0) / S; v = -(OB[..., 1] - V0) / S
KD = {0:.6,5:.45,11:.5,13:.4,15:.3,17:0,18.4:-.15,19.3:-.3,20:-.5,21.3:-.85,22:-.6,23:.7,24.3:.5,25.3:.35,30:.3,31.3:.3,33.7:.25,35:.4,36.2:.9,37.1:.3,37.8:-.3,38.6:-.35,39.6:-.15,41:.45,42:.6,46:.6}; kk = sorted(KD); DK = []
for p in kk:
    x = sua.lay(p)[30:]; y = KD[p]; a_, b_ = (x[2] - x[0]) / S, (-(x[3] - x[1]) / S - 1.54 * y * s_) / c_; h = np.hypot(a_, b_); DK.append([a_ / h * np.sqrt(1 - y * y), y, b_ / h * np.sqrt(1 - y * y)])
DK = np.array(DK); [print('huong', p, d.round(2).tolist()) for p, d in zip(kk, DK)]
def slp(p):
    k = np.r_[kk, kk[0] + T]; q = np.r_[DK, DK[:1]]; i = int(np.searchsorted(k, p, 'right') - 1); w = (p - k[i]) / (k[i + 1] - k[i]); a, b = q[i], q[i + 1]; o_ = np.arccos(np.clip(a @ b, -1, 1)); return a if o_ < 1e-3 else (np.sin((1 - w) * o_) * a + np.sin(w * o_) * b) / np.sin(o_)
DA = np.array([slp(p) for p in pt])
# khoi tao
P0 = np.zeros((N, 17, 3)); P0[..., 0] = u
for j in (11, 14): P0[:, j, 2] = .125; P0[:, j, 1] = (v[:, j] - .125 * c_) / s_
P0[:, 0, 1] = np.clip((P0[:, 11, 1] + P0[:, 14, 1]) / 2, -.6, .5)
def dz(j): P0[:, j, 2] = (v[:, j] - P0[:, j, 1] * s_) / c_
dz(0)
P0[:, 1, 1] = P0[:, 0, 1] + .2 * fC[:, 1]; P0[:, 2, 1] = P0[:, 0, 1] + .3 * fC[:, 1]; dz(1); dz(2)
for j, k, r in ((3, 1, rC), (6, 1, -rC)): P0[:, j, 1] = P0[:, 1, 1] + .16 * r[:, 1]; dz(j)
for j, r in ((9, rP), (12, -rP)): P0[:, j, 1] = P0[:, 0, 1] + .1 * r[:, 1]; dz(j)
for j, a, b, f in ((10, 9, 11, fP), (13, 12, 14, fP), (4, 3, 3, fC), (7, 6, 6, fC), (5, 3, 3, fC), (8, 6, 6, fC)): P0[:, j, 1] = (P0[:, a, 1] + P0[:, b, 1]) / 2 + (.2 if j != 5 and j != 8 else .35) * f[:, 1]; dz(j)
P0[:, 15, 1] = P0[:, 5, 1] - ay * .7; P0[:, 16, 1] = P0[:, 5, 1] + ay * .7; dz(15); dz(16)
spd = np.linalg.norm(np.gradient(OB[:, 16], axis=0), axis=1); nhanh = np.clip((spd - 25) / 40, 0, 1)
wa = np.full(17, .35); wa[[11, 14]] = .25; wa[[15, 16]] = .22; wa[[0, 1]] = .6; wa[[4, 7]] = .8; wa[[5, 8]] = .45
SAU = kn({0:0,23:0,24:1,35.8:1,36.6:0,46:0}); DAU = kn({0:0,37:0,37.6:1,39:1,39.8:0,46:0}); P0[:, 15:, 1] += .35 * SAU[:, None]
nrm = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)
def res(x, chi=False):
    P = x.reshape(N, 17, 3); o = []; pu = P[..., 0] - u; pv = P[..., 2] * c_ + P[..., 1] * s_ - v
    wt = WO[None] * np.ones((N, 1)); wt[:, 15:] *= (1 - .6 * nhanh)[:, None]; hu = lambda r: r / np.sqrt(1 + (r / .12) ** 2) * 1.0
    o.append((hu(pu) * wt * 6)); o.append(hu(pv) * wt * 6)
    o.append(np.stack([(np.linalg.norm(P[:, a] - P[:, b], axis=1) - L) * 25 for a, b, L in BL], 1))
    ax = nrm(P[:, 16] - P[:, 15])
    for j, g, on in ((5, gR, np.ones(N)), (8, gL, onL)):
        q = P[:, 15] + (P[:, 16] - P[:, 15]) * g[:, None]; o.append((P[:, j] - q) * 10 * on[:, None])
    o.append(((P[:, 3] - P[:, 6]) / .32 - rC) * [[1.6, 1.6, .7]]); o.append(((P[:, 9] - P[:, 12]) / .20 - rP) * [[1.6, 1.6, 1.2]])
    o.append((ax - DA) * 4.0); td = nrm(P[:, 1] - P[:, 0]); o.append((td - nrm(.62 * fC * [[1, 1, 0]] + [[0, 0, 1]]))[:, :2] * [[.6, 1.6]])
    for a, b, k, f in ((9, 11, 10, fP), (12, 14, 13, fP)): m = P[:, k] - (P[:, a] + P[:, b]) / 2; o.append(np.minimum(0, (m * f).sum(1) - .06)[:, None] * 5); o.append(np.minimum(0, P[:, k, 2] - .09)[:, None] * 15)
    for a, b, k in ((3, 5, 4), (6, 8, 7)): m = P[:, k] - (P[:, a] + P[:, b]) / 2; o.append(np.minimum(0, .04 - (m * fC).sum(1))[:, None] * 2.0); o.append(np.maximum(0, m[:, 2] - .02)[:, None] * 2.0)
    for j, pl in ((11, plR), (14, plL)):
        o.append(((P[:, j, 2] - .125) * (.6 + 14 * pl))[:, None]); o.append(np.minimum(0, P[:, j, 2] - .125)[:, None] * 15); d = np.roll(P[:, j], -1, 0) - P[:, j]; o.append(d[:, :2] * (np.minimum(pl, np.roll(pl, -1)) ** 2 * 9)[:, None])
    mid = (P[:, 11, :2] * (plR + .15)[:, None] + P[:, 14, :2] * (plL + .15)[:, None]) / (plR + plL + .3)[:, None]; o.append((P[:, 0, :2] - mid) * [[.5, 1.2]])
    for w in (.25, .5, .75, 1.):                                   # can khong xuyen than
        c = P[:, 0] + (P[:, 1] - P[:, 0]) * w; tt = np.clip(((c - P[:, 15]) * ax).sum(1), 0, 1.75)[:, None]; q_ = P[:, 15] + ax * tt - c; o.append(np.minimum(0, np.linalg.norm(q_, axis=1) - .24)[:, None] * 8); o.append((np.minimum(0, -(q_ * rC).sum(1) - .24) * SAU)[:, None] * 8)
    tt = ((P[:, 2] - P[:, 15]) * ax).sum(1)[:, None]; o.append((np.minimum(0, (P[:, 15] + ax * tt - P[:, 2])[:, 2] - .05) * DAU)[:, None] * 6)
    for j in (10, 13): tt = np.clip(((P[:, j] - P[:, 15]) * ax).sum(1), 0, 1.75)[:, None]; o.append(np.minimum(0, np.linalg.norm(P[:, 15] + ax * tt - P[:, j], axis=1) - .13)[:, None] * 6)
    o.append(np.minimum(0, P[:, 16, 2] - .28)[:, None] * 6); o.append(np.minimum(0, P[:, 15, 2] - .10)[:, None] * 6)
    ac = np.roll(P, -1, 0) - 2 * P + np.roll(P, 1, 0); W = wa[None] * np.ones((N, 1)) * (1 - .75 * nhanh)[:, None]; o.append((ac * 9 * W[..., None]).reshape(N, -1))
    if chi: return o
    return np.concatenate([a.reshape(N, -1) for a in o], 1).ravel()
r0 = res(P0.ravel()); m = r0.size // N; J = lil_matrix((r0.size, N * 51), dtype=int)
for i in range(N):
    for k in (-1, 0, 1): q = (i + k) % N; J[i * m:(i + 1) * m, q * 51:(q + 1) * 51] = 1
r = least_squares(res, P0.ravel(), jac_sparsity=J, method='trf', max_nfev=45, x_scale=.1, tr_solver='lsmr'); P = r.x.reshape(N, 17, 3); print('cost', round(r0 @ r0 / 2, 1), '->', round(r.cost, 1), r.nfev)
pr = np.stack([U0 + S * P[..., 0], V0 - S * (P[..., 2] * c_ + P[..., 1] * s_)], -1); e = np.linalg.norm(pr - OB, axis=-1); print('lech px tung khop', e.mean(0).round(1)); print('lech theo khung', e.mean(1).round().astype(int).tolist())
bl = np.array([np.linalg.norm(P[:, a] - P[:, b], axis=1) / L for a, b, L in BL]); print('do dai xuong min/max', bl.min().round(2), bl.max().round(2))
for n, j in (('hR', 5), ('hL', 8)): g = gR if j == 5 else gL; print(n, 'cach can max', np.max(np.linalg.norm(P[:, j] - (P[:, 15] + (P[:, 16] - P[:, 15]) * g[:, None]), axis=1) * (onL if j == 8 else 1)).round(2))
print('hong z', P[::3, 0, 2].round(2).tolist()); print('truc y', nrm(P[:, 16] - P[:, 15])[::3].round(1).tolist())
np.savez('x3d.npz', P=P, pt=pt, T=T, gR=gR, gL=gL, onL=onL, plR=plR, plL=plL, yC=yawC, yP=yawP, OB=OB, pr=pr, S=S, U0=U0, V0=V0, PH=PH)
