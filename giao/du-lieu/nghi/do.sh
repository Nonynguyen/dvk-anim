_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"
"$B" -b --factory-startup anims/giao/tmp/nghi/Nghi1.blend -P anims/giao/tmp/nghi/kin.py 2>&1 | grep -E "^CK|Error" &
(for x in "Nghi_vao 0 123 4" "Nghi_lap 0 241 40" "Nghi_vuon 0 107 9" "Nghi_ra 0 183 4"; do set -- $x; "$B" -b --factory-startup anims/giao/tmp/nghi/Nghi1.blend -P anims/giao/tmp/dichay/va.py -- $x 2>&1 | grep -E "^CK|Error"; done) & wait
