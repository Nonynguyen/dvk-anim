"""a10_check.py -- do moi khung tu ma tran FBX NHAP LAI (a10_reimport.py) tren luoi that.  blend <- Knight_*.blend ; -- <npz> <ra.json> [--fast]"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a10_hand import *
from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index('--') + 1:]; Z_ = np.load(a[0]); FAST = '--fast' in a; OUT = {}
SPEED = {'AS_Walk': lambda t, n: sc.get('AS_Walk_v', 1.8), 'AS_Run': lambda t, n: sc.get('AS_Run_v', 4.2), 'AS_IdleToWalk': lambda t, n: sc.get('AS_Walk_v', 1.8) * (t / n)**sc.get('AS_IdleToWalk_g', 1.3), 'AS_WalkToIdle': lambda t, n: sc.get('AS_Walk_v', 1.8) * (1 - t / n)**sc.get('AS_WalkToIdle_g', 2.4)}
_h = [a for a in bpy.data.actions if a.name == 'AS_SlashHeavy' and 'tien_cm' in a]
if _h: _d = np.gradient(np.array(_h[0]['tien_cm'], float)) * .3; SPEED['AS_SlashHeavy'] = lambda t, n: float(np.interp(t, np.arange(len(_d)), _d))
for _a in [x for x in bpy.data.actions if x.name.startswith('AS_Combo') and 'tien_cm' in x]: SPEED[_a.name] = lambda t, n, _d=(np.array(_a['v_cms'], float) / 100 if 'v_cms' in _a else np.gradient(np.array(_a['tien_cm'], float)) * .3): float(np.interp(t, np.arange(len(_d)), _d))
LOOP = ('AS_Idle', 'AS_IdlePlant', 'AS_Walk', 'AS_Run'); me = sk.data; nv = len(me.vertices); co = np.empty(nv * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
gn = [g.name for g in sk.vertex_groups]; idx = np.zeros((nv, 8), int); wt = np.zeros((nv, 8)); BI = {b: i for i, b in enumerate(BN)}
for v in me.vertices:
    g = sorted([(x.weight, gn[x.group]) for x in v.groups if gn[x.group] in BI], reverse=True)[:8]
    for k, (w, n) in enumerate(g): idx[v.index, k] = BI[n]; wt[v.index, k] = w
wt /= wt.sum(1, keepdims=True); dom = np.array([BN[i] for i in idx[:, 0]]); REST = np.array([np.array(ad.bones[b].matrix_local) for b in BN]); RI = np.linalg.inv(REST)
def cls(n):
    if n in HB_: return 'tay'
    if n.startswith(('skirt', 'cape', 'chain', 'star')): return 'vai'
    if n in ('lowerarm_r', 'upperarm_r', 'pauldron_r', 'clavicle_r') or n.startswith(('lowerarm_twist_01_r', 'upperarm_twist_01_r')): return 'tay_phai'
    return 'than'
C_ = np.array([cls(n) for n in dom]); FC = {k: [] for k in ('tay', 'vai', 'tay_phai', 'than')}
for p in me.polygons: FC[C_[p.vertices[0]]].append(tuple(p.vertices))
bpy.ops.import_scene.fbx(filepath=DVK+'/models/ban-tho/xuat/Weapons/SM_KiemVong.fbx'); so = [o for o in bpy.context.selected_objects if o.type == 'MESH'][0]; sv = np.array([v.co[:] for v in so.data.vertices]); sf_ = [tuple(p.vertices) for p in so.data.polygons]
FT = {s: np.where((np.isin(dom, ['foot' + s, 'ball' + s])) & (co[:, 2] < .045))[0] for s in ('_l', '_r')}
hv = None; hair = bpy.data.objects.get('SM_HairTemp')
if hair: hv = np.array([v.co[:] for v in hair.data.vertices]); hf = [tuple(p.vertices) for p in hair.data.polygons]
def ang(R): return np.degrees(np.arccos(np.clip((np.trace(R, axis1=-2, axis2=-1) - 1) / 2, -1, 1)))
for c in [k for k in Z_.files if '|' not in k]:
    names = list(Z_[c + '|b']); M = Z_[c][:, [names.index(b) for b in BN]].copy() if all(b in names for b in BN) else None; assert M is not None, 'thieu xuong'
    M[:, :, :3, :3] /= np.linalg.norm(M[:, :, :3, :3], axis=2, keepdims=True); N = len(M); T = M @ RI; D_ = T[:, :, :3, :3]; pos = M[:, :, :3, 3]; r = {'khung': N - 1}; P_ = np.concatenate([co, np.ones((nv, 1))], 1)
    r['cay_xuong_dung'] = all((PAR[b] or '') == Z_[c + '|p'][names.index(b)] for b in BN) and len(names) == len(BN); r['root_dich_cm'] = float(np.abs(pos[:, BI['root']]).max() * 100); r['root_xoay_do'] = float(ang(D_[:, BI['root']]).max()); r['dau_trung_cuoi_cm'] = float(np.linalg.norm(pos[0] - pos[-1], axis=1).max() * 100)
    if c in LOOP: v0 = pos[1] - pos[0]; v1 = pos[-1] - pos[-2]; mk = np.array([not n.startswith(('skirt', 'cape')) for n in BN]); vv = np.linalg.norm(np.diff(pos, axis=0, append=pos[1:2]), axis=2); r['nhay_van_toc_o_moi_noi_cm_khung'] = float(np.linalg.norm(v0 - v1, axis=1)[mk].max() * 100); r['nhay_van_toc_lon_nhat_giua_clip'] = float(np.linalg.norm(np.diff(pos, 2, axis=0), axis=2)[:, mk].max() * 100)
    # luoi
    V_ = np.zeros((N, nv, 3))
    for k in range(8):
        w = wt[:, k]; m = w > 0
        for f in range(N): V_[f, m] += w[m, None] * np.einsum('nij,nj->ni', T[f][idx[m, k]][:, :3], P_[m])
    # chan
    vq = Z_[c + '|v'] if c + '|v' in Z_.files else None; S_ = SPEED.get(c, lambda t, n: 0.0) if vq is None else (lambda t, n: float(np.interp(t, np.arange(len(vq)), vq))); sl = []; lo = {}; ct = {}
    for s in ('_l', '_r'):
        F = V_[:, FT[s]]; z = F[:, :, 2]; lo[s] = z.min(1); ct[s] = lo[s] < .004
        for f in range(N - 1):
            if ct[s][f] and ct[s][f + 1]:
                j = int(np.argmin(np.maximum(z[f], z[f + 1]))); d = F[f + 1, j] - F[f, j]; vm = (S_(f, N - 1) + 4 * S_(f + .5, N - 1) + S_(f + 1, N - 1)) / 6; sl.append((float(np.hypot(d[0], d[1] - vm / 30) * 100), f, s))
    r['truot_chan_moi_khung'] = {k: round(max(x[0] for x in sl if x[1] == k), 2) for k in sorted({x[1] for x in sl})} if vq is not None else None; r['truot_chan_max_cm_khung'] = max(sl)[:3] if sl else None; r['truot_chan_tb'] = float(np.mean([x[0] for x in sl])) if sl else None; r['de_giay_thap_nhat_cm'] = [round(float(lo[s].min() * 100), 2) for s in lo]; r['khung_cham'] = {s: int(ct[s].sum()) for s in ct}; r['ho_san_khi_cham_max_cm'] = round(float(max(lo[s][ct[s]].max() for s in ct if ct[s].any()) * 100), 2); r['khung_ca_hai_chan_roi_dat'] = int((~ct['_l'] & ~ct['_r']).sum())
    # khop ban le: goc gap quanh truc nghi (duong = dung chieu)
    for s in ('_l', '_r'):
        for nm, a_, b_, e_ in (('goi', 'thigh', 'calf', 'foot'), ('khuyu', 'upperarm', 'lowerarm', 'hand')):
            u = pos[:, BI[b_ + s]] - pos[:, BI[a_ + s]]; w = pos[:, BI[e_ + s]] - pos[:, BI[b_ + s]]; g = np.degrees(np.arccos(np.clip((u * w).sum(1) / np.linalg.norm(u, axis=1) / np.linalg.norm(w, axis=1), -1, 1)))
            if nm == 'goi': hx = D_[:, BI['thigh' + s]] @ np.array([1., 0, 0]); sg = -(np.cross(u, w) * hx).sum(1); sg = -sg if nm == 'goi' else sg
            else: h0 = np.array((H['lowerarm' + s] - H['upperarm' + s]).cross(H['hand' + s] - H['lowerarm' + s]).normalized()); hx = D_[:, BI['upperarm' + s]] @ h0; sg = (np.cross(u, w) * hx).sum(1)
            sgn = g * np.sign(sg); n_ = hx; r[nm + s + '_gap_do'] = [round(float(sgn.min()), 1), round(float(sgn.max()), 1)]; r[nm + s + '_quay_ban_le_max_do_khung'] = round(float(np.degrees(np.arccos(np.clip((n_[1:] * n_[:-1]).sum(1), -1, 1))).max()), 1)
    # xoan quanh truc: bap tay so voi xuong don, cang tay so voi bap tay (phan tach nghieng-xoan tu tu the nghi), doi giua hai khung khong nhay
    for s in ('_l', '_r'):
        for nm, p_, b_, e_, gh in (('bap_tay', 'clavicle', 'upperarm', 'lowerarm', 75), ('cang_tay', 'upperarm', 'lowerarm', 'hand', 90)):
            ax = (H[e_ + s] - H[b_ + s]).normalized(); t_ = np.array([twist(Matrix((D_[f, BI[p_ + s]].T @ D_[f, BI[b_ + s]]).tolist()), ax)[0] for f in range(N)]); dt_ = np.abs((np.diff(t_) + 180) % 360 - 180); k_ = int(np.abs(t_).argmax())
            r['xoan_%s%s' % (nm, s)] = dict(lon_nhat_do=round(float(t_[k_]), 1), khung=k_, doi_max_do_khung=round(float(dt_.max()), 1), dat=bool(abs(t_[k_]) <= gh and dt_.max() < 60))
    # kiem
    S = M[:, BI['Sword_R']]; tip = S[:, :3, 3] + S[:, :3, 2] * SW_TIP; r['mui_z_min_cm'] = round(float(tip[:, 2].min() * 100), 2); r['mui_dich_max_cm'] = round(float(np.linalg.norm(tip - tip[0], axis=1).max() * 100), 3); r['kiem_xoay_max_do'] = round(float(ang(np.swapaxes(S[:, :3, :3], 1, 2) @ S[0, :3, :3]).max()), 2)
    tv = np.linalg.norm(np.gradient(tip, axis=0), axis=1) * 30; r['toc_do_mui_max_ms'] = [round(float(tv.max()), 1), int(tv.argmax())]
    if c.startswith('AS_Slash'):
        i = 10 + int(tv[10:max(30, N - 25)].argmax()); mid = S[:, :3, 3] + S[:, :3, 2] * .8; vv = np.gradient(mid, axis=0); r['luoi_nhanh_nhat_khung'] = i; r['canh_lech_huong_chem_do'] = {k: round(float(np.degrees(np.arccos(min(1, abs((vv[k] / np.linalg.norm(vv[k])) @ S[k, :3, 0]) / np.sqrt(1 - ((vv[k] / np.linalg.norm(vv[k])) @ S[k, :3, 2])**2))))), 0) for k in range(i - 3, i + 4)}
    pen = []; gapmin = []; ov = {'than': [], 'vai': [], 'tay_phai': [], 'toc': []}; sz = []
    for f in range(N):
        P = Pose()
        for b in HB_ + ['Sword_R']: P.D[b] = Matrix(D_[f, BI[b]].tolist()); P.P[b] = V(pos[f, BI[b]])
        d = hand_sd(P); pen.append(float(-d.min() * 1000)); gapmin.append(float(d[ISPALM].min() * 1000)); sp = sv @ S[f, :3, :3].T + S[f, :3, 3]; sz.append(float(sp[:, 2].min() * 100))
        if not FAST:
            bs = BVHTree.FromPolygons(sp.tolist(), sf_); pl = V_[f].tolist()
            for k in ('than', 'vai', 'tay_phai'): ov[k].append(len(bs.overlap(BVHTree.FromPolygons(pl, FC[k]))))
            if hair is not None: X = M[f, BI['head']] @ RI[BI['head']]; ov['toc'].append(len(bs.overlap(BVHTree.FromPolygons((hv @ X[:3, :3].T + X[:3, 3]).tolist(), hf))))
    r['kiem_thap_nhat_cm'] = round(min(sz), 2); r['ban_tay_lun_vao_kiem_max_mm'] = [round(max(pen), 1), int(np.argmax(pen))]; r['long_tay_cach_kiem_mm'] = [round(min(gapmin), 1), round(max(gapmin), 1)]; r['cap_giao_kiem'] = {k: {i: x for i, x in enumerate(v) if x} for k, v in ov.items() if v}
    # do giat: dao ham bac 3
    for k, b in (('co_tay_phai', 'hand_r'), ('co_tay_trai', 'hand_l'), ('hong', 'pelvis'), ('dau', 'head')):
        x = pos[:, BI[b]]; x = np.concatenate([x[-4:-1], x, x[1:4]]) if c in LOOP else x; j = np.linalg.norm(np.diff(x, 3, axis=0), axis=1) * 27000; q = np.linalg.norm(np.diff(x, 2, axis=0), axis=1) * 900; r['giat_%s_m_s3' % k] = [round(float(np.sqrt((j**2).mean()))), round(float(j.max()))]; r['gia_toc_%s_max' % k] = round(float(q.max()), 1)
    r['xoay_xuong_max_do_khung'] = max((round(float(ang(np.swapaxes(D_[:-1, BI[b]], 1, 2) @ D_[1:, BI[b]]).max()), 1), b) for b in BN if b != 'Sword_R'); r['hong_z_cm'] = [round(float(x) * 100, 1) for x in pos[:, BI['pelvis'], 2]][::max(1, N // 26)]
    OUT[c] = r; print('DO', c); [print('   ', k, v) for k, v in r.items()]
def khop(a, i, b, j):                                                    # so MOI xuong o khung noi: goc quay, vi tri dau xuong
    na, nb = list(Z_[a + '|b']), list(Z_[b + '|b']); cm = [x for x in na if x in nb]; A, B_ = Z_[a][i][[na.index(x) for x in cm]], Z_[b][j][[nb.index(x) for x in cm]]; p = np.linalg.norm(A[:, :3, 3] - B_[:, :3, 3], axis=1) * 100
    ra, rb = [x[:, :3, :3] / np.linalg.norm(x[:, :3, :3], axis=1, keepdims=True) for x in (A, B_)]; g = np.degrees(2 * np.arcsin(np.clip(np.linalg.norm(ra - rb, axis=(1, 2)) / math.sqrt(8), 0, 1))); return dict(xuong=len(cm), thieu=len(na) - len(cm), goc_max_do=[round(float(g.max()), 3), cm[int(g.argmax())]], vi_tri_max_cm=[round(float(p.max()), 4), cm[int(p.argmax())]], dat=bool(g.max() < .1 and p.max() < .01))
NOI = [('AS_IdlePlant', -1, 'AS_IdlePlant', 0), ('AS_IdleToPlant', 0, 'AS_Idle', 0), ('AS_IdleToPlant', -1, 'AS_IdlePlant', 0), ('AS_PlantToIdle', 0, 'AS_IdlePlant', 0), ('AS_PlantToIdle', -1, 'AS_Idle', 0), ('AS_SlashHeavy', 0, 'AS_Idle', 0), ('AS_SlashHeavy', -1, 'AS_Idle', 0), ('AS_Jump', 0, 'AS_Idle', 0), ('AS_Jump', -1, 'AS_Idle', 0), ('AS_Idle', -1, 'AS_Idle', 0), ('AS_Walk', -1, 'AS_Walk', 0), ('AS_Run', -1, 'AS_Run', 0), ('AS_IdleToWalk', 0, 'AS_Idle', 0), ('AS_IdleToWalk', -1, 'AS_Walk', 14), ('AS_WalkToIdle', 0, 'AS_Walk', 0), ('AS_WalkToIdle', -1, 'AS_Idle', 0), ('AS_Slash', 0, 'AS_Idle', 0), ('AS_Slash', -1, 'AS_Idle', 0),
       ('AS_SlashMove', 0, 'AS_Walk', 0), ('AS_SlashMove', -1, 'AS_Walk', 0), ('AS_SlashMove', -1, 'AS_WalkToIdle', 0), ('AS_SlashMove_R', 0, 'AS_Walk', 14), ('AS_SlashMove_R', -1, 'AS_Walk', 14)]
OUT['khop_noi'] = {'%s[%d] = %s[%d]' % q: khop(*q) for q in NOI if q[0] in Z_.files and q[2] in Z_.files}
for k, v in OUT['khop_noi'].items(): print('KHOP', 'DAT' if v['dat'] else 'LOI', k, v)
json.dump(OUT, open(a[1], 'w', encoding='utf8'), ensure_ascii=False, indent=1, default=str)
