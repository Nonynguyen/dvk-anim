"""a10_qa_rieng.py -- kiem rieng dot 2: tach lop SlashMove tren chan Walk/Run, bam chem khi dang chong kiem, duong bay Heavy/Jump. Khong goi script cua nguoi dung clip.
  python a10_qa_rieng.py <thu muc du 12 clip + anim_info.json> <thu muc ra>    (can chay a10_qa_chay.py truoc de co kho npz)"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, os, glob, json, hashlib, subprocess, concurrent.futures as cf
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/'); sys.path.insert(0, HERE); GOC = DVK
import a10_qa_lib as L, a10_qa_do as D, a10_qa_them as X
BO, RA = sys.argv[1:3]; TAM = os.environ['A10_QA_TAM']; KHO = TAM + '/kho/'; BL = (__import__('os').environ.get('DVK_BLENDER') or 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe'); np.set_printoptions(precision=2, suppress=True, linewidth=220)
def kho(f, loai): return glob.glob(f"{KHO}{loai}_{hashlib.sha256(open(f, 'rb').read()).hexdigest()[:16]}_*.npz")[0].replace('\\', '/')
fSK, f74, fK, fT = GOC + '/models/nhan-vat/fbx/V3/SK_NuHiepSi.fbx', GOC + '/models/ban-tho/xuat/Character/SK_NuHiepSi.fbx', GOC + '/models/kiem/fbx/Sword/SM_KiemVong.fbx', GOC + '/models/nhan-vat/fbx/Hair/SM_Hair.fbx'
SK, M = L.Luoi(kho(fSK, 'luoi')), L.Luoi(kho(f74, 'luoi')); K = dict(np.load(kho(fK, 'luoi'))); ZM = K['V'][:, 2].max(); INFO = json.load(open(BO + '/anim_info.json', encoding='utf8'))['clip']
C = {n: L.Clip(kho(f'{BO}/{n}.fbx', 'clip')).lay_nghi(SK) for n in INFO}; N = lambda s: L.Clip(kho(f'{GOC}/anims/mocap/user_anim/{s}.fbx', 'clip'), True); KQ = {}


def ghi_npz(x, f):
    A = np.zeros((x.n, len(x.ten), 4, 4)); A[..., :3, :3] = x.R; A[..., :3, 3] = x.P; A[..., 3, 3] = 1; np.savez(f, ten=x.ten, cha=x.cha, nghi=x.nghi, M=A, O=np.tile(np.eye(4), (x.n, 1, 1)), fps=30., dai=[0, x.n - 1], so_goc=1, tep=f)
def dung(c, R, P): r = object.__new__(L.Clip); r.__dict__.update(c.__dict__); r.__dict__.pop('_q', None); r.R, r.P, r.n = R, P, len(R); return r
def con(c, goc):
    g = c.i[goc]; o = np.zeros(len(c.ten), bool)
    for b in range(len(c.ten)):
        k = b
        while k >= 0 and k != g: k = c.cha[k]
        o[b] = k == g
    return o
mui = lambda x: x.p('Sword_R') + x.r('Sword_R')[:, :, 2] * ZM


def tach_lop(nen, clip, w, sau=1):
    """Layered blend per bone tu spine_01, Mesh Space Rotation Blend: goc quay tron trong he khong gian thanh phan, vi tri cuc bo tron tuyen tinh roi noi lai theo cha. sau = Blend Depth cua Branch Filter: trong so tang dan spine_01 1/sau, spine_02 2/sau, ..."""
    tr = con(nen, 'spine_01'); _, Pa = nen.cuc_bo(); _, Pb = clip.cuc_bo(); R = nen.R.copy(); P = nen.P.copy(); bac = np.ones(len(nen.ten)); bac[[nen.i['spine_01'], nen.i['spine_02']]] = [min(1, 1 / sau), min(1, 2 / sau)]; w3 = w[:, None, None] * bac[None, :, None]; S = L.q2R(L.slerp(L.R2q(nen.R), L.R2q(clip.R), w3)); R[:, tr] = S[:, tr]; Pl = Pa * (1 - w3) + Pb * w3
    for b in np.where(tr)[0]: k = nen.cha[b]; P[:, b] = P[:, k] + np.einsum('fij,fj->fi', R[:, k], Pl[:, b])
    return dung(nen, R, P)


def blender(viec, nhan, script='a10_qa_kiem.py'):
    f = f'{TAM}/rieng_{nhan}.json'; json.dump(viec, open(f, 'w')); p = subprocess.run([BL, '-b', '--factory-startup', '--disable-autoexec', '--python-exit-code', '1', '-P', f'{HERE}/{script}', '--', f], capture_output=True, text=True, encoding='utf8', errors='replace', timeout=580); assert not p.returncode, (p.stdout + p.stderr)[-1500:]
def kiem(ds):
    os.makedirs(TAM + '/rieng', exist_ok=True); v = []
    for nh, x in ds: z = f'{TAM}/rieng/{nh}'; ghi_npz(x, z + '.npz'); v.append(dict(npz=z + '.npz', luoi=kho(f74, 'luoi'), ra=z + '.json'))
    g = [v[0::2], v[1::2]]
    with cf.ThreadPoolExecutor(2) as ex: list(ex.map(lambda i: blender(dict(clip=g[i], kiem=kho(fK, 'luoi'), toc=kho(fT, 'luoi')), f'k{i}') if g[i] else None, (0, 1)))
    return {nh: json.load(open(f'{TAM}/rieng/{nh}.json')) for nh, _ in ds}
def tom(k):
    c = np.array(k['cat']); s = np.array(k['san'], float); ho = np.array(k['ho'], float); l = np.array(k['lun'], float); return dict(cat={n: [int((c[:, i] > 0).sum()), round(float(k['t'][int(c[:, i].argmax())]), 1), k['xuong'][int(c[:, i].argmax())][i]] for i, n in enumerate(k['nhom']) if c[:, i].max() > 0}, ho={n: round(float(ho[:, i].min()), 1) for i, n in enumerate(k['nhom']) if ho[:, i].min() < 6}, san_cm=round(float(s.min()), 1), san_khung=round(float(k['t'][int(s.argmin())]), 1), lun_cm=round(float(l.max()), 2), lun_khung=round(float(k['t'][int(l.argmax())]), 1), mau=len(s))


# ---------- A. tach lop
yaw = lambda R: np.degrees(np.arctan2(R[:, 1, 0], R[:, 0, 0])); wrap = lambda a: (a + 180) % 360 - 180
def van_minh(x):
    """goc xoan nguc so voi hong quanh truc dung, goc gap truoc sau/ngang, va goc cua tung dot song lung so voi cha"""
    q = {n: L.quay_so_nghi(x, n) for n in ('pelvis', 'spine_01', 'spine_02', 'chest', 'head') if n in x.i}; D_ = np.einsum('fji,fjk->fik', q['pelvis'], q['chest']); dot = {}
    for a, b in (('pelvis', 'spine_01'), ('spine_01', 'spine_02'), ('spine_02', 'chest')):
        if a in q and b in q: dot[b] = L.goc_R(q[a], q[b])
    return dict(xoan=wrap(yaw(D_)), tong=L.goc_R(q['pelvis'], q['chest']), dau=L.goc_R(q['chest'], q['head']), **dot)
SM = C['AS_SlashMove']; NM = SM.n - 1; TV, TR = .1, .167; ds, thong = [], {}
for ten, goc in (('AS_Walk', 180), ('AS_Run', 320)):
    c = C[ten]; r = INFO[ten]['play_rate_dung']; pha = np.arange(8) / 8
    for p, sau in [(p, s) for s in (1, 3) for p in pha]:
        k = np.arange(-6, NM + 7); t = k / 30; ng = L.lay_mau(c, p * (c.n - 1) + (k + 6) * r, True); cl = L.lay_mau(SM, np.clip(k, 0, NM), False); w = np.clip(np.minimum(t / TV, (NM / 30 - t) / TR), 0, 1); x = tach_lop(ng, cl, w, sau); nh = f"{ten[3:]}_{int(p * 1000):03d}_d{sau}"; ds.append((nh, x)); v = goc / 30 * np.arange(x.n); a = X.truot(x, M, v, 30); x6 = None; vm = van_minh(x); vn = van_minh(ng); m_ = mui(x); u = np.diff(m_, axis=0); E = D.r4(np.stack([x.p(n) for n in D.KEY] + [m_], 1), False) / [D.DONG[n.split('_')[0]] if n != 'mui_kiem' else 13. for n in D.KEY + ['mui_kiem']]; i = np.unravel_index(E.argmax(), E.shape)
        thong[nh] = dict(truot=a[0], mep=a[1], troi=a[2], lun=a[5], xoan_max=float(np.abs(vm['xoan']).max()), xoan_khung=int(k[np.abs(vm['xoan']).argmax()]), xoan_chem=float(vm['xoan'][6 + 14]), xoan_nen=float(np.abs(vn['xoan']).max()), tong=float(vm['tong'].max()), spine_01=float(vm['spine_01'].max()), spine_02=float(vm['spine_02'].max()), chest=float(vm['chest'].max()), dau=float(vm['dau'].max()), mui_lech=0., nhay=float(E.max()), nhay_o=f"{(D.KEY + ['mui_kiem'])[i[1]]} khung {k[i[0]]}", mui_khung=int(k[np.linalg.norm(u, axis=1).argmax()]), mui_ms=float(np.linalg.norm(u, axis=1).max() * .3))
S = N('light slash'); vs = van_minh(S); vc = van_minh(SM); va = van_minh(C['AS_Slash']); print('doi chieu xoan nguc-hong: nguon light slash', np.abs(vs['xoan']).max().round(1), 'tong', vs['tong'].max().round(1), '| AS_Slash', np.abs(va['xoan']).max().round(1), 'tong', va['tong'].max().round(1), 'spine_01', va['spine_01'].max().round(1), '| AS_SlashMove', np.abs(vc['xoan']).max().round(1), 'tong', vc['tong'].max().round(1), 'spine_01', vc['spine_01'].max().round(1))
KQ['doi_chieu_xoan'] = {n: {k: float(np.abs(v).max()) for k, v in z.items()} for n, z in (('nguon', vs), ('AS_Slash', va), ('AS_SlashMove', vc))}
# ---------- D. chong kiem -> chem
IP, SL = C['AS_IdlePlant'], C['AS_Slash']; tb = {}
def tron_toan(A, B, tv, cong):
    n = 20; k = np.arange(-3, n + 1); a = X.cb(IP, A + k, True); b = X.cb(SL, np.clip(k, 0, SL.n - 1), False); w = np.clip(k / 30 / tv, 0, 1); w = w * w * (3 - 2 * w) if cong else w; return L.ghep(IP, *X.tron(a, b, w)) if hasattr(L, 'ghep') else X.ghep(IP, *X.tron(a, b, w))
for p in (0, 52, 105, 157):
    for tv in (.15,): ds.append((f'Chong_{p:03d}_{int(tv * 100)}', tron_toan(p, 0, tv, True)))
ds += [('Chong_000_15_tt', tron_toan(0, 0, .15, False)), ('Chong_000_8', tron_toan(0, 0, .08, True)), ('Chong_000_10', tron_toan(0, 0, .10, True)), ('Chong_000_20', tron_toan(0, 0, .2, True))]
for nh, x in ds:
    if nh.startswith('Chong'): a = X.truot(x, M, np.zeros(x.n), 30); m_ = mui(x); E = D.r4(m_[:, None], False)[:, 0]; tb[nh] = dict(truot=a[0], mep=a[1], quet=a[6][:2], nhay_mui=float(E[:12].max()), nhay_khung=int(E[:12].argmax()) - 3, toc_do_mui=np.linalg.norm(np.diff(m_, axis=0), axis=1)[2:12].round(1).tolist())
va_ = kiem(ds)
for nh, _ in ds: (thong if nh in thong else tb)[nh]['kiem'] = tom(va_[nh]) | dict(lun_khung_list=[round(float(v), 2) for v in va_[nh]['lun']][:60] if nh.startswith('Chong') else None, t=[round(float(v), 2) for v in va_[nh]['t']][:60] if nh.startswith('Chong') else None)
KQ['tach_lop'], KQ['chong_chem'] = thong, tb
for n, v in thong.items():
    if n.endswith('_d3'): v['mui_lech'] = float(np.linalg.norm(mui(dict(ds)[n]) - mui(dict(ds)[n[:-1] + '1']), axis=1).max())
for n, v in thong.items(): print(n, {k: (round(x, 2) if isinstance(x, float) else x) for k, x in v.items() if k != 'kiem'}, '\n    ', {k: x for k, x in v['kiem'].items() if x is not None})
for n, v in tb.items(): print(n, {k: x for k, x in v.items() if k != 'kiem'}, '\n    ', {k: x for k, x in v['kiem'].items() if k not in ('t', 'lun_khung_list')})


# ---------- B, C. duong bay
KL = dict(pelvis=.142, chest=.216, head=.081, arm=.028, fore=.016, hand=.006, thigh=.100, calf=.0465, foot=.0145, bung=.139)   # Dempster / Winter
def trong_tam(x, kiem=0.):
    g = lambda n: x.p(n); mid = lambda a, b, t: g(a) * (1 - t) + g(b) * t; P = [(KL['pelvis'], g('pelvis')), (KL['bung'], mid('pelvis', 'chest', .5)), (KL['chest'], mid('chest', 'neck', .4)), (KL['head'], g('head') + x.r('head') @ (x.Rn[x.i['head']].T @ np.array([0, 0, 8.])))]
    for s in ('_l', '_r'): P += [(KL['arm'], mid('upperarm' + s, 'lowerarm' + s, .436)), (KL['fore'], mid('lowerarm' + s, 'hand' + s, .43)), (KL['hand'], g('hand' + s)), (KL['thigh'], mid('thigh' + s, 'calf' + s, .433)), (KL['calf'], mid('calf' + s, 'foot' + s, .433)), (KL['foot'], mid('foot' + s, 'ball' + s, .5))]
    m = sum(a for a, _ in P); return sum(a * b for a, b in P) / m
for n, src in (('AS_SlashHeavy', 'Sword And Shield Slash'), ('AS_Jump', 'Standing Jump')):
    c = C[n]; i = INFO[n]; A, _, _ = M.khop(c); z = np.stack([M.skin(a)[M.la_than][:, 2].min() for a in A]); bay = np.where(z > .5)[0]; f0, f1 = i['khung_roi_dat'], i['khung_cham_dat']; tt = trong_tam(c); hp = c.p('pelvis'); S = N(src); a, r, _ = D.can_thoi(c, S, False); g, _ = D.can_tung_khung(c, S, a, r, False); s = L.lay_mau(S, g, False); ts = trong_tam(s); hs = s.p('pelvis'); o = dict(khai=[f0, f1], thap_nhat=z.round(1).tolist(), bay_do=[int(bay[0]), int(bay[-1])] if len(bay) else None)
    k = np.arange(int(np.ceil(f0)) + 1, int(np.floor(f1)))
    for nm, q in (('hông', hp[:, 2]), ('trọng tâm', tt[:, 2]), ('trọng tâm nguồn', ts[:, 2])):
        p = np.polyfit(k / 30, q[k], 2); e = q[k] - np.polyval(p, k / 30); d2 = np.diff(q, 2) * 900; o[nm] = dict(gia_toc=float(-2 * p[0]), sai_max=float(np.abs(e).max()), dinh=float(-p[1] / 2 / p[0] * 30), cao=float(q.max() - q[int(np.ceil(f0))]), gia_toc_khung=d2[k[0] - 1:k[-1]].round(0).tolist())
    vz = np.diff(tt[:, 2]) * 30; o['toc_do_dung'] = vz.round(0).tolist(); o['hong_z'] = hp[:, 2].round(1).tolist(); g_ = L.khop_goi_khuyu(c); o['goi'] = {x: g_[x][0].round(0).tolist() for x in g_ if x.startswith('goi')}; o['dau_z'] = c.p('head')[:, 2].round(1).tolist(); o['dau_r4'] = D.r4(c.p('head')[:, None], False)[:, 0].round(2).tolist(); o['dau_r4_nguon'] = D.r4(s.p('head')[:, None], False)[:, 0].round(2).tolist(); o['dau_z_nguon'] = s.p('head')[:, 2].round(1).tolist(); o['thoi_gian_nguon'] = g.round(1).tolist()
    Rl, _ = c.cuc_bo(); Rs, _ = s.cuc_bo(); o['quay'] = {b: [L.goc_R(q[1:, u.i[b]], q[:-1, u.i[b]]).round(0).tolist() for q, u in ((Rl, c), (Rs, s))] for b in ('upperarm_l', 'upperarm_r', 'calf_r', 'thigh_r')}; o['calf_r4'] = [D.r4(u.p('calf_r')[:, None], False)[:, 0].round(1).tolist() for u in (c, s)]; o['calf_toc_do'] = [np.linalg.norm(np.diff(u.p('calf_r'), axis=0), axis=1).round(1).tolist() for u in (c, s)]; KQ[n] = o; print('\n==', n); [print(' ', x, y) for x, y in o.items()]
json.dump(L.json_an_toan(KQ), open(RA + '/kiem_rieng.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
