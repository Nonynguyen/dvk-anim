# chan.py -- ten : do ban chan ca chuoi. xoay = van ban chan quanh truc cang so voi goi (o dang nghi = 0), gap = gap co chan so dang nghi, ngh = nghieng long ban chan
import bpy,sys,math
from mathutils import Vector as V
ten=sys.argv[-1]; sc=bpy.context.scene; arm=bpy.data.objects['Armature']; PB=arm.pose.bones; R=arm.data.bones
print('CK xuong',[b.name for b in R if any(k in b.name for k in('foot','ball','calf','toe','thigh'))])
dg=math.degrees; import os; BUOC=int(os.environ.get("BUOC","4")); T0,T1=map(float,os.environ.get("KH","78,210").split(","))
def do(n):
    A=bpy.data.actions[n]; arm.animation_data_create(); arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]
    f0,f1=map(int,A.frame_range); out={'l':[],'r':[]}
    for f in range(f0,f1+1):
        sc.frame_set(f)
        for s in'lr':
            rel=(PB['calf_'+s].matrix.to_3x3()@R['calf_'+s].matrix_local.to_3x3().inverted()).inverted()@(PB['foot_'+s].matrix.to_3x3()@R['foot_'+s].matrix_local.to_3x3().inverted())
            q=rel.to_quaternion(); q=q if q.w>0 else -q; ax=(R['foot_'+s].head_local-R['calf_'+s].head_local).normalized()
            tw=dg(2*math.atan2(V((q.x,q.y,q.z)).dot(ax),q.w)); from mathutils import Quaternion as Q
            sw=q@Q(ax,math.radians(tw)).inverted(); v=sw.to_exponential_map(); 
            B=PB.get('ball_'+s); F=arm.matrix_world@PB['foot_'+s].matrix.translation; b=arm.matrix_world@B.matrix.translation if B else F
            wr=(PB['foot_'+s].matrix.to_3x3()@R['foot_'+s].matrix_local.to_3x3().inverted()); up=wr@V((0,0,1)); fw=wr@V((0,-1,0))
            th=(PB['thigh_'+s].matrix.translation-PB['calf_'+s].matrix.translation); ca=(PB['foot_'+s].matrix.translation-PB['calf_'+s].matrix.translation)
            pl=-(th.normalized()+ca.normalized()); fl=V((fw.x,fw.y,0)); pf=V((pl.x,pl.y,0)); lech=dg(math.atan2(pf.cross(fl).z,pf.dot(fl))) if pf.length>.12 else 999
            out[s].append((f,tw,dg(v.x),dg(v.y),F.z,b.z,dg(up.angle(V((0,0,1)))),dg(math.asin(max(-1,min(1,fw.z)))),lech,F.x,F.y,wr.to_quaternion()))
    return out
for n in('Chuoi','Ve1','Ve2','Ve3','Vao4'):
    o=do(n)
    for s in'lr':
        L=o[s]; print('CK ##',n,s,'khung: van | gap(x) nghieng(y) | co chan z, ball z | lech dung, mui chan doc | lech goi-mui | truot cm, xoay/khung')
        for i,(f,tw,x,y,z,bz,up,pz,le,X,Y,q) in enumerate(L):
            if f%(BUOC if n=="Chuoi" else 7) or not T0<=f/2+78<=T1 and n=="Chuoi": continue
            p=L[max(0,i-1)]; print('CK %s %s t%g: %.0f | %.0f %.0f | %.2f %.2f | %.0f %.0f | %s | %.1f %.0f'%(n,s,78+f/2 if n=='Chuoi' else f,tw,x,y,z,bz,up,pz,'-' if le==999 else '%.0f'%le,math.hypot(X-p[9],Y-p[10])*100,min(dg(q.rotation_difference(p[11]).angle),360-dg(q.rotation_difference(p[11]).angle))))
