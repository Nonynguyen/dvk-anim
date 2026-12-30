"""Muc clip 3 goc tren index: anh, du lieu, chen mau_slash.html vao mau_moi (moc SLASH). Chay trong anims/giao/tmp/slash, sau do chay m3_trang trong anims/giao/tmp/moi"""
import numpy as np,sys,os,json,shutil
sys.path.insert(0,'../../../anims/giao/script'); from h2_3d import *
from PIL import Image; from concurrent.futures import ThreadPoolExecutor as TX
W='../../web_anim/slash/'; shutil.rmtree(W,ignore_errors=True); os.makedirs(W); c_=np.load('cam.npz'); o=c_['o']; z=np.load('x3.npz'); x,r,q,T=z['x'].copy(),z['r'],z['q'],z['T']; n=len(T); O=(0,int(o[0]),int(o[1])); fr=[]; anh=set()
for i,t in enumerate(T):
    lat=q[i]>=4; h=q[i]%4; sw=[lat,bool(h&1)^lat,bool(h&2)^lat]; v_=[]
    for v in range(3):
        F,k,s=R[v]; a=int(np.clip(np.searchsorted(F,t+O[v]+.01,side='right')-1,0,len(F)-1)); p=k[a][SJ] if sw[v] else k[a]; sc=s[a][SJ] if sw[v] else s[a]; anh.add(int(F[a]))
        v_.append([int(F[a]),[None if sc[j]<.3 else [round((p[j,0]-150)*.35),round((p[j,1]-30)*.35)] for j in range(16)]])
    fr.append(v_)
y=x.copy()
for i in range(1,n-1): y[i]=np.median(x[i-1:i+2],0)
w=np.exp(-.5*(np.arange(-2,3)/.8)**2); w/=w.sum(); pd=np.pad(y,((2,2),(0,0),(0,0)),'edge'); y=sum(w[k]*pd[k:k+n] for k in range(5)); xau=[int(e>34) for e in np.median(r,(1,2))]
def luu(f): Image.open(f'f/f{f:04d}.jpg').crop((150,30,1750,1030)).resize((560,350),Image.LANCZOS).save(W+f'{f}.jpg',quality=80)
with TX(6) as e: list(e.map(luu,sorted(anh)))
open(W+'du_lieu.js','w').write('window.SLASH='+json.dumps(dict(t0=int(T[0]),fr=fr,x=[[[round(float(a)) for a in p] for p in k] for k in y],xau=xau,dj=J),separators=(',',':'))+';')
p='../../../anims/giao/script/mau_moi.html'; s=open(p,encoding='utf-8').read(); m='<!--SLASH-->'+open('../../../anims/giao/script/mau_slash.html',encoding='utf-8').read()+'<!--/SLASH-->'
if '<!--SLASH-->' in s: s=s[:s.index('<!--SLASH-->')]+m+s[s.index('<!--/SLASH-->')+13:]
else:
    b="const k=e.key.toLowerCase();if((k==='u'"; assert s.count(b)==1; s=s.replace(b,"const k=e.key.toLowerCase();if(window.__phim&&__phim()==='slash')return;if((k==='u'")
    a='<h1 class="g2">Clip mẫu mới: các đòn giáo</h1>'; assert s.count(a)==1; s=s.replace(a,m+'<h1 class="g2">Bộ đòn trước (clip spear new): bản 1 trên nhân vật</h1>')
open(p,'w',encoding='utf-8').write(s); print('anh',len(anh),sum(os.path.getsize(W+a) for a in os.listdir(W))//1024,'KB | khung kho',sum(xau))
