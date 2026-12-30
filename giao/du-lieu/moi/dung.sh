_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
"$DVK_BLENDER" -b --factory-startup --disable-autoexec $DVK/models/nhan-vat/blender/Knight_Rig.blend --python-exit-code 1 -P anims/giao/script/m4_dung.py 2>&1 | grep -E "^CK (Chuoi|Danh|Mua|Ve|Vao|xong)|Error|line "
