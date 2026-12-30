# noi tay: trong khoang ngan, co tay di thang tu the truoc sang the sau (can xoay trong long ban tay)
import bpy, math
from mathutils import Quaternion as Q, Vector as V
sc=bpy.context.scene; a=bpy.data.objects['Armature']; ad=a.animation_data; act=ad.action
fcs=list(act.fcurves) if hasattr(act,'fcurves') else [f for l in act.layers for st in l.strips for cb in st.channelbags for f in cb.fcurves]
for b,p0,p1 in (('hand_l',22.75,26.25),('hand_r',38.75,41.25)):
    F=sorted((f for f in fcs if f.data_path==f'pose.bones["{b}"].rotation_quaternion'),key=lambda f:f.array_index); assert len(F)==4,(b,len(F)); g=lambda t:Q([f.evaluate(t) for f in F]).normalized(); lo,hi=F[0].range(); n=0
    for k in range(-2,6):
        t0,t1=24+k*50+p0,24+k*50+p1; t0-=24; t1-=24
        if t0<lo or t1>hi: continue
        q0,q1=g(t0),g(t1); q1=q1 if q0.dot(q1)>0 else -q1; prev=q0
        ks=[i for i,kp in enumerate(F[0].keyframe_points) if t0<kp.co.x<t1]
        for i in ks:
            u=(F[0].keyframe_points[i].co.x-t0)/(t1-t0); u=u*u*(3-2*u); q=q0.slerp(q1,u); ref=Q([f.evaluate(t0) for f in F]); q=q if q.dot(ref)>0 else -q; n+=1
            for c,f in enumerate(F): kp=f.keyframe_points[i]; d=q[c]-kp.co.y; kp.co.y=q[c]; kp.handle_left.y=q[c]; kp.handle_right.y=q[c]
    for f in F: f.update()
    print('CK noi tay',b,'khoa sua',n,'khoang goc',round(math.degrees(q0.rotation_difference(q1).angle)))
bpy.ops.wm.save_mainfile()
