import bpy,sys,os,math,numpy as np
A=sys.argv[sys.argv.index('--')+1:];a=bpy.data.objects['Armature'];sc=bpy.context.scene;RI={b.name:b.matrix_local.to_3x3().inverted() for b in a.data.bones};o=[]
from mathutils import Vector as V
def tw(x,y):
    q=(x.inverted()@y).to_quaternion();t=math.degrees(2*math.atan2(q.z,q.w));return (t+180)%360-180
for f in range(217):
    sc.frame_set(f);G={n:a.pose.bones[n].matrix.to_3x3()@RI[n] for n in('pelvis','spine_01','spine_02','chest')};yw=lambda n:math.degrees(math.atan2((G[n]@V((0,-1,0))).x,-(G[n]@V((0,-1,0))).y))
    o.append([tw(G['pelvis'],G['chest']),tw(G['pelvis'],G['spine_01']),tw(G['spine_01'],G['spine_02']),tw(G['spine_02'],G['chest']),yw('pelvis'),yw('chest')])
np.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),A[0]),np.array(o))
