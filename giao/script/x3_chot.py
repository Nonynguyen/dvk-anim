# -*- coding: utf-8 -*-
"""Xuong cuoi: dao nhan trai/phai tu khung 38, giao danh dau tay (chuoi -> mui), huong than doc bang mat, so lieu tung khung. Ra xuong.npz, du_lieu.json"""
import numpy as np, json
z = np.load('xuong_may.npz'); f = z['f'].tolist(); k = z['k'].copy(); s = z['s'].copy(); n = len(f); I = {a: i for i, a in enumerate(f)}
SW = np.arange(26)
for a, b in ((1,2),(3,4),(5,6),(7,8),(9,10),(11,12),(13,14),(15,16),(20,21),(22,23),(24,25)): SW[a], SW[b] = b, a
for i in range(n):
    if f[i] >= 38: k[i], s[i] = k[i, SW], s[i, SW]
i = I[65]; k[i, [5, 7, 9]] = (805, 215), (730, 130), (665, 118); k[i, [6, 8, 10]] = (768, 190), (765, 292), (705, 205); s[i, 5:11] = .4
# giao: khung: (chuoi x, y, mui x, y, chieu sau cua mui: + ra xa may quay, - ve phia may, 0 gan song song man hinh, khuat?)
G = {18:(1115,440,368,951,0),20:(1115,440,368,951,0),23:(1100,530,395,870,0),24:(942,830,1020,30,0),25:(1110,750,900,-60,0),27:(1010,760,690,70,-1),28:(800,590,595,240,-1,1),30:(545,785,758,284,1),31:(540,785,765,290,1),32:(444,804,771,334,1),34:(437,756,716,403,1),
 35:(790,690,330,515,-1),37:(925,672,620,610,-1),38:(735,710,1560,715,0),41:(1010,690,410,560,1),43:(940,660,295,335,1),44:(625,505,905,165,1),46:(509,510,1227,171,1),47:(535,474,1153,254,1),49:(590,474,1007,288,1),50:(630,475,850,320,1),52:(685,450,690,320,1,1),53:(670,500,555,295,1,1),
 55:(771,686,300,395,-1),56:(650,725,1190,930,-1),58:(464,671,1201,921,0),59:(437,705,1166,902,1),60:(425,666,1056,875,1),61:(430,671,1056,875,1),62:(463,565,920,835,1),63:(528,268,815,650,1),65:(616,75,728,278,1,1),66:(585,22,680,110,1,1),67:(512,57,620,110,1,1),69:(475,85,530,115,1,1),70:(500,135,385,82,1,1),
 72:(470,270,330,165,1,1),74:(560,420,360,275,1,1),76:(800,710,200,390,-1),77:(880,745,1130,725,-1,1),78:(485,745,1180,835,0),80:(515,625,370,790,1),98:(565,680,385,815,1),99:(510,660,512,830,1),101:(445,610,760,870,1,1),102:(435,530,910,895,1),104:(540,395,1020,975,0),105:(680,235,965,1015,0),
 107:(775,205,735,1000,0),108:(895,285,530,880,-1),109:(1125,500,250,405,0),111:(1060,755,520,100,0),112:(925,800,870,90,0),114:(605,835,1270,365,0),116:(655,680,1010,740,-1),118:(745,700,725,920,-1,1),119:(880,560,460,1030,-1),121:(953,531,334,1028,-1),122:(981,526,290,1018,0),124:(992,527,280,1018,0),
 125:(987,522,275,1018,0),127:(987,522,275,1018,0),128:(987,522,275,1018,0),130:(987,522,275,1018,0),131:(997,515,298,998,0),133:(978,548,230,995,0),134:(610,530,700,920,-1),136:(640,620,1270,370,0),137:(640,620,1270,370,0)}
for a, x, y in ((81,270,735),(83,295,717),(84,322,726),(86,322,733),(87,299,733),(89,299,733),(90,290,728),(91,295,726),(92,295,726),(94,290,724),(95,299,746),(96,318,772)):     # giao xuoi theo canh tay: chuoi khuat sau tay
    w = k[I[a], 9]; d = (w - (x, y)) / np.linalg.norm(w - (x, y)); G[a] = (*(np.array([x, y]) + d * 290).round(), x, y, 1, 1)
g = np.full((n, 6), np.nan)
for a, v in G.items(): g[I[a], :len(v)] = v; g[I[a], 5] = v[5] if len(v) > 5 else 0
LM = 915.; L = np.hypot(g[:, 2] - g[:, 0], g[:, 3] - g[:, 1]); sau = np.sqrt(np.clip(1 - (L / LM) ** 2, 0, 1)) * np.sign(g[:, 4])
# huong than (do): 0 = mat ve may quay, +90 = quay mat sang trai anh, am dan = xoay qua phai anh roi ra sau
Y = {18:0,23:0,24:20,25:35,27:15,28:25,30:70,34:80,35:50,37:-75,38:-140,40:-180,41:-215,43:-255,44:-285,46:-305,49:-318,52:-330,53:-338,55:-345,56:-480,58:-570,59:-590,61:-610,62:-620,63:-630,65:-650,66:-675,67:-680,70:-690,72:-685,74:-690,76:-705,77:-805,78:-845,81:-855,96:-850,98:-840,99:-835,101:-815,102:-805,104:-775,105:-762,109:-750,112:-742,114:-725,116:-720,133:-720,134:-705,137:-770}
yaw = np.interp(f, list(Y), list(Y.values()))
ok = tot = 0; bad = []
for i in range(n):
    c = np.cos(np.radians(yaw[i])); dx = k[i, 5, 0] - k[i, 6, 0]; dh = k[i, 11, 0] - k[i, 12, 0]        # mat ve may: vai trai nam ben phai anh
    if abs(c) > .35:
        tot += 1; r = np.sign(dx) == np.sign(c) or np.sign(dh) == np.sign(c); ok += r
        if not r: bad.append((f[i], int(yaw[i]), int(dx), int(dh)))
print(f'kiem cheo huong than voi vai/hong: {ok}/{tot}, lech:', bad)
A = lambda a, b, c: np.degrees(np.arccos(np.clip(((k[:, a] - k[:, b]) * (k[:, c] - k[:, b])).sum(-1) / np.linalg.norm(k[:, a] - k[:, b], axis=1) / np.linalg.norm(k[:, c] - k[:, b], axis=1), -1, 1)))
hip = (k[:, 11] + k[:, 12]) / 2; t = k[:, 18] - hip; low = np.maximum(k[:, 15, 1], k[:, 16, 1]); f_ = np.array(f); cao = np.linalg.norm(k[I[40], 17] - (hip[I[40], 0], low[I[40]])); 
san = np.interp(f_, [18, 34, 40, 50, 56, 61, 78, 98, 107, 137], [921, 955, 960, 950, 975, 965, 995, 1000, 995, 992]); nhay = np.where((f_ >= 62) & (f_ <= 74), np.clip(san - low, 0, None) / cao, 0)
def tay(i):                                        # tay nao tren can giao: khoang cach co tay toi duong giao
    if np.isnan(g[i, 0]): return ''
    p, q = g[i, :2], g[i, 2:4]; u = (q - p) / L[i]; o = ''
    for nm, j in (('P', 10), ('T', 9)):
        e = k[i, j] - p; o += nm if abs(u[0] * e[1] - u[1] * e[0]) < 48 and -60 < e @ u < L[i] + 60 else ''
    return o
def ghi(i): return 'T' if 81 <= f[i] <= 101 else 'P' if f[i] <= 24 or 116 <= f[i] <= 134 else tay(i)
goc = np.degrees(np.arctan2(-(g[:, 3] - g[:, 1]), g[:, 2] - g[:, 0])); np.savez('xuong.npz', f=f, k=k, s=s, g=g, yaw=yaw)
D = dict(f=f, k=k[:, 5:20].round(1).tolist(), s=s[:, 5:20].round(2).tolist(), g=[None if np.isnan(r[0]) else [round(float(v), 1) for v in r] for r in g], sau=[None if np.isnan(v) else round(float(v), 2) for v in sau], yaw=yaw.round().tolist(), lean=np.degrees(np.arctan2(t[:, 0], -t[:, 1])).round().tolist(),
 hong=((low - hip[:, 1]) / (low - hip[:, 1])[I[107]]).round(2).tolist(), gP=A(12, 14, 16).round().tolist(), gT=A(11, 13, 15).round().tolist(), nhay=nhay.round(2).tolist(), tay=[ghi(i) for i in range(n)], goc=[None if np.isnan(v) else round(float(v)) for v in goc]); json.dump(D, open('du_lieu.json', 'w'))
for a in (18, 32, 38, 44, 49, 55, 58, 61, 66, 69, 74, 78, 90, 102, 107, 111, 116, 128): i = I[a]; print(a, 'than', int(yaw[i]), 'nghieng', D['lean'][i], 'hong', D['hong'][i], 'goi P/T', D['gP'][i], D['gT'][i], 'nhay', D['nhay'][i], 'tay', D['tay'][i], 'giao', D['goc'][i], 'sau', D['sau'][i])
print('tin cay TB', round(float(s[:, 5:17].mean()), 2), 'khung yeu nhat', [(f[i], round(float(s[i, 5:17].mean()), 2)) for i in np.argsort(s[:, 5:17].mean(1))[:8]], '| tay', ''.join(f'{a}:{b} ' for a, b in zip(f, D['tay'])))
