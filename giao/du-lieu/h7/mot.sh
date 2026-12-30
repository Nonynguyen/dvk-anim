# mot.sh ten "TSV" "TSV2" khung goc : mo phong -> do + render (song song)
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; B="$DVK_BLENDER"; export PYTHONIOENCODING=utf-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
TSV="$2" TSV2="$3" "$B" -b --factory-startup anims/giao/tmp/h7/Danh.blend -P anims/giao/script/t1_vai.py -- $DVK/anims/giao/tmp/h7/$1.blend 2>&1 | grep -E "Error|line |xong|gian 265" | sed "s/^/$1 /"
"$B" -b --factory-startup anims/giao/tmp/h7/$1.blend -P anims/giao/tmp/h7/antia.py -- $1 2>&1 | grep -E "^CK|Error|line " | sed 's/np.float64(\([0-9.]*\))/\1/g' > anims/giao/tmp/h7/at_$1.txt &
XA=4.4 OUT=anims/giao/tmp/h7/r THEO=1 "$B" -b --factory-startup anims/giao/tmp/h7/$1.blend -P anims/giao/script/h8_render.py -- $4 $5 480 360 $1 Chuoi 2>&1 | grep -E "Error|line " & wait
