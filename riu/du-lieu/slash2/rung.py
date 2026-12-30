import bpy, numpy as np
from mathutils import Matrix
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); sc = bpy.context.scene; pb = arm.pose.bones
for o in bpy.data.objects:
    for m in o.modifiers: m.show_viewport = False
N = ['upperarm_l','lowerarm_l','hand_l','upperarm_r','lowerarm_r','hand_r','chest','head','pelvis']; Q = {n: [] for n in N}; P = {n: [] for n in N}
for i in range(208):
    sc.frame_set(i); C = pb['chest'].matrix.inverted()
    for n in N: M = pb[n].matrix if n in ('chest', 'pelvis', 'head') else C @ pb[n].matrix; Q[n].append(M.to_quaternion()); P[n].append(M.translation.copy())
def ang(a, b): return np.degrees(2 * np.arccos(min(1, abs(a.dot(b)))))
for n in N:
    q = Q[n]; v = np.array([ang(q[i], q[i + 1]) for i in range(207)]); p = np.array([list(x) for x in P[n]]); j = np.zeros(208)
    for i in range(1, 207): d1 = q[i] @ q[i - 1].inverted(); d2 = q[i + 1] @ q[i].inverted(); j[i] = ang(d1, d2)                    # doi toc do quay: giat
    a = np.r_[0, np.linalg.norm(p[2:] - 2 * p[1:-1] + p[:-2], axis=1), 0] * 100; w = np.argsort(-j)[:12]
    print(f"CK {n:11} giat TB {j.mean():5.1f} do | vi tri {a.mean():4.1f}cm | te nhat", sorted((int(x) + 24, int(j[x])) for x in w), "| ngoai cu danh TB %.1f" % j[[i for i in range(208) if min(abs(i+24-h) for h in (66,91,151))>3]].mean())
