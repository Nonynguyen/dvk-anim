_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
bash anims/giao/tmp/dc.sh | grep -v "tu goc"
B="$DVK_BLENDER"
for a in "k_d Di_lap" "k_c Chay_lap"; do "$B" -b --factory-startup anims/giao/tmp/dichay/DiChay1.blend -P anims/giao/tmp/dichay/chan.py -- $a 2>&1 | grep -E "^CK|Error|line " & done
"$B" -b --factory-startup anims/giao/tmp/dichay/DiChay1.blend -P anims/giao/tmp/dichay/kin.py 2>&1 | grep -E "^CK|Error" & wait; python anims/giao/tmp/dichay/ghepk.py
