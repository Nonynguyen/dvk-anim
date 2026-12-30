"""Dong goi trang anims/giao/web/di_chay.html. Chay trong anims/giao/tmp/dichay"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np, json, cv2, sys
sys.path.insert(0,DVK+'/anims/giao/script'); from ve import net
O=DVK+'/anims/giao/web/'; z=np.load('lien.npz'); T,k,g=z['T'],z['k'],z['g']; r=np.load('dc.npz'); f,t=z['f'],z['t']
hx=(k[:,11,0]+k[:,12,0])/2; p=np.concatenate([k[:,5:20],k[:,[24,25]] if 0 else k[:,20:22],g.reshape(-1,2,2)],1).copy()     # 15,16 = ngon cai trai, phai
p[...,0]-=hx[:,None]; san=float(np.percentile(k[:,20:26,1].max(1),60))
dang=[[(91,'Chân phải chạm trước'),(99,'Chân trái đưa qua'),(107,'Chân trái chạm trước'),(115,'Chân phải đưa qua')],[(268,'Bay, chân phải vươn tới'),(274,'Chân phải trụ'),(280,'Bay, chân trái vươn tới'),(286,'Chân trái trụ')]]
bang=[['Thủ thế','29–35','giữ','Trùng dáng thủ của combo, nối đòn được ngay'],['Bắt đầu đi','36–90','1,80 s','Trùng gối, đứng thẳng lên rồi bước'],['Đi, lặp','90–122','1,07 s','Video có hơn hai vòng gần như y hệt nhau'],['Dừng đi','154–201','1,57 s','Bước rộng ra, hạ người về thủ thế'],['Lấy đà chạy','207–268','1,30 s','Nén thấp ở khung 214 rồi bật tới; đã bỏ đoạn video bị tạm dừng'],['Chạy, lặp','268–291','0,77 s','Giáo kéo sau, mũi không chạm đất'],['Hãm lại','291–314','0,77 s','Chân trái chống tới, hạ người về thủ thế'],['Đi sang chạy và ngược lại','không có','0,23 s','Hòa dáng theo nhịp chân']]
fs=[int(a) for a in f]
for a in fs: cv2.imwrite(O+f'dc/{a}.jpg',cv2.resize(cv2.imread(f'f{a:03d}.jpg'),(726,475),interpolation=cv2.INTER_AREA),[1,82])
for a,_ in sum(dang,[]):
    i=fs.index(a); im=cv2.imread(f'f{a:03d}.jpg'); j=int(t[i]-29); net(im,k[j],np.r_[g[j,2:4],g[j,:2]] if 0 else np.r_[g[j,2:4],g[j,:2]],6); x=int(np.clip(hx[j]-560,0,320)); cv2.imwrite(O+f'dc/x{a}.jpg',cv2.resize(im[200:792,x:x+890],(640,426),interpolation=cv2.INTER_AREA),[1,86])
D=dict(T0=29,k=p.round(1).tolist(),f=fs,t=t.tolist(),san=san,dang=dang,bang=bang)
open(O+'di_chay.html','w',encoding='utf-8').write(open(DVK+'/anims/giao/script/mau_dichay.html',encoding='utf-8').read().replace('/*DATA*/',json.dumps(D,ensure_ascii=False))); print('san',san,'khung',len(fs),p.shape)
for q in (DVK+'/anims/giao/script/mau.html',O+'index.html'):
    s=open(q,encoding='utf-8').read(); m='<h1>Ghép lên nhân vật: tiến trình</h1>'
    if 'di_chay.html' not in s: assert s.count(m)==1; open(q,'w',encoding='utf-8').write(s.replace(m,'<p class="sub"><a href="di_chay.html" style="color:var(--ac)">Mới: bản phác đi và chạy cầm giáo</a></p>'+m))
