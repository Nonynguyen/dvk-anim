_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; BL="$DVK_BLENDER"
for j in "A 24-128" "A 128-232" "B 24-128" "B 128-232"; do "$BL" -b --factory-startup --disable-autoexec anims/riu/tmp/slash2/Combo.blend --python-exit-code 1 -P anims/riu/script/combo_05_fx.py -- $j 2>&1 | grep -E "^CK|Error|line " & done; wait
python anims/riu/script/combo_06_ghep.py 24-232 && echo XONG
