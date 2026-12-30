# Nguồn và điều khoản dữ liệu mocap (A10)

Tải ngày 2026-12-23. Chỉ tải file văn bản, không chạy mã tải về, không đăng ký tài khoản.

## Nguồn

- Dữ liệu gốc: CMU Graphics Lab Motion Capture Database, `mocap.cs.cmu.edu`.
- Bản BVH: Bruce Hahne chuyển đổi (cgspeed, 2010), lấy qua bản sao GitHub `una-dinosauria/cmu-mocap`.
- Trang CMU **không vào trực tiếp được** (hết thời gian chờ cổng 80 và 443). Điều khoản dưới đây chép từ bản lưu Wayback Machine, chưa đối chiếu với trang đang chạy.

## Điều khoản (nguyên văn)

Trang chủ CMU, bản lưu 2025-01-07:

> This dataset of motions is free for all uses.

> This data is free for use in research projects. You may include this data in commercially-sold products, but you may not resell this data directly, even in converted form.

`READMEFIRST.txt` của bản BVH:

> CMU places no restrictions on the use of the original dataset, and I (Bruce) place no additional restrictions on the use of this particular BVH conversion.

## Áp dụng cho dự án

- Được dùng clip đã retarget trong game bán thương mại.
- **Không bán lại chính dữ liệu**, kể cả đã chuyển định dạng: không đưa file BVH vào bản phát hành, không bán riêng gói clip `AS_*` như một bộ mocap.
- Lời ghi nhận CMU đề nghị, nên đặt ở phần credit:

> The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.

## File được dùng trong clip

| File | Dùng cho | URL |
|---|---|---|
| 137_24.bvh | Walk: thân, hông, đầu | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/137/137_24.bvh |
| 08_02.bvh | Walk: chân, tay trái | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/008/08_02.bvh |
| 104_48.bvh | Run: thân, tay | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/104/104_48.bvh |
| 16_45.bvh | Run: chân | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/016/16_45.bvh |
| 111_28.bvh | Idle: nhịp đung đưa | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/111/111_28.bvh |
| 02_08.bvh | Slash: thân, hông | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/002/02_08.bvh |

## File điều khoản và chỉ mục

| File | URL |
|---|---|
| cmu_official_archive/web_archive_index.html | https://web.archive.org/web/20250107175851/http://mocap.cs.cmu.edu/ |
| cmu_official_archive/web_archive_faqs.php.html | https://web.archive.org/web/20250119001310/http://mocap.cs.cmu.edu/faqs.php |
| cmu_official_archive/web_archive_resources.php.html | https://web.archive.org/web/20240927182317/http://mocap.cs.cmu.edu/resources.php |
| una_dinosauria_bvh/README.md | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/README.md |
| una_dinosauria_bvh/READMEFIRST.txt | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/READMEFIRST.txt |
| una_dinosauria_bvh/cmu-mocap-index-text.txt | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/cmu-mocap-index-text.txt |

## File BVH đã tải để chọn, không dùng trong clip

| File | URL |
|---|---|
| 02_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/002/02_01.bvh |
| 02_02.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/002/02_02.bvh |
| 02_03.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/002/02_03.bvh |
| 02_05.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/002/02_05.bvh |
| 02_07.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/002/02_07.bvh |
| 02_09.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/002/02_09.bvh |
| 07_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/007/07_01.bvh |
| 07_02.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/007/07_02.bvh |
| 07_03.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/007/07_03.bvh |
| 07_06.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/007/07_06.bvh |
| 07_08.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/007/07_08.bvh |
| 07_12.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/007/07_12.bvh |
| 08_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/008/08_01.bvh |
| 08_05.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/008/08_05.bvh |
| 08_08.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/008/08_08.bvh |
| 08_11.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/008/08_11.bvh |
| 09_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/009/09_01.bvh |
| 09_02.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/009/09_02.bvh |
| 09_05.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/009/09_05.bvh |
| 104_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/104/104_01.bvh |
| 104_04.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/104/104_04.bvh |
| 104_19.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/104/104_19.bvh |
| 104_28.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/104/104_28.bvh |
| 104_29.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/104/104_29.bvh |
| 104_35.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/104/104_35.bvh |
| 104_37.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/104/104_37.bvh |
| 104_44.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/104/104_44.bvh |
| 105_02.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/105/105_02.bvh |
| 105_17.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/105/105_17.bvh |
| 105_29.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/105/105_29.bvh |
| 105_36.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/105/105_36.bvh |
| 106_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/106/106_01.bvh |
| 106_02.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/106/106_02.bvh |
| 106_03.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/106/106_03.bvh |
| 111_23.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/111/111_23.bvh |
| 111_34.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/111/111_34.bvh |
| 113_09.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/113/113_09.bvh |
| 113_21.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/113/113_21.bvh |
| 127_03.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/127/127_03.bvh |
| 127_06.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/127/127_06.bvh |
| 127_07.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/127/127_07.bvh |
| 127_08.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/127/127_08.bvh |
| 136_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/136/136_01.bvh |
| 137_22.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/137/137_22.bvh |
| 137_23.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/137/137_23.bvh |
| 137_26.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/137/137_26.bvh |
| 137_27.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/137/137_27.bvh |
| 137_28.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/137/137_28.bvh |
| 137_29.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/137/137_29.bvh |
| 137_30.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/137/137_30.bvh |
| 137_31.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/137/137_31.bvh |
| 137_38.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/137/137_38.bvh |
| 138_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/138/138_01.bvh |
| 140_06.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/140/140_06.bvh |
| 140_07.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/140/140_07.bvh |
| 16_15.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/016/16_15.bvh |
| 16_35.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/016/16_35.bvh |
| 16_36.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/016/16_36.bvh |
| 16_55.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/016/16_55.bvh |
| 35_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/035/35_01.bvh |
| 35_02.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/035/35_02.bvh |
| 35_05.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/035/35_05.bvh |
| 35_17.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/035/35_17.bvh |
| 35_18.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/035/35_18.bvh |
| 35_20.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/035/35_20.bvh |
| 35_22.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/035/35_22.bvh |
| 35_24.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/035/35_24.bvh |
| 39_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/039/39_01.bvh |
| 39_02.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/039/39_02.bvh |
| 45_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/045/45_01.bvh |
| 49_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/049/49_01.bvh |
| 69_01.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/069/69_01.bvh |
| 77_02.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/077/77_02.bvh |
| 91_02.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/091/91_02.bvh |
| 91_11.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/091/91_11.bvh |
| 91_17.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/091/91_17.bvh |
| 91_19.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/091/91_19.bvh |
| 91_29.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/091/91_29.bvh |
| 91_31.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/091/91_31.bvh |
| 91_33.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/091/91_33.bvh |
| 91_36.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/091/91_36.bvh |
| 91_57.bvh | https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/091/91_57.bvh |

## Clip do chủ dự án cung cấp (bản v3)

- Tệp trong `anims/mocap/user_anim/`: Standing Idle, Walking, Unarmed Run Forward, Female Stop Walking, light slash, Sword And Shield Slash, Standing Jump. Chép nguyên từ thư mục của chủ dự án, khung xương mixamorig.
- Dùng làm nguồn cho clip của nhân vật. **Không phát hành riêng tệp gốc.**
- Tôi chưa kiểm điều khoản của nơi chủ dự án lấy các tệp này.
- Dữ liệu CMU ở trên chỉ còn dùng cho AS_IdlePlant và bản dự phòng `v2_cmu/`.
