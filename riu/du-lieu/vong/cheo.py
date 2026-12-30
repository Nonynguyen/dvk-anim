import bpy, numpy as np
from mathutils import Vector as V
a=bpy.data.objects['Armature']; o=[]; P=lambda n:a.matrix_world@a.pose.bones[n].head
def cat(p,q,r,s):   # hai doan cat nhau tren mat phang?
    c=lambda a,b,d:(b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0]); return c(p,q,r)*c(p,q,s)<0 and c(r,s,p)*c(r,s,q)<0
for i in range(50,100):
    bpy.context.scene.frame_set(i); r=(P('upperarm_r')-P('upperarm_l')).normalized(); u=(P('neck')-P('pelvis')); u=(u-r*u.dot(r)).normalized(); f=lambda n:(P(n).dot(r),P(n).dot(u))
    lat=(P('hand_r')-P('hand_l')).dot(r)*100; A=[f(n) for n in ('upperarm_r','lowerarm_r','hand_r')]; B=[f(n) for n in ('upperarm_l','lowerarm_l','hand_l')]; x=any(cat(A[j],A[j+1],B[k],B[k+1]) for j in (0,1) for k in (0,1)); o.append((i-50,int(lat),int(x)))
print('CK cheo tay (khung: tay P lech ve ben phai tay T, cm):',' '.join(f'{i}:{l}{"X" if x else ""}' for i,l,x in o)); print('CK so khung cheo', sum(x for *_,x in o))
