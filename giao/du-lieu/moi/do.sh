_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; F="-b --factory-startup anims/giao/tmp/moi/Danh.blend"
"$B" $F -P anims/giao/tmp/moi/do.py 2>&1 | grep -E "^CK|Error" > anims/giao/tmp/moi/k0 &
for x in "Danh1 0 55 2" "Danh2 0 95 3" "Danh3 0 73 3" "Mua 0 123 4"; do set -- $x; "$B" $F -P anims/giao/tmp/dichay/va.py -- $x 2>&1 | grep -E "^CK|Error" > anims/giao/tmp/moi/k_$1 & done; wait; cat anims/giao/tmp/moi/k0 anims/giao/tmp/moi/k_Danh* anims/giao/tmp/moi/k_Mua
"$DVK_BLENDER" -b --factory-startup anims/giao/tmp/moi/Danh.blend -P anims/giao/tmp/moi/bung.py -- Danh1 Danh2 Danh3 Mua Ve1 Ve2 Vao3 2>&1 | grep -E "^CK|Error"
