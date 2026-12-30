"""a10_qa_baocao.py -- viet ketqua.json, anh khung xấu nhất, report.md (tieng Viet) cho a10_qa_chay.py"""
import json, os, time, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import a10_qa_lib as L, a10_qa_do as D
TEN_KQ = {'DAT': 'Đạt', 'LOI': 'Lỗi', 'CANH_BAO': 'Cảnh báo', 'CHUA_DO': 'Chưa đo', 'THAM_KHAO': 'Tham khảo'}
LY_DO = [
    ('Khung nối, góc xương', 'Đạt ≤ 2°, Lỗi > 5°', 'Clip nối thẳng phải trùng dáng. Dưới 2° không nhìn ra ở cự ly 3 m của camera; trên 5° ở đầu là nhảy thấy rõ (lỗi cũ là 17°).'),
    ('Khung nối, vị trí xương', 'Đạt ≤ 1 cm, Lỗi > 3 cm', '1 cm là khoảng 2 điểm ảnh ở cự ly 3 m, FOV 75°, màn 1080p.'),
    ('Khung nối, váy khăn xích', 'Đạt ≤ 6°, Lỗi > 15°', 'Vải mềm và có trộn 0,08 đến 0,2 s nên nới hơn thân.'),
    ('Vòng lặp, tư thế', 'Đạt ≤ 0,1, Lỗi > 0,5 (cm hoặc độ)', 'Khung cuối phải là bản sao khung đầu.'),
    ('Vòng lặp, vận tốc', 'Đạt ≤ 1,2 lần, Lỗi > 1,6 lần', 'Bước đổi vận tốc ở mối nối chia cho bước lớn nhất bên trong clip của chính xương đó. Trên 1 nghĩa là chỗ gắt nhất nằm đúng mối nối.'),
    ('Chân trượt', 'Đạt ≤ 0,5 cm/khung, Lỗi > 1', '0,5 cm/khung = 15 cm/s, khoảng 8% tốc độ đi. Đo trung vị các đỉnh đế giày chạm sàn, bỏ một khung sát mép pha chạm (báo riêng).'),
    ('Trôi cộng dồn mỗi pha chạm', 'Đạt ≤ 2 cm, Lỗi > 4 cm', 'Bắt trường hợp trượt chậm đều mà từng khung vẫn dưới ngưỡng. 4 cm là nửa bề ngang đế giày.'),
    ('Tốc độ chân trụ so với khai báo', 'Đạt ≤ 5%, Lỗi > 12%', '5% của 180 cm/s là 0,3 cm/khung, còn dưới ngưỡng trượt.'),
    ('Lún sàn', 'Đạt ≤ 0,5 cm, Lỗi > 1 cm', 'Đế giày ở tư thế nghỉ nằm đúng 0. Cỏ và đất che được khoảng 1 cm.'),
    ('Lơ lửng', 'Đạt ≤ 1 cm, Lỗi > 2 cm', 'Chân thấp nhất của mỗi khung. Không áp cho Run; với Jump và SlashHeavy chỉ xét ngoài đoạn rời đất đến chạm đất đã khai.'),
    ('Gối, khuỷu gập ngược', 'Đạt 0°, Lỗi > 5°', 'Góc có dấu quanh trục bản lề giải phẫu, 0° là chi thẳng.'),
    ('Gối lệch ngang', 'Đạt ≤ 20°, Lỗi > 35°', 'Tư thế nghỉ của rig đã lệch khoảng 3,5°; người thật lệch dưới 10°.'),
    ('Khung nhảy (giật)', 'Đạt ≤ 1,3 lần, Lỗi > 1,8 lần mức tự nhiên', 'Sai phân bậc 4 chia 6: một khung bị nhảy h cm cho đúng h. Mức tự nhiên là giá trị lớn nhất đo trên 6 clip nguồn lấy mẫu 30 fps (đi: gối 1,5 cm, bàn chân 1,7 cm, tay 0,8 cm; chém và nhảy: tay 5,3 cm). Có clip nguồn tương ứng thì so với đúng xương và đoạn đó của nguồn.'),
    ('Kiếm cắt thân, đầu, váy, khăn, tóc', '0 cặp mặt giao nhau', 'Lưỡi kiếm xuyên người luôn là lỗi. Có nội suy khung con khi mũi đi quá 8 cm mỗi khung.'),
    ('Kiếm dưới sàn', 'Đạt ≤ 0,2 cm, Lỗi > 1 cm', ''),
    ('Tay ôm cán', 'Đạt ≥ 240°, Lỗi < 200°', 'Phần chu vi cán có da tay trong vòng 0,8 cm. Dưới 200° thì cán tuột ra khỏi lòng tay.'),
    ('Tay lún vào kiếm', 'Đạt ≤ 0,5 cm, Lỗi > 1 cm', 'Cán bán kính 1,8 cm; trong là đếm số vòng quấn theo tia trên lưới kiếm thật.'),
    ('Kiếm xoay trong tay lúc vung', 'Đạt ≤ 3, Lỗi > 10 (độ mỗi khung, hoặc 5 × cm mỗi khung)', 'Lúc vung cán phải cố định trong tay.'),
    ('Cạnh chém đi trước', 'Đạt ≤ 25° ở khung nhanh nhất, ≤ 30° trung vị; Lỗi > 45°', 'Quá 45° là vỗ bằng mặt phẳng lưỡi. Đo tại điểm cách tay 95 cm.'),
    ('Khung lưỡi nhanh nhất', 'Đạt lệch ≤ 1 khung, Lỗi > 2', '1 khung = 33 ms, dưới ngưỡng nghe lệch tiếng.'),
    ('Giống nguồn, hướng chân', 'Trung vị ≤ 12°, Lỗi > 20°', 'Hai bộ xương lệch nhau 5 đến 6° ở đùi ngay tư thế nghỉ.'),
    ('Giống nguồn, hướng tay', 'Trung vị ≤ 15°, Lỗi > 28°', 'Nới cho việc giữ kiếm dài 156 cm khỏi chạm người.'),
    ('Giống nguồn, hông, ngực, đầu', 'Trung vị ≤ 15°, Lỗi > 25°', 'So phép quay so với tư thế nghỉ của mỗi bộ xương.'),
    ('Giống nguồn, biên độ', 'Tỉ lệ ≤ 1,35, Lỗi > 1,8', 'Nhấp nhô, xoay, nghiêng hông, xoay ngực, tầm vươn chân và tay trái, chuẩn hóa theo chiều cao hông. Bị là phẳng thì tỉ lệ này tăng vọt.'),
    ('Giống nguồn, pha bước', 'Lệch ≤ 1 khung, Lỗi > 2,5', 'Tương quan chéo của tầm vươn hai bàn chân và nhấp nhô hông.'),
]


def bieu_do(y, ten, f0, ft):
    """cot theo khung: do nhay cua mot xuong so voi muc tu nhien; do = vuot nguong Loi"""
    im = Image.new('RGB', (640, 720), (255, 255, 255)); d = ImageDraw.Draw(im); y = np.array(y); x0, x1, y0, y1 = 70, 610, 610, 120; mx = max(2., np.ceil(y.max() * 2) / 2); Y = lambda v: y0 - (y0 - y1) * v / mx; b = (x1 - x0) / len(y); w = max(1, min(24, b - 2))
    d.text((24, 22), f'Độ nhảy của {ten} theo khung', font=ft(24), fill=(25, 25, 25)); d.text((24, 56), 'số lần so với mức tự nhiên lớn nhất đo trên clip nguồn', font=ft(17), fill=(102, 102, 102))
    for v in np.arange(0, mx + .01, .5 if mx <= 4 else np.ceil(mx / 6)): d.line([x0, Y(v), x1, Y(v)], fill=(230, 230, 230)); d.text((24, Y(v) - 9), f'{v:g}'.replace('.', ','), font=ft(16), fill=(102, 102, 102))
    for k, v in enumerate(y):
        x = x0 + (k + .5) * b - w / 2; c = (220, 60, 61) if v > 1.8 else (37, 125, 224)
        if Y(0) - Y(v) >= 1: d.rounded_rectangle([x, Y(v), x + w, y0], min(4, w / 2, (y0 - Y(v)) / 2), fill=c, corners=(True, True, False, False))
    for v, t in ((1.3, 'Đạt tới 1,3'), (1.8, 'Lỗi trên 1,8')): [d.line([x, Y(v), x + 6, Y(v)], fill=(102, 102, 102), width=2) for x in range(x0, x1, 10)]; tw = d.textlength(t, font=ft(15)); d.rectangle([x1 - tw - 6, Y(v) - 21, x1, Y(v) - 3], fill=(255, 255, 255)); d.text((x1 - tw - 3, Y(v) - 21), t, font=ft(15), fill=(102, 102, 102))
    k = int(y.argmax()); t = f'{y[k]:.1f}'.replace('.', ','); d.text((x0 + (k + .5) * b - d.textlength(t, font=ft(18)) / 2, Y(y[k]) - 24), t, font=ft(18), fill=(25, 25, 25)); st = max(1, int(np.ceil(len(y) / 10 / 5) * 5) if len(y) > 20 else 2)
    for k in range(0, len(y), st): t = str(k); d.text((x0 + (k + .5) * b - d.textlength(t, font=ft(16)) / 2, y0 + 8), t, font=ft(16), fill=(102, 102, 102))
    d.text((x0, y0 + 36), 'Khung (cột đỏ: vượt ngưỡng Lỗi)', font=ft(16), fill=(102, 102, 102)); return im


def anh(P, KQ, C, NG, luoi_cua, that, K, H, blender, TAM, RA, bo, nguon_cua):
    viec, nhan = [], {}
    for n, o in KQ.items():
        c = C[n]; m = luoi_cua(n); Rl, Pl = c.cuc_bo(); q = L.R2q(Rl); chon, thay = [], set()
        for x in o.anh:
            k = re.split(r'[\d.]', x[2])[0][:16]
            if k not in thay: thay.add(k); chon.append(x)
            if len(chon) == 2: break
        nhan[n] = chon
        for i, (_, t, ch, dg) in enumerate(chon):
            t = float(np.clip(t if t is not None else 0, 0, c.n - 1)); f = min(int(t), c.n - 2); a = np.array([t - f]); R, Pp = L.fk(c.cha, L.q2R(L.slerp(q[[f]], q[[f + 1]], a[:, None, None])), Pl[[f]] * (1 - a) + Pl[[f + 1]] * a); A, RR, PP = m.khop(c, R, Pp); V = m.skin(A[0]); hb, kb = m.i['head'], m.i['Sword_R']; ql = np.zeros((0, 2, 3)); rong = 70
            mau = np.arange(len(m.slot)) if that[n] else np.array([5 if 'Head' in s or 'Body' in s else 6 if 'Eye' in s else 2 if 'Cloth' in s else 12 if 'Gold' in s else 3 if s in ('M_Glove', 'M_Silver') else 0 for s in m.slot])
            cau = lambda X, k, d=None: np.array([[X.P[k, X.i[a]], X.P[k, X.i[b]]] for a, b in L.CHI + [('pelvis', 'chest'), ('chest', 'neck'), ('neck', 'head'), ('chest', 'upperarm_l'), ('chest', 'upperarm_r'), ('pelvis', 'thigh_l'), ('pelvis', 'thigh_r'), ('foot_l', 'ball_l'), ('foot_r', 'ball_r')]])
            if ch.startswith(('Đầu nối', 'Cuối nối')): T, fb = o.so['noi_' + ch.split()[0]][:2]; ql = cau(C[T], fb)
            elif 'nguon' in o.so and ch.startswith('Khác nguồn'):
                s = NG[o.so['nguon']['ten']]; X = L.lay_mau(s, [np.interp(t, np.arange(c.n), o.so['nguon']['khung_nguon'])], o.so['nguon']['ten'] in L.NGUON_LAP and 'To' not in n); ql = cau(X, 0); ql = (ql - X.p('pelvis')[0] * [1, 1, 0]) * c.Pn[c.i['pelvis'], 2] / s.Pn[s.i['pelvis'], 2] + c.p('pelvis')[f] * [1, 1, 0]; rong = 130
            diem = np.array(dg, float) if isinstance(dg, (list, np.ndarray)) else PP[0, m.i[dg]] if dg in m.i else np.full(3, np.nan)
            z = f'{bo}/anh_{n}_{i}.npz'; np.savez(z, V=V, T=m.T, mau=mau[m.tm], K=K['V'] @ RR[0, kb].T + PP[0, kb], KT=K['T'], H=H['V'] @ RR[0, hb].T + PP[0, hb], HT=H['T'], diem=diem, que=ql, goc=PP[0, m.i['pelvis']], rong=rong); viec.append(dict(npz=z, ra=f'{bo}/anh_{n}_{i}'))
    for k in range(0, len(viec), 12): blender('a10_qa_anh.py', viec[k:k + 12], f'anh{k // 12}')
    ft = lambda s: ImageFont.truetype('C:/Windows/Fonts/arial.ttf', s); ds = {}
    for n, chon in nhan.items():
        im = Image.new('RGB', (1920, 60 + 760 * len(chon)), (24, 28, 36)); d = ImageDraw.Draw(im); so = [h['kq'] for h in KQ[n].h]; d.text((16, 14), f"{n}   {so.count('LOI')} lỗi, {so.count('CANH_BAO')} cảnh báo   (que cam: tư thế đối chiếu, vòng đỏ: chỗ lỗi)", font=ft(26), fill=(240, 240, 240))
        for i, x in enumerate(chon):
            xy = json.load(open(f'{bo}/anh_{n}_{i}.json'))
            for v in range(3):
                g = Image.open(f'{bo}/anh_{n}_{i}_{v}.png').convert('RGB')
                if xy[v]: r_ = 60 if v == 2 else 22; u = ImageDraw.Draw(g); [u.ellipse([xy[v][0] - k, xy[v][1] - k, xy[v][0] + k, xy[v][1] + k], outline=c_, width=w_) for k, c_, w_ in ((r_ + 2, (255, 255, 255), 8), (r_, (220, 60, 61), 4))]
                im.paste(g, (640 * v, 100 + 760 * i))
            if x[2].startswith('Giật') and x[3] in KQ[n].so['chuoi_giat']: im.paste(bieu_do(KQ[n].so['chuoi_giat'][x[3]], 'mũi kiếm' if x[3] == 'Sword_R' else x[3], x[1], ft), (1280, 100 + 760 * i))
            d.text((16, 66 + 760 * i), f'Khung {x[1]:.4g}: {x[2]}', font=ft(24), fill=(255, 190, 90) if x[0] else (170, 230, 170))
        im.save(f'{RA}/{n}_xau_nhat.png'); ds[n] = [f'khung {x[1]:.4g}: {x[2]}' for x in chon]
    return ds


def viet(P, KQ, TK, info, C, NG, Z, FC, that, luoi_cua, J, K, H, blender, TAM, RA, HERE, bo, T0, ma, nguon_cua):
    ds = {} if P.khong_anh else anh(P, KQ, C, NG, luoi_cua, that, K, H, blender, TAM, RA, bo, nguon_cua); moc = json.load(open(P.moc, encoding='utf8')) if P.moc else None
    j = dict(thoi_diem=time.strftime('%Y-%m-%d %H:%M:%S'), thu_muc_clip=P.clip, bo=info.get('bo'), dau_vao=ma, ket_qua={n: dict(xuong=len(C[n].ten), luoi='SK_NuHiepSi 142' if that[n] else 'v3 74 (vay uoc luong)', phep=o.h, so_do=o.so, anh=ds.get(n)) for n, o in KQ.items()}, tu_kiem=TK, nguong=D.NG); json.dump(L.json_an_toan(j), open(RA + '/ketqua.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    w = []; a = w.append; dem = lambda o, k: sum(h['kq'] == k for h in o.h)
    a(f"# Kiểm animation A10, {j['thoi_diem']}\n"); a(f"Bộ clip: `{P.clip}` (bộ `{info.get('bo', 'không ghi')}`), đo trên bản chép. Người kiểm không dựng clip. Chưa kiểm trong UE. Bộ kiểm phiên bản `{ma['bo_kiem']}`{'' if not moc or moc.get('dau_vao', {}).get('bo_kiem') == ma['bo_kiem'] else ', mốc đo bằng phiên bản khác nên số chỉ so được gần đúng'}.\n"); nd = RA + '/nhan_dinh.md'; a(open(nd, encoding='utf8').read()) if os.path.exists(nd) else None; a('## Tổng hợp\n'); a('| Clip | Khung | Xương | Lưới đo | Lỗi | Cảnh báo | Chưa đo | Kết luận | Ảnh |'); a('|---|---|---|---|---|---|---|---|---|')
    for n, o in KQ.items(): a(f"| {n} | {C[n].n - 1} | {len(C[n].ten)} | {'SK thật' if that[n] else 'v3 tạm'} | {dem(o, 'LOI')} | {dem(o, 'CANH_BAO')} | {dem(o, 'CHUA_DO')} | {'**Lỗi**' if dem(o, 'LOI') else 'Đạt, có cảnh báo' if dem(o, 'CANH_BAO') else 'Đạt'} | {f'[{n}_xau_nhat.png]({n}_xau_nhat.png)' if n in ds else ''} |")
    for k, tt in (('LOI', 'Lỗi'), ('CANH_BAO', 'Cảnh báo'), ('CHUA_DO', 'Chưa đo được')):
        a(f'\n## {tt}\n'); r = [h for o in KQ.values() for h in o.h if h['kq'] == k]
        if not r: a('Không có.'); continue
        a('| Clip | Phép đo | Giá trị | Ngưỡng | Khung | Ghi chú |'); a('|---|---|---|---|---|---|')
        for h in r: a(f"| {h['clip']} | {h['phep']} | {h['gia_tri']} | {h['nguong']} | {'' if h['khung'] is None else h['khung']} | {h['ghi_chu']} |")
    if TK is not None:
        a('\n## Tự kiểm bộ đo\n'); a('Lỗi được cấy vào clip, xuất ra FBX thật rồi nhập lại và đo như clip thường. Hàng đối chứng không sửa gì và phải không phát sinh lỗi mới.\n'); a('| Lỗi cấy | Clip | Cách làm | Bắt được | Bằng chứng | Phép khác cũng báo |'); a('|---|---|---|---|---|---|')
        for x in TK: a(f"| {x['loi']} | {x['clip']} | {x['mo_ta']} | {'Đúng' if x['bat_duoc'] else '**KHÔNG**'} | {x['bang_chung']} | {', '.join(x['loi_khac'][:4])} |")
        e = [x['sai_so_xuat_nhap_cm'] for x in TK if x['sai_so_xuat_nhap_cm'] is not None]; a(f'\nSai số vị trí xương sau khi xuất rồi nhập lại FBX: tối đa {max(e):.4f} cm.')
    if moc:
        a('\n## So với mốc\n'); a('| Clip | Phép đo | Mốc | Lần này |'); a('|---|---|---|---|')
        for n, o in KQ.items():
            cu = {h['phep']: h for h in moc['ket_qua'].get(n, {}).get('phep', [])}
            for h in o.h:
                b = cu.get(h['phep'])
                if b and b['kq'] != h['kq']: a(f"| {n} | {h['phep']} | {b['gia_tri']} ({TEN_KQ[b['kq']]}) | {h['gia_tri']} ({TEN_KQ[h['kq']]}) |")
    a('\n## Ngưỡng và lý do\n'); a('| Phép | Ngưỡng | Lý do |'); a('|---|---|---|'); [a('| ' + ' | '.join(x) + ' |') for x in LY_DO]
    a('\n## Bảng đầy đủ\n'); a('| Clip | Nhóm | Phép đo | Giá trị | Ngưỡng | Kết quả | Khung | Ghi chú |'); a('|---|---|---|---|---|---|---|---|')
    for o in KQ.values(): [a(f"| {h['clip']} | {h['nhom']} | {h['phep']} | {h['gia_tri']} | {h['nguong']} | {TEN_KQ[h['kq']]} | {'' if h['khung'] is None else h['khung']} | {h['ghi_chu']} |") for h in o.h]
    a('\n## Độ giật theo xương (jerk hiệu dụng, m/s³)\n'); ten = D.KEY + ['mui_kiem']; a('| Clip | ' + ' | '.join(ten) + ' |'); a('|---' * (len(ten) + 1) + '|')
    for n, o in KQ.items(): a(f'| {n} | ' + ' | '.join((f"{o.so['giat'][k]['jerk_rms']:.0f}" + (f" (nguồn {o.so['giat'][k]['jerk_rms_nguon']:.0f})" if 'jerk_rms_nguon' in o.so['giat'][k] else '')) if 'giat' in o.so else '' for k in ten) + ' |')
    a('\n## Chạy lại\n'); a(f"```\npython {HERE}/a10_qa_chay.py --clip <thư mục clip> --ra <thư mục kết quả> [--moc ketqua.json cũ] [--tu_kiem]\n```"); a(f"Đầu vào (sha256, 12 ký tự): {', '.join(f'{k} {v}' for k, v in ma.items())}. Thời gian chạy {time.time() - T0:.0f} s.")
    open(RA + '/report.md', 'w', encoding='utf8').write('\n'.join(w) + '\n')
