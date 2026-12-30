"""a10_qa_trich.py (Blender) -- trich ma tran xuong the gioi MOI KHUNG va luoi da gan trong so ra .npz, de phan do chay bang numpy.
-- <viec.json>   viec = {"clip":[[fbx,npz],...], "luoi":[[fbx,npz],...]}
Don vi ra: cm, truc Blender (Z len, mat nhin -Y). M[f,b] = ma tran 4x4 co ca scale. Khong dung ham nao cua a10_check/a10_reimport."""
import bpy, sys, json, os
import numpy as np
from mathutils import Matrix
job = json.load(open(sys.argv[sys.argv.index('--') + 1], encoding='utf8'))
CM = Matrix.Scale(100, 4)


def nhap(f):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=f)
    return next((o for o in bpy.data.objects if o.type == 'ARMATURE'), None), [o for o in bpy.data.objects if o.type == 'MESH']


def tg(arm, m):
    """the gioi (m) -> cm: chi nhan phan tinh tien, giu truc xuong va scale so voi khung doi tuong"""
    s = arm.matrix_world.to_scale()[0]
    w = arm.matrix_world @ m
    r = np.array(w)
    r[:3, :3] /= s
    r[:3, 3] *= 100
    return r


for f, out in job.get('clip', []):
    arm, _ = nhap(f)
    sc = bpy.context.scene
    ac = arm.animation_data.action
    a, b = ac.frame_range
    n = int(round(b - a)) + 1
    names = [x.name for x in arm.data.bones]
    par = [names.index(x.parent.name) if x.parent else -1 for x in arm.data.bones]
    rest = np.array([tg(arm, x.matrix_local) for x in arm.data.bones])
    M = np.zeros((n, len(names), 4, 4)); O = np.zeros((n, 4, 4))
    for i in range(n):
        sc.frame_set(int(round(a)) + i)
        O[i] = np.array(arm.matrix_world)
        for j, x in enumerate(names):
            M[i, j] = tg(arm, arm.pose.bones[x].matrix)
    khoa = {}
    for l in ac.layers:
        for s in l.strips:
            for cb in s.channelbags:
                for c in cb.fcurves:
                    khoa[c.data_path.split('.')[-1]] = max(khoa.get(c.data_path.split('.')[-1], 0), len(c.keyframe_points))
    np.savez(out, ten=names, cha=par, nghi=rest, M=M, O=O, fps=sc.render.fps / sc.render.fps_base, dai=[a, b], so_goc=len([p for p in par if p < 0]), so_khoa=json.dumps(khoa), so_action=len(bpy.data.actions), tep=f)
    print('TRICH', os.path.basename(f), n, 'khung', len(names), 'xuong')

for f, out in job.get('luoi', []):
    arm, ms = nhap(f)
    ms = [o for o in ms if not o.name.startswith('UCX')]
    o = max(ms, key=lambda x: len(x.data.vertices)); me = o.data
    me.calc_loop_triangles()
    T = np.array([t.vertices[:] for t in me.loop_triangles], dtype=np.int32); tm = np.array([t.material_index for t in me.loop_triangles], dtype=np.int16)
    mw = np.array(o.matrix_world); V = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3)
    V = (V @ mw[:3, :3].T + mw[:3, 3]) * 100
    d = dict(V=V, T=T, tm=tm, slot=[m.name for m in me.materials])
    if arm:
        names = [x.name for x in arm.data.bones]
        g = [names.index(x.name) if x.name in names else -1 for x in o.vertex_groups]
        I = np.zeros((len(V), 4), np.int32); W = np.zeros((len(V), 4)); mx = 0
        for v in me.vertices:
            q = sorted(((e.weight, g[e.group]) for e in v.groups if g[e.group] >= 0), reverse=True)
            mx = max(mx, len([1 for x in q if x[0] > 1e-4]))
            for k, (w, b) in enumerate(q[:4]): I[v.index, k] = b; W[v.index, k] = w
        W /= np.maximum(W.sum(1, keepdims=True), 1e-9)
        d.update(ten=names, cha=[names.index(x.parent.name) if x.parent else -1 for x in arm.data.bones], nghi=np.array([tg(arm, x.matrix_local) for x in arm.data.bones]), I=I, W=W, max_ah=mx)
    np.savez(out, **d)
    print('LUOI', os.path.basename(f), len(V), len(T))
