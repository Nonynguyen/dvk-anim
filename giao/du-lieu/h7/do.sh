_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; F="-b --factory-startup anims/giao/tmp/h7/Danh.blend"
"$B" $F -P anims/giao/tmp/h7/do.py 2>&1 | grep -E "^CK|Error" > anims/giao/tmp/h7/k0 &
"$B" $F -P anims/giao/tmp/moi/bung.py -- Danh1 Danh2 Danh3 Danh4 Thu Ve1 Ve2 Ve3 Vao4 2>&1 | grep -E "^CK|Error" > anims/giao/tmp/h7/k1 &
for x in "Danh1 0 53 2" "Danh2 0 31 2" "Danh3 0 47 2" "Danh4 0 83 3" "Thu 0 55 3"; do set -- $x; "$B" $F -P anims/giao/tmp/dichay/va.py -- $x 2>&1 | grep -E "^CK|Error" > anims/giao/tmp/h7/k_$1 & done; wait; cat anims/giao/tmp/h7/k0 anims/giao/tmp/h7/k1; grep -hvE "vay|choang" anims/giao/tmp/h7/k_*
