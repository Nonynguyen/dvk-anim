import json,math,sys
for n in('moi','cu'):
    print(n)
    for r in json.load(open(n+'.json')):
        if r['t'] in(164,166,168,169,169.5,170,172,176,180,181.5): print(r['t'],'min r mm L %.1f R %.1f'%(1e3*r['rminl'],1e3*r['rminr']),'R khop',' | '.join(k[:2]+' '+' '.join('%3.0f'%(1000*math.hypot(*r['Jr'][k+s][:2])) for s in('01','02','03','T')) for k in('thumb','index','middle','ring','pinky')),r['penr'])
