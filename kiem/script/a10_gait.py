"""a10_gait.py -- retarget chu ky buoc tu mocap CMU sang khung nu hiep si: than theo do lech quanh dang chuan, chan khoa tuyet doi bang mo hinh cham dat."""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a10_hand import *
import a10_bvh as B
MOC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'Mocap', 'una_dinosauria_bvh') + os.sep
FPS = 30
MR = np.array([1, -1, -1.]); MP = np.array([-1, 1, 1.])                 # guong trai phai cho vector xoay / vi tri

class Cycle:
    """mot chu ky mocap: ev = (cham, cham chan kia, cham lai); first = chan cham dau tien. Pha 0 = chan TRAI cham dat, 0.5 = chan PHAI."""
    def __init__(s, clip, ev, first='L', deg=1, sm=2):
        s.O = O = B.local_track(MOC + clip + '.bvh', ev[0], ev[2], 'travel', deg, sm); n = ev[2] - ev[0]; fr = np.arange(n + 1) / n; s.ev = [e - ev[0] for e in ev]; s.first = first; s.S = {}
        s.stride = O['hip'][-1, 1] - O['hip'][0, 1]
        for k, v in O.items():
            if isinstance(v, np.ndarray): O[k] = v - (v[-1] - v[0]) * (fr - .5).reshape((-1,) + (1,) * (v.ndim - 1))
        s.v = 0
    def t(s, p):
        p = np.mod(np.asarray(p, float) - (0 if s.first == 'L' else .5), 1); a, b, c = s.ev; return np.where(p < .5, a + (b - a) * 2 * p, b + (c - b) * (2 * p - 1))
    def __call__(s, k, p):
        v = s.O[k]; t = s.t(p); return np.interp(t, np.arange(len(v)), v) if v.ndim == 1 else np.stack([np.interp(t, np.arange(len(v)), v[:, i]) for i in range(v.shape[1])], -1)
    def symv(s, k, p, m, w):                                         # tron w phan guong nua chu ky: bo khap khieng, giu mot it bat doi xung that
        return (1 - w / 2) * s(k, p) + w / 2 * s(k, np.asarray(p) + .5) * m
    def side(s, k, own, sf, w, flip=1.0):                             # tin hieu chan theo pha rieng cua chan (0 = chan do cham)
        a, b = ('Left', 0), ('Right', .5); (n, o), (n2, o2) = (a, b) if sf == '_l' else (b, a)
        x = s(n + k, np.asarray(own) + o); y = s(n2 + k, np.asarray(own) + o2); return (1 - w / 2) * x + w / 2 * y * flip

def swing_fix(u, m, a, b, da, db):                                     # duong mocap m(u) uon cho khop vi tri va van toc hai dau, giu dang giua
    e = u[1] - u[0]; ma, mb = m[0], m[-1]; dma, dmb = (m[1] - m[0]) / e, (m[-1] - m[-2]) / e
    y = m + (a - ma) * (1 - u) + (b - mb) * u; s0, s1 = da - (dma - (a - ma) + (b - mb)), db - (dmb - (a - ma) + (b - mb))
    return y + s0 * u * (1 - u)**4 - s1 * (1 - u) * u**4               # sua van toc tat nhanh ve hai dau

def spring_loop(x, w, z, reps=6):                                      # loc bac hai tuan hoan (tre + nay cua vat nang)
    N = len(x); y = x[0].copy(); v = np.zeros_like(y); out = None
    for _ in range(reps):
        out = []
        for i in range(N):
            for q in range(8): tg = x[i] + (x[(i + 1) % N] - x[i]) * q / 8; v = v + (w * w * (tg - y) - 2 * z * w * v) / (FPS * 8); y = y + v / (FPS * 8)
            out.append(y.copy())
    return np.array([out[-1]] + out[:-1])

def make_feet(cy, N, v, S, G):
    """tra ve ham foot(own_phase, sf) -> y, z, x, goc ban chan, goc mui, dang cham"""
    T = N / FPS; M = 240; out = {}
    for sf in ('_l', '_r'):
        q = np.linspace(0, 1, M + 1); f = cy.side('pitch', q, sf, G['sym']); fl = np.median(f[int(.25 * S * M):int(.6 * S * M)]); f = f - fl
        fy = cy.side('Foot', q, sf, G['sym'], MP); hy = cy.symv('hip', q + (0 if sf == '_l' else .5), np.array([-1, 1, 1.]), G['sym']); y = fy[:, 1] + hy[:, 1] - hy[:, 1].mean(); z = fy[:, 2] + hy[:, 2]; x = fy[:, 0] + (hy[:, 0] - hy[:, 0].mean())
        z0 = np.median(z[int(.25 * S * M):int(.6 * S * M)]); ws = np.array([1 - ss((p - .10 * S) / (.22 * S)) for p in q]); wl = np.array([ss((p - G.get('ho', .42) * S) / (.30 * S)) for p in q])
        c = np.where(q <= S + 3 / M, np.maximum(np.minimum(f, 0) * .42, G['strike']) * ws * (q < .34 * S) + G['off'] * np.tanh(np.maximum(f, 0) / G['off']) * wl, 0)
        out[sf] = (q, f, y, z - z0, x - x.mean(), c)
    k_ = v * T / abs(cy.stride); y0 = np.mean([o[2][0] for o in out.values()]) * k_ + G.get('ymid', 0)                   # diem cham dat theo mocap, nhan ti le sai buoc
    if not getattr(make_feet, 'quiet', 0): print('FEET mocap cham y %.3f sai buoc %.3f ti le %.3f' % (np.mean([o[2][0] for o in out.values()]), abs(cy.stride) / 2, k_))
    xc = {}; xe = {}
    def contact(p, sf):
        q, f, y, z, x, c = out[sf]; g = y0 + v * T * p; a = float(np.interp(p, q, c)); R_ = rot(X, a); piv = HEEL if a < 0 else (H['ball' + sf] - H['foot' + sf] if G.get('khop_mui') else BALL); w = V((0, g, AZ)) + rot(Z, (1 if sf == '_l' else -1) * G['toe']) @ (piv - R_ @ piv); xc[sf] = w.x; return w.y, w.z, a
    tab = {}
    for sf in out:
        q, f, y, z, x, c = out[sf]; e = 2e-3; c0, c1 = contact(0, sf), contact(S, sf); d0 = [(a - b) / e * (1 - S) for a, b in zip(contact(e, sf), c0)]; d1 = [(a - b) / e * (1 - S) for a, b in zip(c1, contact(S - e, sf))]
        u = np.linspace(0, 1, 121); p = S + u * (1 - S); g = lambda a: np.interp(p, q, a); ys = g(y); k = 1. if G.get('khop_mui') else (c0[0] - c1[0]) / (ys[-1] - ys[0])
        if G.get('in'): print('SW', sf, 'lech dau %.3f cuoi %.3f' % (c1[0] - ys[0], c0[0] - ys[-1]), 'vt can', np.round((d1[0], d0[0]), 2), 'vt nguon', np.round(((ys[1] - ys[0]) * 120, (ys[-1] - ys[-2]) * 120), 2), 'z', np.round((c1[1], c0[1], g(z)[0] + AZ, g(z)[-1] + AZ), 3), 'pitch', np.round((c1[2], c0[2], g(f)[0], g(f)[-1])))
        Y_ = swing_fix(u, ys * k, c1[0], c0[0], d1[0], d0[0]); Z_ = swing_fix(u, g(z) * G['lift'] + AZ, c1[1], c0[1], d1[1], d0[1] * .6); F_ = swing_fix(u, np.clip(g(f), -25, 110) * G.get('fk', .85), c1[2], c0[2], d1[2] * .7, d0[2] * .3); X_ = np.array(g(x)) * G['xk']; tab[sf] = (u, Y_, Z_, F_)
        # khoang ho san cua mui va got khi vung chan
        for i, uu in enumerate(u):
            R_ = rot(X, float(F_[i])); lo = min((R_ @ HEEL).z, (R_ @ (BALL + V((0, -.075, .004)))).z, (R_ @ BALL).z) + Z_[i]; need = G['clear'] * math.sin(pi * uu)**.7; Z_[i] += max(0, need - lo)
        Z_[:] = np.concatenate([[Z_[0]], np.convolve(np.pad(Z_, 6, 'reflect', reflect_type='odd'), np.hanning(15)[1:-1] / np.hanning(15).sum(), 'valid')[1:-1], [Z_[-1]]])
    for sf in out: contact(0, sf); xe[sf] = [xc[sf]]; contact(S, sf); xe[sf].append(xc[sf])
    def foot(p, sf):
        p %= 1; q, f, y, z, x, c = out[sf]; xo = float(np.interp(p, q, x)) * G['xk'] 
        if p <= S: a, b, d = contact(p, sf); return a, b, xc[sf], d, (0 if d > 0 else d), True
        u, Y_, Z_, F_ = tab[sf]; t = (p - S) / (1 - S); g = lambda a: float(np.interp(t, u, a)); d = g(F_); return g(Y_), g(Z_), G['xk'] * float(np.interp(p, q, x)) * math.sin(pi * t)**2 + xe[sf][1] * (1 - ss(t)) + xe[sf][0] * ss(t), d, (d * ss(t / .45) if d > 0 else d), False
    foot.y0 = y0; foot.vT = v * T; foot.S = S; return foot, y0

CLOTH = {}
DEV = ('pelvis', 'spine_01', 'spine_02', 'chest', 'neck', 'head')
def gait(name, N, v, S, leg, trunk, armc, G, upper, cl):
    t = np.arange(N) / N; foot, y0 = leg.feet(N, v, G) if hasattr(leg, 'feet') else make_feet(leg, N, v, S, G)
    R_ = {}
    for b in DEV:
        r = np.degrees(trunk.symv('r_' + b, t, MR, G['sym'])); m = r.mean(0); st = np.array(G['mean'][b], float); keep = np.array([1, 1 - G['sym'], 1 - G['sym']]) * G.get('keepmean', .0); R_[b] = np.radians(st + m * keep + (r - m) * np.array(G['gain'][b]))
    hip = leg.symv('hip', t, MP, G['sym']); hip = hip - hip.mean(0)
    def rvm(r): a = V(r); return Matrix.Rotation(a.length, 3, a.normalized()) if a.length > 1e-9 else I3.copy()
    def build(drop):
        ps = []
        for i in range(N):
            P = Pose(); off = V((hip[i, 0] * G['sway'], hip[i, 1] * G['surge'] + G['oy'], hip[i, 2] * G['bob'] + G['oz'] - drop[i])); s = P; s.off = off
            s.loc.update({b: rvm(R_[b][i]) for b in DEV}); s.fk(['root'] + list(DEV))
            for sf, sg, po in (('_l', 1, 0), ('_r', -1, .5)):
                y, z, xo, f, toe, ct = foot(i / N + po, sf); P.leg(sf, V((G['ax'] * sg + xo, y, z)), f, sg * G['toe'], toe, V((G['knee'] * sg, -1, 0))); P.info['ct' + sf] = (ct, f)
            ps.append(P)
        return ps
    drop = np.zeros(N); lim = G.get('ext', .9925); La = (H['calf_l'] - H['thigh_l']).length + (H['foot_l'] - H['calf_l']).length
    for it in range(30):                                              # ha hong muot de goi khong bao gio duoi het
        ps = build(drop); ext = np.array([max((P.P['foot' + sf] - P.P['thigh' + sf]).length / La + P.info['over' + sf] / La for sf in ('_l', '_r')) for P in ps]); ov = np.maximum(0, ext - lim) * La
        if ov.max() < 4e-4: break
        nd = drop + np.max([np.roll(ov, k) * w for k, w in ((-2, .5), (-1, .85), (0, 1.05), (1, .85), (2, .5))], 0); drop = np.minimum(nd * .8 + .1 * (np.roll(nd, 1) + np.roll(nd, -1)), .25)
    if G.get('in'): print('HA', name, np.round(drop * 100, 1).tolist(), 'DUOI', np.round(ext, 3).tolist())
    upper(ps, t); CLOTH[name] = cloth(ps, True, **cl)
    print('GAIT', name, 'v %.2f N %d T %.3f buoc %.3f y0 %.3f S %.2f ha hong tb %.3f max %.3f duoi chan max %.4f' % (v, N, N / FPS, v * N / FPS / 2, y0, S, drop.mean(), drop.max(), ext.max()))
    write(name, ps, True); return ps, foot

# ---------- tay ----------
SL = [None]
def sword_of(P, grip, tip, pole, clav):                                # huong kiem tu nhien theo cang tay (co tay chi gap trong mat phang canh chem)
    P.lo.pop('Sword_R', None); P.loc.pop('Sword_R', None); P.armr(grip, tip, pole, clav); P.fk(['Sword_R']); return P.P['Sword_R'].copy(), P.D['Sword_R'].copy()
def grab(P, grip, tip, pole, clav): sp, Ds = sword_of(P, grip, tip, pole, clav); hold(P, sp, Ds, ARC, SL[0], pole, clav); P.info['clav'] = clav
UL = lambda sf: (H['lowerarm' + sf] - H['upperarm' + sf]).length; FL = lambda sf: (H['hand' + sf] - H['lowerarm' + sf]).length
def unit(a): return a / np.linalg.norm(a, axis=-1, keepdims=True)
def left_arm(ps, t, armc, A):
    """tay trai tu mocap: huong bap tay, cang tay quanh huong trung binh da chinh"""
    u = armc('Leftudir', t); f = armc('Leftfdir', t); u = unit(np.array(A['u']) + (u - u.mean(0)) * A['gu']); f = unit(np.array(A['f']) + (f - f.mean(0)) * A['gf'])
    for i, P in enumerate(ps):
        cl = E3(0, A['clav'], float(-u[i, 1] * A.get('cz', 8))); P.loc['clavicle_l'] = cl; P.fk(['clavicle_l', 'upperarm_l']); S_ = P.P['upperarm_l']; E = S_ + V(u[i]) * UL('_l'); W_ = E + V(f[i]) * FL('_l'); P.arml(W_, (E - (S_ + W_) / 2), cl, A['curl'], A['tw'], A['flex'])
def right_carry(ps, t, armc, A):
    """tay phai xach kiem: vai dung im hon vi suc nang, dau kiem tre va nay theo lo xo tat dan"""
    w = armc('RightHand', t) - armc('RightArm', t); w = (w - w.mean(0)) * np.array(A['g']); N = len(ps); cl = [E3(0, A['clav'], float(-w[i, 1] * A.get('cz', 20))) for i in range(N)]
    S_ = []
    for i, P in enumerate(ps): P.loc['clavicle_r'] = cl[i]; P.fk(['clavicle_r', 'upperarm_r']); S_.append(np.array(P.P['upperarm_r']))
    S_ = np.array(S_); Sm = S_.mean(0); hand = Sm + (S_ - Sm) * np.array(A.get('follow', (1, 1, .85))) + np.array(A['base']) + w; hand = spring_loop(hand, A.get('wh', 26), .9)
    acc = (np.roll(hand, -1, 0) - 2 * hand + np.roll(hand, 1, 0)) * FPS**2; d0 = unit(np.array(A['tip'], float)); tgt = np.tile(d0, (N, 1)) - acc * np.array(A['inert']); tip = unit(spring_loop(tgt, A['ws'], A.get('zs', .45)))
    for i, P in enumerate(ps): grab(P, V(hand[i]), V(tip[i]), V(A['pole']), cl[i])
