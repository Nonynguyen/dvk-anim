import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
from PIL import Image,ImageDraw
import json,numpy as np
o=np.load('out_4.npz')
G={'20_32':list(range(20,33)),'52_62':list(range(52,63)),'96_131':[96,100,103,106,109,112,115,118,121,124,126,128,129,130,131],'140_178':[140,143,146,149,152,155,158,161,164,167,170,173,174,175,176,178],'thu':[0,8,16,40,48,72,80,88,184,192,200,216]}
import os
for k,S in G.items():
    S=[f for f in S if os.path.exists(f'r4/r0_{f:03d}.jpg')]
    im=Image.new('RGB',(len(S)*220,40+5*220));d=ImageDraw.Draw(im)
    for i,n in enumerate(S):
        im.paste(Image.open(DVK+f'/anims/giao/tmp/ghep/v/{n:04d}.jpg').crop((0,0,640,720)).resize((195,220)),(i*220,40))
        for j,(s,c) in enumerate((('r',0),('r',1),('l',0),('l',1))): im.paste(Image.open(f'r4/{s}{c}_{n:03d}.jpg').resize((220,220),3),(i*220,260+220*j))
        for j,s in enumerate('rl'): d.text((i*220+3,3+16*j),f'f{n} {s} tot{int(o[s+"tot"][n])} sup{int(o[s+"sup"][n])} '+('HELD' if o[s+'dist'][n]<6 else 'free'),fill='yellow')
    im.save(f'sheet4_{k}.jpg',quality=92); print(k,S)
