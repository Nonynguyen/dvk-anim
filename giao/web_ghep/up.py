"""cap nhat trang: up.set(buoc, st=..., text=..., notes=[...], imgs=[(tep, chu thich)])"""
import json, os, time
H = os.path.dirname(os.path.abspath(__file__)); J = H + '/status.json'
def save(S): S['time'] = time.strftime('%H:%M:%S'); json.dump(S, open(J, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); open(H + '/status.js', 'w', encoding='utf-8').write('window.STATUS=' + json.dumps(S, ensure_ascii=False) + ';')
def set(i=None, now=None, finished=None, **k):
    S = json.load(open(J, encoding='utf-8'))
    if i: S['steps'][i - 1].update({a: ([[m[0], m[1], int(os.path.getmtime(H + '/img/' + m[0]))] for m in b] if a == 'imgs' else b) for a, b in k.items()})
    if now: S['now'] = now
    if finished is not None: S['finished'] = finished
    save(S)

def moi(**k):
    """muc clip moi o dau trang: up.moi(now=..., phan=[...], steps=[...])"""
    S = json.load(open(J, encoding='utf-8')); M = S.setdefault('moi', {}); M.update(k); M['time'] = time.strftime('%H:%M:%S')
    json.dump(S, open(J, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); open(H + '/status.js', 'w', encoding='utf-8').write('window.STATUS=' + json.dumps(S, ensure_ascii=False) + ';')
