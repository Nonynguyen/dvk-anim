import numpy as np
from PIL import Image
g=lambda f:np.asarray(Image.open(f)); ok=np.load('anims/giao/tmp/trong.npy'); d=(np.abs(g('models/giao/textures/T_Giao_BC.png').astype(int)-g('anims/giao/tmp/xuat_sp/T_Giao_BC.png')[...,:3])).max(-1)>12; d&=ok
print('tong lech',d.sum())
for k in ('gi','gi_sang','ban','vang','den','nen','da','thep_toi'):
    m=g(f'models/giao/painter/mask/m_{k}.png'); print(k,'lech tai mask>10: %.1f%%'%(d[m>10].sum()/d.sum()*100),'| ti le diem mask bi lech %.1f%%'%(d[(m>10)&ok].mean()*100))
v=g('models/giao/painter/mask/m_vang.png'); print('mep vang mem 5..250: %.1f%% so lech'%(d[(v>5)&(v<250)].sum()/d.sum()*100))
