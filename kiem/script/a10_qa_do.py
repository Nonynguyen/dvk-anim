"""a10_qa_do.py (Python thuong, numpy) -- cac phep do va ket luan Dat / Canh bao / Loi / Chua do.
Khong doc so do cua track dung clip; chi doc loi KHAI BAO trong anim_info.json (toc do, khung noi, khung nhanh nhat) roi tu do lai."""
import os, re, json, hashlib, math
import numpy as np
import a10_qa_lib as L

# nguong: (Dat neu <=, Loi neu >). Ly do ghi trong report.md, muc Nguong
NG = {
    'noi_goc': (2., 5.), 'noi_vt': (1., 3.), 'noi_phu': (6., 15.), 'lap_tu_the': (.1, .5), 'lap_van_toc': (1.2, 1.6),
    'truot': (.5, 1.), 'troi_pha': (2., 4.), 'toc_do_lech': (5., 12.), 'lun_san': (.5, 1.), 'ho_san': (1., 2.),
    'gap_nguoc': (0., 5.), 'lech_goi': (20., 35.), 'giat_nen': (1.3, 1.8), 'xoay_kiem': (3., 10.),
    'lun_tay': (.5, 1.), 'phu_tay': (240., 200.), 'san_kiem': (.2, 1.), 'canh_dinh': (25., 45.), 'canh_tb': (30., 45.), 'notify': (1., 2.),
    'chi_chan': (12., 20.), 'chi_tay': (15., 28.), 'than_quay': (15., 25.), 'ti_le': (1.35, 1.8), 'pha': (1., 2.5)}
NGUON = {'AS_Walk': 'Walking', 'AS_Run': 'Unarmed Run Forward', 'AS_WalkToIdle': 'Female Stop Walking', 'AS_IdleToWalk': 'Walking', 'AS_Slash': 'light slash', 'AS_SlashMove': 'light slash', 'AS_SlashHeavy': 'Sword And Shield Slash', 'AS_Jump': 'Standing Jump'}
NOI = {'AS_Slash': (('AS_Idle', 0), ('AS_Idle', 0)), 'AS_SlashHeavy': (('AS_Idle', 0), ('AS_Idle', 0)), 'AS_Jump': (('AS_Idle', 0), ('AS_Idle', 0)), 'AS_SlashMove': (('AS_Walk', 0), ('AS_Walk', 0)), 'AS_SlashMove_R': (('AS_Walk', None), ('AS_Walk', None)),
       'AS_IdleToWalk': (('AS_Idle', 0), ('AS_Walk', None)), 'AS_WalkToIdle': (('AS_Walk', None), ('AS_Idle', 0))}
CHO_BAY = ('AS_Run', 'AS_Jump', 'AS_SlashHeavy')                          # clip duoc phep co pha ca hai chan roi dat
DICH_OK = ('root', 'pelvis', 'Sword_R', 'chain_back_l_01', 'chain_back_r_01')


class Do:
    def __init__(s, ten): s.ten = ten; s.h = []; s.anh = []; s.so = {}
    def ghi(s, nhom, phep, v, nguong, kq, khung=None, ghi_chu=''): s.h.append(dict(clip=s.ten, nhom=nhom, phep=phep, gia_tri=v, nguong=nguong, kq=kq, khung=khung, ghi_chu=ghi_chu))
    def so_ng(s, nhom, phep, v, ng, dv='', khung=None, ghi_chu='', nguoc=False):
        a, b = NG[ng]; ok = v >= a if nguoc else v <= a; xau = v < b if nguoc else v > b
        s.ghi(nhom, phep, f'{v:.2f}{dv}', f"{'>=' if nguoc else '<='} {a:g}, lỗi khi {'<' if nguoc else '>'} {b:g}", 'DAT' if ok else 'LOI' if xau else 'CANH_BAO', khung, ghi_chu)
        return ok


def cau_truc(o, c, m, info, fps_can, f):
    b74 = [n for n in m['goc'].ten]; ten = c.ten; cha = {n: (ten[c.cha[i]] if c.cha[i] >= 0 else None) for i, n in enumerate(ten)}; sk = m['chinh']; chask = {n: (sk.ten[sk.cha[i]] if sk.cha[i] >= 0 else None) for i, n in enumerate(sk.ten)}
    sai = [n for n in b74 if n not in cha] + [n for n in ten if n not in chask] + [n for n in ten if n in chask and cha[n] != chask[n]]
    o.ghi('Cấu trúc', 'Cây xương', f'{len(ten)} xương, {c.so_goc} gốc, {len(sai)} sai', '74 hoặc 142, 1 gốc, cha con như SK', 'DAT' if len(ten) in (74, 142) and c.so_goc == 1 and not sai else 'LOI', None, ', '.join(sai[:5]))
    n_kb = info.get('dai_khung'); o.ghi('Cấu trúc', 'fps và số khung', f'{c.fps:g} fps, {c.n - 1} khung', f'{fps_can} fps, {n_kb} khung', 'DAT' if abs(c.fps - fps_can) < .01 and (n_kb is None or n_kb == c.n - 1) else 'LOI')
    xau = ~np.isfinite(c.M4).all((1, 2, 3)); o.ghi('Cấu trúc', 'NaN', int(xau.sum()), '0 khung', 'DAT' if not xau.any() else 'LOI')
    d = np.abs(c.sc - 1).max(2); k = np.unravel_index(d.argmax(), d.shape); dt = np.linalg.det(c.R).min(); o.ghi('Cấu trúc', 'Scale xương', f'lệch {d.max():.4f}', '<= 0,002; định thức dương', 'DAT' if d.max() <= .002 and dt > 0 else 'LOI', int(k[0]), ten[k[1]])
    r = c.i['root']; dp = np.linalg.norm(c.P[:, r] - c.Pn[r], axis=1); da = L.goc_R(c.R[:, r], np.broadcast_to(sk.nghi[sk.i['root'], :3, :3], (c.n, 3, 3))); do = np.abs(c.O - c.O[0]).max()
    o.ghi('Cấu trúc', 'Root đứng yên', f'{dp.max():.3f} cm, {da.max():.3f} độ', '<= 0,01 cm và 0,05 độ', 'DAT' if dp.max() <= .01 and da.max() <= .05 and do < 1e-5 else 'LOI', int((dp + da).argmax()))
    _, Pl = c.cuc_bo(); w = 0, '', 0
    for b, n in enumerate(ten):
        if n in DICH_OK or n not in sk.i or c.cha[b] < 0: continue
        j = sk.i[n]; q = sk.cha[j]; ref = sk.nghi[q, :3, :3].T @ (sk.nghi[j, :3, 3] - sk.nghi[q, :3, 3]); e = np.linalg.norm(Pl[:, b] - ref, axis=1)
        if e.max() > w[0]: w = e.max(), n, int(e.argmax())
    o.ghi('Cấu trúc', 'Độ dài xương so với SK', f'{w[0]:.3f} cm', '<= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01)', 'DAT' if w[0] <= .05 else 'LOI', w[2], w[1] + ('' if w[0] <= .05 else ': UE lấy độ dài xương từ Skeleton nên sẽ khác Blender'))
    if info.get('sha256') and f: h = hashlib.sha256(open(f, 'rb').read()).hexdigest() == info['sha256']; o.ghi('Cấu trúc', 'sha256 khớp anim_info', 'khớp' if h else 'KHÁC', 'khớp', 'DAT' if h else 'THAM_KHAO' if len(ten) == 142 else 'CANH_BAO', None, '' if h else 'tệp khác bản được khai báo (bình thường nếu là bộ 142 xương)')


def lap(o, c):
    N = c.n - 1; e = np.linalg.norm(c.P[0] - c.P[-1], axis=1); a = L.goc_R(c.R[0], c.R[-1]); k = max(e.max(), a.max())
    o.so_ng('Vòng lặp', 'Tư thế khung đầu = cuối', k, 'lap_tu_the', ' (cm/độ)', N, c.ten[int((e + a).argmax())])
    P = np.concatenate([c.P[-2:-1], c.P[:-1], c.P[:2]]); d2 = np.linalg.norm(P[2:] - 2 * P[1:-1] + P[:-2], axis=2)     # d2[f], f=0 la moi noi
    Rl, _ = c.cuc_bo(); R = np.concatenate([Rl[-2:-1], Rl[:-1], Rl[:2]]); D = np.einsum('fbji,fbjk->fbik', R[:-1], R[1:]); w = np.stack([D[..., 2, 1] - D[..., 1, 2], D[..., 0, 2] - D[..., 2, 0], D[..., 1, 0] - D[..., 0, 1]], -1) / 2 * 57.29578; w2 = np.linalg.norm(np.diff(w, axis=0), axis=2)
    for nm, x, san, dv in (('vị trí', d2, .4, 'cm'), ('góc', w2, 2., 'độ')):
        for nh, ch in (('', [i for i, n in enumerate(c.ten) if not L.la_phu(n)]), (' (váy, khăn, xích)', [i for i, n in enumerate(c.ten) if L.la_phu(n)])):
            if not ch: continue
            noi = np.minimum(np.maximum(x[0], x[N]) if len(x) > N else x[0], 1e9)[ch]; tr = np.maximum(x[1:N][:, ch].max(0), san); q = noi / tr; j = int(q.argmax())
            o.so_ng('Vòng lặp', f'Vận tốc liên tục qua mối nối, {nm}{nh}', q[j], 'lap_van_toc', ' lần', 0, f'{c.ten[ch[j]]}: bước nhảy {noi[j]:.2f} {dv}/khung, lớn nhất trong clip {x[1:N][:, ch[j]].max():.2f}')


def tim_noi(o_ten, info):
    """khung noi: uu tien loi khai bao trong anim_info"""
    a, b = NOI.get(o_ten, (None, None)); src = ['mặc định', 'mặc định']; rx = r'(AS_\w+?) khung (\d+)'; g = info.get('ghi_chu', ''); g = ' '.join(g) if isinstance(g, list) else str(g)
    m = re.search(rx, str(info.get('bat_dau_va_ket_thuc', ''))) or (re.search(rx, g) if 'bat dau va ket thuc' in g.lower() else None)
    if m: a = b = (m[1], int(m[2])); src = ['khai báo'] * 2
    for i, ks in enumerate((('bat_dau_tu', 'bat_dau'), ('noi_vao', 'ket_thuc'))):
        for k in ks:
            m = re.search(rx, str(info.get(k, '')))
            if m:
                src[i] = 'khai báo'
                if i: b = (m[1], int(m[2]))
                else: a = (m[1], int(m[2]))
    return (a, src[0]), (b, src[1])


def so_khung(A, fa, B, fb):
    ch = [n for n in A.ten if n in B.i]; ia, ib = [A.i[n] for n in ch], [B.i[n] for n in ch]; return ch, L.goc_R(A.R[fa][ia], B.R[fb][ib]), np.linalg.norm(A.P[fa][ia] - B.P[fb][ib], axis=1)


def noi(o, c, tat, info):
    for dau, (muc, src) in zip((True, False), tim_noi(o.ten, info)):
        if info.get('lap') or muc is None: continue
        T, fb = muc; fa = 0 if dau else c.n - 1; tn = 'Đầu' if dau else 'Cuối'
        if T not in tat: o.ghi('Khung nối', f'{tn} nối {T}', '-', '', 'CHUA_DO', None, f'không có {T} trong bộ'); continue
        B = tat[T]; chinh = lambda ch: np.array([not L.la_phu(n) for n in ch]); q = [max(g[chinh(ch)].max() / 2, p[chinh(ch)].max()) for ch, g, p in (so_khung(c, fa, B, k) for k in range(B.n))]; tot = int(np.argmin(q))
        if fb is None: fb = tot; src = 'tìm khung hợp nhất'
        ch, g, p = so_khung(c, fa, B, min(fb, B.n - 1)); mk = chinh(ch); gc, pc = np.where(mk, g, -1), np.where(mk, p, -1); i, j = int(gc.argmax()), int(pc.argmax()); top = ', '.join(f'{ch[k]} {gc[k]:.1f}' for k in gc.argsort()[::-1][:3]); gt = f'{src}; lệch nhất: {top}' + (f'; khung hợp hơn: {T} {tot}' if q[tot] < .5 * q[min(fb, B.n - 1)] - .2 else '')
        o.so_ng('Khung nối', f'{tn} nối {T} khung {fb}, góc', gc[i], 'noi_goc', ' độ', fa, gt); o.so_ng('Khung nối', f'{tn} nối {T} khung {fb}, vị trí', pc[j], 'noi_vt', ' cm', fa, ch[j]); o.so[f'noi_{tn}'] = [T, fb, float(gc[i]), ch[i]]
        if gc[i] > NG['noi_goc'][0] or pc[j] > NG['noi_vt'][0]: o.anh.append((gc[i] / NG['noi_goc'][1] + pc[j] / NG['noi_vt'][1], fa, f'{tn} nối {T} {fb}: {ch[i]} {gc[i]:.1f} độ', ch[i]))
        if (~mk).any(): k = int(np.where(mk, -1, g).argmax()); o.so_ng('Khung nối', f'{tn} nối {T} khung {fb}, váy khăn xích', g[k], 'noi_phu', ' độ', fa, ch[k])
        # van toc qua moi noi
        v1 = (c.P[1] - c.P[0] if dau else c.P[-1] - c.P[-2]); fb2 = fb % (B.n - 1); v2 = (B.P[fb2] - B.P[fb2 - 1] if fb2 else (B.P[-1] - B.P[-2])) if dau else B.P[fb2 + 1] - B.P[fb2]
        dv = np.array([np.linalg.norm(v1[c.i[n]] - v2[B.i[n]]) if not L.la_phu(n) else 0 for n in ch]); mx = np.linalg.norm(np.diff(c.P, 2, axis=0), axis=2).max(); k = int(dv.argmax()); o.ghi('Khung nối', f'{tn} nối {T}, đổi vận tốc đột ngột', f'{dv[k]:.2f} cm/khung', f'<= {max(1, mx):.2f} (gia tốc lớn nhất trong clip) và <= 3', 'DAT' if dv[k] <= max(1, min(mx, 3)) else 'CANH_BAO', fa, ch[k])


def chan(o, c, m, info, src):
    fps = c.fps; v, chuoi, co = L.ham_toc_do(info, fps); S = L.quang_duong(v, c.n, fps); ghi_v = '' if co else 'tốc độ không khai báo, coi là 0'; A, _, _ = m.khop(c); KQ = {}; low = {}; tiep = {}
    for s in 'lr':
        w = sum(np.where(np.isin(m.I[:, k], [m.i['foot_' + s], m.i['ball_' + s]]), m.W[:, k], 0) for k in range(4)); ids = np.where((w > .9) & (m.V[:, 2] < 1.2))[0]; Q = np.stack([m.skin(a, ids) for a in A]); z = Q[..., 2]; Q[..., 1] -= S[:, None]
        lo = z.min(1); low[s] = lo; d = np.linalg.norm(np.diff(Q[..., :2], axis=0), axis=2); muc = np.clip(np.percentile(lo, 10), -3, 3) + .8          # san that cua clip nay, de chan lun hay ho van duoc xet truot
        cm = (z[:-1] < np.minimum(lo[:-1] + .6, muc)[:, None]) & (z[1:] < np.minimum(lo[1:] + .6, muc)[:, None]); ok = cm.sum(1) >= 3; dinh = np.array([np.median(x) for x in d]).max(); quet = np.array([ok[f] and np.median(d[f][cm[f]]) > max(6, .5 * dinh) for f in range(c.n - 1)]); ok &= ~quet; tiep[s] = ok; KQ['quet_' + s] = quet
        sl = np.array([np.median(d[f][cm[f]]) if ok[f] else 0 for f in range(c.n - 1)]); dy = np.array([np.median((Q[f + 1, cm[f], 1] - Q[f, cm[f], 1])) if ok[f] else np.nan for f in range(c.n - 1)]); vec = np.array([np.median(Q[f + 1, cm[f], :2] - Q[f, cm[f], :2], axis=0) if ok[f] else [0, 0] for f in range(c.n - 1)]); KQ[s] = dict(sl=sl, dy=dy, vec=vec, Q=Q)
    t = {'l': 'trái', 'r': 'phải'}
    for s in 'lr':
        ok, sl = tiep[s], KQ[s]['sl']
        if not ok.any(): o.ghi('Chân', f'Trượt chân {t[s]}', '-', '', 'CHUA_DO', None, 'không có pha chạm đất'); continue
        vg = bool(info.get('lap')); a = np.r_[ok[-1] if vg else True, ok[:-1]]; b = np.r_[ok[1:], ok[0] if vg else True]; loi_ = ok & a & b; mep = ok & ~loi_; loi_ = loi_ if loi_.any() else ok; f = int(np.where(loi_, sl, -1).argmax())
        if (mep & ~loi_).any(): k = int(np.where(mep, sl, -1).argmax()); o.ghi('Chân', f'Trượt lúc đặt/nhấc chân {t[s]} (khung sát mép pha chạm)', f'{sl[k]:.2f} cm/khung', '<= 3; gót và mũi chân lăn nên khung mép luôn có chút', 'DAT' if sl[k] <= 3 else 'CANH_BAO', k)
        if KQ['quet_' + s].any(): k = int(KQ['quet_' + s].argmax()); o.ghi('Chân', f'Chân lăng {t[s]} quét sát sàn', f"{int(KQ['quet_' + s].sum())} khung", '0 khung (đang vung nhanh mà đế cách sàn dưới 0,8 cm)', 'CANH_BAO', k)
        if not o.so_ng('Chân', f'Trượt chân {t[s]}, cm/khung', sl[f], 'truot', '', f, f'tốc độ {chuoi}; {ghi_v}'.strip('; ')): o.anh.append((sl[f] / NG['truot'][1], f, f'Trượt chân {t[s]} {sl[f]:.2f} cm/khung', 'foot_' + s))
        pha = np.split(np.arange(c.n - 1), np.where(~ok)[0]); tr = [(np.linalg.norm(KQ[s]['vec'][q[ok[q]]].sum(0)), int(q[-1])) for q in pha if ok[q].sum() > 1]
        if tr: x = max(tr); o.so_ng('Chân', f'Trôi cộng dồn một pha chạm, chân {t[s]}', x[0], 'troi_pha', ' cm', x[1])
    if info.get('lap') and isinstance(info.get('toc_do_cm_s'), (int, float)) and info['toc_do_cm_s'] > 0:
        v0 = info['toc_do_cm_s']; a = np.concatenate([KQ[s]['dy'][tiep[s]] for s in 'lr']); r = (np.median(a) * fps + v0) if len(a) else np.nan
        o.so_ng('Chân', 'Tốc độ thật của chân trụ so với khai báo', abs(r / v0 - 1) * 100, 'toc_do_lech', ' %', None, f'đo được {r:.0f} cm/s, khai báo {v0:g}')
        o.so['toc_do_do'] = float(r)
    zl = np.minimum(low['l'], low['r']); f = int(zl.argmin()); sz = -zl[f]
    if not o.so_ng('Chân', 'Đế giày lún sàn', max(sz, 0), 'lun_san', ' cm', f): o.anh.append((sz, f, f'Đế giày lún {sz:.1f} cm', 'foot_l' if low['l'][f] < low['r'][f] else 'foot_r'))
    bay = zl > 1.5; dem = src['bay'] if src else None
    if o.ten in CHO_BAY: o.ghi('Chân', 'Pha cả hai chân rời đất', f'{int(bay.sum())}/{c.n} khung, cao nhất {zl.max():.1f} cm', 'clip này được phép bay', 'THAM_KHAO', int(zl.argmax())); lo_lung_ngoai(o, zl, info)
    else:
        f = int(zl.argmax())
        if not o.so_ng('Chân', 'Lơ lửng: chân thấp nhất cách sàn', max(zl[f], 0), 'ho_san', ' cm', f): o.anh.append((zl[f] / 2, f, f'Cả hai chân cách sàn {zl[f]:.1f} cm', 'foot_l'))
    tr = []
    for s in 'lr':
        Q = KQ[s]['Q'].mean(1); d = np.linalg.norm(np.diff(Q, axis=0), axis=1); h = (d < .6) & (low[s][:-1] > 1.5) & (low[s][:-1] < 12); k = 0
        for f in range(len(h)):
            k = k + 1 if h[f] else 0
            if k >= 4: tr.append((k, f, s))
    x = max(tr) if tr else (0, None, ''); o.ghi('Chân', 'Chân treo bất động trên không', f'{x[0]} khung', '< 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm)', 'DAT' if x[0] < 4 else 'CANH_BAO', x[1], t.get(x[2], ''))
    V = [m.skin(a)[m.la_than][:, 2].min() for a in A[::max(1, c.n // 40)]]; k = int(np.argmin(V)) * max(1, c.n // 40); o.so_ng('Chân', 'Toàn thân dưới sàn (trừ vải)', max(-min(V), 0), 'lun_san', ' cm', k); o.so['cham_l'], o.so['cham_r'] = tiep['l'].astype(int).tolist(), tiep['r'].astype(int).tolist()


def khop(o, c, S):
    g = L.khop_goi_khuyu(c); q = L.khop_goi_khuyu(S) if S is not None else None; t = {'l': 'trái', 'r': 'phải'}
    for nm in g:
        gap, lech = g[nm]; ten = f"{'Gối' if nm[:3] == 'goi' else 'Khuỷu'} {t[nm[-1]]}"; f = int(gap.argmin()); b = ('calf_' if nm[:3] == 'goi' else 'lowerarm_') + nm[-1]; o.so[nm] = [float(gap.min()), float(gap.max()), float(np.abs(lech).max())]
        if not o.so_ng('Khớp', f'{ten} gập ngược', max(-gap[f], 0), 'gap_nguoc', ' độ', f, f'gập từ {gap.min():.0f} đến {gap.max():.0f} độ' + (f'; nguồn {q[nm][0].min():.0f} đến {q[nm][0].max():.0f}' if q else '')): o.anh.append((-gap[f] / 5, f, f'{ten} gập ngược {-gap[f]:.0f} độ', b))
        if nm[:3] == 'goi':
            f = int(np.abs(lech).argmax())
            if not o.so_ng('Khớp', f'{ten} lệch ngang khỏi mặt bản lề', abs(lech[f]), 'lech_goi', ' độ', f): o.anh.append((abs(lech[f]) / 35, f, f'{ten} lệch ngang {lech[f]:.0f} độ', b))
        d = np.abs(np.diff(gap)); kh = (gap[:-1] < 3) & (d < .3); dai = mx = fe = 0
        for f, x in enumerate(kh):
            dai = dai + 1 if x else 0
            if dai > mx: mx, fe = dai, f
        o.ghi('Khớp', f'{ten} khóa cứng', f'{mx} khung', '<= 5 khung liền dưới 3 độ và bất động' if o.ten != 'AS_Idle' else 'clip đứng yên: chỉ ghi', 'THAM_KHAO' if o.ten == 'AS_Idle' else 'DAT' if mx <= 5 else 'CANH_BAO', fe if mx else None)


KEY = ['pelvis', 'chest', 'head', 'hand_l', 'hand_r', 'foot_l', 'foot_r', 'lowerarm_l', 'lowerarm_r', 'calf_l', 'calf_r']


# muc nhay lon nhat (cm) do tren 6 clip nguon lay mau 30 fps: nhom di/chay/dung, va nhom chem/nhay
DI = dict(pelvis=.65, chest=.65, head=.65, hand=.8, lowerarm=.75, foot=1.7, calf=1.5, mui_kiem=2.)
DONG = dict(pelvis=1.45, chest=1.4, head=1.5, hand=5.3, lowerarm=4.2, foot=4.9, calf=4.4, mui_kiem=13.)


def r4(x, vong):
    """sai phan bac 4 / 6: mot khung nhay h cm giua chuyen dong muot cho dung h"""
    N = len(x)
    if N < 6: return np.zeros(x.shape[:-1])
    y = np.concatenate([x[-3:-1], x, x[1:3]]) if vong else x; e = np.linalg.norm(y[:-4] - 4 * y[1:-3] + 6 * y[2:-2] - 4 * y[3:-1] + y[4:], axis=-1) / 6
    return e if vong else np.concatenate([np.zeros((2,) + e.shape[1:]), e, np.zeros((2,) + e.shape[1:])])


def giat(o, c, S, vong, mui):
    X = np.concatenate([np.stack([c.p(n) for n in KEY], 1), mui[:, None]], 1); ten = KEY + ['mui_kiem']; E = r4(X, vong); v_mui = np.linalg.norm(np.gradient(mui, axis=0), axis=1); nhanh = v_mui > .35 * max(v_mui.max(), 1) if v_mui.max() > 20 else np.zeros(c.n, bool); nhanh = np.convolve(nhanh, np.ones(5), 'same') > 0
    ES = None
    if S is not None:                                                    # gan mot kiem ao cung do dai, goc co dinh, vao tay phai clip nguon: muc nhay ma chinh nguon se cho o mui kiem
        XS = np.stack([S.p(n) for n in KEY], 1); a = c.r('Sword_R')[:, :, 2]; w = (.05 + nhanh)[:, None]; k = L.nrm((np.einsum('fji,fj->fi', S.r('hand_r'), a) * w).sum(0)); XS = np.concatenate([XS, (S.p('hand_r') + S.r('hand_r') @ k * np.median(np.linalg.norm(mui - c.p('hand_r'), axis=1)))[:, None]], 1); ES = r4(XS, False); o.so['kiem_ao_nguon'] = dict(nhay_max=float(ES[:, -1].max()), khung=int(ES[:, -1].argmax()), nhay_clip=float(E[:, -1].max()), lech_goc_trung_vi=float(np.median(L.goc_v(S.r('hand_r') @ k, a)[nhanh])) if nhanh.any() else None)
    nen = DONG if 'Slash' in o.ten or 'Jump' in o.ten else DI; q = np.zeros_like(E)
    for i, n in enumerate(ten):
        g = nen[n.split('_')[0] if n != 'mui_kiem' else n]; g = np.array([max(.5 * g, ES[max(0, f - 3):f + 4, i].max()) for f in range(c.n)]) if ES is not None else np.full(c.n, g); q[:, i] = E[:, i] / g
    for tn, mk in (('ngoài đoạn vung', ~nhanh), ('trong đoạn vung', nhanh)):
        if not mk.any(): continue
        o.so.setdefault('chuoi_giat', {}); z = np.where(mk[:, None], q, 0); f, i = np.unravel_index(z.argmax(), z.shape); so_ = int((z > NG['giat_nen'][0]).sum())
        if not o.so_ng('Giật', f'Khung nhảy, {tn}', z[f, i], 'giat_nen', ' lần mức tự nhiên', int(f), f"{ten[i]} nhảy {E[f, i]:.2f} cm; {so_} chỗ vượt" + ('; so với clip nguồn' if ES is not None else '; so với dải của 6 clip nguồn')): o.anh.append((z[f, i] / 1.8, int(f), f"Giật {ten[i].replace('mui_kiem', 'mũi kiếm')} "f'{E[f, i]:.1f} cm, {z[f, i]:.1f} lần tự nhiên', ten[i] if ten[i] != 'mui_kiem' else 'Sword_R'))
    for n in {x[3] for x in o.anh if x[2].startswith('Giật')}: i = ten.index('mui_kiem' if n == 'Sword_R' else n); o.so['chuoi_giat'][n] = q[:, i].tolist()
    dt = 1 / c.fps; o.so['giat'] = {}
    for b, n in enumerate(ten):
        x = X[:, b] / 100; x = np.concatenate([x, x[1:4]]) if vong else x; a = np.linalg.norm(np.diff(x, 2, axis=0), axis=1) / dt ** 2; j = np.linalg.norm(np.diff(x, 3, axis=0), axis=1) / dt ** 3; r = dict(gia_toc=float(a.max()), jerk=float(j.max()), jerk_rms=float(np.sqrt((j ** 2).mean())), khung=int(j.argmax()) % c.n)
        if S is not None and b < len(KEY): y = XS[:, b] / 100; js = np.linalg.norm(np.diff(y, 3, axis=0), axis=1) / dt ** 3; r['jerk_rms_nguon'] = float(np.sqrt((js ** 2).mean()))
        o.so['giat'][n] = r
    # nhay goc cuc bo: gia toc goc giua hai khung
    Rl, _ = c.cuc_bo(); D = np.einsum('fbji,fbjk->fbik', Rl[:-1], Rl[1:]); w = np.stack([D[..., 2, 1] - D[..., 1, 2], D[..., 0, 2] - D[..., 2, 0], D[..., 1, 0] - D[..., 0, 1]], -1) / 2 * 57.29578; w2 = np.linalg.norm(np.diff(w, axis=0), axis=2); w1 = L.goc_R(Rl[:-1], Rl[1:])
    ch = [i for i, n in enumerate(c.ten) if not L.la_phu(n) and not L.la_ngon(n) and n != 'Sword_R']; k = np.unravel_index(w1[:, ch].argmax(), (c.n - 1, len(ch))); o.ghi('Giật', 'Tốc độ quay khớp lớn nhất (thân, tay, chân)', f'{w1[:, ch].max():.0f} độ/khung', '<= 45 (1350 độ/s)', 'DAT' if w1[:, ch].max() <= 45 else 'CANH_BAO', int(k[0]), c.ten[ch[k[1]]])
    ng = [i for i, n in enumerate(c.ten) if L.la_ngon(n)]; k = np.unravel_index(w1[:, ng].argmax(), (c.n - 1, len(ng))); o.ghi('Giật', 'Tốc độ quay ngón tay lớn nhất', f'{w1[:, ng].max():.0f} độ/khung', '<= 45', 'DAT' if w1[:, ng].max() <= 45 else 'CANH_BAO', int(k[0]), c.ten[ng[k[1]]])


def kiem(o, c, kq, info, K, dung_v3):
    v, _, _ = L.ham_toc_do(info, c.fps); S = L.quang_duong(v, c.n, c.fps); zm = K['V'][:, 2].max(); R, P = c.r('Sword_R'), c.p('Sword_R'); Pw = P - np.c_[0 * S, S, 0 * S]; mui = Pw + R[:, :, 2] * zm; vm = np.linalg.norm(np.diff(mui, axis=0), axis=1) * c.fps / 100
    # do bang 3 diem de khung dinh dung giua khung: toc do tai khung f = trung binh hai ben
    vf = np.r_[vm[0], (vm[1:] + vm[:-1]) / 2, vm[-1]]; f = int(vf.argmax()); o.so['mui_max_m_s'], o.so['mui_khung'] = float(vf[f]), f; chem = 'Slash' in o.ten
    kb = info.get('notify_luoi_nhanh_nhat_khung')
    if chem:
        if kb is None: o.ghi('Kiếm', 'Khung mũi kiếm nhanh nhất', f'khung {f}, {vf[f]:.1f} m/s', 'không khai báo', 'THAM_KHAO', f)
        else: o.so_ng('Kiếm', 'Khung mũi nhanh nhất so với notify', abs(f - kb), 'notify', ' khung', f, f'đo được khung {f} ({vf[f]:.1f} m/s), khai báo {kb}')
        cs = info.get('cua_so_chem_khung'); W = np.arange(cs[0], min(cs[1], c.n - 2) + 1) if cs else np.where(vf > .5 * vf[f])[0]; q = Pw + R[:, :, 2] * 95; dv = np.gradient(q, axis=0); vuong = dv - R[:, :, 2] * (dv * R[:, :, 2]).sum(1, keepdims=True); g = L.goc_v(vuong, R[:, :, 0]); g = np.minimum(g, 180 - g); o.so['goc_canh'] = g[W].tolist()
        if not o.so_ng('Kiếm', 'Cạnh chém đi trước, tại khung nhanh nhất', g[f], 'canh_dinh', ' độ', f, 'góc giữa hướng bay của lưỡi và cạnh +-X'): o.anh.append((g[f] / 45, f, f'Lưỡi lệch cạnh {g[f]:.0f} độ', 'Sword_R'))
        o.so_ng('Kiếm', 'Cạnh chém đi trước, trung vị cửa sổ vung', float(np.median(g[W])), 'canh_tb', ' độ', int(W[g[W].argmax()]), f'khung {W[0]} đến {W[-1]}, xấu nhất {g[W].max():.0f} độ')
    if kq is None: o.ghi('Kiếm', 'Va chạm với lưới thật', '-', '', 'CHUA_DO', None, 'chưa chạy a10_qa_kiem'); return
    a = {k: np.array(kq[k], float) for k in ('t', 'cat', 'sau', 'ho', 'lun', 'lun95', 'phu', 'xa', 'san', 'zmin')}; t = a['t']; ten = {'than': 'Kiếm cắt thân và giáp', 'dau': 'Kiếm cắt đầu, cổ', 'tay_phai': 'Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải', 'co_tay_phai': 'Kiếm cắt cẳng tay phải', 'vay': 'Kiếm cắt váy', 'khan': 'Kiếm cắt khăn', 'toc': 'Kiếm cắt tóc'}
    for i, n in enumerate(kq['nhom']):
        d = a['cat'][:, i]; ho = a['ho'][:, i]; k = int(d.argmax()); uoc = dung_v3 and n in ('vay', 'khan')
        if d.max() > 0:
            z = kq['zcat'][k][i]; sg = a['sau'][:, i].max(); nh = uoc
            if n == 'tay_phai' and max(x[i][1] for x in kq['zcat'] if x[i][1] is not None) < 8: sg = a['lun'][d > 0].max(); nh = sg <= NG['lun_tay'][0]                    # vung can va duoi kiem: dung do lun do bang tia, chinh xac hon
            o.ghi('Kiếm', ten[n], f'{int((d > 0).sum())}/{len(t)} mẫu, {int(d.max())} cặp mặt', '0', 'CANH_BAO' if nh else 'LOI', round(t[k], 2), f"tại {kq['xuong'][k][i]}, đoạn kiếm z {z[0]:.0f} đến {z[1]:.0f} cm, sâu ước lượng {sg:.1f} cm" + ('; váy của lưới v3 tạm, chỉ ước lượng' if uoc else ''))
            o.anh.append((min(3, 1 + d.max() / 50) if not nh else .4, t[k], f"{ten[n]} tại {kq['xuong'][k][i]}", kq['diem'][k][i]))
        else: k = int(ho.argmin()); o.ghi('Kiếm', ten[n], '0', '0', 'DAT', round(t[k], 2) if ho[k] < 6 else None, f'hở nhỏ nhất {ho[k]:.1f} cm' if ho[k] < 6 else 'luôn cách trên 6 cm')
    k = int(a['san'].argmin()); o.so_ng('Kiếm', 'Kiếm dưới sàn', max(-a['san'][k], 0), 'san_kiem', ' cm', round(t[k], 2), f"thấp nhất {a['san'][k]:.1f} cm")
    # nam can
    nam = a['phu'] >= NG['phu_tay'][1]; vt = np.interp(t, np.arange(c.n), vf); can = vt > 1.; o.so['nam_can'] = [int(nam.sum()), len(t)]; k = int(np.where(can, a['phu'], 999).argmin()) if can.any() else 0
    if can.any():
        if not o.so_ng('Kiếm', 'Tay ôm cán khi kiếm đang đi (góc ôm)', a['phu'][k], 'phu_tay', ' độ', round(t[k], 2), 'xét khi mũi trên 1 m/s', nguoc=True): o.anh.append((1.2, t[k], f"Tay ôm cán {a['phu'][k]:.0f} do", 'hand_r'))
    ro = ~nam; k = int(np.where(ro, a['xa'], -9).argmax()) if ro.any() else None
    if ro.any(): o.ghi('Kiếm', 'Tay không nắm quanh cán', f'{int(ro.sum())}/{len(t)} mẫu, tay cách kiếm tối đa {a["xa"][k]:.1f} cm', '<= 1 cm (tay đặt trên đuôi kiếm khi chống)', 'DAT' if a['xa'][k] <= 1 else 'LOI' if a['xa'][k] > 3 else 'CANH_BAO', round(t[k], 2))
    k = int(a['lun'].argmax()); o.so_ng('Kiếm', 'Tay lún vào kiếm', a['lun'][k], 'lun_tay', ' cm', round(t[k], 2), f"95% đỉnh lún dưới {a['lun95'][k]:.2f} cm")
    # kiem xoay hoac truot trong tay luc dang vung
    Rh, Ph = c.r('hand_r'), c.p('hand_r'); Rr = np.einsum('fji,fjk->fik', Rh, R); Pr = np.einsum('fji,fj->fi', Rh, P - Ph); d = L.goc_R(Rr[:-1], Rr[1:]); e = np.linalg.norm(np.diff(Pr, axis=0), axis=1); mk = vm > .5 * vm.max() if chem else np.ones(len(d), bool); x = np.where(mk, np.maximum(d, e * 5), 0); k = int(x.argmax())
    if chem or 'To' not in o.ten: o.so_ng('Kiếm', 'Kiếm xoay/trượt trong bàn tay' + (' lúc vung' if chem else ''), x[k], 'xoay_kiem', ' (độ, hoặc 5 x cm)/khung', k, f'{d[k]:.1f} độ, {e[k]:.2f} cm')
    if (~mk).any(): k = int(np.where(~mk, d, 0).argmax()); o.ghi('Kiếm', 'Đổi chỗ nắm ngoài đoạn vung', f'{d[k]:.0f} độ/khung, {e[~mk].max():.1f} cm/khung', '<= 20 độ và 4 cm mỗi khung', 'DAT' if d[k] <= 20 and e[~mk].max() <= 4 else 'CANH_BAO', k)


def can_thoi(c, S, lap_, kieu=None):
    """tim khung nguon = a + r*f sao cho huong chi khop nhat. -> (a, r, sai trung binh). r tinh theo khung nguon moi khung clip"""
    H = L.huong(c); HS = L.huong(S); T = np.stack([S.r(n) @ S.Rn[S.i[n]].T for n in ('pelvis', 'chest')], 1); Tc = np.stack([c.r(n) @ c.Rn[c.i[n]].T for n in ('pelvis', 'chest')], 1); f = np.arange(c.n); N = S.n - 1; goc = S.fps / c.fps
    def sai(a, r):
        t = a + r * f; t = t % N if lap_ else np.clip(t, 0, N); k = np.rint(t).astype(int); e = L.goc_v(H, HS[k]); return np.minimum(e, 60).mean() + .3 * np.minimum(L.goc_R(Tc, T[k]), 60).mean()
    rs = [N * m / (c.n - 1) for m in (1, 2, .5)] if lap_ else [goc * x for x in np.arange(.5, 2.55, .05)]; best = (1e9, 0, 0)
    for r in rs:
        for a in (np.arange(0, N, 1) if lap_ else np.arange(-.25 * N, N - .3 * r * c.n, 2)): e = sai(a, r); best = min(best, (e, float(a), float(r)))
    e, a, r = best
    for _ in range(3):
        for da in (-1, -.5, .5, 1):
            for dr in ((0,) if lap_ else (-.02, 0, .02)): best = min(best, (sai(a + da, r + dr), a + da, r + dr))
        e, a, r = best
    return a, r, e


def lo_lung_ngoai(o, zl, info):
    """clip duoc phep bay, nhung chi trong doan khai roi dat -> cham dat; ngoai doan do ca hai chan khong duoc cach san"""
    if info.get('khung_roi_dat') is None or info.get('khung_cham_dat') is None: return
    k = np.arange(len(zl)); z = np.where((k < info['khung_roi_dat'] - .5) | (k > info['khung_cham_dat'] + .5), zl, 0); f = int(z.argmax()); b = np.where(z > 1)[0]
    if not o.so_ng('Chân', 'Lơ lửng ngoài đoạn bay: chân thấp nhất cách sàn', max(z[f], 0), 'ho_san', ' cm', f, f"{len(b)} khung trên 1 cm: {', '.join(map(str, b))}" if len(b) else ''): o.anh.append((z[f] / 2, f, f'Cả hai chân cách sàn {z[f]:.1f} cm ngoài đoạn bay', 'foot_l'))


def can_tung_khung(c, S, a, r, khai=True):
    """clip khong lap co the da keo gian thoi gian khong deu: tim khung nguon cho tung khung bang quy hoach dong don dieu. Chi dung hong, nguc, dau, dui, cang chan; KHONG dung tay de khong tu lam dep so cua tay. khai=False: anim_info khong noi doan nguon, tim tren ca clip nguon, hai dau tha tu do"""
    g = np.arange(max(0, a - 6), min(S.n - 1, a + r * (c.n - 1) + 6) + 1e-6, .25) if khai else np.arange(0, S.n - 1 + 1e-6, .25); pd = .3 if khai else .02; X = L.lay_mau(S, g, False); hc, hx = L.huong(c)[:, 4:8], L.huong(X)[:, 4:8]; B = ('pelvis', 'chest', 'head')
    E = np.stack([L.goc_R(L.quay_so_nghi(c, b)[:, None], L.quay_so_nghi(X, b)[None]) for b in B] + [L.goc_v(hc[:, None, j], hx[None, :, j]) for j in range(4)], -1); E = np.minimum(E, 25).mean(-1); N, G = E.shape; buoc = np.arange(1, int(3 * r / .25) + 1); phat = .35 * np.abs(buoc * .25 / r - 1); D_ = np.full((N, G), 1e9); tu = np.zeros((N, G), int); D_[0] = E[0] + pd * np.abs(g - a)
    for f in range(1, N):
        V = np.full((len(buoc), G), 1e9)
        for k, b in enumerate(buoc): V[k, b:] = D_[f - 1, :-b] + phat[k]
        k = V.argmin(0); D_[f] = V[k, np.arange(G)] + E[f]; tu[f] = np.arange(G) - buoc[k]
    i = int((D_[-1] + pd * np.abs(g - (a + r * (N - 1)))).argmin()); o = [i]
    for f in range(N - 1, 0, -1): i = tu[f, i]; o.append(i)
    j = np.array(o[::-1]); t = g[j]; m = np.convolve(np.pad(t, 1, 'edge'), [.25, .5, .25], 'valid'); m[[0, -1]] = t[[0, -1]]; return m, E[np.arange(N), j]


def giong(o, c, S, a, r, lap_, tinh, ten_nguon, tg=None):
    nh = lambda ok, xau: ('DAT' if ok else 'LOI' if xau else 'CANH_BAO') if tinh else 'THAM_KHAO'; gc = '' if tinh else 'nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng'
    def g(phep, v, ng, dv, kh=None, t='', dat=True): A, B = NG[ng]; o.ghi('Giống nguồn', phep, f'{v:.1f}{dv}' if ng != 'ti_le' else f'{v:.2f}{dv}', f'<= {A:g}, lỗi khi > {B:g}', nh(v <= A, v > B), kh, '; '.join(x for x in (t, gc) if x)); return v <= A
    t = a + r * np.arange(c.n) if tg is None else np.asarray(tg); tr = np.ones(c.n, bool) if lap_ else (t >= -.5) & (t <= S.n - .5); X = L.lay_mau(S, t, lap_); e = L.goc_v(L.huong(c), L.huong(X)); o.so['nguon'] = dict(khung_nguon=np.round(t, 2).tolist(), ten=ten_nguon, khung_dau=a, buoc=r, toc_do_phat=r * c.fps / S.fps, sai_tb=float(e[tr].mean())); ten = [f'{x[0]}' for x in L.CHI]
    for phep, js, ng in (('Hướng đoạn chân (trung vị, đoạn tệ nhất)', (4, 5, 6, 7), 'chi_chan'), ('Hướng đoạn tay trái', (0, 1), 'chi_tay'), ('Hướng đoạn tay phải (tay kiếm)', (2, 3), 'chi_tay')):
        md = [np.median(e[tr, j]) for j in js]; j = js[int(np.argmax(md))]; f = int(np.where(tr, e[:, j], -1).argmax())
        if not g(phep, max(md), ng, ' độ', f, f'{ten[j]}; xấu nhất {e[f, j]:.0f} độ') and tinh: o.anh.append((max(md) / NG[ng][1], f, f'Khác nguồn: {ten[j]} {e[f, j]:.0f} độ', ten[j]))
    q = {n: L.goc_R(L.quay_so_nghi(c, n), L.quay_so_nghi(X, n)) for n in L.THAN}; n = max(('pelvis', 'chest', 'head'), key=lambda n: np.median(q[n][tr])); f = int(np.where(tr, q[n], -1).argmax()); g('Quay hông, ngực, đầu so với nguồn (trung vị)', float(np.median(q[n][tr])), 'than_quay', ' độ', f, n + ', ' + ', '.join(f'{k} {np.median(q[k][tr]):.0f}' for k in L.THAN))
    # bien do: hong len xuong, xoay, nghieng; ngực xoay; chan vuon. Chuan hoa theo chieu cao hong
    hc, hs = c.Pn[c.i['pelvis'], 2], S.Pn[S.i['pelvis'], 2]; yaw = lambda M: np.degrees(np.unwrap(np.arctan2(M[:, 1, 0], M[:, 0, 0]))); ngh = lambda M: np.degrees(np.arcsin(np.clip(M[:, 2, 0], -1, 1))); bd = lambda x: float(np.ptp(x[tr])); R = {}
    dai = X.p('pelvis')[:, 1]; yS = np.polyval(np.polyfit(np.arange(c.n), dai, 1), np.arange(c.n)) if lap_ else 0
    R['hông nhấp nhô'] = c.p('pelvis')[:, 2] / hc * 100, X.p('pelvis')[:, 2] / hs * 100, 1.; R['hông xoay'] = yaw(L.quay_so_nghi(c, 'pelvis')), yaw(L.quay_so_nghi(X, 'pelvis')), 4.; R['hông nghiêng'] = ngh(L.quay_so_nghi(c, 'pelvis')), ngh(L.quay_so_nghi(X, 'pelvis')), 3.; R['ngực xoay'] = yaw(L.quay_so_nghi(c, 'chest')), yaw(L.quay_so_nghi(X, 'chest')), 4.
    for s, t_ in (('l', 'trái'), ('r', 'phải')): R['chân ' + t_ + ' vươn'] = (c.p('foot_' + s) - c.p('pelvis'))[:, 1] / hc * 100, (X.p('foot_' + s) - X.p('pelvis'))[:, 1] / hs * 100, 5.; R['tay ' + t_ + ' vung'] = (c.p('hand_' + s) - c.p('chest'))[:, 1] / hc * 100, (X.p('hand_' + s) - X.p('chest'))[:, 1] / hs * 100, 5.
    o.so['bien_do'] = {}; xau = []
    for k, (x, y, san) in R.items():
        A, B = bd(x), bd(y); q_ = max(A, B) / max(min(A, B), 1e-3) if max(A, B) > san else 1.; lt = np.corrcoef(x[tr], y[tr])[0, 1] if A > 1e-3 and B > 1e-3 else np.nan; o.so['bien_do'][k] = [A, B, float(lt)]; xau.append((q_, k, A, B, lt))
    z = [x for x in xau if 'tay phải' not in x[1]]; w = max(z); g('Biên độ nhịp thân và chân, tỉ lệ tệ nhất', w[0], 'ti_le', ' lần', None, f'{w[1]}: clip {w[2]:.1f}, nguồn {w[3]:.1f}; ' + ', '.join(f'{k} {A:.1f}/{B:.1f}' for _, k, A, B, _ in xau))
    if lap_:
        ph = []
        if bd(R['chân trái vươn'][0]) < 5: o.ghi('Giống nguồn', 'Lệch pha bước và nhịp hông', '-', '', 'THAM_KHAO', None, f"không áp dụng: clip không có bước chân (chân vươn {bd(R['chân trái vươn'][0]):.1f} %, hông nhấp nhô {bd(R['hông nhấp nhô'][0]):.2f} % chiều cao hông)"); return
        for k in ('hông nhấp nhô', 'chân trái vươn', 'chân phải vươn', 'hông xoay'):
            x, y, _ = R[k]; x, y = x[:-1] - x[:-1].mean(), y[:-1] - y[:-1].mean(); cc = [float((x * np.roll(y, s)).sum()) for s in range(len(x))]; s = min((s_ - len(x) if s_ > len(x) / 2 else s_ for s_ in range(len(x)) if cc[s_] >= max(cc) - .03 * abs(max(cc))), key=abs); h_ = len(x) / 2; s = int(round(s - h_ * round(s / h_))) if k == 'hông nhấp nhô' else s; ph.append((abs(s), k, s))
        w = max(ph[1:3] + ph[:1]); g('Lệch pha bước và nhịp hông', w[0], 'pha', ' khung', None, ', '.join(f'{k} {s:+d}' for _, k, s in ph))


def do_mot(ten, c, tat, m, info, fps_can, nguon, kq, K, tep, tinh_giong=True):
    """m = {'chinh': luoi SK, 'goc': luoi 74 xuong, 'dung': luoi dung cho clip nay}"""
    assert getattr(c, 'nghi_that', False), 'phai goi c.lay_nghi(SK) truoc khi do'
    o = Do(ten); lap_ = bool(info.get('lap', ten in ('AS_Idle', 'AS_Walk', 'AS_Run'))); info = dict(info, lap=lap_); S = Xs = None
    cau_truc(o, c, m, info, fps_can, tep)
    if not np.isfinite(c.M4).all(): o.ghi('Khac', 'Các phép còn lại', '-', '', 'CHUA_DO', None, 'clip có NaN'); return o
    if nguon is not None:
        nl = lap_ and nguon[1] in L.NGUON_LAP; tg = None; a, r, _ = can_thoi(c, nguon[0], nl); dn = info.get('doan_nguon_khung_60fps'); a, r = (float(dn[0]), (dn[1] - dn[0]) / (c.n - 1)) if dn else (a, r); S = nguon[0]; tg = a + r * np.arange(c.n)
        if not nl:                                                             # giua clip than phai bam nguon duoi 8 do thi phep can moi dang tin; khong thi lui ve anh xa deu
            g_, e_ = can_tung_khung(c, S, a, r, bool(dn)); e_ = float(np.median(e_[int(.2 * c.n):int(.6 * c.n) + 1])); ok_ = e_ <= 8; tg = g_ if ok_ else tg
            o.ghi('Giống nguồn', 'Căn thời gian với nguồn', 'tự căn từng khung' if ok_ else 'ánh xạ đều', 'chỉ ghi', 'THAM_KHAO', None, f'thân lệch nguồn {e_:.1f} độ ở giữa clip' + ('' if ok_ else '; thân không bám nguồn nên không căn từng khung được, số lệch nguồn chỉ là ước lượng'))
        Xs = L.lay_mau(S, tg, nl) if tinh_giong else None
    if lap_: lap(o, c)
    noi(o, c, tat, info); chan(o, c, m['dung'], info, None); khop(o, c, Xs); zm = K['V'][:, 2].max(); giat(o, c, Xs, lap_, c.p('Sword_R') + c.r('Sword_R')[:, :, 2] * zm); kiem(o, c, kq, info, K, m['dung'] is not m['chinh'])
    if S is not None: giong(o, c, S, a, r, nl, tinh_giong, nguon[1], tg)
    else: o.ghi('Giống nguồn', 'So với clip nguồn', '-', '', 'CHUA_DO' if ten != 'AS_Idle' else 'THAM_KHAO', None, 'không có clip nguồn tương ứng' if ten != 'AS_Idle' else 'AS_Idle giữ nguyên, không có nguồn mới')
    if not o.anh: k = o.so.get('mui_khung', 0) if 'Slash' in ten else c.n // 2; o.anh.append((0, k, 'Không có lỗi; khung tiêu biểu', None))
    o.anh.sort(key=lambda x: -x[0]); return o
