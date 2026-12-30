import re
s=open('anims/riu/tmp/vong/giai3d_v1.py',encoding='utf8').read()
def th(a,b):
    global s; assert a in s,a[:70]; s=s.replace(a,b)
i=s.index("yawC = kn("); j=s.index("ay = kn(")
s=s[:i]+'''yawC = kn({0:-10,5:-5,11:-22,13:-42,15:-68,17.3:-74,18.4:-32,19.3:12,20:38,21.3:66,22:80,23:90,24.3:98,27:86,30:66,31.3:66,33.7:68,35:60,36.2:45,37.1:30,37.8:18,38.6:4,39.6:-8,41:-20,44:-16,46:-12})
yawP = kn({0:0,11:-4,13:-14,15:-28,16.5:-20,17.5:10,18.4:34,19.3:48,20:58,21.3:68,23:72,30:68,32:60,33.7:52,35:35,37:16,38.6:8,41:3,46:0})      # hong xoay truoc, vai theo sau
GAP = kn({0:.85,5:.8,11:.75,15:.45,17:.22,18.4:.22,20:.32,22:.45,24:.65,27:1.1,30:1.0,33.7:.7,36.2:.3,38:-.10,39.6:-.05,41:.5,44:.95,46:.95}); HZ = kn({0:.54,5:.55,11:.57,14:.59,17:.65,18.4:.63,20:.56,21.3:.50,23:.45,27:.41,30:.42,33:.56,36:.66,38.6:.72,41:.60,44:.54,46:.53}); TRC = kn({0:0,12.5:0,14.5:1,18:1,19.2:0,25:0,26.6:1,35.5:1,36.5:0,46:0}); kc = {36.6:(.12,-.33,-.12),37.8:(.10,-.24,.22),38.6:(-.06,-.14,.42),39.6:(-.36,-.16,.33),40.4:(-.46,-.22,.0)}; TAYC = np.stack([np.interp(pt, sorted(kc), [kc[k][i] for k in sorted(kc)]) for i in range(3)], -1); WTC = kn({0:0,36:0,37:1,40:1,41:0,46:0}); CAO = kn({0:0,15:0,17.4:1,24.3:1,26.5:0,46:0}); DUOI = kn({0:0,14:0,16:.5,18:1,24.3:1,26:0,46:0})
'''+s[j:]
s=re.sub(r"gR = kn\(\{.*?\}\); gL = kn\(\{.*?\}\)","gR = kn({0:.50,5:.58,11:.56,15:.52,15:.44,17:.34,18.4:.25,20:.205,23:.205,24.3:.27,25.6:.33,30:.34,33.7:.36,36.2:.44,37.8:.46,39.6:.44,41:.54,44:.56,46:.53}); gL = kn({0:.14,5:.34,11:.30,15:.20,17:.15,18.4:.11,23:.105,24.3:.13,25.6:.19,30:.20,33.7:.22,36.6:.30,37.5:.28,45:.05,46:.06})",s)
th("nrm(.62 * fC *","nrm(GAP[:, None] * fC *"); th("[[.6, 1.6]])","[[2.2, 3.]])")
th("WO = np.array([1, 1, .6,","WO = np.array([.7, .35, .15,")
th("    for w in (.25, .5, .75, 1.):","""    o.append((P[:, 0, 2] - HZ)[:, None] * 9)
    for j_ in (5, 8): o.append(((P[:, j_, 2] - P[:, 1, 2] + .14) * CAO)[:, None] * 12)      # quet ngang nguc
    for j_, r_ in ((5, .30), (8, .30)): q_ = P[:, j_] - P[:, 0]; bd = P[:, 1] - P[:, 0]; q_ = q_ - bd * np.clip((q_ * bd).sum(1) / (bd * bd).sum(1), -.2, 1)[:, None]; o.append((np.minimum(0, (q_ * fC).sum(1) - r_) * TRC)[:, None] * 14)      
    q_ = P[:, 5] - P[:, 0] - bd * .5; o.append((np.maximum(0, -(q_ * rC).sum(1) - .07) * TRC)[:, None] * 14); o.append((np.minimum(0, (q_ * fC).sum(1) - .36) * TRC)[:, None] * 10)
    o.append((P[:, 5] - P[:, 1] - TAYC) * (WTC * 9)[:, None])      # tay phai gio cao, riu vong qua dau
    for a, b in ((3, 5), (6, 8)): o.append((np.minimum(0, np.linalg.norm(P[:, b] - P[:, a], axis=1) - (.56 if a == 3 else .53)) * DUOI)[:, None] * 16)      # tay duoi luc quet
    bd = P[:, 1] - P[:, 0]
    for a, b, w, rr in ((3, 4, .8, .17), (3, 4, 1, .24), (4, 5, .35, .26), (4, 5, .7, .26), (4, 5, 1, .26), (6, 7, .8, .17), (6, 7, 1, .20), (7, 8, .35, .235), (7, 8, .7, .25), (7, 8, 1, .26)):      # tay khong xuyen than
        q_ = P[:, a] + (P[:, b] - P[:, a]) * w - P[:, 0]; uu = np.clip((q_ * bd).sum(1) / (bd * bd).sum(1), -.2, 1)[:, None]; o.append(np.minimum(0, np.linalg.norm(q_ - bd * uu, axis=1) - rr)[:, None] * 14)
    for w in (.25, .5, .75, 1.):""")
th("- .24)[:, None] * 8); o.append((np.minimum(0, -(q_ * rC).sum(1) - .24)","- .27)[:, None] * 12); o.append((np.minimum(0, -(q_ * rC).sum(1) - .24)")
th("37:0,37.6:1,39:1,39.8:0","36.6:0,37.2:1,39.3:1,40:0"); th("[:, 2] - .05) * DAU)[:, None] * 6)","[:, 2] - .16) * DAU)[:, None] * 12)")
s=s[:s.index("bl = np.array(")]+s[s.index("bl = np.array("):]
s+='''
bd = P[:, 1] - P[:, 0]
for n, a, b in (('P', 4, 5), ('T', 7, 8)): print('tay-than min cm', n, (np.min([(lambda q_: np.linalg.norm(q_ - bd * np.clip((q_ * bd).sum(1) / (bd * bd).sum(1), -.2, 1)[:, None], axis=1))(P[:, a] + (P[:, b] - P[:, a]) * w - P[:, 0]) for w in (0, .35, .7, 1)], 0) * 100).round().astype(int).tolist())
print('duoi tay P', np.linalg.norm(P[:, 5] - P[:, 3], axis=1)[15:26].round(2), 'T', np.linalg.norm(P[:, 8] - P[:, 6], axis=1)[15:26].round(2)); print('tay z - co z', (P[15:27, 5, 2] - P[15:27, 1, 2]).round(2), 'co z', P[15:27, 1, 2].round(2)); print('dau riu z', P[15:26, 16, 2].round(2))
'''
th("(1 - .75 * nhanh)[:, None]","(1 - .75 * np.maximum(nhanh, WTC))[:, None]")
th("24.3:.5,25.3:.35,30:.3,31.3:.3,33.7:.25,35:.4","24.3:.66,25.3:.68,30:.66,31.3:.66,33.7:.64,35:.68")
th("WO = np.array(","dR = kn({0:-.24,11:-.24,13:-.24,16:-.12,18:.04,19:.19,30:.19,32:.05,34:-.12,36:-.24,46:-.24}); OB[:, 11, 0] += dR * S; OB[:, 10, 0] += dR * S * .55; OB[:, 11, 1] += kn({0:0,17:0,19:7,30:7,32:0,46:0})      # chan phai dang rong\nWO = np.array(")
i=s.index("def slp(p)"); s=s[:i]+"""GV = {14:(140,-.10),16:(137,-.05),17.2:(146,-.03),18.4:(174,-.02),19.3:(204,0),20:(230,.01),21.3:(283,.01),22:(312,.01),23:(357,.02),24.3:(410,.02),25.4:(448,-.01),26.6:(475,-.04),28:(489,-.09),31.3:(494,-.14)}      # huong can luc quet: goc nhin tu tren xuong, do cao; quay deu, dai
kk = [p for p in kk]; DK = [d for d in DK]
for p in [q for q in kk if 12.9 < q < 31.4]: i_ = kk.index(p); kk.pop(i_); DK.pop(i_)
for p, (g_, z_) in GV.items(): c__ = np.sqrt(1 - z_ * z_); kk.append(p); DK.append(np.array([np.cos(np.radians(g_)) * c__, np.sin(np.radians(g_)) * c__, z_]))
o_ = np.argsort(kk); kk = [kk[i] for i in o_]; DK = np.array([DK[i] for i in o_])
"""+s[i:]
th("wt[:, 15:] *= (1 - .6 * nhanh)[:, None]","wt[:, 15:] *= (1 - .6 * nhanh)[:, None]; wt[:, [5, 8, 15, 16]] *= (1 - .85 * VUNG)[:, None]; wt[:, [4, 7]] *= (1 - .7 * VUNG)[:, None]")
th("SAU = kn(","VUNG = kn({0:0,12:0,14.5:1,31:1,34:.5,36:0,46:0}); SAU = kn(")
th("SAU = kn({0:0,23:0,24:1","SAU = kn({0:0,25:0,26.6:1")
open('anims/riu/tmp/xuong_b/giai3d.py','w',encoding='utf8').write(s)
