# bash anims/giao/tmp/h7/xem.sh  [tap: 1 2 3 4 5 6]
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; PY=$DVK/anims/riu/tmp/xuong/venv/Scripts/python.exe
xem(){ k=$(python -c "print(','.join(str(int(round((float(x)-78)*2))) for x in '$1'.split(',')))"); OUT=anims/giao/tmp/h7/r ANVAY=1 ONG=100 "$B" -b --factory-startup anims/giao/tmp/h7/Danh.blend --python-exit-code 1 -P anims/giao/script/h8_render.py -- $k A,B,C 320 320 s Chuoi 2>&1 | grep -E "Error|line "; (cd anims/giao/tmp/slash; $PY ../h7/soanh.py $1 $2); }
T1=78,80,82,84,86,87.5,88.5,89.5,90,91,92,93,94,95,96,97,98,99,100,101
T2=102,104,105,106,107,108,109,110,111,112,114,116,117,118,119,120,121,122,123,124
T3=125,126,127,128,129,130,131,132,133,134,135,136,137,138,140,142,143,144,145,146
T4=147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166
T5=167,168,169,170,173,177,181,183,185,187,188,190,192,194,196,197,198,199,200,203
for i in ${1:-1 2 3 4 5}; do v=T$i; xem ${!v} e$i.jpg & done; wait
