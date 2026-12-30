import json,math,numpy as np
D=json.load(open('anims/giao/tmp/h7/tay_c.json')); D.update(json.load(open('anims/giao/tmp/h7/tay_n.json'))); qa=lambda a,b:2*math.degrees(math.acos(min(1,abs(np.dot(a,b)))))
W={'r':lambda t:1 if t<=109 or t>=119.8 else 0,'l':lambda t:1 if 101.6<=t<=104.2 or 107.8<=t<=118.8 or 125.6<=t<=132.4 or 164<=t<=182.8 else 0}
def gom(L):                                                      # gom khung lien nhau
    o=[]
    for t,v in L:
        if o and t-o[-1][1]<=1.01: o[-1][1]=t; o[-1][2]=max(o[-1][2],v)
        else: o.append([t,t,v])
    return ' '.join(f'{a:g}-{b:g}:{v:.0f}' if a!=b else f'{a:g}:{v:.0f}' for a,b,v in o)
for a,r in D.items():
    T=lambda i:78+i/2 if a=='Chuoi' else i
    for s in 'rl':
        G=lambda i:(W[s](T(i)) if a=='Chuoi' else s=='r'); C={k:[] for k in('quay tren>45','quay duoi>55','quay ban tay>55','khuyu cm>14','lun than mm>8','lun tay kia','dau','hut can cm>1.5','lech can>35','gap co tay>38','van>75')}
        for i,d in enumerate(r):
            e=d[s]; p=r[max(0,i-1)][s]; c=lambda k,v,n:C[k].append((T(i),v)) if v>n else None
            c('quay tren>45',qa(e['qu'],p['qu']),45); c('quay duoi>55',qa(e['ql'],p['ql']),55); c('quay ban tay>55',qa(e['qh'],p['qh']),55); c('khuyu cm>14',np.linalg.norm(np.array(e['E'])-p['E'])*100,14)
            c('lun than mm>8',10*max(v[1] for k,v in e['hov'].items() if k.endswith('torso')),8); c('lun tay kia',10*max(v[1] for v in e['ov2'].values()),12); c('dau',10*max([e['uh'][1]]+[v[1] for k,v in e['hov'].items() if k.endswith('head')]),8)
            if G(i): c('hut can cm>1.5',e['dist'],1.5); c('lech can>35',min(e['ang'],180-e['ang']),35)
            c('gap co tay>38',max(abs(e['ext']),abs(e['rad'])),38); c('van>75',abs(e['tw']),75)
        print('##',a,s,*[f'\n   {k}: {gom(v)}' for k,v in C.items() if v])
    print('   giao xuyen than:',gom([(T(i),d['sp']['torso']) for i,d in enumerate(r) if d['sp']['torso']]),'| dau:',gom([(T(i),d['sp']['head']) for i,d in enumerate(r) if d['sp']['head']]))
