# do2.sh ten : do <ten>.blend bang thuoc cua subagent, so voi ban 13
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; B="$DVK_BLENDER"; export OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8; n=$1; w=$DVK/anims/giao/tmp/h7/do3; F=${2:-20,34,105,107,111,113,121,128,140,164,186,200}
[ -f anims/giao/tmp/h7/do3/old.npz ] || cp anims/giao/tmp/h7/kiem/old.npz anims/giao/tmp/h7/do3/old.npz
"$B" -b --factory-startup anims/giao/tmp/h7/$n.blend -P $w/dump.py -- $w/new.npz 2>&1 | grep -E "Error|line "
R(){ "$B" -b --factory-startup -P $w/$1 -- "${@:2}" 2>&1; }
R cs.py new > anims/giao/tmp/h7/do3/cs_$n.txt & R pen.py new Chuoi >/dev/null & (R pen.py new Ve3 >/dev/null; R pen.py new Vao4 >/dev/null; R pen.py new Ve1 >/dev/null; R pen.py new Ve2 >/dev/null) & (cd anims/giao/tmp/h7/do3; python mot.py > mot_$n.txt) & "$B" -b --factory-startup anims/giao/tmp/h7/$n.blend -P $w/close.py -- new Chuoi $F 2>&1 | grep -E "Error|line " & wait
cp -n anims/giao/tmp/h7/kiem/pen_old_*.pkl anims/giao/tmp/h7/do3/; cd anims/giao/tmp/h7/do3
for a in Chuoi Ve1 Ve2 Ve3 Vao4; do echo "## $a"; python sum.py $a | grep new | grep -vE "arms.*skirt|torso" | cut -c1-165; grep "new $a " cs_$n.txt | cut -c1-110; done
grep -A1 -E "(Chuoi|Vao4|Ve1) .* new" mot_$n.txt | cut -c1-170; grep "^new.*jump" mot_$n.txt
python - $F <<'P'
import sys
from PIL import Image,ImageDraw
F=[int(x) for x in sys.argv[1].split(',')]; n=len(F); S=Image.new('RGB',(280*6,280*2*((n+5)//6))); d=ImageDraw.Draw(S)
for i,f in enumerate(F):
    for j,v in enumerate('br'): p=(280*(i%6),280*(j+2*(i//6))); S.paste(Image.open(f'c/new_Chuoi_{v}_{f:04d}.jpg').resize((280,280)),p); d.text((p[0]+4,p[1]+4),f'{v} f{f} t{78+f/2:g}',fill='yellow')
S.save('../tp2_3.jpg')
P
