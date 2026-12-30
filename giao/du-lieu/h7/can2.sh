# bash can.sh <action> <khung,..> <ra.jpg> [cam]
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; C=${4:-mau,sau,ben}
OUT=anims/giao/tmp/h7/r ANVAY=1 XA=1.7 "$B" -b --factory-startup anims/giao/tmp/h7/Danh.blend -P anims/giao/script/h8_render.py -- $2 $C 420 420 c_$1 $1 2>&1 | grep -E "Error|line "
python - $1 $2 $3 $C <<'P'
import sys
from PIL import Image,ImageDraw
a,k,o,c=sys.argv[1:]; k=[int(x) for x in k.split(',')]; c=c.split(','); S=Image.new('RGB',(230*len(k),230*len(c)))
for i,f in enumerate(k):
    for v,n in enumerate(c): S.paste(Image.open(f'anims/giao/tmp/h7/r/c_{a}/{n}_{f:04d}.jpg').resize((230,230)),(230*i,230*v))
    ImageDraw.Draw(S).text((230*i+4,4),str(f),fill='white')
S.save('anims/giao/tmp/h7/'+o)
P
