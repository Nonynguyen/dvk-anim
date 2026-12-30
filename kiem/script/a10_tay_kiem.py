"""a10_tay_kiem.py -- ep tay cam kiem sat nguoi. Phep chinh = 3 goc xoay (vai, khuyu, co tay) tinh tai AS_Idle khung 0, luu trong he xuong cha, nhan len moi dang.
Cung cong thuc voi FDVKNode_FloorLift trong DVKAnimInstance.cpp. Dung: K = hieu_chinh(arm); ap(arm, K, w)."""
import bpy, math
from mathutils import Vector as V, Quaternion, Matrix
DANG, TRUOC, KHUYU, MUI, XOAY = 19., -5., 17., 4., 12.                   # do: canh tay dang ngang, dua ra sau, khuyu gap, nang mui kiem, xoay kiem cho chuoi tranh ao choang
GAN, XA = 8., 40.                                                         # do lech so voi AS_Idle: duoi GAN chinh du, tren XA khong chinh
def R(arm, b): return arm.pose.bones[b].matrix.to_quaternion()
def P(arm, b): return arm.pose.bones[b].head.copy()
def loc(arm, b): return R(arm, arm.pose.bones[b].parent.name).inverted() @ R(arm, b)
def lech(arm, K):
    a = 0.
    for q, b in zip(K['goc'], ('upperarm_r', 'lowerarm_r')): t = math.degrees((q.inverted() @ loc(arm, b)).angle); a = max(a, min(t, 360 - t))
    return a
def trong_so(arm, K): x = max(0, min(1, (lech(arm, K) - GAN) / (XA - GAN))); return 1 - x * x * (3 - 2 * x)
def hieu_chinh(arm, dang=DANG, truoc=TRUOC, khuyu=KHUYU, mui=MUI, xoay=XOAY):       # goi khi arm dang o AS_Idle khung 0
    u, l, h = P(arm, 'upperarm_r'), P(arm, 'lowerarm_r'), P(arm, 'hand_r'); A = (l - u).normalized(); B = (h - l).normalized(); tan = lambda d: math.tan(math.radians(d))
    A1 = V((-tan(dang), -tan(truoc), -1)).normalized(); ax = A1.cross(V((.35, -1, 0))).normalized(); B1 = Quaternion(ax, math.radians(khuyu)) @ A1
    Du = A.rotation_difference(A1); Dl = (Du @ B).rotation_difference(B1) @ Du; Dh = Quaternion((0, 0, 1), math.radians(xoay)) @ Quaternion((-1, 0, 0), math.radians(mui)); q = lambda b: R(arm, b)
    c, ru, rl = q('clavicle_r'), q('upperarm_r'), q('lowerarm_r'); return dict(u=c.inverted() @ Du @ c, l=ru.inverted() @ Du.inverted() @ Dl @ ru, h=rl.inverted() @ Dl.inverted() @ Dh @ rl, tg=(Du, Dl, Dh), goc=[loc(arm, b) for b in ('upperarm_r', 'lowerarm_r')])
def ap(arm, K, w=1.):
    for b, k in (('upperarm_r', 'u'), ('lowerarm_r', 'l'), ('hand_r', 'h')):
        pb = arm.pose.bones[b]; rp = pb.parent.matrix.to_quaternion(); L = rp.inverted() @ pb.matrix.to_quaternion(); hd = pb.head.copy(); q = rp @ Quaternion().slerp(K[k], w) @ L
        pb.matrix = Matrix.Translation(hd) @ q.to_matrix().to_4x4(); bpy.context.view_layer.update()
