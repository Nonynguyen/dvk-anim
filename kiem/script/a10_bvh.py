"""a10_bvh.py -- doc BVH (chi du lieu van ban, chi can numpy) va tach chu ky buoc.
Quy uoc ra: he Blender (Z len), nhan vat nhin -Y, ben trai = +X, met. D = xoay so voi tu the 0 cua BVH (truc song song the gioi)."""
import numpy as np
CV = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)             # BVH: Y len, nhin +Z
U = .056444                                                          # don vi CMU -> met (1/0.45 inch)
def load(p):
    L = open(p, encoding='latin1').read().split('\n'); J = []; st = []; i = ch = 0
    while not L[i].strip().startswith('MOTION'):
        t = L[i].split(); i += 1
        if not t: continue
        if t[0] in ('ROOT', 'JOINT', 'End'): J.append(dict(n=t[1] if t[0] != 'End' else J[st[-1]]['n'] + '_end', p=st[-1] if st else -1, c=[], i=ch))
        elif t[0] == '{': st.append(len(J) - 1)
        elif t[0] == '}': st.pop()
        elif t[0] == 'OFFSET': J[st[-1]]['o'] = np.array([float(x) for x in t[1:4]])
        elif t[0] == 'CHANNELS': J[st[-1]]['c'] = t[2:]; J[st[-1]]['i'] = ch; ch += int(t[1])
    n = int(L[i + 1].split()[1]); dt = float(L[i + 2].split()[2])
    return J, np.array([[float(y) for y in x.split()] for x in L[i + 3:i + 3 + n] if x.strip()]), dt
def _R(ax, d):
    a = np.radians(d); c, s = np.cos(a), np.sin(a); o = np.zeros((len(a), 3, 3)); i = 'XYZ'.index(ax); j, k = (i + 1) % 3, (i + 2) % 3
    o[:, i, i] = 1; o[:, j, j] = c; o[:, k, k] = c; o[:, j, k] = -s; o[:, k, j] = s; return o
def fk(J, M):
    n = len(M); P, Q = {}, {}
    for k, j in enumerate(J):
        r = np.tile(np.eye(3), (n, 1, 1)); o = np.tile(j['o'], (n, 1))
        for a, c in enumerate(j['c']):
            v = M[:, j['i'] + a]
            if c.endswith('position'): o[:, 'XYZ'.index(c[0])] += v
            else: r = r @ _R(c[0], v)
        if j['p'] < 0: P[k], Q[k] = o, r
        else: P[k] = P[j['p']] + np.einsum('nij,nj->ni', Q[j['p']], o); Q[k] = Q[j['p']] @ r
    nm = [j['n'] for j in J]
    return {nm[k]: P[k] @ CV.T * U for k in P}, {nm[k]: CV @ Q[k] @ CV.T for k in Q}
def log(R):                                                          # ma tran -> vector xoay
    c = np.clip((np.trace(R, axis1=-2, axis2=-1) - 1) / 2, -1, 1); a = np.arccos(c); s = np.where(a < 1e-6, .5, a / (2 * np.sin(np.maximum(a, 1e-6))))
    return np.stack([R[..., 2, 1] - R[..., 1, 2], R[..., 0, 2] - R[..., 2, 0], R[..., 1, 0] - R[..., 0, 1]], -1) * s[..., None]
def rz(y):
    c, s = np.cos(y), np.sin(y); o = np.zeros(np.shape(y) + (3, 3)); o[..., 0, 0] = c; o[..., 1, 1] = c; o[..., 0, 1] = -s; o[..., 1, 0] = s; o[..., 2, 2] = 1; return o
def smooth(x, w):                                                    # Hann, giu bien
    if w < 2: return x
    k = np.hanning(2 * w + 1); k /= k.sum(); y = np.pad(x, [(w, w)] + [(0, 0)] * (x.ndim - 1), 'edge'); return np.stack([np.convolve(y[:, i], k, 'valid') for i in range(y.shape[1])], 1) if x.ndim > 1 else np.convolve(y, k, 'valid')
CHAIN = [('pelvis', 'Hips', None), ('spine_01', 'LowerBack', 'Hips'), ('spine_02', 'Spine', 'LowerBack'), ('chest', 'Spine1', 'Spine'), ('neck', 'Neck1', 'Spine1'), ('head', 'Head', 'Neck1')]
def local_track(path, s0, s1, heading='travel', deg=1, sm=2):
    """Tin hieu trong khung huong di cua doan [s0, s1]: vector xoay cuc bo tung dot than, vi tri tuong doi hong. Loc nhe +-sm mau 120 Hz."""
    J, M, dt = load(path); P, Q = fk(J, M); n = len(M); pad = 12; a, b = max(1, s0 - pad), min(n, s1 + pad + 1); T0 = {k: Q[k][0] for k in Q}
    P = {k: v[a:b] for k, v in P.items()}; Q = {k: v[a:b] for k, v in Q.items()}; h = P['Hips']; t = np.arange(b - a); W = slice(s0 - a, s1 - a + 1)
    if heading == 'travel': v = np.gradient(smooth(h, 10), axis=0); y = np.unwrap(np.arctan2(v[:, 0], -v[:, 1])); y = np.polyval(np.polyfit(t[W], y[W], deg), t)
    else: q = Q['Hips']; y = np.unwrap(np.arctan2(-q[:, 0, 1] * -1, q[:, 1, 1])); y = np.full(len(t), y[W].mean() if heading == 'mean' else -np.arctan2(q[W][0][0, 1], q[W][0][1, 1]))
    Ri = rz(-y); loc = lambda k: np.einsum('nij,nj->ni', Ri, P[k] - h); O = dict(dt=dt)
    dh = np.einsum('nij,nj->ni', Ri, np.gradient(h, axis=0)); path_ = np.cumsum(dh, 0); O['hip'] = np.concatenate([path_[:, :2] - path_[W][0, :2], h[:, 2:]], 1)
    for tn, c, p in CHAIN:
        r = Ri @ Q[c] if p is None else np.swapaxes(Q[p], 1, 2) @ Q[c]
        if tn in ('neck', 'head'): r = r @ (T0[p].T @ T0[c]).T                # bu goc co/dau cua khung T
        O['r_' + tn] = log(r)
    for s in ('Left', 'Right'):
        for k in ('UpLeg', 'Leg', 'Foot', 'ToeBase', 'Arm', 'ForeArm', 'Hand'): O[s + k] = loc(s + k)
        f = O[s + 'ToeBase'] - O[s + 'Foot']; O[s + 'pitch'] = np.degrees(np.unwrap(np.arctan2(-f[:, 2], -f[:, 1]))); O[s + 'yaw'] = np.degrees(np.unwrap(np.arctan2(f[:, 0], -f[:, 1])))
        u, w = O[s + 'ForeArm'] - O[s + 'Arm'], O[s + 'Hand'] - O[s + 'ForeArm']; O[s + 'udir'] = u / np.linalg.norm(u, axis=1)[:, None]; O[s + 'fdir'] = w / np.linalg.norm(w, axis=1)[:, None]; O[s + 'toez'] = P[s + 'ToeBase'][:, 2]; O[s + 'ankz'] = P[s + 'Foot'][:, 2]
    O['handR'] = log(Ri @ Q['RightHand'])
    O = {k: (smooth(v, sm)[W] if k != 'dt' else v) for k, v in O.items()}; O['hipH'] = float(np.median(O['hip'][:, 2])); return O
def events(O):
    """khung cham/roi dat tung chan: van toc co chan so voi dat."""
    r = {}
    for s in ('Left', 'Right'):
        g = O[s + 'Foot'][:, 1] + O['hip'][:, 1]; v = -np.gradient(g) / O['dt']; vm = -(O['hip'][-1, 1] - O['hip'][0, 1]) / (len(g) * O['dt'])
        toe = O[s + 'ToeBase'][:, 1] + O['hip'][:, 1]; vt = -np.gradient(toe) / O['dt']
        on = [i for i in range(3, len(v) - 1) if v[i] < .55 * vm <= v[i - 1]]; off = [i for i in range(3, len(vt) - 1) if vt[i] >= .55 * vm > vt[i - 1]]; r[s] = (on, off)
    return r, vm
