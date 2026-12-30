# thu.sh ten "ma python ghi de" : dung ban nhap, do tay trai, chup can (khong dung Danh.blend)
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; BL=$DVK/models/nhan-vat/blender/Knight_Rig.blend
ANVAY=1 RA7=$1 THU7="$2" "$B" -b --factory-startup --disable-autoexec "$BL" -P anims/giao/tmp/h7/dung_thu.py 2>&1 | grep -E "Error|line "
("$B" -b --factory-startup anims/giao/tmp/h7/$1.blend -P anims/giao/tmp/h7/camL.py -- $1 2>&1 | grep -E "^CK|Error" | sed "s/^/$1 /") & (bash anims/giao/tmp/h7/cham.sh $1 | grep x) & wait
