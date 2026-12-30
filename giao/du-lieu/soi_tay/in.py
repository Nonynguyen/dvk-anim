import json,math
for n in('moi','cu'):
    print('=====',n)
    for r in json.load(open(n+'.json')):
        if r['f']<166: continue
        J=r['Jl']; f=lambda p:'%3.0f@%4.0f'%(1000*math.hypot(*p[:2]),math.degrees(math.atan2(p[1],p[0])))
        print(r['t'],'z%.2f'%(r['zhl'] or 9),'nin',r['ninl'],r['ninr'],'cov',r['covl'],'R',r['covr'][1:5],'dZ/co %.0f %.0f bend %.0f'%(r['foreZl'],r['wristl'],r['bendl']),'E(%.2f %.2f %.2f)'%tuple(r['El_l'] if 'El_l' in r else r['El']),'yaw %.0f %.0f Xz %.2f Zz %.2f'%(r['yaw'],r['yawZ'],r['Xz'],r['Zz'][2]),'T',r['shaftT'],r['shaftTv'],'S',len(r['shaftS']),'arm',r['armTl'],r['armTr'])
    print('--- khop trai r(mm)@goc')
    for r in json.load(open(n+'.json')):
        if r['f']<166: continue
        J=r['Jl']; print(r['t'],' | '.join(k[:2]+' '+' '.join(f(J[k+s]) for s in('01','02','03','T')) for k in('thumb','index','middle','ring','pinky')),{a.replace('_l',''):b for a,b in r['penl'].items()})
