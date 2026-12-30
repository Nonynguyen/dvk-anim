# do rieng canh tay: bash tay.sh
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"
for x in "Chuoi tay_c" "Ve1,Ve2,Ve3,Vao4 tay_n"; do set -- $x; "$B" -b --factory-startup anims/giao/tmp/h7/Danh.blend -P anims/giao/tmp/h7/kiem2/m.py -- $1 anims/giao/tmp/h7/$2.json 2>&1 | grep -E "Error|line " & done; wait
python anims/giao/tmp/h7/tay.py
