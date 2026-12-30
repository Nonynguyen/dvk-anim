_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; python anims/riu/tmp/vong/tao.py && python anims/riu/tmp/vong/va.py && rm -f anims/riu/tmp/vong/Combo.blend; bash anims/riu/tmp/vong/dung.sh $1 | grep -E "khuyu|noi|giat [hl]|dau nhin|trong tam|sai|Err|line"
"$DVK_BLENDER" -b --factory-startup --disable-autoexec anims/riu/tmp/vong/Combo.blend --python-exit-code 1 -P anims/riu/tmp/vong/noi.py 2>&1 | grep -E "^CK|Error"
("$DVK_BLENDER" -b --factory-startup --disable-autoexec anims/riu/tmp/vong/Combo.blend --python-exit-code 1 -P anims/riu/tmp/vong/xuyen.py 2>&1 | grep -E "^CK|Error|line " | grep -v dui) &
("$DVK_BLENDER" -b --factory-startup --disable-autoexec anims/riu/tmp/vong/Combo.blend -P anims/riu/tmp/vong/cheo.py 2>&1 | grep -E "^CK|Error") &
python anims/riu/tmp/vong/luoi.py | cut -c1-60 | sed -n 8,16p &
python anims/riu/tmp/vong/tam.py &
"$DVK_BLENDER" -b --factory-startup --disable-autoexec anims/riu/tmp/vong/Combo.blend -P anims/riu/tmp/vong/cotay.py 2>&1 | grep -E "^CK|Error" &
wait
test -f anims/riu/tmp/vong/Combo.blend && bash anims/riu/tmp/vong/cantay.sh
