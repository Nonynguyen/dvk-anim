_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; F="$B -b --factory-startup anims/giao/tmp/luot/Ne1.blend"
"$B" -b --factory-startup anims/giao/tmp/luot/Ne1.blend -P anims/giao/tmp/luot/kin.py 2>&1 | grep -E "^CK|Error" > anims/giao/tmp/luot/k0 &
"$B" -b --factory-startup anims/giao/tmp/luot/Ne1.blend -P anims/giao/tmp/luot/truot.py 2>&1 | grep -E "^CK|Error" > anims/giao/tmp/luot/k1 &
for x in "Ne_lui 0 127 4" "Ne_toi 0 81 3" "Ne_trai 0 67 4" "Ne_phai 0 63 4"; do set -- $x; "$B" -b --factory-startup anims/giao/tmp/luot/Ne1.blend -P anims/giao/tmp/dichay/va.py -- $x 2>&1 | grep -E "^CK|Error" > anims/giao/tmp/luot/k_$1 & done; wait; cat anims/giao/tmp/luot/k0 anims/giao/tmp/luot/k1 anims/giao/tmp/luot/k_Ne*
