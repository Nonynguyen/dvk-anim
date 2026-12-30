import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
R=DVK+"/"; _s=open(R+'anims/giao/script/l2_dung.py',encoding='utf-8').read(); exec(_s[:_s.index("LOG={}")])
for _k in ('r','l','ur','vr','ul','vl','ng','z'): THU[_k]=Rz(-40)@THU[_k]
p=lambda v:(round(-v.y,3),round(v.z,3),round(-v.x,3))
print('CK THU (x phai,len,ve may)',{k:p(THU[k]) for k in ('r','l','ur','vr','ul','vl','ng','z')},'yaw',{k:THU[k]-40 for k in('yh','yc','fr','fl')},'hz',THU['hz'])
print('CK dai l1 %.3f l2 %.3f la %.3f lb %.3f'%(l1,l2,la,lb),'GR',GR,'xuong',ORD)
for n in ('pelvis','spine_01','chest','neck','head','clavicle_r','upperarm_r','hand_r','thigh_r','foot_r'): print('CK',n,[round(x,3) for x in hd(n)],[round(x,3) for x in tl(n)])
