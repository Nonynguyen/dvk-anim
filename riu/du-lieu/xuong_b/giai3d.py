"""Xuong 2D (mot vong, may cao) -> 3D theo kich thuoc nhan vat. x phai man hinh, y ra xa may, z len. Ra x3d.npz"""
import numpy as np, sua
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
N = 50; T = sua.T; pt = np.arange(N) * T / N; PH = np.radians(25); S, U0, V0 = 150., 285., 300.; c_, s_ = np.cos(PH), np.sin(PH)
R2 = np.array([sua.lay(p) for p in pt]); D2 = R2[:, :30].reshape(N, 5, 3, 2); X2 = R2[:, 30:].reshape(N, 2, 2)
def kn(d, x=pt):
    k = sorted(d); a = np.array([d[i] for i in k], float); return np.interp(x, np.r_[k, k[0] + T], np.r_[a, a[:1]])
yawC = kn({0:-10,5:-5,11:-22,13:-42,15:-68,17.3:-74,18.4:-32,19.3:12,20:38,21.3:66,22:80,23:96,24.3:113,25.5:112,27:94,30:66,31.3:66,33.7:68,35:60,36.2:45,37.1:30,37.8:18,38.6:4,39.6:-8,41:-20,44:-16,46:-12})
yawP = kn({0:0,11:-4,13:-14,15:-28,16.5:-20,17.5:10,18.4:34,19.3:48,20:58,21.3:68,23:72,30:68,32:60,33.7:52,35:35,37:16,38.6:8,41:3,46:0})      # hong xoay truoc, vai theo sau
GAP = kn({0:.85,5:.8,11:.75,15:.45,17:.22,18.4:.22,20:.32,22:.45,24:.65,27:1.1,30:1.0,33.7:.7,36.2:.3,38:-.10,39.6:-.05,41:.5,44:.95,46:.95}); HZ = kn({0:.54,5:.55,11:.57,14:.59,17:.65,18.4:.63,20:.56,21.3:.50,23:.45,27:.41,30:.42,33:.56,36:.66,38.6:.72,41:.60,44:.54,46:.53}); TRC = kn({0:0,12.5:0,14.5:1,18:1,19.2:0,25:0,26.6:1,35.5:1,36.5:0,46:0}); kc = {36.6:(.12,-.33,-.12),37.8:(.10,-.24,.22),38.6:(-.06,-.14,.42),39.6:(-.36,-.16,.33),40.4:(-.46,-.22,.0)}; TAYC = np.stack([np.interp(pt, sorted(kc), [kc[k][i] for k in sorted(kc)]) for i in range(3)], -1); WTC = kn({0:0,36:0,37:1,40:1,41:0,46:0}); HA = kn({0:0,26.2:0,28:1,33.5:1,35.5:0,46:0}); CAO = kn({0:0,15:0,17.4:1,24.3:1,26.5:0,46:0}); DUOI = kn({0:0,14:0,16:.5,18:1,24.3:1,26:0,46:0})
ay = kn({0:.6,5:.45,11:.5,13:.4,15:.3,17:0,18.4:-.15,19.3:-.3,20:-.5,21.3:-.85,22:-.6,23:.7,24.3:.5,25.3:.35,30:.3,33.7:.25,35:.4,36.2:.9,37.1:.3,37.8:-.3,38.6:-.35,39.6:-.15,41:.45,42:.6,46:.6})
gR = kn({0:.50,5:.58,11:.56,15:.52,15:.44,17:.34,18.4:.25,20:.205,23:.205,24.3:.23,25.6:.26,30:.30,33.7:.32,36.2:.42,37.8:.46,39.6:.44,41:.54,44:.56,46:.53}); gL = kn({0:.14,5:.34,11:.30,15:.20,17:.15,18.4:.11,23:.105,24.3:.13,25.6:.16,30:.20,33.7:.22,36.6:.32,37.5:.28,45:.05,46:.06})
onL = kn({0:1,34.9:1,36.0:0,44.8:0,46:1}); plR = kn({0:1,12:1,14:0,18:0,18.8:1,21.8:1,22.6:0,23.4:1,30:1,31:.3,34:.3,36:1,49:1}); plL = kn({0:1,11.5:1,13:0,18.6:0,20:1,30:1,31.5:0,34:0,35.4:1,49:1})
# diem: 0 hong 1 co 2 dinh 3-5 tay P 6-8 tay T 9-11 chan P 12-14 chan T 15 chuoi 16 dau riu
OB = np.stack([D2[:, 0, 2], D2[:, 0, 1], D2[:, 0, 0], *[D2[:, 1, j] for j in range(3)], *[D2[:, 2, j] for j in range(3)], *[D2[:, 3, j] for j in range(3)], *[D2[:, 4, j] for j in range(3)], X2[:, 0], X2[:, 1]], 1)
dR = kn({0:-.24,11:-.24,13:-.24,16:-.12,18:.04,19:.19,30:.19,32:.05,34:-.12,36:-.24,46:-.24}); OB[:, 11, 0] += dR * S; OB[:, 10, 0] += dR * S * .55; OB[:, 11, 1] += kn({0:0,17:0,19:7,30:7,32:0,46:0})      # chan phai dang rong
WO = np.array([.7, .35, .15, .5, .5, .5, .5, .5, .5, .5, .8, 1.2, .5, .8, 1.2, .5, .6])
BL = [(0, 1, .60), (1, 2, .30), (3, 4, .284), (4, 5, .285), (6, 7, .284), (7, 8, .285), (9, 10, .417), (10, 11, .411), (12, 13, .417), (13, 14, .411), (15, 16, 1.54), (3, 6, .32), (9, 12, .20), (1, 3, .18), (1, 6, .18), (0, 9, .12), (0, 12, .12)]
def hv(y): y = np.radians(y); return np.stack([np.sin(y), -np.cos(y), 0 * y], -1), np.stack([-np.cos(y), -np.sin(y), 0 * y], -1)
fC, rC = hv(yawC); fP, rP = hv(yawP)
u = (OB[..., 0] - U0) / S; v = -(OB[..., 1] - V0) / S
KD = {0:.6,5:.45,11:.5,13:.4,15:.3,17:0,18.4:-.15,19.3:-.3,20:-.5,21.3:-.85,22:-.6,23:.7,24.3:.66,25.3:.68,30:.66,31.3:.66,33.7:.64,35:.68,36.2:.9,37.1:.3,37.8:-.3,38.6:-.35,39.6:-.15,41:.45,42:.6,46:.6}; kk = sorted(KD); DK = []
for p in kk:
    x = sua.lay(p)[30:]; y = KD[p]; a_, b_ = (x[2] - x[0]) / S, (-(x[3] - x[1]) / S - 1.54 * y * s_) / c_; h = np.hypot(a_, b_); DK.append([a_ / h * np.sqrt(1 - y * y), y, b_ / h * np.sqrt(1 - y * y)])
DK = np.array(DK); [print('huong', p, d.round(2).tolist()) for p, d in zip(kk, DK)]
GV = {14:(140,-.10),16:(137,-.05),17.2:(146,-.03),18.4:(174,-.02),19.3:(204,0),20:(230,.01),21.3:(283,.01),22:(312,.01),23:(357,.02),24.3:(410,.02),25.4:(455,-.02),26.6:(492,-.06),28:(512,-.12),31.3:(516,-.16),33.7:(508,-.20),35:(484,-.24)}      # huong can luc quet: goc nhin tu tren xuong, do cao; quay deu, dai
kk = [p for p in kk]; DK = [d for d in DK]
for p in [q for q in kk if 12.9 < q < 35.5]: i_ = kk.index(p); kk.pop(i_); DK.pop(i_)
for p, (g_, z_) in GV.items(): c__ = np.sqrt(1 - z_ * z_); kk.append(p); DK.append(np.array([np.cos(np.radians(g_)) * c__, np.sin(np.radians(g_)) * c__, z_]))
o_ = np.argsort(kk); kk = [kk[i] for i in o_]; DK = np.array([DK[i] for i in o_])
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
VUNG = kn({0:0,12:0,14.5:1,31:1,34:.5,36:0,46:0}); SAU = kn({0:0,25:0,26.6:1,35.8:1,36.6:0,46:0}); DAU = kn({0:0,36.6:0,37.2:1,39.3:1,40:0,46:0}); P0[:, 15:, 1] += .35 * SAU[:, None]
nrm = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)
def res(x, chi=False):
    P = x.reshape(N, 17, 3); o = []; pu = P[..., 0] - u; pv = P[..., 2] * c_ + P[..., 1] * s_ - v
    wt = WO[None] * np.ones((N, 1)); wt[:, 15:] *= (1 - .6 * nhanh)[:, None]; wt[:, [5, 8, 15, 16]] *= (1 - .85 * VUNG)[:, None]; wt[:, [4, 7]] *= (1 - .7 * VUNG)[:, None]; hu = lambda r: r / np.sqrt(1 + (r / .12) ** 2) * 1.0
    o.append((hu(pu) * wt * 6)); o.append(hu(pv) * wt * 6)
    o.append(np.stack([(np.linalg.norm(P[:, a] - P[:, b], axis=1) - L) * 25 for a, b, L in BL], 1))
    ax = nrm(P[:, 16] - P[:, 15])
    for j, g, on in ((5, gR, np.ones(N)), (8, gL, onL)):
        q = P[:, 15] + (P[:, 16] - P[:, 15]) * g[:, None]; o.append((P[:, j] - q) * 10 * on[:, None])
    o.append(((P[:, 3] - P[:, 6]) / .32 - rC) * [[1.6, 1.6, .7]]); o.append(((P[:, 9] - P[:, 12]) / .20 - rP) * [[1.6, 1.6, 1.2]])
    o.append((ax - DA) * 4.0); td = nrm(P[:, 1] - P[:, 0]); o.append((td - nrm(GAP[:, None] * fC * [[1, 1, 0]] + [[0, 0, 1]]))[:, :2] * [[2.2, 3.]])
    for a, b, k, f in ((9, 11, 10, fP), (12, 14, 13, fP)): m = P[:, k] - (P[:, a] + P[:, b]) / 2; o.append(np.minimum(0, (m * f).sum(1) - .06)[:, None] * 5); o.append(np.minimum(0, P[:, k, 2] - .09)[:, None] * 15)
    for a, b, k in ((3, 5, 4), (6, 8, 7)): m = P[:, k] - (P[:, a] + P[:, b]) / 2; o.append(np.minimum(0, .04 - (m * fC).sum(1))[:, None] * 2.0); o.append(np.maximum(0, m[:, 2] - .02)[:, None] * 2.0)
    for j, pl in ((11, plR), (14, plL)):
        o.append(((P[:, j, 2] - .125) * (.6 + 14 * pl))[:, None]); o.append(np.minimum(0, P[:, j, 2] - .125)[:, None] * 15); d = np.roll(P[:, j], -1, 0) - P[:, j]; o.append(d[:, :2] * (np.minimum(pl, np.roll(pl, -1)) ** 2 * 9)[:, None])
    mid = (P[:, 11, :2] * (plR + .15)[:, None] + P[:, 14, :2] * (plL + .15)[:, None]) / (plR + plL + .3)[:, None]; o.append((P[:, 0, :2] - mid) * [[.5, 1.2]])
    o.append((P[:, 0, 2] - HZ)[:, None] * 9)
    o.append(((P[:, 5, 2] - P[:, 1, 2] + .40) * HA)[:, None] * 9)
    for j_ in (5, 8): o.append(((P[:, j_, 2] - P[:, 1, 2] + .14) * CAO)[:, None] * 12)      # quet ngang nguc
    for j_, r_ in ((5, kn({0:.30,20:.30,25:.24,36:.24,37:.30})), (8, kn({0:.30,20:.30,25:.28,36:.28,37:.30}))): q_ = P[:, j_] - P[:, 0]; bd = P[:, 1] - P[:, 0]; q_ = q_ - bd * np.clip((q_ * bd).sum(1) / (bd * bd).sum(1), -.2, 1)[:, None]; o.append((np.minimum(0, (q_ * fC).sum(1) - r_) * TRC)[:, None] * 14)      
    q_ = P[:, 5] - P[:, 0] - bd * .5; o.append((np.maximum(0, -(q_ * rC).sum(1) - kn({0:.07,20:.07,25:.30,36:.30,37:.07})) * TRC)[:, None] * 14); o.append((np.minimum(0, (q_ * fC).sum(1) - kn({0:.36,20:.36,25:.26,36:.26,37:.36})) * TRC)[:, None] * 10)
    o.append((P[:, 5] - P[:, 1] - TAYC) * (WTC * 9)[:, None])      # tay phai gio cao, riu vong qua dau
    for a, b in ((3, 5), (6, 8)): o.append((np.minimum(0, np.linalg.norm(P[:, b] - P[:, a], axis=1) - (.56 if a == 3 else .53)) * DUOI)[:, None] * 16)      # tay duoi luc quet
    bd = P[:, 1] - P[:, 0]
    for a, b, w, rr in ((3, 4, .8, .17), (3, 4, 1, .24), (4, 5, .35, .26), (4, 5, .7, .26), (4, 5, 1, .26), (6, 7, .8, .17), (6, 7, 1, .20), (7, 8, .35, .235), (7, 8, .7, .25), (7, 8, 1, .26)):      # tay khong xuyen than
        q_ = P[:, a] + (P[:, b] - P[:, a]) * w - P[:, 0]; uu = np.clip((q_ * bd).sum(1) / (bd * bd).sum(1), -.2, 1)[:, None]; o.append(np.minimum(0, np.linalg.norm(q_ - bd * uu, axis=1) - rr)[:, None] * 14)
    for w in (.25, .5, .75, 1.):                                   # can khong xuyen than
        c = P[:, 0] + (P[:, 1] - P[:, 0]) * w; tt = np.clip(((c - P[:, 15]) * ax).sum(1), 0, 1.75)[:, None]; q_ = P[:, 15] + ax * tt - c; o.append(np.minimum(0, np.linalg.norm(q_, axis=1) - .27)[:, None] * 12); o.append((np.minimum(0, -(q_ * rC).sum(1) - .24) * SAU)[:, None] * 8)
    tt = ((P[:, 2] - P[:, 15]) * ax).sum(1)[:, None]; o.append((np.minimum(0, (P[:, 15] + ax * tt - P[:, 2])[:, 2] - .16) * DAU)[:, None] * 12)
    for j in (10, 13): tt = np.clip(((P[:, j] - P[:, 15]) * ax).sum(1), 0, 1.75)[:, None]; o.append(np.minimum(0, np.linalg.norm(P[:, 15] + ax * tt - P[:, j], axis=1) - .13)[:, None] * 6)
    o.append(np.minimum(0, P[:, 16, 2] - .28)[:, None] * 6); o.append(np.minimum(0, P[:, 15, 2] - .10)[:, None] * 6)
    ac = np.roll(P, -1, 0) - 2 * P + np.roll(P, 1, 0); W = wa[None] * np.ones((N, 1)) * (1 - .75 * np.maximum(nhanh, WTC))[:, None]; o.append((ac * 9 * W[..., None]).reshape(N, -1))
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

bd = P[:, 1] - P[:, 0]
for n, a, b in (('P', 4, 5), ('T', 7, 8)): print('tay-than min cm', n, (np.min([(lambda q_: np.linalg.norm(q_ - bd * np.clip((q_ * bd).sum(1) / (bd * bd).sum(1), -.2, 1)[:, None], axis=1))(P[:, a] + (P[:, b] - P[:, a]) * w - P[:, 0]) for w in (0, .35, .7, 1)], 0) * 100).round().astype(int).tolist())
print('duoi tay P', np.linalg.norm(P[:, 5] - P[:, 3], axis=1)[15:26].round(2), 'T', np.linalg.norm(P[:, 8] - P[:, 6], axis=1)[15:26].round(2)); print('tay z - co z', (P[15:27, 5, 2] - P[15:27, 1, 2]).round(2), 'co z', P[15:27, 1, 2].round(2)); print('dau riu z', P[15:26, 16, 2].round(2))
