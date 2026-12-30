_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; T="${@:-Ne_lui Ne_toi Ne_trai Ne_phai}"
for t in $T; do k=$(python -c "import sys;sys.path.insert(0,'tmp');from nes2 import KH;a,k=KH['$t'];print(','.join(str((f-a)*2) for f in k))"); c=ben; ANVAY=1 "$B" -b --factory-startup anims/giao/tmp/luot/Ne1.blend --python-exit-code 1 -P anims/giao/script/n3_render.py -- $k $c 460 460 s_$t $t 2>&1 | grep -E "Error|line " & done; wait; python anims/giao/tmp/nes2.py $T
