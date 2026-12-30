"""Do xuyen: so cap tam giac tay/than, can/than cat nhau moi khung (luoi that sau khi bien dang)"""
import bpy, numpy as np
from mathutils.bvhtree import BVHTree
sc = bpy.context.scene; sk = bpy.data.objects['SK_NuHiepSi']; ax = bpy.data.objects['SM_RiuVong']; me = sk.data; gn = [g.name for g in sk.vertex_groups]; N = len(me.vertices); dom = np.array([max(v.groups, key=lambda g: g.weight).group if v.groups else -1 for v in me.vertices])
mt = [m.name for m in me.materials]; F = [(p.vertices[:], mt[p.material_index]) for p in me.polygons]; nm = lambda f: {gn[dom[i]] for i in f}
TH = {'pelvis', 'spine_01', 'spine_02', 'chest', 'neck', 'head'}; than = [f for f, m in F if m != 'Cloth' and nm(f) <= TH]; tay = {s: [f for f, m in F if m != 'Cloth' and all(n in ('lowerarm_' + s, 'hand_' + s) or n.split('_')[0] in ('index', 'middle', 'ring', 'pinky', 'thumb') and n[-1] == s for n in nm(f))] for s in 'lr'}
dui = [f for f, m in F if m != 'Cloth' and nm(f) <= {'thigh_l', 'thigh_r', 'calf_l', 'calf_r'}]
print('CK mat', len(than), {s: len(v) for s, v in tay.items()}); O = {k: [] for k in ('tayT-than', 'tayP-than', 'tayT-dui', 'tayP-dui', 'can-than', 'can-dui')}; HD = []
for i in range(50, 100):
    sc.frame_set(i); ev = sk.evaluated_get(bpy.context.evaluated_depsgraph_get()); co = np.empty(N * 3, 'f'); ev.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3); M = np.array(sk.matrix_world); co = co @ M[:3, :3].T + M[:3, 3]; T = lambda f: BVHTree.FromPolygons(co.tolist(), f); B = {'than': T(than), 'dui': T(dui), 'tayT': T(tay['l']), 'tayP': T(tay['r'])}
    B['can'] = BVHTree.FromPolygons([ax.matrix_world @ v.co for v in ax.data.vertices], [p.vertices[:] for p in ax.data.polygons])
    for k in O: a, b = k.split('-'); O[k].append(len(B[a].overlap(B[b])))
    HD.append(list(ax.matrix_world @ __import__('mathutils').Vector((0, 0, .27))))
for k, v in O.items(): print('CK', k, sum(x > 0 for x in v), 'khung', v)
HD = np.array(HD); sp = np.linalg.norm(np.diff(HD, axis=0), axis=1) * 30; print('CK toc do dau riu m/s', sp.round().astype(int).tolist()); print('CK ban kinh quet', np.ptp(HD[17:25], axis=0).round(2))
