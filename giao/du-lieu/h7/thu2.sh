# thu2.sh ten "ghi de" T : ban nhap + do + chup can ban tay trai
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; BL=$DVK/models/nhan-vat/blender/Knight_Rig.blend
ANVAY=1 RA7=$1 THU7="$2" "$B" -b --factory-startup --disable-autoexec "$BL" -P anims/giao/tmp/h7/dung_thu.py 2>&1 | grep -E "Error|line "
("$B" -b --factory-startup anims/giao/tmp/h7/$1.blend -P anims/giao/tmp/h7/camL.py -- $1 2>&1 | grep -E "^CK|Error" | sed "s/^/$1 /;s/ k([^)]*)//g;s/cang.can/c/g") & (bash anims/giao/tmp/h7/cham.sh $1 | grep x) & ("$B" -b --factory-startup anims/giao/tmp/h7/$1.blend -P anims/giao/tmp/h7/cantrai.py -- $1 $3 2>&1 | grep Error; python anims/giao/tmp/h7/ghept.py $1 $3) & wait
