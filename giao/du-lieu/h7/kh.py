import bpy,math,sys
A=bpy.data.objects['Armature']; sc=bpy.context.scene; a=bpy.data.actions['Chuoi']; A.animation_data.action=a; A.animation_data.action_slot=a.slots[0]
for s,t0,t1 in(('l',117,124),('l',158,164),('r',143,146),('r',109,113)):
    for f in range(int((t0-78)*2),int((t1-78)*2)):
        sc.frame_set(f); B=A.pose.bones; S,E,W=[B[n+'_'+s].head for n in('upperarm','lowerarm','hand')]; M=B['chest'].matrix.to_3x3(); R=A.data.bones['chest'].matrix_local.to_3x3(); L=(M@R.inverted()).transposed(); u=L@(E-S).normalized(); v=L@(W-E).normalized(); x=L@B['upperarm_'+s].matrix.to_3x3().col[0]
        print('CK',s,78+f/2,'gap',round(math.degrees((E-S).angle(W-E))),'bap',[round(q,1) for q in u],'cang',[round(q,1) for q in v],'truc',[round(q,1) for q in x])
