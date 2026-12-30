import json,math,numpy as np
D={n:json.load(open(n+'.json')) for n in('moi','cu')}
def ang(a,b): return math.degrees(math.acos(max(-1,min(1,float(np.dot(a,b)/np.linalg.norm(a)/np.linalg.norm(b))))))
def qa(a,b): return 2*math.degrees(math.acos(min(1,abs(float(np.dot(a,b)))/np.linalg.norm(a)/np.linalg.norm(b))))
for n,d in D.items():
    print('==',n,'t: buoc cm Wl Wr Ell | gia toc Wl Wr mui | do khuyu(huong) | xoay tay l r | z tay l r| goc hang dot/can l')
    for i in range(3,len(d)-1):
        a,b,c=d[i-1],d[i],d[i+1]; P=lambda r,k:np.array(r[k])
        st=lambda k:100*np.linalg.norm(P(b,k)-P(a,k)); ac=lambda k:100*np.linalg.norm(P(c,k)-2*P(b,k)+P(a,k))
        J=b['Jl']; kn=np.array(J['pinky01'])-np.array(J['index01']); JR=b['Jr']; kr=np.array(JR['pinky01'])-np.array(JR['index01'])
        print(b['t'],'%4.1f %4.1f %4.1f | %4.1f %4.1f %5.1f | %3.0f %3.0f | %3.0f %3.0f | %.2f %.2f | %.0f %.0f'%(st('Wl'),st('Wr'),st('Ell'),ac('Wl'),ac('Wr'),ac('tip'),ang(a['Ell'] and P(b,'Ell')*0+P(a,'El') if 0 else np.array(a['Wl'])-np.array(a['Ell']),np.array(b['Wl'])-np.array(b['Ell'])),ang(np.array(a['Wr'])-np.array(a['Elr']),np.array(b['Wr'])-np.array(b['Elr'])),qa(a['ql'],b['ql']),qa(a['qr'],b['qr']),J['hand'][2],JR['hand'][2],ang(kn,[0,0,1]),ang(kr,[0,0,1])),'Er(%.2f %.2f %.2f) bendr %.0f wr %.0f'%(*b['Er'],b['bendr'],b['wristr']),'tipz %.2f'%b['tip'][2])
