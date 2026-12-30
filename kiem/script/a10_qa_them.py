"""a10_qa_them.py -- phep do them cho dot v3: truot o toc do game (play rate), tron di/chay, xoan tay, chuoi noi co tron. Chi numpy."""
import numpy as np
import a10_qa_lib as L, a10_qa_do as D
D.NG.update(xoan=(75., 100.), noi_giat=(1.3, 1.8))
smooth = lambda x: (lambda t: t * t * (3 - 2 * t))(np.clip(x, 0, 1))


def cb(c, t, vong):
    x = L.lay_mau(c, t, vong); R, P = x.cuc_bo(); return L.R2q(R), P
def ghep(c, q, P): r = object.__new__(L.Clip); r.__dict__.update(c.__dict__); r.__dict__.pop('_q', None); r.R, r.P = L.fk(c.cha, L.q2R(q), P); r.n = len(P); return r
def tron(A, B, w): w = np.asarray(w, float)[:, None, None]; return L.slerp(A[0], B[0], w), A[1] * (1 - w) + B[1] * w


def truot(c, m, S, fps):
    """c: tu the theo khung hinh; S: quang duong nhan vat (cm) theo khung. -> truot loi, truot mep, troi (cm), khung, chan, lun, (quet cm/khung, tong cm, khung, chan)
    truot = de con ti san (duoi muc tru + 0,35 cm), bo 1/30 s o hai mep pha cham. quet = de da nhac 0,35-0,8 cm nhung mui giay con la la tren san (khong mang trong luong)"""
    A, _, _ = m.khop(c); r = []
    for s in 'lr':
        w = sum(np.where(np.isin(m.I[:, k], [m.i['foot_' + s], m.i['ball_' + s]]), m.W[:, k], 0) for k in range(4)); ids = np.where((w > .9) & (m.V[:, 2] < 1.2))[0]; Q = np.stack([m.skin(a, ids) for a in A]); z = Q[..., 2]; Q[..., 1] -= S[:, None]; lo = z.min(1); nen = np.clip(np.percentile(lo, 10), -3, 3); muc = nen + .8
        d = np.linalg.norm(np.diff(Q[..., :2], axis=0), axis=2); cm = (z[:-1] < np.minimum(lo[:-1] + .6, muc)[:, None]) & (z[1:] < np.minimum(lo[1:] + .6, muc)[:, None]); ok = cm.sum(1) >= 3; sl = np.array([np.median(d[f][cm[f]]) if ok[f] else 0 for f in range(len(d))]); ok &= sl <= max(6 * 30 / fps, .5 * np.median(d, 1).max()); ti = np.maximum(lo[:-1], lo[1:]) < nen + .35; la = ok & ~ti; ok = ok & ti; e = max(1, round(fps / 30))
        loi = np.array([ok[max(0, f - e):f + e + 1].all() for f in range(len(ok))]); v = np.array([np.median(Q[f + 1, cm[f], :2] - Q[f, cm[f], :2], axis=0) if ok[f] else [0, 0] for f in range(len(d))]); troi = max([np.linalg.norm(v[q[ok[q]]].sum(0)) for q in np.split(np.arange(len(d)), np.where(~ok)[0]) if ok[q].any()] or [0]); mep = ok & ~loi
        r.append((float(np.where(loi, sl, 0).max()), float(np.where(mep, sl, 0).max()), float(troi), int(np.where(loi, sl, 0).argmax()), {'l': 'trái', 'r': 'phải'}[s], float(-lo.min()), (float(np.where(la, sl, 0).max()), max(float(sl[q[la[q]]].sum()) for q in np.split(np.arange(len(d)), np.where(~la)[0])), int(np.where(la, sl, 0).argmax()), {'l': 'trái', 'r': 'phải'}[s])))
    return max(r)[0], max(x[1] for x in r), max(x[2] for x in r), max(r)[3], max(r)[4], max(x[5] for x in r), max(x[6] for x in r)


def toc_do_game(o, c, m, info):
    rate = info.get('play_rate_dung'); v0 = info.get('toc_do_game_cm_s')
    if not rate: return
    vong = bool(info.get('lap')); vf, _, _ = L.ham_toc_do(info, c.fps); dai = (c.n - 1) / c.fps / rate * (3 if vong else 1)
    if vong: o.so_ng('Tốc độ game', 'Tốc độ gốc x play rate so với tốc độ game', abs(info['toc_do_cm_s'] * rate / v0 - 1) * 100, 'toc_do_lech', ' %', None, f"{info['toc_do_cm_s']} x {rate} = {info['toc_do_cm_s'] * rate:.1f}, game {v0}")
    for fps in (30, 47, 60, 120):
        t = np.arange(0, dai + 1e-6, 1 / fps); x = L.lay_mau(c, t * rate * c.fps, vong); u = np.linspace(0, dai, 4001); v = np.full(4001, float(v0)) if vong else vf(u * rate) * rate; S = np.interp(t, u, np.r_[0, np.cumsum((v[1:] + v[:-1]) / 2 * (u[1] - u[0]))]); a, mep, troi, f, chan, lun, la = truot(x, m, S, fps); q = a * fps / 30
        o.so_ng('Tốc độ game', f'Trượt ở play rate {rate:g}, màn {fps} fps (quy về 30 fps)', q, 'truot', ' cm/khung', int(t[f] * rate * c.fps) % (c.n - 1 if vong else c.n), f"chân {chan}; {a * fps:.1f} cm/s; khung đặt/nhấc {mep * fps / 30:.2f}; trôi mỗi pha {troi:.2f} cm; đế lún {max(lun, 0):.2f} cm")
        if fps == 60: v_ = la[0] * 2; o.ghi('Tốc độ game', 'Mũi giày quệt sàn sau khi nhấc chân (hở 0,35 đến 0,8 cm)', f'{v_:.2f} cm/khung, tổng {la[1]:.1f} cm', '<= 1 cm/khung hoặc tổng <= 2 cm; không mang trọng lượng nên cao nhất là Cảnh báo', 'DAT' if v_ <= 1 or la[1] <= 2 else 'CANH_BAO', int(t[la[2]] * rate * c.fps) % (c.n - 1 if vong else c.n), f'chân {la[3]}')


def xoan(o, c):
    Rl, _ = c.cuc_bo(); Pn, Rn = c.Pn, c.Rn; o.so['xoan'] = {}
    for s, ts in (('l', 'trái'), ('r', 'phải')):
        def tw(b, ax_cha):                                               # xoan cua b so voi cha quanh truc (truc cho trong he the gioi luc nghi)
            i = c.i[b]; j = c.cha[i]; D_ = np.einsum('ji,fjk->fik', Rn[j].T @ Rn[i], Rl[:, i]); q = L.R2q(D_); a = np.degrees(2 * np.arctan2(q[:, 1:] @ (Rn[i].T @ ax_cha), q[:, 0])); return np.degrees(np.unwrap(np.radians((a + 180) % 360 - 180)))
        i, j, k = (c.i[x + s] for x in ('upperarm_', 'lowerarm_', 'hand_')); a1, a2 = L.nrm(Pn[j] - Pn[i]), L.nrm(Pn[k] - Pn[j]); b, h = tw('upperarm_' + s, a1), tw('lowerarm_' + s, a2) + tw('hand_' + s, a2); o.so['xoan'][s] = dict(bap=b.tolist(), cang=h.tolist())
        for nm, x, bone in (('Bắp tay', b, 'upperarm_' + s), ('Cẳng tay (khuỷu tới cổ tay)', h, 'hand_' + s)):
            f = int(np.abs(x).argmax()); tq = np.abs(np.diff(x)).max() if c.n > 1 else 0
            if not o.so_ng('Xoắn tay', f'{nm} {ts} xoắn so với tư thế nghỉ', abs(x[f]), 'xoan', ' độ', f, f'từ {x.min():.0f} đến {x.max():.0f} độ; nhanh nhất {tq:.0f} độ/khung'): o.anh.append((abs(x[f]) / 100, f, f'{nm} {ts} xoắn {x[f]:.0f} độ', bone))


def chuoi_noi(tat, info, K, m, KQ):
    """noi that: clip truoc dang phat, clip sau vao voi thoi gian tron da khai (cong hermite nhu montage). Do nhay r4 quanh moi noi, truoc va sau khi tron"""
    zm = K['V'][:, 2].max(); I = info['clip']; ra = []
    def them(ten, A, fa, va, B, vb, tb, nen):
        n = 14; ka = np.arange(-6, n); a = cb(tat[A], fa + ka if va else np.clip(fa + ka, 0, tat[A].n - 1), va); b = cb(tat[B], np.maximum(ka, 0) if not vb else ka, vb); out = {}
        for nh, w in (('không trộn', (ka > 0).astype(float)), ('có trộn', smooth(ka / 30 / max(tb, 1e-3)))):
            x = ghep(tat[A], *tron(a, b, w)); X = np.concatenate([np.stack([x.p(k) for k in D.KEY], 1), (x.p('Sword_R') + x.r('Sword_R')[:, :, 2] * zm)[:, None]], 1); E = D.r4(X, False)[3:12]; q = E / [nen[k.split('_')[0] if k != 'mui_kiem' else k] for k in D.KEY + ['mui_kiem']]; f, i = np.unravel_index(q.argmax(), q.shape); out[nh] = (float(q[f, i]), (D.KEY + ['mũi kiếm'])[i], float(E[f, i]), int(ka[3:12][f]))
        ra.append((ten, B if A in ('AS_Idle', 'AS_Walk', 'AS_IdlePlant') else A, out, tb))
    for A, fa, va, B, vb, nen in (('AS_Idle', 0, True, 'AS_Slash', False, D.DONG), ('AS_Slash', None, False, 'AS_Idle', True, D.DONG), ('AS_Idle', 0, True, 'AS_IdleToWalk', False, D.DI), ('AS_IdleToWalk', None, False, 'AS_Walk', 'w', D.DI), ('AS_Walk', 0, True, 'AS_WalkToIdle', False, D.DI), ('AS_WalkToIdle', None, False, 'AS_Idle', True, D.DI), ('AS_Walk', 0, True, 'AS_SlashMove', False, D.DONG), ('AS_SlashMove', None, False, 'AS_Walk', True, D.DONG), ('AS_Idle', 0, True, 'AS_SlashHeavy', False, D.DONG), ('AS_SlashHeavy', None, False, 'AS_Idle', True, D.DONG), ('AS_Idle', 0, True, 'AS_Jump', False, D.DONG), ('AS_Jump', None, False, 'AS_Idle', True, D.DONG), ('AS_Idle', 0, True, 'AS_IdleToPlant', False, D.DI), ('AS_IdleToPlant', None, False, 'AS_IdlePlant', True, D.DI), ('AS_IdlePlant', 0, True, 'AS_PlantToIdle', False, D.DI), ('AS_PlantToIdle', None, False, 'AS_Idle', True, D.DI)):
        if A not in tat or B not in tat: continue
        fa = tat[A].n - 1 if fa is None else fa; tb = I[B].get('blend_vao_s', .1) if not vb else I[A].get('blend_ra_s', .1)
        if vb == 'w': (_, _), (muc, _) = D.tim_noi(A, I[A]); T = tat[B]; q = L.Clip.__new__(L.Clip); s = muc[1]; q.__dict__.update(T.__dict__); q.__dict__.pop('_q', None); idx = (np.arange(T.n - 1) + s) % (T.n - 1); idx = np.r_[idx, idx[0]]; q.R, q.P = T.R[idx], T.P[idx]; t2 = dict(tat); t2[B] = q; t_, tat_ = tat, t2; tat = t2; them(f'{A} sang {B} khung {s}', A, fa, va, B, True, tb, nen); tat = t_
        else: them(f'{A} khung {fa} sang {B}', A, fa, va, B, bool(vb), tb, nen)
    for ten, B, out, tb in ra:
        if B not in KQ: continue
        o = KQ[B]; q, b, e, f = out['có trộn']; q0, b0, e0, f0 = out['không trộn']; o.so_ng('Chuỗi nối', f'{ten}, trộn {tb:g} s: độ nhảy', q, 'noi_giat', ' lần mức tự nhiên', f, f'{b} {e:.1f} cm, {f:+d} khung so với mối nối; không trộn: {b0} {e0:.1f} cm, {q0:.2f} lần')


def idle_bat_ky(o, c, tat, info):
    """montage phu len Idle dang chay o pha bat ky: Idle lech khung 0 toi da bao nhieu"""
    if o.ten not in ('AS_Slash', 'AS_SlashHeavy', 'AS_Jump') or 'AS_Idle' not in tat: return
    B = tat['AS_Idle']; w = max(((*[float(x.max()) for x in L_[1:]], k, L_[0][int(L_[1].argmax())]) for k in range(B.n) for L_ in [D.so_khung(c, 0, B, k)]), key=lambda x: x[0]); o.ghi('Chuỗi nối', 'Vào clip khi Idle ở khung bất kỳ: lệch góc lớn nhất', f'{w[0]:.1f} độ, {w[1]:.1f} cm', 'chỉ ghi: trộn vào 0,08 s phải che phần này', 'THAM_KHAO', w[2], f'{w[3]}')


def tron_di_chay(tat, m, info):
    """blend space 180-320: tron Walk va Run cung pha, do truot o toc do giua"""
    I = info['clip']; W, R = tat['AS_Walk'], tat['AS_Run']; a, b = I['AS_Walk'], I['AS_Run']; ra = []; Lw, Lr = (W.n - 1) / 30 / a['play_rate_dung'], (R.n - 1) / 30 / b['play_rate_dung']
    for w in (0, .25, .5, .75, 1.): T = (1 - w) * Lw + w * Lr; v = (1 - w) * a['toc_do_game_cm_s'] + w * b['toc_do_game_cm_s']; t = np.arange(0, 3 * T, 1 / 60); p = t / T; x = ghep(W, *tron(cb(W, p * (W.n - 1), True), cb(R, p * (R.n - 1), True), np.full(len(t), w))); s = truot(x, m, v * t, 60); ra.append(dict(trong_so_run=w, toc_do=v, truot_cm_khung_30=s[0] * 2, mep=s[1] * 2, troi_cm=s[2], lun_cm=s[5]))
    return ra


def tu_kiem(tat, m, info, NG={}):
    """cay loi biet truoc dap so cho hai phep moi"""
    ra = []; I = info['clip']
    for n in ('AS_Walk', 'AS_Run'):
        if n not in tat or not I.get(n, {}).get('play_rate_dung'): continue
        c = tat[n]; vg, v0, r = I[n]['toc_do_game_cm_s'], I[n]['toc_do_cm_s'], I[n]['play_rate_dung']; t = np.arange(0, 2 * (c.n - 1) / 30, 1 / 60); a = truot(L.lay_mau(c, t * 30, True), m, vg * t, 60)[0] * 2; dung = (vg - v0) / 30; t2 = np.arange(0, 2 * (c.n - 1) / 30 / r, 1 / 60); b = truot(L.lay_mau(c, t2 * 30 * r, True), m, vg * t2, 60)[0] * 2
        ra.append(dict(loi='quen_play_rate', clip=n, mo_ta=f'phát ở play rate 1 trong khi nhân vật đi {vg} cm/s', bat_duoc=bool(abs(a - dung) < .35 and a > D.NG['truot'][0] and b < D.NG['truot'][0]), bang_chung=f'đo {a:.2f} cm/khung, tính tay {dung:.2f}; đúng play rate thì {b:.2f}', loi_khac=[], sai_so_xuat_nhap_cm=None))
    if 'AS_Idle' in tat:
        c = tat['AS_Idle']; q, P = c.cuc_bo(); i = c.i['upperarm_l']; j = c.i['lowerarm_l']; ax = L.nrm(c.Rn[i].T @ (c.Pn[j] - c.Pn[i])); q = q.copy(); q[:, i] = q[:, i] @ L.rot(ax, 60); x = ghep(c, L.R2q(q), P); a, b = D.Do('a'), D.Do('b'); xoan(a, c); xoan(b, x); d = float(np.median(np.array(b.so['xoan']['l']['bap']) - a.so['xoan']['l']['bap']))
        ra.append(dict(loi='xoan_60_do', clip='AS_Idle', mo_ta='vặn bắp tay trái 60° quanh trục xương', bat_duoc=bool(abs(abs(d) - 60) < 1), bang_chung=f'đo thêm {d:.1f} độ', loi_khac=[], sai_so_xuat_nhap_cm=None))
    if 'AS_Jump' in tat and I.get('AS_Jump', {}).get('khung_roi_dat'):
        c = tat['AS_Jump']; A, _, _ = m.khop(c); w = sum(np.where(np.isin(m.I[:, k], [m.i[x + s] for x in ('foot_', 'ball_') for s in 'lr']), m.W[:, k], 0) for k in range(4)); ids = np.where(w > .9)[0]; z = np.array([m.skin(a, ids)[:, 2].min() for a in A]); z[37:42] = 0; x = z.copy(); x[37:42] += 3; a, b = D.Do('a'), D.Do('b'); z0 = z.copy(); z0[(np.arange(len(z)) < I['AS_Jump']['khung_roi_dat']) | (np.arange(len(z)) > I['AS_Jump']['khung_cham_dat'])] = 0; x0 = z0.copy(); x0[37:42] = 3; D.lo_lung_ngoai(a, z0, I['AS_Jump']); D.lo_lung_ngoai(b, x0, I['AS_Jump'])
        ra.append(dict(loi='lo_lung_ngoai_doan_bay', clip='AS_Jump', mo_ta='nâng cả hai chân 3 cm ở khung 37 đến 41, sau khi đã chạm đất', bat_duoc=a.h[0]['kq'] == 'DAT' and b.h[0]['kq'] == 'LOI' and b.h[0]['khung'] == 37, bang_chung=f"không cấy: {a.h[0]['gia_tri']} (đoạn bay thật không bị báo nhầm); cấy: {b.h[0]['gia_tri']}, khung {b.h[0]['khung']}", loi_khac=[], sai_so_xuat_nhap_cm=None))
    if 'light slash' in NG:
        S = NG['light slash']; f = np.arange(41); that = np.interp(f, [0, 14, 20, 40], [20, 49, 61, 99]); x = L.lay_mau(S, that, False); x.fps = 30; g, _ = D.can_tung_khung(x, S, 20., 79 / 40); e, e0 = np.abs(g - that), np.abs(20 + 79 / 40 * f - that)
        ra.append(dict(loi='keo_gian_thoi_gian', clip='nguồn light slash', mo_ta='kéo giãn không đều (khung 14 ứng 49, khung 20 ứng 61)', bat_duoc=bool(np.median(e) < .5 and e[2:39].max() < 1.5), bang_chung=f'tìm lại khung nguồn lệch trung vị {np.median(e):.2f}, tối đa {e.max():.2f}; ánh xạ đều lệch tối đa {e0.max():.2f}', loi_khac=[], sai_so_xuat_nhap_cm=None))
    return ra
