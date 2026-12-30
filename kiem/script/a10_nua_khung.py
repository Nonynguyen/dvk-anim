"""a10_nua_khung.py -- do vi tri xuong o NUA khung sau khi nhap lai FBX. blender -b --factory-startup -P ... -- <fbx>...
curve = noi suy duong euler trong FBX; slerp = noi suy quaternion cuc bo giua hai khung nguyen (cach UE phat). In z nho nhat (cm) cua mui / co chan, do lech voi trung binh hai khung nguyen, buoc euler lon nhat."""
import bpy, sys, numpy as np
from mathutils import Matrix
for f in sys.argv[sys.argv.index('--') + 1:]:
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    bpy.ops.import_scene.fbx(filepath=f); arm = next(o for o in bpy.context.selected_objects if o.type == 'ARMATURE'); a = arm.animation_data.action; n = int(round(a.frame_range[1] - a.frame_range[0])); f0 = a.frame_range[0]; sc = bpy.context.scene; pb = arm.pose.bones; F = ['ball_l', 'ball_r', 'foot_l', 'foot_r']; order = [b.name for b in pb]
    def at(t): sc.frame_set(int(f0 + t), subframe=(f0 + t) % 1); bpy.context.view_layer.update(); return {b.name: b.matrix.copy() for b in pb}
    I = [at(i) for i in range(n + 1)]; W = arm.matrix_world; u = 100. if W.to_scale().x * (W @ I[0]['head']).to_translation().z < 10 else 1.; z = lambda M, b: (W @ M[b]).to_translation().z * u
    loc = lambda M: {b.name: ((M[b.parent.name].inverted() if b.parent else Matrix()) @ M[b.name]).decompose()[:2] for b in pb}; L = [loc(M) for M in I]; r = {}
    for i in range(n):
        H = at(i + .5); G = {}
        for b in pb: p0, q0 = L[i][b.name]; p1, q1 = L[i + 1][b.name]; q1 = q1 if q0.dot(q1) >= 0 else -q1; m = Matrix.Translation(p0.lerp(p1, .5)) @ q0.slerp(q1, .5).to_matrix().to_4x4(); G[b.name] = (G[b.parent.name] if b.parent else Matrix()) @ m
        for b in F: m = min(z(I[i], b), z(I[i + 1], b)); r.setdefault(b, []).append((round(z(H, b) - m, 1), round(z(G, b) - m, 1), i))
    st = [0, '', 0]
    for l in a.layers:
        for s in l.strips:
            for cb in s.channelbags:
                for fc in cb.fcurves:
                    if 'rotation' in fc.data_path and '"' in fc.data_path and len(fc.keyframe_points) > 1: v = np.array([k.co.y for k in fc.keyframe_points]); d = np.abs(np.diff(v)); k = int(d.argmax()); st = max(st, [round(float(d[k]), 2), fc.data_path.split('"')[1], k])
    zm = lambda k: {b: min((round(z(M, b) * 1., 1), i) for i, M in k) for b in ('ball_l', 'ball_r')}; HH = []
    for i in range(n):
        G = {}
        for b in pb: p0, q0 = L[i][b.name]; p1, q1 = L[i + 1][b.name]; q1 = q1 if q0.dot(q1) >= 0 else -q1; G[b.name] = (G[b.parent.name] if b.parent else Matrix()) @ (Matrix.Translation(p0.lerp(p1, .5)) @ q0.slerp(q1, .5).to_matrix().to_4x4())
        HH.append((i + .5, G))
    print('MUI z tuyet doi: khung nguyen', zm(list(enumerate(I))), 'nua khung', zm(HH))
    print('NUA', f.split('/')[-1], {b: ('curve %.1f k%d' % min((x[0], x[2]) for x in v), 'slerp %.1f k%d' % min((x[1], x[2]) for x in v)) for b, v in r.items()}, 'buoc xoay lon nhat', st)
