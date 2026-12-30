"""Dang di/chay tu video 2D -> bang theo pha (128 mau), he nguoi: truoc, phai, len. Video quay cheo 40 do. Ra anims/giao/tmp/dichay/bang.npz"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np
z=np.load(DVK+'/anims/giao/tmp/dichay/lien.npz'); T,k,g=z['T'].astype(float),z['k'],z['g']; c=np.cos(np.radians(40)); PX=360.; o={}; ph=np.arange(128)/128
hip=(k[:,11]+k[:,12])/2; v=lambda a,b:k[:,b]-k[:,a]
def goc(d): return np.unwrap(np.arctan2(d[:,0]/c,d[:,1]))
S={'nghieng':np.arctan2((k[:,18]-hip)[:,0]/c,-(k[:,18]-hip)[:,1]),'hz':-hip[:,1]/PX,'vai':np.degrees(np.arccos(np.clip((k[:,5,0]-k[:,6,0])/113,-1,1)))-50,'hong':np.degrees(np.arccos(np.clip((k[:,11,0]-k[:,12,0])/62,-1,1)))-50}
for s,(h,kn,a,sh,el,w) in {'r':(12,14,16,6,8,10),'l':(11,13,15,5,7,9)}.items():
    S['dui_'+s]=goc(v(h,kn)); S['ong_'+s]=goc(v(kn,a)); S['bap_'+s]=goc(v(sh,el)); S['cang_'+s]=goc(v(el,w))
S['giao']=np.arctan2(g[:,1]-g[:,3],g[:,2]-g[:,0]); S['mui']=-g[:,1]/PX
def fit(y,t,p,n,t0):
    f=lambda t:np.stack([np.ones_like(t)]+[q(2*np.pi*m*(t-t0)/p) for m in range(1,n+1) for q in (np.cos,np.sin)],1); A=np.c_[f(t),(t-t.mean())/p]; b=np.linalg.lstsq(A,y,rcond=None)[0]; r=y-A@b; return f(t0+ph*p)@b[:-1],np.sqrt((r**2).mean())
for ten,a,b,t0,n,ps in (('di',74,164,90,4,np.arange(31,33.1,.1)),('chay',227,272,246,5,np.arange(21.5,24.6,.1))):
    m=(T>=a)&(T<=b); LEG=['dui_r','dui_l','ong_r','ong_l']; e=[sum(fit(S[q][m],T[m],p,n,t0)[1] for q in LEG) for p in ps]; p=ps[int(np.argmin(e))]; o[ten+'_p']=p; print(ten,'chu ky',round(p,1),'khung =',round(p/30,3),'s')
    for q in S:
        nh=n if q in LEG else (3 if q.startswith(('bap_l','cang_l')) else 2); y,r=fit(S[q][m],T[m],p,nh,t0); o[ten+'_'+q]=y; d=1 if q in('vai','hong','hz','mui') else 57.3; print('  %-8s %.2f .. %.2f  sai so %.2f'%(q,y.min()*d,y.max()*d,r*d))
np.savez(DVK+'/anims/giao/tmp/dichay/bang.npz',**o)
