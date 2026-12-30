"""a10_truot_rate.py <clip.npz> <ra.json> <v_walk> <v_run> : truot chan cua AS_Walk / AS_Run khi UE phat dung play rate va capsule chay 180 / 320 cm/s.
Lay mau 30 va 60 khung/giay o khung le (noi suy tuyen tinh nhu UE). Diem do: got va dem ban chan dang cham san."""
import numpy as np, sys, json
z = np.load(sys.argv[1], allow_pickle=True); out = {}
for c, v0, dich in (('AS_Walk', float(sys.argv[3]), 180.), ('AS_Run', float(sys.argv[4]), 320.)):
    M = z[c]; b = list(z[c + '|b']); N = len(M) - 1; r = dich / v0; res = {}
    for hz in (30, 60):
        d = r * 30 / hz; te = []; dr = []
        for ph in np.arange(0, 1, .25):
            t = ph + np.arange(int(4 * N / d)) * d; k = np.floor(t).astype(int); f = (t - k)[:, None]
            for s in 'lr':
                X = M[:, b.index('ball_' + s), :3, 3] * 100; X = X[k % N] * (1 - f) + X[k % N + 1] * f; lo = X[:, 2] < X[:, 2].min() + .25; w = X.copy(); w[:, 1] -= dich * np.arange(len(t)) / hz; g = lo[1:] & lo[:-1]; e = np.linalg.norm(np.diff(w[:, :2], axis=0), axis=1); te.append(e[g].max()); i = 0   # nhan vat quay ve -Y, ban chan lui ve +Y trong khung cuc bo
                while i < len(lo):
                    if lo[i]:
                        j = i
                        while j + 1 < len(lo) and lo[j + 1]: j += 1
                        dr.append(np.linalg.norm(w[j, :2] - w[i, :2])); i = j
                    i += 1
        res['%d_fps' % hz] = dict(truot_max_cm_khung=round(float(max(te)), 3), troi_max_mot_lan_cham_cm=round(float(max(dr)), 3))
    out[c] = dict(toc_do_capsule_cm_s=dich, play_rate=round(r, 4), nhip_buoc_moi_phut=round(120 / (N / 30) * r, 1), **res); print(c, out[c])
json.dump(out, open(sys.argv[2], 'w', encoding='utf8'), ensure_ascii=False, indent=1)
