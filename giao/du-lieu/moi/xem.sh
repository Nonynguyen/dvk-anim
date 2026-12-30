_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; rm -rf anims/giao/tmp/moi/r/s_Chuoi
xem(){ k=$(python -c "print(','.join(str(int((float(x)-160)*2)) for x in '$1'.split(',')))"); ANVAY=1 "$B" -b --factory-startup anims/giao/tmp/moi/Danh.blend --python-exit-code 1 -P anims/giao/script/m5_render.py -- $k ben 480 390 s_Chuoi Chuoi 2>&1 | grep -E "Error|line "; python anims/giao/tmp/moi/soanh.py Chuoi 160 $1 $2; }
xem 160,161,163,164,165,166,168,169,170,171,172,174,175,177,178,181,184,187 e1.jpg &
xem 188,190,191,193,194,195,196,197,199,201,202,204,205,207,209,211,213,216,219,222,223,225,226,228 e2.jpg &
xem 233,235,236,237,239,241,242,244,245,247,248,250,251,253,254,256,257,268 e3.jpg &
xem 271,273,274,276,279,280,282,283,285,286,288,291,294,296,299,302,305,308,311,314,318,325,327,330 e4.jpg & wait
