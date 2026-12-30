# so goc dui/ong cua nhan vat voi bang tu video + chup chan khong vay (nhin ngang). -- <blend da mo> <thu muc>
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy,sys,math,numpy as np,bmesh
R=DVK+'/'; sys.argv=[*sys.argv[:sys.argv.index('--')+1],'0','ben','420','420',sys.argv[-2],sys.argv[-1]]; TEN=sys.argv[-1]
src=open(R+'anims/giao/script/l3_render.py',encoding='utf-8').read(); CAT=src.index('for f in fr:\n    g ='); exec(src[:CAT]); SAN=s; CD=c
g='di' if TEN[0]=='D' else 'chay'; Tb=np.load(R+'anims/giao/tmp/dichay/bang.npz'); N=n0; arm=sk_a; rows=[]
for f in range(N):
    sc.frame_set(f); r=[]
    for s in 'rl':
        h,k,a_,b_=[arm.pose.bones[n+'_'+s].head for n in('thigh','calf','foot','ball')]; q=lambda u,v:math.degrees(math.atan2(-(v.y-u.y),u.z-v.z)); r+=[q(h,k),q(k,a_),math.degrees(math.atan2(b_.z-a_.z,-(b_.y-a_.y)))+52,a_.z,-(a_.y),k.x-(h.x+a_.x)/2]
    p=arm.pose.bones['pelvis']; r+=[p.head.z,p.head.x]; rows.append(r)
Z=np.array(rows); ph=np.arange(N)/N; L=lambda q:np.degrees(np.interp(ph*128,np.arange(129),np.r_[Tb[q],Tb[q][:1]]))
for i,s in enumerate('rl'):
    d=Z[:,i*6]-L(f'{g}_dui_{s}'); o=Z[:,i*6+1]-L(f'{g}_ong_{s}'); o=(o+180)%360-180; print('CK',TEN,s,'dui lech tb %.0f max %.0f | ong lech tb %.0f max %.0f'%(abs(d).mean(),abs(d).max(),abs(o).mean(),abs(o).max()))
    j=range(0,N,max(1,N//12)); print('CK   pha',[round(x/N,2) for x in j]); 
    for t,c in(('dui',Z[:,i*6]),('dui V',L(f'{g}_dui_{s}')),('goi',Z[:,i*6]-Z[:,i*6+1]),('goi V',L(f'{g}_dui_{s}')-L(f'{g}_ong_{s}')),('ban chan',Z[:,i*6+2]),('co z cm',Z[:,i*6+3]*100)): print('CK    %-8s'%t,' '.join('%4d'%c[x] for x in j))
print('CK hong z cm %.1f..%.1f x %.1f..%.1f'%(Z[:,12].min()*100,Z[:,12].max()*100,Z[:,13].min()*100,Z[:,13].max()*100))
vg={v.index:v.name for v in sk.vertex_groups}; bm=bmesh.new(); bm.from_mesh(sk.data); dl=bm.verts.layers.deform.active; bad=[v for v in bm.verts if v[dl] and vg[max(v[dl].items(),key=lambda x:x[1])[0]].startswith(('skirt','cape'))]; bmesh.ops.delete(bm,geom=bad,context='VERTS'); bm.to_mesh(sk.data)
cam.data.lens=62; fr=list(range(N)) if __import__('os').environ.get('DU') else [round(i*N/12) for i in range(12)]
src2=src[CAT:].replace(".95))",".62))").replace("4.7","3.6"); s=SAN; c=CD; exec(src2)
