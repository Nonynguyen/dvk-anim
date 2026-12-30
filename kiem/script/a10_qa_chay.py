"""a10_qa_chay.py (Python thuong) -- LENH CHAY CHUNG cua bo kiem A10.
  python a10_qa_chay.py --clip <thu muc AS_*.fbx> --ra <thu muc ket qua> [--info anim_info.json] [--moc ketqua.json cu] [--chi AS_Walk,AS_Slash] [--tu_kiem] [--khong_anh]
Chep clip vao thu muc tam roi do tren ban chep. Toi da 2 Blender cung luc. Clip 142 xuong do tren SK_NuHiepSi that; clip 74 xuong do tren luoi v3 (vay chi uoc luong).
Ma thoat: 0 khong co Loi, 2 co Loi, 1 bo do hong."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import argparse, concurrent.futures as cf, glob, hashlib, json, os, shutil, subprocess, sys, tempfile, time, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/'); sys.path.insert(0, HERE); GOC = DVK
import a10_qa_lib as L, a10_qa_do as D, a10_qa_them as X
BL = (__import__('os').environ.get('DVK_BLENDER') or 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe')
ap = argparse.ArgumentParser(); A = ap.add_argument
A('--clip', required=True); A('--ra', required=True); A('--info'); A('--sk', default=GOC + '/models/nhan-vat/fbx/V3/SK_NuHiepSi.fbx'); A('--sk74', default=GOC + '/models/ban-tho/xuat/Character/SK_NuHiepSi.fbx'); A('--kiem', default=GOC + '/models/kiem/fbx/Sword/SM_KiemVong.fbx'); A('--toc', default=GOC + '/models/nhan-vat/fbx/Hair/SM_Hair.fbx')
A('--nguon', default=GOC + '/anims/mocap/user_anim'); A('--tam', default=os.environ.get('A10_QA_TAM') or tempfile.gettempdir() + '/a10_qa'); A('--moc'); A('--chi'); A('--tu_kiem', action='store_true'); A('--khong_anh', action='store_true'); A('--giong', choices=('auto', 'co', 'khong'), default='auto')
P = ap.parse_args(); TAM = P.tam.replace('\\', '/'); RA = P.ra.replace('\\', '/'); os.makedirs(TAM + '/kho', exist_ok=True); os.makedirs(RA, exist_ok=True); T0 = time.time()
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()


def blender(script, viec, nhan):
    f = f'{TAM}/viec_{nhan}.json'; json.dump(viec, open(f, 'w', encoding='utf8')); t = time.time()
    p = subprocess.run([BL, '-b', '--factory-startup', '--disable-autoexec', '--python-exit-code', '1', '-P', f'{HERE}/{script}', '--', f], capture_output=True, text=True, encoding='utf8', errors='replace', timeout=580); open(f'{TAM}/log_{nhan}.txt', 'w', encoding='utf8').write(p.stdout + p.stderr)
    if p.returncode: raise SystemExit(f'Blender hong o {script} ({nhan}), xem {TAM}/log_{nhan}.txt\n' + (p.stdout + p.stderr)[-1500:])
    print(f'  {script} {nhan}: {time.time() - t:.0f} s')


def trich(clips, luoi, nhan):
    """[(fbx)] -> npz trong kho, khoa theo noi dung tep"""
    ks = sha(HERE + '/a10_qa_trich.py')[:6]; ra = {}; v = {'clip': [], 'luoi': []}
    for loai, ds in (('clip', clips), ('luoi', luoi)):
        for f in ds:
            o = f'{TAM}/kho/{loai}_{sha(f)[:16]}_{ks}.npz'; ra[f] = o
            if not os.path.exists(o) and o not in [x[1] for x in v[loai]]: v[loai].append([f, o])
    if v['clip'] or v['luoi']: blender('a10_qa_trich.py', v, nhan)
    return ra


def kiem_luoi(ds, kn, tn):
    """[(npz, luoi)] -> json; chia thanh viec ngan, 2 Blender song song"""
    ks = hashlib.sha256((sha(HERE + '/a10_qa_kiem.py') + sha(HERE + '/a10_qa_lib.py') + kn + tn).encode()).hexdigest()[:10]; ra, can = {}, []
    for n, l in ds:
        o = f"{TAM}/kho/kiem_{hashlib.sha256((n + l).encode()).hexdigest()[:16]}_{ks}.json"; ra[n] = o
        if not os.path.exists(o): can.append((L.Clip(n).n, dict(npz=n, luoi=l, ra=o)))
    can.sort(key=lambda x: -x[0]); nhom = []
    for k, v in can:
        for g in nhom:
            if g[0] + max(k, 60) <= 190: g[0] += max(k, 60); g[1].append(v); break
        else: nhom.append([max(k, 60), [v]])
    with cf.ThreadPoolExecutor(2) as ex: list(ex.map(lambda i: blender('a10_qa_kiem.py', dict(clip=nhom[i][1], kiem=kn, toc=tn), f'kiem{i}'), range(len(nhom))))
    return ra


# ---- chep dau vao
bo = f"{TAM}/bo_{time.strftime('%H%M%S')}_{os.getpid()}"; os.makedirs(bo + '/nguon'); chi = P.chi.split(',') if P.chi else None
goc_info = P.info or next((x for x in (P.clip + '/anim_info.json', GOC + '/anims/kiem/fbx/goc/anim_info.json') if os.path.exists(x)), None)
info = json.load(open(goc_info, encoding='utf8')) if goc_info else {}; info.setdefault('clip', {})
for f in sorted(glob.glob(glob.escape(P.clip) + '/AS_*.fbx')): shutil.copy2(f, bo)
for f in glob.glob(glob.escape(P.nguon) + '/*.fbx'): shutil.copy2(f, bo + '/nguon')
for n, f in (('sk', P.sk), ('sk74', P.sk74), ('kiem', P.kiem), ('toc', P.toc)): shutil.copy2(f, f'{bo}/{n}.fbx')
FC = {os.path.basename(f)[:-4]: f.replace('\\', '/') for f in sorted(glob.glob(bo + '/AS_*.fbx'))}; FN = {os.path.basename(f)[:-4]: f.replace('\\', '/') for f in glob.glob(bo + '/nguon/*.fbx')}
if not FC: raise SystemExit('khong thay AS_*.fbx trong ' + P.clip)
print(f'Bo clip: {len(FC)} clip tu {P.clip}, chep vao {bo}')
Z = trich(list(FC.values()) + list(FN.values()), [f'{bo}/{x}.fbx' for x in ('sk', 'sk74', 'kiem', 'toc')], 'trich'); NG = {n: L.Clip(Z[f], True) for n, f in FN.items()}
zs, z74, zk, zt = (Z[f'{bo}/{x}.fbx'] for x in ('sk', 'sk74', 'kiem', 'toc')); SK, S74 = L.Luoi(zs), L.Luoi(z74); C = {n: L.Clip(Z[f]).lay_nghi(SK) for n, f in FC.items()}; K = dict(np.load(zk)); H = dict(np.load(zt)); that = {n: len(c.ten) == len(SK.ten) for n, c in C.items()}
luoi_cua = lambda n: SK if that.get(n) else S74
DS = [n for n in C if not chi or n in chi]; J = kiem_luoi([(Z[FC[n]], zs if that[n] else z74) for n in DS], zk, zt)


def tinh_dc(n): return P.giong == 'co' or (P.giong == 'auto' and (nguon_cua(n)[1] or info.get('bo') != 'v2_cmu'))


def nguon_cua(n):
    """uu tien loi khai trong anim_info (truong bat ky chua ten tep nguon), khong co thi bang mặc định"""
    s = json.dumps(info['clip'].get(n, {}), ensure_ascii=False).lower(); hit = [x for x in NG if x.lower() in s]
    if hit: return max(hit, key=len), True
    d = D.NGUON.get(n); return (d if d in NG and n != 'AS_IdleToWalk' else None), False


KQ = {}
for n in DS:
    s, kb = nguon_cua(n); tinh = P.giong == 'co' or (P.giong == 'auto' and (kb or info.get('bo') != 'v2_cmu')); m = dict(chinh=SK, goc=S74, dung=luoi_cua(n)); KQ[n] = o_ = D.do_mot(n, C[n], C, m, info['clip'].get(n, {}), info.get('fps', 30), (NG[s], s) if s else None, json.load(open(J[Z[FC[n]]])), K, FC[n], tinh)
    X.toc_do_game(o_, C[n], luoi_cua(n), info['clip'].get(n, {})); X.xoan(o_, C[n]); X.idle_bat_ky(o_, C[n], C, info)
    if tinh and s and n in C and not kb:
        e = sorted((D.can_thoi(C[n], x, o_.so['nguon']['ten'] == t and C[n].n < 40 and t in L.NGUON_LAP)[2], t) for t, x in NG.items()); o_.ghi('Giống nguồn', 'Nguồn khớp nhất (tự tìm)', f'{e[0][1]} ({e[0][0]:.0f} độ)', 'chỉ ghi', 'THAM_KHAO', None, ', '.join(f'{t} {v:.0f}' for v, t in e[1:3]) + f'; đang so với {s} vì anim_info không khai nguồn')


if all(n in info['clip'] for n in C): X.chuoi_noi(C, info, K, S74, KQ)
if 'AS_Walk' in KQ and 'AS_Run' in KQ and info['clip'].get('AS_Run', {}).get('play_rate_dung'): KQ['AS_Run'].so['tron_di_chay'] = X.tron_di_chay(C, luoi_cua('AS_Run'), info)
for o_ in KQ.values(): o_.anh = [x for x in o_.anh if x[0] or len(o_.anh) == 1]; o_.anh.sort(key=lambda x: -x[0])


# ---- tu kiem bo do
def lan(c): return [[i for i in range(len(c.ten)) if i == b or b in to(c, i)] for b in range(len(c.ten))]
def to(c, i):
    o = []
    while c.cha[i] >= 0: i = c.cha[i]; o.append(i)
    return o
def xoay(M, c, b, f, R):
    b = c.i[b]; q = M[f, b, :3, 3].copy()
    for i in [i for i in range(len(c.ten)) if i == b or b in to(c, i)]: M[f, i, :3, :3] = R @ M[f, i, :3, :3]; M[f, i, :3, 3] = R @ (M[f, i, :3, 3] - q) + q


def tu_kiem():
    QT = 'AS_SlashMove' if 'AS_SlashMove' in C else 'AS_Slash'; X = np.array([1., 0, 0]); Yv = np.array([0, 1., 0]); hinh = lambda f, a, b, m=2: float(np.clip(min((f - a) / m, (b - f) / m, 1), 0, 1)); L_ = []
    def them(ten, clip, sua, trong, ta):
        if clip in C: M = C[clip].M4.copy(); M = sua(M, C[clip]) if sua else M; L_.append([ten, clip, M, trong, ta])
    def dau(M, c):
        for f in range(c.n - 8, c.n): xoay(M, c, 'head', f, L.rot(X, 17 * (f - c.n + 9) / 8))
        return M
    def truot(M, c):
        ok = np.array(KQ['AS_Walk'].so['cham_l'] * 2); r_ = []; k = 0
        for f, x in enumerate(ok): k = k + 1 if x else 0; r_.append(k)
        e = int(np.argmax(r_)); d = r_[e]; s = e - d + 1
        for f in range(c.n):
            u = [(g - s) / d for g in (f, f + c.n - 1) if s <= g <= s + d]
            if u: xoay(M, c, 'thigh_l', f, L.rot(X, 6 * np.sin(np.pi * u[0])))
        return M
    def quathan(M, c):
        k = KQ[QT].so['mui_khung']
        for f in range(c.n):
            w = hinh(f, k - 7, k + 7, 4)
            if w <= 0: continue
            a = M[f, c.i['Sword_R'], :3, 2]; b = L.nrm(M[f, c.i['spine_02'], :3, 3] - M[f, c.i['Sword_R'], :3, 3]); v = np.cross(a, b); g = np.degrees(np.arctan2(np.linalg.norm(v), a @ b)); xoay(M, c, 'hand_r', f, L.rot(v, g * w))
        return M
    def giat(M, c): xoay(M, c, 'upperarm_l', c.n // 2, L.rot(X, 6)); return M
    def vong(M, c):
        t = (c.n - 1) * (np.arange(c.n) / (c.n - 1)) ** 1.5; x = L.lay_mau(c, t, False); M[..., :3, :3] = x.R; M[..., :3, 3] = x.P; return M
    def goi(M, c):
        g = L.khop_goi_khuyu(c)['goi_l'][0]; a = c.i['thigh_l']; k = int(g[2:-2].argmin()) + 2
        for f in range(c.n):
            w = hinh(f, k - 3, k + 3, 2)
            if w > 0: xoay(M, c, 'calf_l', f, L.rot(c.R[f, a] @ (c.Rn[a].T @ X), -(g[f] + 15) * w))
        return M
    def det(M, c):
        for f in range(c.n): w = hinh(f, 4, c.n - 5, 5); xoay(M, c, 'Sword_R', f, L.rot(M[f, c.i['Sword_R'], :3, 2], 80 * w))
        return M
    def dich(dz):
        def g(M, c): M[:, 1:, 2, 3] += dz; return M
        return g
    def scale(M, c): M[c.n // 2, c.i['chest'], :3, :3] *= 1.05; return M
    def root(M, c): M[:, :, 1, 3] -= np.linspace(0, 20, c.n)[:, None]; return M
    for n in ('AS_Walk', 'AS_Slash', 'AS_SlashMove', 'AS_Run', 'AS_Idle'): them('doi_chung', n, None, None, 'xuất rồi nhập lại, không sửa gì')
    them('dau_17_do', 'AS_Slash', dau, 'Cuối nối', 'xoay đầu 17°, tăng dần trong 8 khung cuối'); them('truot_chan', 'AS_Walk', truot, 'chân trái', 'quay đùi trái 6° trong pha trụ'); them('kiem_qua_than', QT, quathan, 'Kiếm cắt thân', 'bẻ cổ tay cho lưỡi quét qua bụng')
    them('giat_mot_khung', 'AS_Idle', giat, 'Khung nhảy', 'quay vai trái 6° đúng một khung'); them('vong_lap_gay', 'AS_Walk', vong, 'Vận tốc liên tục', 'kéo thời gian: tư thế đầu cuối vẫn trùng, vận tốc thì không'); them('goi_gap_nguoc', 'AS_Run', goi, 'Gối trái gập ngược', 'gối trái gập ngược 15°'); them('luoi_nam_ngang', 'AS_Slash', det, 'Cạnh chém', 'xoay kiếm 80° quanh trục của nó')
    them('lun_4cm', 'AS_Walk', dich(-4), 'Đế giày lún', 'hạ cả người 4 cm'); them('lo_lung_4cm', 'AS_Walk', dich(4), 'Lơ lửng', 'nâng cả người 4 cm'); them('scale_105', 'AS_Run', scale, 'Scale xương', 'ngực phóng 1,05 đúng một khung'); them('root_troi', 'AS_Walk', root, 'Root đứng yên', 'root trôi 20 cm')
    v = []; os.makedirs(bo + '/loi', exist_ok=True)
    for i, (t, n, M, _, _) in enumerate(L_): c = C[n]; z = f'{bo}/loi/{i:02d}.npz'; np.savez(z, ten=c.ten, cha=c.cha, nghi=luoi_cua(n).nghi, M=M); v.append(dict(npz=z, ra=f'{bo}/loi/{i:02d}_{t}_{n}.fbx'))
    h = [v[0::2], v[1::2]]
    with cf.ThreadPoolExecutor(2) as ex: list(ex.map(lambda i: blender('a10_qa_loi.py', h[i], f'loi{i}'), (0, 1)))
    ZL = trich([x['ra'] for x in v], [], 'trich_loi'); jl = kiem_luoi([(ZL[x['ra']], zs if that[n] else z74) for x, (t, n, *_) in zip(v, L_) if t in ('kiem_qua_than',) or (t == 'doi_chung' and n == QT)], zk, zt); ra = []
    for x, (t, n, M, tr, ta) in zip(v, L_):
        c = L.Clip(ZL[x['ra']]).lay_nghi(SK); inf = dict(info['clip'].get(n, {})); inf.pop('sha256', None); f = jl.get(ZL[x['ra']]); o = D.do_mot(n, c, {**C, n: C[n]}, dict(chinh=SK, goc=S74, dung=luoi_cua(n)), inf, 30, (NG[nguon_cua(n)[0]], nguon_cua(n)[0]) if nguon_cua(n)[0] and tinh_dc(n) else None, json.load(open(f)) if f else None, K, None, tinh_dc(n)); cu = {h_['phep']: h_ for h_ in KQ[n].h}; moi = [h_ for h_ in o.h if h_['kq'] == 'LOI' and cu.get(h_['phep'], {}).get('kq') != 'LOI']
        # sai so xuat/nhap: so ma tran
        ss = float(np.abs(c.P - M[..., :3, 3]).max()); bat = [h_ for h_ in moi if tr and re.search(tr, h_['phep'])]
        ra.append(dict(loi=t, clip=n, mo_ta=ta, bat_duoc=(not moi) if tr is None else bool(bat), bang_chung='; '.join(f"{h_['phep']} = {h_['gia_tri']}" + (f" (trước: {cu[h_['phep']]['gia_tri']})" if h_['phep'] in cu else '') for h_ in (bat if tr else moi)[:2]) or ('không phát sinh lỗi mới' if tr is None else 'KHÔNG BẮT ĐƯỢC'), loi_khac=[h_['phep'] for h_ in moi if h_ not in bat], sai_so_xuat_nhap_cm=ss))
    # do giong nguon: nguon so voi chinh no (phai Dat) va ban bi lam mat tinh cach (phai Loi)
    if 'Walking' in NG:
        s = NG['Walking']; t = np.linspace(0, s.n - 1, 29); c = L.lay_mau(s, t, False); c.fps = 30; d = np.linspace(0, 1, 29)[:, None, None] * (c.P[-1, 0] - c.P[0, 0]) * [1, 1, 0]; c.P = c.P - d
        c2 = L.lay_mau(s, t, False); c2.fps = 30; c2.P = c2.P - d; Rl, Pl = c2.cuc_bo()
        for n in ('spine_01', 'spine_02', 'chest', 'upperarm_l', 'lowerarm_l', 'clavicle_l'): q = L.R2q(Rl[:, c2.i[n]]); q = np.where((q @ q[0])[:, None] < 0, -q, q); Rl[:, c2.i[n]] = L.q2R(L.nrm(q.mean(0)))[None]
        c2.R, c2.P = L.fk(c2.cha, Rl, Pl); 
        for ten, x, tr in (('nguon_so_voi_chinh_no', c, None), ('mat_tinh_cach', c2, 'x')):
            o = D.Do(ten); a, r, _ = D.can_thoi(x, s, True); D.giong(o, x, s, a, r, True, True, 'Walking'); lo = [h_ for h_ in o.h if h_['kq'] == 'LOI']; kh = [h_ for h_ in o.h if h_['kq'] != 'DAT']
            ra.append(dict(loi=ten, clip='nguồn Walking', mo_ta='lấy mẫu lại 30 fps, không sửa' if tr is None else 'giữ nguyên chân, đông cứng cột sống và tay trái', bat_duoc=(not kh) if tr is None else bool(lo), bang_chung='; '.join(f"{h_['phep']} = {h_['gia_tri']}" for h_ in (o.h[:2] if tr is None else lo[:2])) or 'KHÔNG BẮT ĐƯỢC', loi_khac=[], sai_so_xuat_nhap_cm=None))
    return ra


TK = tu_kiem() + X.tu_kiem(C, S74, info, NG) if P.tu_kiem else None
import a10_qa_baocao as B
B.viet(P, KQ, TK, info, C, NG, Z, FC, that, luoi_cua, J, K, H, blender, TAM, RA, HERE, bo, T0, dict(SK=sha(f'{bo}/sk.fbx')[:12], v3=sha(f'{bo}/sk74.fbx')[:12], kiem=sha(f'{bo}/kiem.fbx')[:12], toc=sha(f'{bo}/toc.fbx')[:12], bo_kiem=hashlib.sha256(''.join(sha(f'{HERE}/a10_qa_{x}.py') for x in ('lib', 'do', 'them', 'kiem', 'trich', 'chay')).encode()).hexdigest()[:10]), nguon_cua)
loi = sum(h['kq'] == 'LOI' for o in KQ.values() for h in o.h); print(f'XONG {time.time() - T0:.0f} s; {loi} phep Loi; ket qua: {RA}/report.md'); sys.exit(2 if loi else 0)
