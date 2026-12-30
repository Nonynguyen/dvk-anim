"""Trang duyet clip spear new (chay trong anims/giao/tmp/moi) -> muc dau anims/giao/web/index.html + anims/giao/web/moi/"""
import numpy as np,cv2,json,os
R='../../web_anim/'; os.makedirs(R+'moi',exist_ok=True); d=np.load('sach.npz'); f,k,s,mu=d['f'],d['k'],d['s'],d['mu']
AN={180:[15,16],196:[13,15],242:[15],254:[13,15],256:[13,15,16],257:[13,15],259:[13,15],265:[15],266:[15],232:[15],237:[15,16]}
J=[17,18,5,6,7,8,9,10,11,12,13,14,15,16,20,21]; Q=.5; fr=[]
for i,x in enumerate(f):
    im=cv2.imread(f'f{x:04d}.jpg')[:925]; os.path.exists(R+f'moi/{x}.jpg') or cv2.imwrite(R+f'moi/{x}.jpg',cv2.resize(im,None,fx=Q,fy=Q,interpolation=cv2.INTER_AREA),[1,80]); p=[]
    for j in J:
        bad=mu[i] or j in AN.get(int(x),[]) or (j>=20 and (j-5 in AN.get(int(x),[]) or np.linalg.norm(k[i,j]-k[i,j-5])>75))
        p.append(None if bad else [round(float(v)*Q) for v in k[i,j]])
    fr.append([int(x),p])
D=[('Thủ thế',138,160,'nen'),('Đòn 1: Xoay quét, đâm chéo lên',160,187,'d1'),('Đòn 2: Quét thấp, chồm đâm',187,233,'d2'),('Đòn 3: Chống giáo lộn, bổ xuống',233,270,'d3'),('Múa giáo về thế',270,332,'mua'),('Thủ thế',332,367,'nen')]
data=json.dumps(dict(fr=fr,dj=J,doan=D),separators=(',',':'),ensure_ascii=False); open(R+'moi/du_lieu.js','w',encoding='utf-8').write('window.MOI='+data+';')
# chen vao dau index hien tai va mau.html (mau sinh ra index), giua hai moc MOI
import re
import time; M='<!--MOI-->'+open('../../../anims/giao/script/mau_moi.html',encoding='utf-8').read().replace('VER',str(int(time.time())))+'<!--/MOI-->'
for q in (R+'index.html','../../../anims/giao/script/mau.html'):
    a=open(q,encoding='utf-8').read()
    if '<!--MOI-->' in a: a=re.sub(r'<!--MOI-->.*?<!--/MOI-->',lambda m:M,a,flags=re.S)
    else:
        a=re.sub(r'<p class="sub"><a href="(?:di_chay|ne|nghi)\.html"[^>]*>[^<]*</a></p>','',a); h='<h1>Ghép lên nhân vật: tiến trình</h1>'; assert a.count(h)==1; a=a.replace(h,M+'<h1 class="g2">Combo cũ trên nhân vật: tiến trình</h1>')
    if '<details id="cu"' not in a:                                # bo don moi thay combo cu: gap lai, khong xoa
        a=a.replace('<!--/MOI-->','<!--/MOI--><details id="cu" style="margin-top:40px"><summary style="cursor:pointer;font-weight:620;font-size:19px">Combo cũ (đã thay bằng bộ đòn mới, giữ để đối chiếu)</summary>',1); i=a.index('<script',a.index('<details id="cu"')); j=a.rfind('</div>',0,i)
        assert a[j:i].strip()=='</div>',a[j:i][:200]; a=a[:j]+'</details>'+a[j:]
        a=a.replace('</body>','<script>document.getElementById("cu").addEventListener("toggle",()=>dispatchEvent(new Event("resize")))</script></body>') if '</body>' in a else a+'<script>document.getElementById("cu").addEventListener("toggle",()=>dispatchEvent(new Event("resize")))</script>'
    open(q,'w',encoding='utf-8').write(a)
print(len(fr),'khung',sum(os.path.getsize(R+'moi/'+a) for a in os.listdir(R+'moi'))//1024,'KB')
