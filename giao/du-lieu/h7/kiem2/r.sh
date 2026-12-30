_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"
"$B" -b --factory-startup anims/giao/blender/Danh_giao_thu2.blend --python-exit-code 1 -P anims/giao/tmp/h7/kiem2/rd.py -- $1 ${3:-A,B,C,F,L,R} ${4:-300} ${4:-300} $2 $2 2>&1 | grep -E "Error|line "
