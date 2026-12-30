import json,math,numpy as np
D=json.load(open('n3/chuoi.json'));D.update(json.load(open('n3/noi.json')))
qa=lambda a,b:2*math.degrees(math.acos(min(1,abs(np.dot(a,b)))))
import sys
sel=sys.argv[1].split(',')
for a in sel:
    r=D[a]
    for s in 'rl':
        print('##',a,s,'f t | tw ext rad | el utw | grip dist pos slide ang | speed up low hand | overlaps')
        for i,d in enumerate(r):
            e=d[s];p=r[max(0,i-1)][s]; t=78+i/2 if a=='Chuoi' else i
            sl=(e['pos']-p['pos'])*100; ov=' '.join(f'{k}:{v[0]}/{v[1]}' for k,v in {**e['hov'],**e['ov2'],'U>head':e['uh']}.items() if v[1]>=.8)
            print(f"{i:3d} {t:5} |{e['tw']:5.0f}{e['ext']:5.0f}{e['rad']:5.0f} |{e['el']:5.0f}{e['utw']:5.0f} |{e['dist']:5.1f}{e['pos']:6.2f}{sl:6.1f}{e['ang']:5.0f} |{qa(e['qu'],p['qu']):4.0f}{qa(e['ql'],p['ql']):4.0f}{qa(e['qh'],p['qh']):4.0f} | {ov}"+(' SP'+str({k:v for k,v in d['sp'].items() if v}) if s=='r' and any(d['sp'].values()) else ''))
