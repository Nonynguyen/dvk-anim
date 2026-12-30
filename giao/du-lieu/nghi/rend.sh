_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
rm -rf anims/giao/tmp/nghi/r/s_Nghi_* anims/giao/tmp/nghi/r/k_Nghi_*
for x in "Nghi_vao 123 mau s" "Nghi_vao 123 sau s" "Nghi_lap 240 mau s" "Nghi_lap 240 sau s" "Nghi_vuon 107 mau s" "Nghi_vuon 107 sau s" "Nghi_ra 183 mau s" "Nghi_ra 183 sau s" "Nghi_vao 123 mau k" "Nghi_ra 183 mau k"; do echo $x; done | xargs -P 2 -L 1 bash -c '"$DVK_BLENDER" -b --factory-startup anims/giao/tmp/nghi/Nghi1.blend --python-exit-code 1 -P anims/giao/script/r2_render.py -- 0-$1/1 $2 640 640 $3_$0_$2 $0 2>&1 | grep -E "Error|line "'
for d in anims/giao/tmp/nghi/r/[sk]_Nghi*/; do echo $d $(ls $d|wc -l); done
