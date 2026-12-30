"""a10_qa_kiem.py (Blender, chi dung BVHTree) -- kiem voi luoi that: cat than, vay, khan, dau, toc, san; can trong long ban tay; do day san cua luoi.
-- <viec.json>   {"clip":[{"npz","luoi","ra","chia":0|1}], "kiem":npz, "toc":npz}
Moi khung, them khung con (noi suy cuc bo nhu UE) khi mui kiem di qua 8 cm giua hai khung, de luoi nhanh khong 'nhay' qua than."""
import sys, json, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a10_qa_lib as L
from mathutils import Vector
from mathutils.bvhtree import BVHTree
job = json.load(open(sys.argv[sys.argv.index('--') + 1], encoding='utf8'))
K = np.load(job['kiem']); KV, KT = K['V'], K['T']; H = np.load(job['toc']); HV, HT = H['V'], H['T']
CAN = (-19.5, 8.0)                                                       # doan can co the nam trong tay (cm, truc kiem)
zt = KV[KT][:, :, 2]; tri_can = (zt.max(1) < CAN[1] + .8) & (zt.min(1) > CAN[0])
# diem mau tren kiem: dinh + diem chia canh dai, de do khoang ho va do sau
E = np.unique(np.sort(np.concatenate([KT[:, [0, 1]], KT[:, [1, 2]], KT[:, [2, 0]]]), 1), axis=0); ln = np.linalg.norm(KV[E[:, 0]] - KV[E[:, 1]], axis=1); extra = [KV[a] + (KV[b] - KV[a]) * t for (a, b), l in zip(E[ln > 2], ln[ln > 2]) for t in np.arange(1, int(l // 2) + 1) / (int(l // 2) + 1)]
S = np.concatenate([KV, extra]) if extra else KV; _, u = np.unique(np.round(S / 1.2), axis=0, return_index=True); S = S[u]; S_can = (S[:, 2] > CAN[0]) & (S[:, 2] < CAN[1])
def trong_kiem(q):
    """so vong quan > 0 tren it nhat 2/3 tia: diem nam trong than kiem that. Phap tuyen mat gan nhat khong du tin vi kiem gom nhieu manh long nhau"""
    o = np.zeros(len(q), bool)
    for i, x in enumerate(q):
        phieu = 0
        for d in TIA:                                                    # tong dau cac lan xuyen mat doc theo tia = so vong quan
            w, p = 0, Vector(x)
            for _ in range(200):
                h = kiem_bvh.ray_cast(p, d, 200)
                if h[0] is None: break
                w += 1 if h[1].dot(d) > 0 else -1; p = h[0] + d * 1e-4
            phieu += w > 0
        o[i] = phieu >= 2
    return o


TIA = [Vector(v).normalized() for v in ((.83, .31, .11), (-.42, .77, -.13), (-.29, -.88, .17))]
kiem_bvh = BVHTree.FromPolygons(KV.tolist(), KT.tolist())
NHOM = ['than', 'dau', 'tay_phai', 'co_tay_phai', 'vay', 'khan', 'toc']


def nhom_tam_giac(m):
    d = m.troi[m.T]; ten = np.array(m.ten); mid = ten[d[:, 0]]; g = np.zeros(len(m.T), int)
    tay = np.array([n == 'hand_r' or (L.la_ngon(n) and n.endswith('_r')) for n in ten]); ct = np.array([n in ('lowerarm_twist_01_r', 'lowerarm_r', 'lowerarm_half_r') for n in ten]); dau = np.array([n in ('head', 'neck') for n in ten])
    g[dau[d].any(1)] = 1; g[ct[d].any(1)] = 3; g[tay[d].any(1)] = 2
    vai = m.tri_vai
    cape = np.array([n.startswith('cape') for n in ten]); tren = m.V[m.T][:, :, 2].mean(1) > 125
    g[vai] = 4; g[vai & (cape[d].any(1) | tren)] = 5; return g


for j in job['clip']:
    c = L.Clip(j['npz']); m = L.Luoi(j['luoi']); g = nhom_tam_giac(m); Rl, Pl = c.cuc_bo(); ql = L.R2q(Rl); kb = m.i['Sword_R']; hb = m.i['head']; tri_nhom = [np.where(g == k)[0] for k in range(6)]
    tip = c.p('Sword_R') + c.r('Sword_R') @ np.array([0, 0, KV[:, 2].max()]); di = np.r_[np.linalg.norm(np.diff(tip, axis=0), axis=1), 0]
    T = [(f + k / q) for f in range(c.n) for q in [min(8, max(1, math.ceil(di[f] / 8)))] for k in range(q)] if j.get('chia', 1) else list(range(c.n))
    T = np.array(T, float); f0 = np.minimum(T.astype(int), max(c.n - 2, 0)); a = T - f0
    R, P = L.fk(c.cha, L.q2R(L.slerp(ql[f0], ql[f0 + 1], a[:, None, None])), Pl[f0] * (1 - a)[:, None, None] + Pl[f0 + 1] * a[:, None, None]); A, RR, PP = m.khop(c, R, P)
    ra = {'t': T, 'thieu': m.thieu, 'nhom': NHOM}; cat = np.zeros((len(T), 7), int); sau = np.zeros((len(T), 7)); ho = np.full((len(T), 7), 99.); zcat = np.full((len(T), 7, 2), np.nan); diem = np.full((len(T), 7, 3), np.nan); san = np.zeros(len(T)); xuong = [['']*7 for _ in T]
    tay_ids = np.where(np.array([m.ten[b] == 'hand_r' or (L.la_ngon(m.ten[b]) and m.ten[b].endswith('_r')) for b in m.troi]))[0]
    lun = np.zeros(len(T)); lun95 = np.zeros(len(T)); phu = np.zeros(len(T)); xa = np.zeros(len(T)); tam = np.zeros(len(T)); gan = np.zeros((len(T), 5)); zmin = np.zeros((len(T), 7)); zcham = np.zeros((len(T), 3))
    ngon = [np.isin(m.troi[tay_ids], [m.i[f'{n}_0{i}_r'] for i in (1, 2, 3)]) for n in ('thumb', 'index', 'middle', 'ring', 'pinky')]
    for k in range(len(T)):
        V = m.skin(A[k]); kR, kP = RR[k, kb], PP[k, kb]; kv = KV @ kR.T + kP; s = S @ kR.T + kP; san[k] = kv[:, 2].min(); V7 = HV @ RR[k, hb].T + PP[k, hb]
        for gi in range(7):
            VV, TT = (V7, HT) if gi == 6 else (V, m.T[tri_nhom[gi]])
            if not len(TT): continue
            p = VV[TT]; zmin[k, gi] = p[:, :, 2].min(); mask = ~tri_can if gi == 2 else np.ones(len(KT), bool); kt = KT[mask]
            lo, hi = kv.min(0) - 6, kv.max(0) + 6; near = np.all(p.max(1) > lo, 1) & np.all(p.min(1) < hi, 1); idx = np.where(near)[0]
            if not len(idx): continue
            u, inv = np.unique(TT[idx], return_inverse=True); b = BVHTree.FromPolygons(VV[u].tolist(), inv.reshape(-1, 3).tolist()); kb_t = BVHTree.FromPolygons(kv.tolist(), kt.tolist()); ov = b.overlap(kb_t); ss = s[~S_can] if gi == 2 else s
            q = [(b.find_nearest(Vector(x), 6.0), x) for x in ss]; q = [(h, x) for h, x in q if h[0] is not None]
            if q: ho[k, gi] = min(h[3] for h, _ in q)
            if ov:
                ho[k, gi] = 0; cat[k, gi] = len(ov); ii = np.array([x[1] for x in ov]); z = KV[kt[ii]][:, :, 2]; zcat[k, gi] = z.min(), z.max(); tt = TT[idx[np.array([x[0] for x in ov])]]; diem[k, gi] = VV[tt].mean((0, 1))
                neg = [h[3] for h, x in q if (Vector(x) - h[0]).dot(h[1]) < 0]; sau[k, gi] = max(neg) if neg else 0
                if gi < 6: xs, n = np.unique(m.troi[tt], return_counts=True); xuong[k][gi] = m.ten[xs[n.argmax()]]
                else: xuong[k][gi] = 'toc'
        # can trong long ban tay, xet trong he truc kiem
        hv = (V[tay_ids] - kP) @ kR; vung = (hv[:, 2] > CAN[0]) & (hv[:, 2] < CAN[1]); d = np.full(len(hv), 9.)
        r = np.hypot(hv[:, 0], hv[:, 1]); q = np.where((hv[:, 2] > -31) & (hv[:, 2] < CAN[1]) & (r < 5))[0]; dd = np.full(len(hv), 9.)
        for i in q: dd[i] = kiem_bvh.find_nearest(Vector(hv[i]))[3]
        z = q[r[q] < 3.2]
        if len(z): z = z[trong_kiem(hv[z])]; dd[z] *= -1
        d = np.where(vung, dd, 9.); xa[k] = dd.min()
        neg = -dd[dd < 0]; lun[k] = neg.max() if len(neg) else 0; lun95[k] = np.percentile(neg, 95) if len(neg) else 0; cham = d < .8
        if cham.any(): an = np.unique((np.degrees(np.arctan2(hv[cham, 1], hv[cham, 0])) // 15).astype(int)); phu[k] = len(an) * 15; zcham[k] = hv[cham, 2].min(), hv[cham, 2].mean(), hv[cham, 2].max()
        gan[k] = [d[n].min() if n.any() else 9 for n in ngon]
    ra.update(cat=cat, sau=sau, ho=ho, zcat=zcat, diem=diem, san=san, xuong=xuong, lun=lun, lun95=lun95, phu=phu, xa=xa, gan=gan, zmin=zmin, zcham=zcham); json.dump(L.json_an_toan(ra), open(j['ra'], 'w'))
    print('KIEM', os.path.basename(j['npz']), len(T), 'mau; cat', dict(zip(NHOM, (cat > 0).sum(0).tolist())), 'thieu', len(m.thieu))
