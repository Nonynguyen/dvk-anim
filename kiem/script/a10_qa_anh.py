"""a10_qa_anh.py (Blender, Workbench) -- ve khung xau: 3 goc nhin (truoc cheo, ben, can canh cho loi) tu dinh da tinh san. Que cam = tu the doi chieu.
-- <viec.json>  [{"npz": dinh+que, "ra": tien to png}]   npz: V,T,mau(tam giac),K(kiem),KT,H(toc),HT, diem[3], que[n,2,3] (cam), que0 (xanh, xuong cua chinh clip)"""
import bpy, sys, json, math
import numpy as np
from mathutils import Vector, Matrix
job = json.load(open(sys.argv[sys.argv.index('--') + 1], encoding='utf8'))
MAU = [(.42, .46, .56), (.30, .33, .42), (.40, .58, .82), (.62, .62, .68), (.93, .74, .64), (.93, .74, .64), (.15, .25, .6), (.62, .62, .66), (.95, .82, .25), (.90, .12, .10), (.98, .50, .05), (.55, .57, .55), (.85, .68, .25)]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
mats = []
for i, c in enumerate(MAU): m = bpy.data.materials.new(str(i)); m.diffuse_color = (*c, 1); mats.append(m)
r = sc.render; r.engine = 'BLENDER_WORKBENCH'; r.resolution_x, r.resolution_y = 640, 720; r.image_settings.file_format = 'PNG'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_cavity = True; sh.show_object_outline = False; sh.show_shadows = False
w = bpy.data.worlds.new('w'); sc.world = w; sh.background_type = 'VIEWPORT'; sh.background_color = (.93, .94, .96); sc.view_settings.view_transform = 'Standard'
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.clip_end = 5000; cam.data.clip_start = 1


def luoi(V, T, m, muot=True):
    me = bpy.data.meshes.new('m'); me.from_pydata(np.asarray(V).tolist(), [], np.asarray(T).tolist())
    for x in mats: me.materials.append(x)
    me.polygons.foreach_set('material_index', np.broadcast_to(m, len(T)).astype(np.int32)); me.polygons.foreach_set('use_smooth', np.full(len(T), muot)); me.update(); o = bpy.data.objects.new('m', me); sc.collection.objects.link(o); return o


def que(Q, r_, m):
    V, T = [], []
    for a, b in Q:
        d = b - a; l = np.linalg.norm(d)
        if l < .1: continue
        z = d / l; x = np.cross(z, [0, 0, 1.] if abs(z[2]) < .9 else [1., 0, 0]); x /= np.linalg.norm(x); y = np.cross(z, x); n = len(V)
        for c in (a, b): V += [c + r_ * (math.cos(t) * x + math.sin(t) * y) for t in np.arange(6) * math.pi / 3]
        T += [(n + i, n + (i + 1) % 6, n + 6 + (i + 1) % 6) for i in range(6)] + [(n + i, n + 6 + (i + 1) % 6, n + 6 + i) for i in range(6)]
    return luoi(V, T, m, False) if V else None


def may(tam, huong, cao):
    h = Vector(huong).normalized(); cam.location = Vector(tam) + h * 900; cam.rotation_euler = h.to_track_quat('Z', 'Y').to_euler(); cam.data.ortho_scale = cao


def vua(tam, h, X, cao):
    """noi khung hinh cho du ca nguoi lan kiem"""
    M = Vector(h).normalized().to_track_quat('Z', 'Y').to_matrix(); X = (np.concatenate(X) - tam) @ np.array(M); lo, hi = X.min(0), X.max(0); can = max((hi[1] - lo[1]) * 1.08, (hi[0] - lo[0]) * 1.08 * 720 / 640); u, v = np.array(M)[:, 0], np.array(M)[:, 1]
    return (tam, cao) if max(-lo[1], hi[1]) * 2.04 <= cao and max(-lo[0], hi[0]) * 2.04 * 720 / 640 <= cao else (tam + v * (lo[1] + hi[1]) / 2 + u * (lo[0] + hi[0]) / 2, max(can, cao * .8))


XY = {}


def chieu(p, co, j, v):
    q = cam.rotation_euler.to_matrix().transposed() @ (Vector(p) - cam.location) if co else None; XY.setdefault(j['ra'], []).append([320 + q.x / cam.data.ortho_scale * 720, 360 - q.y / cam.data.ortho_scale * 720] if co else None)


for j in job:
    d = np.load(j['npz']); obs = [luoi(d['V'], d['T'], d['mau']), luoi(d['K'], d['KT'], 8), luoi(d['H'], d['HT'], 7)]; g = d['goc']; n = 13
    obs.append(luoi([[g[0] + x, g[1] + y, 0] for x in (-200, 200) for y in (-200, 200)], [(0, 2, 3), (0, 3, 1)], 11))
    obs.append(que([(np.array([g[0] + k * 25, g[1] - 200, .1]), np.array([g[0] + k * 25, g[1] + 200, .1])) for k in range(-8, 9)] + [(np.array([g[0] - 200, g[1] + k * 25, .1]), np.array([g[0] + 200, g[1] + k * 25, .1])) for k in range(-8, 9)], .25, 7))
    p = d['diem']; co = np.isfinite(p).all()
    for v, (h, lech) in enumerate((((-.55, -1, .16), (1, -.55, 0)), ((-1, -.02, .06), (0, -1, 0)))):
        o = None
        if len(d['que']): L_ = np.array(lech, float); L_ /= np.linalg.norm(L_); o = que(d['que'] + L_ * 85, 1.6, 10)
        tam = np.array([g[0], g[1], 105.]) + (np.array(lech, float) / np.linalg.norm(lech) * 40 if o else 0); tam, cao = vua(tam, h, [d['V'][::40], d['K'][::20]], 300 if o else 270); may(tam, h, cao); chieu(p, co, j, v); r.filepath = f"{j['ra']}_{v}.png"; bpy.ops.render.render(write_still=True)
        if o: bpy.data.objects.remove(o)
    c = p if co else np.array([g[0], g[1], 100.]); h = d['huong'] if 'huong' in d else (-.8, -1, .3); may(c, h, float(d['rong'])); chieu(p, co, j, 2); r.filepath = f"{j['ra']}_2.png"; bpy.ops.render.render(write_still=True)
    for o in obs:
        if o: bpy.data.objects.remove(o)
    for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)
    json.dump(XY[j['ra']], open(j['ra'] + '.json', 'w')); print('ANH', j['ra'])
