_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"
r(){ "$B" -b --factory-startup anims/giao/tmp/moi/Danh.blend --python-exit-code 1 -P anims/giao/script/m5_render.py -- $1 $2 640 640 $3 $4 2>&1 | grep -E "Error|line "; }
export -f r; export B; rm -rf anims/giao/tmp/moi/r/w_*
{ for k in 0-86/1 86-172/1 172-258/1 258-343/1; do echo $k ben w_vay Chuoi 0; echo $k ben w_an Chuoi 1; echo $k mau w_cheo Chuoi 0; done; for a in "Ve1 35" "Ve2 31" "Vao3 17"; do set -- $a; echo 0-$2/1 ben w_$1 $1 0; done; } | xargs -P 5 -L 1 bash -c 'if [ $4 = 1 ]; then export ANVAY=1; fi; r $0 $1 $2 $3'
ls anims/giao/tmp/moi/r/w_vay | wc -l; ls anims/giao/tmp/moi/r/w_an | wc -l; ls anims/giao/tmp/moi/r/w_cheo | wc -l
