
import bpy
sc=bpy.context.scene; arm=bpy.data.objects['Armature']; L=[]
P=dict(Ne_lui=(47,dict(r=[(47,49),(78,110)],l=[(47,49),(81.5,90),(95.5,110)])),Ne_toi=(108,dict(r=[(108,109.5),(127.5,148)],l=[(108,109.5),(131,133.5),(138,148)])),Ne_trai=(149,dict(r=[(149,156),(166,182)],l=[(149,154.5),(164.5,182)])),Ne_phai=(181,dict(r=[(181,184.5),(192,212)],l=[(181,184.5),(193,212)])))
for t,(a,D) in P.items():
    A=bpy.data.actions[t]; arm.animation_data.action=A; arm.animation_data.action_slot=A.slots[0]; o=[]
    for s,I in D.items():
        for x0,x1 in I:
            q=[]
            for f in range(round((x0-a)*2),round((x1-a)*2)+1): sc.frame_set(f); q.append(arm.pose.bones['ball_'+s].head.copy())
            o.append((s,x0,x1,round(max((v-q[-1]).length for v in q)*100,1)))
    print('CK truot cm',t,o)
