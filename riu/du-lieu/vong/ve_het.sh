_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; BL="$DVK_BLENDER"
for j in "A 74-99" "A 99-124" "B 74-99" "B 99-124"; do "$BL" -b --factory-startup --disable-autoexec anims/riu/tmp/vong/Combo.blend --python-exit-code 1 -P anims/riu/script/combo_08_fx.py -- $j 2>&1 | grep -E "Error|line " & done; wait
python anims/riu/script/combo_09_ghep.py 74-124 && echo XONG
