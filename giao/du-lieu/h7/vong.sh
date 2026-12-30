# dung + do + so clip: bash vong.sh "khung1" "khung2" ...  (khung video, moi nhom 8)
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
bash anims/giao/tmp/h7/dung.sh > anims/giao/tmp/h7/dung.txt; grep -E "Error|line|xong|xoay" anims/giao/tmp/h7/dung.txt; grep -q "CK xong" anims/giao/tmp/h7/dung.txt || exit 1
V=$DVK/anims/riu/tmp/xuong/venv/Scripts/python.exe; export ANVAY=1; k=0
bash anims/giao/tmp/h7/tay.sh > anims/giao/tmp/h7/tay5.txt &
for g in "$@"; do k=$((k+1)); (F=$(python -c "print(','.join(str(int((float(x)-78)*2)) for x in '$g'.split(',')))"); bash anims/giao/tmp/h7/r2.sh $F Chuoi A,B,C 420; $V anims/giao/tmp/h7/kiem2/sh.py Chuoi $g A,B,C+v q$k.jpg 8 240) & done; wait
sed -n '1,/## Ve1 r/p' anims/giao/tmp/h7/tay5.txt
