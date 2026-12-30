_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
"$DVK_BLENDER" -b --factory-startup anims/giao/tmp/h7/$1.blend -P anims/giao/tmp/dichay/va.py -- Danh4 48 83 2 2>&1 | grep -E "^CK|Error" | grep -vE "vay|choang" | sed "s/^/$1 /"
