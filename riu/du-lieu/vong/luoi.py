import numpy as np
z=np.load('anims/riu/tmp/vong/riu.npz'); M=z['m']; S=int(z['sub']); p=lambda t,q:(M[int(round((50+t)*S))]@np.array([*q,1]))[:3]
for t in list(range(0,16,5))+list(range(15,27))+[30,34]+list(range(35,44)):
    v=(p(t+.25,(0,0,.27))-p(t-.25,(0,0,.27)))/.5*30; b=p(t,(-1,0,0))-p(t,(0,0,0)); d=p(t,(0,0,1))-p(t,(0,0,0)); g=np.degrees(np.arccos(np.clip(b@v/np.linalg.norm(v),-1,1))); h=p(t,(0,0,.27))
    print(t,'v %3.0f'%np.linalg.norm(v),'goc luoi-huong bay %3.0f'%g,'luoi',b.round(1),'can',d.round(1),'dau',h.round(2))
