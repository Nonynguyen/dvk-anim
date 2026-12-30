# frames views tgt xa dir act
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"
ANVAY=1 TGT=$3 XA=$4 "$B" -b --factory-startup D.blend --python-exit-code 1 -P render.py -- $1 $2 560 460 $5 $6 2>&1 | grep -E "Error|line "
