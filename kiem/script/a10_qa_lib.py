"""a10_qa_lib.py -- phep toan dung chung cua bo kiem A10 (chi numpy, chay duoc ca trong Blender lan Python thuong). Viet doc lap voi a10_lib/a10_check.
Quy uoc: cm, giay, Z len, mat nhin -Y. M[f,b] 4x4 the gioi. Xuong UE; nguon Mixamo doi ten qua MX."""
import json, re, math
import numpy as np

NGUON_LAP = ('Walking', 'Unarmed Run Forward', 'Standing Idle')          # clip nguon tu lap
MX = {'pelvis': 'Hips', 'spine_01': 'Spine', 'spine_02': 'Spine1', 'chest': 'Spine2', 'neck': 'Neck', 'head': 'Head'}
for s, S in (('l', 'Left'), ('r', 'Right')):
    MX.update({'clavicle_' + s: S + 'Shoulder', 'upperarm_' + s: S + 'Arm', 'lowerarm_' + s: S + 'ForeArm', 'hand_' + s: S + 'Hand', 'middle_01_' + s: S + 'HandMiddle1',
               'thigh_' + s: S + 'UpLeg', 'calf_' + s: S + 'Leg', 'foot_' + s: S + 'Foot', 'ball_' + s: S + 'ToeBase'})
FINGER = tuple(f'{a}_0{i}_' for a in ('thumb', 'index', 'middle', 'ring', 'pinky') for i in (1, 2, 3))
PHU = ('skirt', 'cape', 'chain', 'star', 'hair', 'pauldron', 'thigh_half', 'calf_half', 'lowerarm_half', 'lowerarm_twist', 'upperarm_twist', 'thigh_twist')
la_phu = lambda n: n.startswith(PHU)
la_ngon = lambda n: n.startswith(FINGER)


def nrm(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)


def goc_R(A, B):
    """goc (do) giua hai ma tran quay; dung atan2 nen khong mat do nhay quanh 0"""
    D = np.einsum('...ji,...jk->...ik', A, B)
    w = np.stack([D[..., 2, 1] - D[..., 1, 2], D[..., 0, 2] - D[..., 2, 0], D[..., 1, 0] - D[..., 0, 1]], -1)
    return np.degrees(np.arctan2(np.linalg.norm(w, axis=-1), np.trace(D, axis1=-2, axis2=-1) - 1))


def goc_v(a, b): return np.degrees(np.arctan2(np.linalg.norm(np.cross(a, b), axis=-1), (a * b).sum(-1)))


def R2q(R):
    R = np.asarray(R); K = np.empty(R.shape[:-2] + (4, 4)); xx, yy, zz = R[..., 0, 0], R[..., 1, 1], R[..., 2, 2]
    K[..., 0, 0] = xx + yy + zz; K[..., 1, 1] = xx - yy - zz; K[..., 2, 2] = yy - xx - zz; K[..., 3, 3] = zz - xx - yy
    K[..., 0, 1] = K[..., 1, 0] = R[..., 2, 1] - R[..., 1, 2]; K[..., 0, 2] = K[..., 2, 0] = R[..., 0, 2] - R[..., 2, 0]; K[..., 0, 3] = K[..., 3, 0] = R[..., 1, 0] - R[..., 0, 1]
    K[..., 1, 2] = K[..., 2, 1] = R[..., 1, 0] + R[..., 0, 1]; K[..., 1, 3] = K[..., 3, 1] = R[..., 0, 2] + R[..., 2, 0]; K[..., 2, 3] = K[..., 3, 2] = R[..., 2, 1] + R[..., 1, 2]
    return np.linalg.eigh(K)[1][..., :, -1]


def q2R(q):
    w, x, y, z = np.moveaxis(np.asarray(q), -1, 0)
    return np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y), 2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x), 2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)], -1).reshape(np.shape(w) + (3, 3))


def slerp(p, q, t):
    d = (p * q).sum(-1, keepdims=True); q = np.where(d < 0, -q, q); d = np.clip(np.abs(d), 0, 1); a = np.arccos(d); s = np.sin(a)
    with np.errstate(all='ignore'): r = np.where(s > 1e-6, (np.sin((1 - t) * a) * p + np.sin(t * a) * q) / s, p + t * (q - p))
    return nrm(r)


def rot(ax, deg):
    x, y, z = nrm(np.asarray(ax, float)); a = math.radians(deg); K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K


class Clip:
    """clip da trich (.npz). mx=True: nguon Mixamo, doi ten xuong sang ten UE"""
    def __init__(s, f, mx=False):
        d = np.load(f); s.ten = [str(x) for x in d['ten']]; s.cha = d['cha']; s.fps = float(d['fps']); s.O = d['O']; s.tep = str(d['tep']); s.so_goc = int(d['so_goc'])
        s.nghi = d['nghi']; s.M4 = d['M']; s.dai = d['dai']
        if mx: inv = {v: k for k, v in MX.items()}; s.ten = [inv.get(n.split(':')[-1], n.split(':')[-1]) for n in s.ten]
        s.i = {n: k for k, n in enumerate(s.ten)}; s.sc = np.linalg.norm(s.M4[:, :, :3, :3], axis=2); s.R = s.M4[..., :3, :3] / np.maximum(s.sc[:, :, None, :], 1e-9); s.P = s.M4[..., :3, 3]; s.n = len(s.P)
        s.Rn = s.nghi[:, :3, :3]; s.Rn = s.Rn / np.linalg.norm(s.Rn, axis=1, keepdims=True); s.Pn = s.nghi[:, :3, 3]

    def lay_nghi(s, m):
        """BAT BUOC voi clip AS_*: FBX chi co clip khong mang tu the nghi (Blender lay khung 0 lam nghi). Lay tu the nghi that tu luoi SK theo ten xuong"""
        s.Rn, s.Pn = s.Rn.copy(), s.Pn.copy()
        for n, k in s.i.items():
            if n in m.i: s.Rn[k] = m.nghi[m.i[n], :3, :3]; s.Pn[k] = m.nghi[m.i[n], :3, 3]
        s.nghi_that = True; return s

    def p(s, n): return s.P[:, s.i[n]]
    def r(s, n): return s.R[:, s.i[n]]
    def cuc_bo(s):
        Rl, Pl = s.R.copy(), s.P.copy()
        for b, c in enumerate(s.cha):
            if c >= 0: Rl[:, b] = np.einsum('fji,fjk->fik', s.R[:, c], s.R[:, b]); Pl[:, b] = np.einsum('fji,fj->fi', s.R[:, c], s.P[:, b] - s.P[:, c])
        return Rl, Pl


def fk(cha, Rl, Pl):
    R, P = Rl.copy(), Pl.copy()
    for b, c in enumerate(cha):
        if c >= 0: R[:, b] = np.einsum('fij,fjk->fik', R[:, c], Rl[:, b]); P[:, b] = P[:, c] + np.einsum('fij,fj->fi', R[:, c], Pl[:, b])
    return R, P


class Luoi:
    """luoi co trong so; nap khop vao clip bang ten xuong. Xuong thieu trong clip: lay tu the nghi cuc bo (giong UE)."""
    def __init__(s, f):
        d = np.load(f); s.V, s.T, s.tm = d['V'], d['T'], d['tm']; s.slot = [str(x) for x in d['slot']]
        if 'I' in d:
            s.I, s.W = d['I'], d['W']; s.ten = [str(x) for x in d['ten']]; s.cha = d['cha']; s.nghi = d['nghi']; s.max_ah = int(d['max_ah'])
            s.troi = s.I[np.arange(len(s.V)), s.W.argmax(1)]; s.i = {n: k for k, n in enumerate(s.ten)}; s.sl = np.zeros(len(s.V), int); s.sl[s.T.ravel()] = np.repeat(s.tm, 3)
            than = np.array([any(k in x for k in ('Armor', 'Body', 'Head', 'PK', 'Glove', 'Chain', 'Eye')) for x in s.slot]); s.la_than = than[s.sl]                    # dinh khong phai vai
            z = s.V[s.T][:, :, 2].mean(1); ten = np.array(s.slot)[s.tm]; s.tri_vai = np.array(['Cloth' in x for x in ten]) | (np.array(['Gold' in x for x in ten]) & (z < 112))

    def khop(s, c, R=None, P=None):
        """-> ma tran skin A[f,b,3,4] theo thu tu xuong cua luoi, va (R,P) day du"""
        R = c.R if R is None else R; P = c.P if P is None else P; F = len(R); B = len(s.ten); RR = np.empty((F, B, 3, 3)); PP = np.empty((F, B, 3)); Rn, Pn = s.nghi[:, :3, :3], s.nghi[:, :3, 3]; s.thieu = []
        for b, n in enumerate(s.ten):
            if n in c.i: RR[:, b] = R[:, c.i[n]]; PP[:, b] = P[:, c.i[n]]
            else: k = s.cha[b]; s.thieu.append(n); RR[:, b] = RR[:, k] @ (Rn[k].T @ Rn[b]); PP[:, b] = PP[:, k] + RR[:, k] @ (Rn[k].T @ (Pn[b] - Pn[k]))
        A = np.empty((F, B, 3, 4)); A[..., :3] = RR @ np.swapaxes(Rn, 1, 2); A[..., 3] = PP - np.einsum('fbij,bj->fbi', A[..., :3], Pn); return A, RR, PP

    def skin(s, A, ids=None):
        ids = np.arange(len(s.V)) if ids is None else ids; h = np.c_[s.V[ids], np.ones(len(ids))]; out = np.zeros((len(ids), 3))
        for k in range(4): out += s.W[ids, k, None] * np.einsum('vij,vj->vi', A[s.I[ids, k]], h)
        return out


def ham_toc_do(info, fps):
    """toc do khai bao -> ham v(t) cm/s. Doc so, hoac bieu thuc theo t trong toc_do_capsule_cm_s. Tra (ham, chuoi, co_khai_bao)"""
    v = info.get('toc_do_cm_s'); e = info.get('toc_do_capsule_cm_s')
    if isinstance(v, (int, float)): return (lambda t: np.full(np.shape(t), float(v))), f'{v} cm/s', True
    if isinstance(e, (int, float)): return (lambda t: np.full(np.shape(t), float(e))), f'{e} cm/s', True
    if isinstance(e, list): a = np.array(e, float); return (lambda t: np.interp(np.asarray(t) * fps, np.arange(len(a)), a)), 'bảng theo khung', True
    if isinstance(e, str) and re.fullmatch(r'[\d\s.t+\-*/^()]+', e):
        x = compile(e.replace('^', '**'), 'v', 'eval'); return (lambda t: np.nan_to_num(np.asarray(eval(x, {'__builtins__': {}}, {'t': np.asarray(t, float)}), float) * np.ones(np.shape(t)))), e, True
    return (lambda t: np.zeros(np.shape(t))), 'không khai báo', False


def quang_duong(v, n, fps, chia=20):
    t = np.arange((n - 1) * chia + 1) / fps / chia; y = v(t); s = np.r_[0, np.cumsum((y[1:] + y[:-1]) / 2) / fps / chia]; return s[::chia]


def goc_ban_le(d1, d2, truc):
    """goc gap co dau quanh truc ban le (do) va goc lech ngang ra khoi mat phang ban le"""
    d1, d2 = nrm(d1), nrm(d2); ax = nrm(truc - d1 * (truc * d1).sum(-1, keepdims=True)); g = np.cross(ax, d1)
    return np.degrees(np.arctan2((d2 * g).sum(-1), (d2 * d1).sum(-1))), np.degrees(np.arcsin(np.clip((d2 * ax).sum(-1), -1, 1)))


def khop_goi_khuyu(c):
    """{ten: (gap, lech)} cho goi va khuyu, tinh tu huong doan chi + truc ban le gan vao xuong tren. Nguon T-pose va dich A-pose dung cung dinh nghia giai phau"""
    o = {}; i, Pn, Rn = c.i, c.Pn, c.Rn
    for s, g in (('l', 1), ('r', -1)):
        a, b, d = (i[x + s] for x in ('thigh_', 'calf_', 'foot_')); tr = c.R[:, a] @ (Rn[a].T @ np.array([1., 0, 0])); o['goi_' + s] = goc_ban_le(c.P[:, b] - c.P[:, a], c.P[:, d] - c.P[:, b], tr)
        a, b, d = (i[x + s] for x in ('upperarm_', 'lowerarm_', 'hand_')); u, w = nrm(Pn[b] - Pn[a]), nrm(Pn[d] - Pn[b]); x = np.cross(u, w)
        x = nrm(x) if np.linalg.norm(x) > .08 else np.array([0, 0, -1. * g])
        o['khuyu_' + s] = goc_ban_le(c.P[:, b] - c.P[:, a], c.P[:, d] - c.P[:, b], c.R[:, a] @ (Rn[a].T @ x))
    return o


def lay_mau(c, t, vong):
    """clip nguon tai khung thuc t (mang) -> Clip nhe (R,P noi suy). vong: gap lai, cong don quang duong hong khong can vi chi dung huong va hieu"""
    n = c.n; t = np.asarray(t, float); k = np.floor(t).astype(int); f = t - k
    if vong: a, b = k % (n - 1), k % (n - 1) + 1
    else: k = np.clip(k, 0, n - 2); f = np.clip(t - k, 0, 1); a, b = k, k + 1
    if '_q' not in c.__dict__: Rl, Pl = c.cuc_bo(); c._q = R2q(Rl), Pl
    q, Pl = c._q; r = object.__new__(Clip); r.__dict__.update(c.__dict__); r.__dict__.pop('_q'); g = f[:, None, None]
    r.R, r.P = fk(c.cha, q2R(slerp(q[a], q[b], g)), Pl[a] * (1 - g) + Pl[b] * g); r.n = len(t)
    if vong: r.P = r.P + np.floor(t / (n - 1))[:, None, None] * (c.P[-1, 0] - c.P[0, 0]) * np.array([1, 1, 0])
    return r


CHI = [('upperarm_l', 'lowerarm_l'), ('lowerarm_l', 'hand_l'), ('upperarm_r', 'lowerarm_r'), ('lowerarm_r', 'hand_r'), ('thigh_l', 'calf_l'), ('calf_l', 'foot_l'), ('thigh_r', 'calf_r'), ('calf_r', 'foot_r')]
THAN = ['pelvis', 'chest', 'head', 'foot_l', 'foot_r']


def huong(c):
    """[f, doan, 3] huong don vi cua 8 doan chi"""
    return np.stack([nrm(c.p(b) - c.p(a)) for a, b in CHI], 1)


def quay_so_nghi(c, n): return c.r(n) @ c.Rn[c.i[n]].T


def json_an_toan(o):
    if isinstance(o, dict): return {str(k): json_an_toan(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [json_an_toan(v) for v in o]
    if isinstance(o, np.ndarray): return json_an_toan(o.tolist())
    if isinstance(o, (np.floating, float)): return None if not math.isfinite(o) else round(float(o), 4)
    if isinstance(o, (np.integer,)): return int(o)
    if isinstance(o, (np.bool_,)): return bool(o)
    return o
