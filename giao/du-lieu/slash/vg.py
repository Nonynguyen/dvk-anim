import sys; sys.argv=['x']; exec(open('../../script/h5_giao.py',encoding='utf-8').read().split("if __name__")[0])
def ve(i,z,Lk):
    o=[]
    for v in range(3):
        F,k,s=RK[v]; a=int(np.clip(np.searchsorted(F,T[i]+of[v]+.25,side='right')-1,0,len(F)-1)); im=cv2.imread(f'f/f{int(F[a]):04d}.jpg'); g0=k[a][ih].mean(0); d,P,g=z[1:4],z[4:7],z[7]; q=lambda X:tuple(int(c) for c in (X@AA[v].T*[1,-1]+g0)); cv2.line(im,q(P+d*(g-Lk)),q(P+d*g),(255,0,255),5); cv2.circle(im,q(P+d*g),14,(0,0,255),4); cv2.circle(im,q(P),10,(255,0,0),-1); cv2.putText(im,f'{T[i]} {z[0]:.1f}',(260,120),0,2,(0,0,255),4); o.append(cv2.resize(im[30:1030,250:1750],(375,250)))
    return np.vstack(o)
if __name__=='__main__':
    GG=(120,220,320,420,520,620,720); ii=[int(np.where(T==t)[0][0]) for t in(79,104,114,140,174)]
    with TX(6) as e: Z=list(e.map(lambda i:do(i,740,GG,5)[:],ii))
    cv2.imwrite('vg.jpg',np.hstack([ve(i,z[z[:,0].argmin()],740) for i,z in zip(ii,Z)]))
