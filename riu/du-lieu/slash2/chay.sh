_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; BL="$DVK_BLENDER"
rm -f anims/riu/tmp/slash2/moi.txt; "$BL" -b --factory-startup --disable-autoexec $DVK/models/nhan-vat/blender/Knight_Rig.blend --python-exit-code 1 -P anims/riu/script/combo_04_xuong.py > anims/riu/tmp/slash2/dung.log 2>&1 || { grep -E "Error|line " anims/riu/tmp/slash2/dung.log; exit 1; }; grep "CK van" anims/riu/tmp/slash2/dung.log
bash anims/riu/tmp/slash2/xem.sh $1 $2 co_san &
"$BL" -b --factory-startup --disable-autoexec anims/riu/tmp/slash2/Combo.blend --python-exit-code 1 -P anims/riu/tmp/slash2/rung.py 2>&1 | grep -E "^CK|Error|line " &
("$BL" -b --factory-startup --disable-autoexec anims/riu/tmp/slash2/Combo.blend --python anims/riu/tmp/slash2/lay.py 2>&1 | grep -E "Error:|Trace"; anims/riu/tmp/xuong/venv/Scripts/python.exe anims/riu/tmp/slash2/do.py) & wait
