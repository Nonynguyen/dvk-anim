"""Thu nho bo anh KHONG VAY cua combo cho trang index: anims/giao/tmp/h7/r0/w_* -> anims/giao/web/slash_nv0. Chay o dau cung duoc (python co PIL). [thu muc ra]"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import os,sys
from PIL import Image
R=DVK+'/'; L=R+'anims/giao/tmp/h7/r0/'; W=sys.argv[1] if len(sys.argv)>1 else R+'anims/giao/web/slash_nv0'; os.makedirs(W,exist_ok=True); n=0
for a in('Chuoi','Ve1','Ve2','Ve3','Vao4'):
    for f in os.listdir(L+'w_'+a): Image.open(L+f'w_{a}/{f}').resize((560,350),Image.LANCZOS).save(f'{W}/{f[0]}_{a}_{f[2:]}',quality=82); n+=1
print('anh khong vay',n)
