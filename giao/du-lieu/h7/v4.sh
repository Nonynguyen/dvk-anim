# v4.sh "t,..": dung, do chan don 4, bang so voi clip
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export ANVAY=1; V=$DVK/anims/riu/tmp/xuong/venv/Scripts/python.exe; B="$DVK_BLENDER"; G=$1
bash anims/giao/tmp/h7/dung.sh > anims/giao/tmp/h7/dung.txt; grep -E "Error|line|CK chan Chuoi|CK xong" anims/giao/tmp/h7/dung.txt | cut -c1-420
F=$(python -c "print(','.join(str(int((float(x)-78)*2)) for x in '$G'.split(',')))")
("$B" -b --factory-startup anims/giao/tmp/h7/Danh.blend -P anims/giao/tmp/h7/dochan4.py 2>&1 | grep -E "^CK ta" >anims/giao/tmp/h7/d4.txt) & (bash anims/giao/tmp/h7/r2.sh $F Chuoi A,B,C 420; $V anims/giao/tmp/h7/kiem2/sh.py Chuoi $G A,B,C+v q1.jpg 8 240) & wait; grep -E "ta (167.5|168.5|170|175|183|187) " anims/giao/tmp/h7/d4.txt
