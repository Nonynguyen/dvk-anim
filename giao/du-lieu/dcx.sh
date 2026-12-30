# dcx.sh <khung di> <khung chay> <khung xem>
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; r(){ "$B" -b --factory-startup anims/giao/tmp/dichay/DiChay1.blend --python-exit-code 1 -P anims/giao/script/l3_render.py -- $1 $2 560 560 $3 $4 2>&1 | grep -E "Error|line "; }
rm -rf anims/giao/tmp/dichay/r/t_*
(r $1 mau t_dm Di_lap; r $1 sau t_ds Di_lap) & (r $2 mau t_cm Chay_lap; r $2 sau t_cs Chay_lap) & (r $3 mau t_xm DiChay_xem) & wait
