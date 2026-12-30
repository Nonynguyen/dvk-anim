_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
"$DVK_BLENDER" -b --factory-startup anims/giao/tmp/h7/Danh.blend -P anims/giao/tmp/h7/kd.py 2>&1 | grep -E "^CK 1(6[7-9]|7|8).*0 hong|^CK 169.5" | sed 's/Z .*//'
