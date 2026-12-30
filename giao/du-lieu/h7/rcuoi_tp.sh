_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; export B OUT=anims/giao/tmp/h7/r THEO=1; rm -rf anims/giao/tmp/h7/r/w_*
r(){ "$B" -b --factory-startup anims/giao/tmp/h7/Danh_tp.blend --python-exit-code 1 -P anims/giao/script/h8_render.py -- $1 A,B,C 640 400 w_$2 $2 2>&1 | grep -E "Error|line "; }; export -f r
printf '%s\n' "0-54/1 Chuoi" "54-108/1 Chuoi" "108-162/1 Chuoi" "162-216/1 Chuoi" "216-265/1 Chuoi" "0-29/1 Ve1" "0-29/1 Ve2" "0-29/1 Ve3" "0-17/1 Vao4" | xargs -P 5 -L 1 bash -c 'r $0 $1'; for d in anims/giao/tmp/h7/r/w_*; do echo $d $(ls $d | wc -l); done
