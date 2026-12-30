import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import os,sys
s=open(DVK+'/anims/giao/script/t1_vai.py',encoding='utf-8').read()
i=s.index("S=chay(O['Chuoi'],X,V_,X0,o,24)"); exec(s[:i])
S=chay(O['Chuoi'],X,V_,X0,o,24); R=np.array([x for x,_ in S]); T=np.array([x for x,_ in thu_gian(S,O['Chuoi'],VONG,MUOT,theo(X0,o,O['Chuoi'][-1]))])
P=np.array([q['pv'][:3,3] for q in O['Chuoi']]); v=np.linalg.norm(np.gradient(P,axis=0)*60,axis=1); W=np.array([q['W'] for q in O['Chuoi']]); h=[c['i'][-1] for c in CHU if c['l']=='vay'][1:6]; k=[c['i'][-1] for c in CHU if c['l']=='choang']
print('DO ten',sys.argv[-1])
for f in(20,34,64,76,94,106,116,144,160,176,196): print('DO f%d toc hong %.1f gio %s | vay tho z-hong %.2f xa %.2f -> sau %.2f %.2f | khan %.2f %.2f -> %.2f %.2f'%(f,v[f],W[f].round(1),*[g(A,j) for j,A in((h,R),(h,T),(k,R),(k,T)) for g in(lambda A,j:(A[f,j,2]-P[f,2]).mean(),lambda A,j:np.linalg.norm((A[f,j,:2]-P[f,:2]).mean(0)))]))
