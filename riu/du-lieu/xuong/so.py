import numpy as np, json
d = np.load('xuong.npz'); k = d['k'].copy(); lap = d['lap']; k[..., 1] *= -1; g = np.radians(d['goc']); c = np.load('combo.npz'); ck = c['k'][..., [0, 2]]; ca = c['ax'][..., [0, 2]]; n = 208
def met(k, ank=0):
    A = lambda a, b, c_: np.degrees(np.arccos(np.clip(((k[:, a] - k[:, b]) * (k[:, c_] - k[:, b])).sum(-1) / np.linalg.norm(k[:, a] - k[:, b], axis=1) / np.linalg.norm(k[:, c_] - k[:, b], axis=1), -1, 1)))
    hip = k[:, 19]; H = hip[:, 1] - np.minimum(k[:, 15, 1], k[:, 16, 1]); t = k[:, 18] - hip; return dict(H=H / np.percentile(H, 97), lean=np.degrees(np.arctan2(t[:, 0], t[:, 1])), gR=A(12, 14, 16), gL=A(11, 13, 15), kR=A(6, 8, 10), kL=A(5, 7, 9), buoc=np.abs(k[:, 15, 0] - k[:, 16, 0]) / np.percentile(H, 97))
m, p = met(k), met(ck); v = ca[:, 1] - ca[:, 0]; pg = np.degrees(np.unwrap(np.arctan2(v[:, 1], v[:, 0]))); mg = d['goc']; dl = (pg - mg + 180) % 360 - 180
np.savez('so.npz', **{'m_' + a: b for a, b in m.items()}, **{'p_' + a: b for a, b in p.items()}, mg=mg, pg=pg, dl=dl)
for f in (24, 42, 51, 59, 62, 65, 67, 69, 78, 87, 91, 92, 93, 98, 103, 111, 121, 131, 141, 149, 152, 155, 170, 191, 206, 218, 230): i = f - 24; print(f, 'hong %.2f/%.2f nghieng %d/%d goiP %d/%d goiT %d/%d buoc %.2f/%.2f riu %d lech %d' % (m['H'][i], p['H'][i], m['lean'][i], p['lean'][i], m['gR'][i], p['gR'][i], m['gL'][i], p['gL'][i], m['buoc'][i], p['buoc'][i], (mg[i] + 180) % 360 - 180, dl[i]))
print('TB lech: nghieng %.0f, hong %.2f, riu %.0f' % (np.abs(m['lean'] - p['lean']).mean(), np.abs(m['H'] - p['H']).mean(), np.abs(dl).mean())); s = np.abs(np.diff(mg)); print('nhanh nhat', [(int(i + 25), int(s[i])) for i in np.argsort(-s)[:10]])
