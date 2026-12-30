# thutp.sh ten "TSV" "TSV0" khung goc
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; TSV="$2" TSV0="$3" "$B" -b --factory-startup anims/giao/tmp/h7/Danh.blend -P anims/giao/script/t1_vai.py -- $DVK/anims/giao/tmp/h7/$1.blend 2>&1 | grep -E "Error|line |xong"
XA=${6:-3.7} OUT=anims/giao/tmp/h7/r THEO=1 "$B" -b --factory-startup anims/giao/tmp/h7/$1.blend -P anims/giao/script/h8_render.py -- $4 $5 480 360 $1 Chuoi 2>&1 | grep -E "Error|line "
