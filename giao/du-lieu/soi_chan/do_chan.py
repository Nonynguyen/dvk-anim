"""Measure legs/feet/torso. blender -b --factory-startup FILE.blend -P do_chan.py -- [outname]
Writes <outname>.npz/.csv next to this script and prints a summary. Read only on the blend.
Depth = how far (cm) a vertex of one leg is inside the outer envelope of the other leg (radial envelope around each bone
axis rebuilt from the deformed mesh each frame; foot = convex hull), minus nothing; rest pose value printed as baseline. BVH = crossing triangle pairs."""
import bpy, bmesh, sys, os, math, csv, numpy as np
from mathutils import Matrix as Mx, Vector as V
from mathutils.bvhtree import BVHTree
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, A[0] if A else 'do')
arm = bpy.data.objects['Armature']; sk = bpy.data.objects['SK_NuHiepSi']; sc = bpy.context.scene; bs = arm.pose.bones
for o in bpy.data.objects:
    if o not in (arm, sk): o.hide_viewport = True
nm = [g.name for g in sk.vertex_groups]; me = sk.data; nv = len(me.vertices)
dom = [None] * nv
for v in me.vertices:
    g = max(v.groups, key=lambda g: g.weight, default=None); dom[v.index] = nm[g.group] if g else ''
mt = [m.name for m in me.materials]; LEG = {'thigh': ('thigh', 'thigh_twist_01', 'thigh_half'), 'calf': ('calf', 'calf_half'), 'foot': ('foot', 'ball')}
okv = np.zeros(nv, bool); me.calc_loop_triangles(); tri = np.array([t.vertices[:] for t in me.loop_triangles]); tm = np.array([t.material_index for t in me.loop_triangles])
good = np.isin(tm, [i for i, m in enumerate(mt) if m.startswith('Body') or m.startswith('ArmorLower') or m in ('xBody', 'xArmorLower')])
okv[tri[good].ravel()] = True
IX = {}; TR = {}
for s in 'lr':
    allv = []
    for p, ns in LEG.items():
        names = {n + '_' + s for n in ns}; IX[p + s] = np.array([i for i in range(nv) if okv[i] and dom[i] in names]); allv.append(IX[p + s])
    m = np.zeros(nv, bool); m[np.concatenate(allv)] = True; t = tri[good]; TR[s] = t[m[t].all(1)]
IX['torso'] = np.array([i for i in range(nv) if dom[i] in ('spine_01', 'spine_02', 'chest') and mt and True])
REST = {b.name: b.matrix_local.copy() for b in arm.data.bones}; RI = {n: REST[n].to_3x3().inverted() for n in REST}
NU, NT = 24, 24
def frame3(a, b, hint):
    y = b - a; L = np.linalg.norm(y); y = y / L; x = hint - y * (hint @ y); x /= np.linalg.norm(x); return y, x, np.cross(x, y), L
def cyl(P, a, F): y, x, z, L = F; d = P - a; u = d @ y / L; p, q = d @ x, d @ z; return u, np.hypot(p, q), (np.arctan2(q, p) / (2 * np.pi) % 1)
def env(P, a, F):
    u, r, th = cyl(P, a, F); E = np.zeros((NU, NT)); k = (u > 0) & (u < 1); iu = (u[k] * NU).astype(int); it = (th[k] * NT).astype(int) % NT; np.maximum.at(E, (iu, it), r[k])
    for _ in range(3):                                   # fill empty bins from neighbours
        z = E == 0
        if not z.any(): break
        n = np.max([np.roll(E, 1, 1), np.roll(E, -1, 1), np.vstack([E[1:], E[-1:]]), np.vstack([E[:1], E[:-1]])], 0); E[z] = n[z]
    return E
def dep(P, a, F, E): u, r, th = cyl(P, a, F); k = (u > .0) & (u < 1); d = np.full(len(P), -9.); d[k] = E[(u[k] * NU).astype(int), (th[k] * NT).astype(int) % NT] - r[k]; return d
def hull(P):
    bm = bmesh.new(); [bm.verts.new(p) for p in P]; r = bmesh.ops.convex_hull(bm, input=bm.verts); fs = [f for f in bm.faces]; c = P.mean(0); N, D = [], []
    for f in fs:
        n = np.array(f.normal[:]) if f.normal.length > .5 else None
        if n is None: continue
        q = np.array(f.verts[0].co[:]); n = n if (c - q) @ n < 0 else -n; N.append(n); D.append(n @ q)
    bm.free(); return np.array(N), np.array(D)
def seg(a, b, c, d):
    u, v, w = b - a, d - c, a - c; A_, B_, C_, D_, E_ = u @ u, u @ v, v @ v, u @ w, v @ w; best = 9
    s = np.linspace(0, 1, 41)[:, None]; P, Q = a + u * s, c + v * s; return np.linalg.norm(P[:, None] - Q[None], axis=-1).min()
def ang(a, b): return math.degrees(math.atan2(a.cross(b).length, a.dot(b)))
def sang(a, b, ax): a = a - ax * a.dot(ax); b = b - ax * b.dot(ax); return math.degrees(math.atan2(a.cross(b).dot(ax), a.dot(b)))
FW, UP = V((0, -1, 0)), V((0, 0, 1))
def measure():
    dg = bpy.context.evaluated_depsgraph_get(); ev = sk.evaluated_get(dg); m = ev.to_mesh(); C = np.empty(nv * 3, np.float32); m.vertices.foreach_get('co', C); C = C.reshape(-1, 3).astype(float); ev.to_mesh_clear(); R = {}
    H = {n: np.array(bs[n].matrix.translation[:]) for n in ('pelvis', 'spine_01', 'chest', 'neck', 'thigh_l', 'thigh_r', 'calf_l', 'calf_r', 'foot_l', 'foot_r', 'ball_l', 'ball_r')}
    G = {n: bs[n].matrix.to_3x3() @ RI[n] for n in bs.keys()}        # global rotation relative to rest
    EN = {}
    for s in 'lr':
        for p, a, b in (('thigh', 'thigh_', 'calf_'), ('calf', 'calf_', 'foot_')): F = frame3(H[a + s], H[b + s], np.array((G[a + s] @ FW)[:])); EN[p + s] = (H[a + s], F, env(C[IX[p + s]], H[a + s], F))
        EN['foot' + s] = hull(C[IX['foot' + s]])
    for a, b in (('l', 'r'), ('r', 'l')):
        for p in LEG:
            for q in LEG:
                P = C[IX[p + a]]; e = EN[q + b]; d = (dep(P, *e) if q != 'foot' else (e[1][None] - P @ e[0].T).min(1)); k = f'{p}-{q}' if a == 'l' else f'{q}-{p}'; R['D_' + k] = max(R.get('D_' + k, -9), float(d.max()) * 100)
    for k in list(R): R[k] = max(0, R[k])
    t = [BVHTree.FromPolygons(C.tolist(), TR[s].tolist()) for s in 'lr']; R['bvh'] = len(t[0].overlap(t[1]))
    for p, a, b in (('thigh', 'thigh_', 'calf_'), ('calf', 'calf_', 'foot_')):
        for q, c, d in (('thigh', 'thigh_', 'calf_'), ('calf', 'calf_', 'foot_')): R[f'seg_{p}-{q}'] = seg(H[a + 'l'], H[b + 'l'], H[c + 'r'], H[d + 'r']) * 100
    R['ankles'] = np.linalg.norm(H['foot_l'] - H['foot_r']) * 100; pf, pr, pu = G['pelvis'] @ FW, G['pelvis'] @ V((-1, 0, 0)), G['pelvis'] @ UP; vh = lambda a: V(a.tolist())
    td = np.zeros(3)
    F = frame3(H['pelvis'], H['neck'], np.array(pf[:])); E = env(C[IX['torso']], H['pelvis'], F)
    for s in 'lr':
        sg = -1 if s == 'l' else 1; T = (vh(H['calf_' + s]) - vh(H['thigh_' + s])).normalized(); K = (vh(H['foot_' + s]) - vh(H['calf_' + s])).normalized()
        R['hipflex_' + s] = math.degrees(math.atan2(T.dot(pf), -T.dot(pu))); R['hipabd_' + s] = math.degrees(math.asin(max(-1, min(1, T.dot(pr) * sg)))); R['knee_' + s] = ang(T, K)
        tf = G['thigh_' + s] @ FW; kp = K - T * K.dot(T); hinge = (G['thigh_' + s] @ V((1, 0, 0))); R['kneesigned_' + s] = math.degrees(math.atan2(-K.dot((tf - T * tf.dot(T)).normalized()), K.dot(T)))   # + = natural
        R['kneetwist_' + s] = sang(tf, -kp, T) if kp.length > .2 else 0.     # bend plane vs kneecap (mesh front of thigh)
        R['calfthigh_' + s] = sang(G['thigh_' + s] @ (REST['calf_' + s].to_3x3() @ V((1, 0, 0))), G['calf_' + s] @ (REST['calf_' + s].to_3x3() @ V((1, 0, 0))), K)
        toe = G['foot_' + s] @ FW; cf = G['calf_' + s] @ FW; R['toe_calf_' + s] = sang(cf, toe, K)          # foot yaw about shin vs kneecap/shin front
        kd = -kp; R['toe_bend_' + s] = sang(kd, toe, K) if kp.length > .2 else 0.
        R['plantar_' + s] = 90 - ang(toe, -K) if True else 0; R['ankle_tot_' + s] = math.degrees((G['calf_' + s].inverted() @ G['foot_' + s]).to_quaternion().angle)
        # hip twist: thigh front vs pelvis front carried by minimal swing
        dn = G['pelvis'] @ (REST['thigh_' + s].to_3x3() @ V((0, 1, 0))); q = dn.rotation_difference(T); R['hiptwist_' + s] = sang(q @ pf, tf, T)
        Z = C[IX['foot' + s]]; R['footmin_' + s] = Z[:, 2].min() * 100; R['kneez_' + s] = C[IX['calf' + s]][:, 2].min() * 100
        R['torso_' + s] = max(0, float(max(dep(C[IX['calf' + s]], H['pelvis'], F, E).max(), dep(C[IX['foot' + s]], H['pelvis'], F, E).max())) * 100)
        for n, h in (('ank', 'foot_'), ('bal', 'ball_')): [R.__setitem__(f'{n}{c}_{s}', H[h + s][i]) for i, c in enumerate('xyz')]
        R['yawpel_foot_' + s] = sang(pf, toe, UP)
    sp = [G[n].to_quaternion() for n in ('pelvis', 'spine_01', 'spine_02', 'chest', 'neck')]
    for a, b, n in zip(sp, sp[1:], ('spine1', 'spine2', 'chest', 'neck')): R['rel_' + n] = math.degrees((a.inverted() @ b).angle); R['rel_' + n] = min(R['rel_' + n], 360 - R['rel_' + n])
    R['lean'] = ang(G['chest'] @ UP, UP); R['leanpel'] = ang(pu, UP); R['pelx'], R['pely'], R['pelz'] = H['pelvis']; q = {n: G[n].to_quaternion() for n in ('pelvis', 'chest', 'thigh_l', 'thigh_r', 'calf_l', 'calf_r', 'foot_l', 'foot_r')}; return R, q, {s: C[IX['foot' + s]] for s in 'lr'}
arm.data.pose_position = 'REST'; bpy.context.view_layer.update(); R0, _, _ = measure(); arm.data.pose_position = 'POSE'
f0, f1 = sc.frame_start, sc.frame_end; T = []; pq = None; pc = None
for f in range(f0, f1 + 1):
    sc.frame_set(f); R, q, ft = measure(); R['f'] = f
    for n in q:
        a = math.degrees((pq[n].inverted() @ q[n]).angle) if pq else 0; R['dr_' + n] = min(a, 360 - a)
    for s in 'lr':                                       # slide of the sole vertices within 1.5 cm of the floor in both frames
        k = (ft[s][:, 2] < .015) & (pc[s][:, 2] < .015) if pc else np.zeros(1, bool); R['slide_' + s] = float(np.linalg.norm((ft[s] - pc[s])[k][:, :2], axis=1).mean() * 100) if k.any() else 0.; R['contact_' + s] = int(k.sum())
    pq, pc = q, ft; T.append(R)
K = ['f'] + [k for k in T[0] if k != 'f']; X = {k: np.array([r[k] for r in T], float) for k in K}; np.savez(OUT + '.npz', **X); w = csv.writer(open(OUT + '.csv', 'w', newline='')); w.writerow(K); [w.writerow([round(r[k], 3) for k in K]) for r in T]
fr = X['f'].astype(int)
def runs(m):
    o = []; m = np.append(m, False); s = None
    for i, b in enumerate(m):
        if b and s is None: s = i
        if not b and s is not None: o.append((s, i - 1)); s = None
    return o
def rep(t, v, m): print(f'\n## {t}'); [print(f'   {fr[a]}-{fr[b]}  peak {v[a:b + 1][np.abs(v[a:b + 1]).argmax()]:.1f} @ {fr[a + np.abs(v[a:b + 1]).argmax()]}') for a, b in runs(m)] or print('   none')
print('REST:', {k: round(v, 1) for k, v in R0.items() if k[:2] in ('D_', 'se', 'bv', 'hi', 'kn', 'to', 'pl', 'an', 'fo', 'ca', 'yaw')})
for k in [k for k in K if k.startswith('D_')]: b = R0[k]; rep(f'depth {k[2:]} (L-R) cm over rest {b:.1f}', X[k] - b, X[k] - b > 1.0)
rep('BVH crossing tris over rest', X['bvh'], X['bvh'] > R0['bvh'] + 5)
for s in 'lr':
    for k, lo, hi in (('hipflex', -30, 120), ('hipabd', -25, 50), ('kneesigned', -2, 145), ('kneetwist', -20, 20), ('hiptwist', -45, 45), ('toe_calf', -35, 35), ('plantar', -30, 55), ('ankle_tot', 0, 55)): v = X[k + '_' + s]; rep(f'{k}_{s} outside {lo}..{hi}', v, (v < lo) | (v > hi))
    rep(f'foot below floor {s} (cm)', X['footmin_' + s], X['footmin_' + s] < -.5); rep(f'knee/shin below floor {s}', X['kneez_' + s], X['kneez_' + s] < -.5); rep(f'slide {s} cm/frame > .6', X['slide_' + s], X['slide_' + s] > .6); rep(f'calf/foot into torso {s} cm', X['torso_' + s], X['torso_' + s] > 1)
    for n in ('thigh_', 'calf_', 'foot_'): rep(f'rot step {n}{s} > 15 deg/frame', X['dr_' + n + s], X['dr_' + n + s] > 15)
for n in ('pelvis', 'chest'): rep(f'rot step {n} > 12', X['dr_' + n], X['dr_' + n] > 12)
for n in ('spine1', 'spine2', 'chest', 'neck'): rep(f'joint {n} > 30', X['rel_' + n], X['rel_' + n] > 30)
print('\nDONE', OUT)
