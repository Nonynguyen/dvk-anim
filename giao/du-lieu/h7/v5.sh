_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; B="$DVK_BLENDER"; bash anims/giao/tmp/h7/v4.sh ${1:-167,168,169,170,175,181,184,187} | grep "CK ta\|Error\|line"
for g in 168,169,170 175,181,184; do "$B" -b --factory-startup anims/giao/tmp/h7/Danh.blend -P anims/giao/tmp/h7/can4.py -- $g c4 2>&1 | grep Error & done; "$B" -b --factory-startup anims/giao/tmp/h7/Danh.blend -P anims/giao/tmp/h7/imlang.py 2>&1 | grep -E "^CK|Error" | sed 's/.*| giu/  giu/;' & bash anims/giao/tmp/h7/do.sh > anims/giao/tmp/h7/do.txt 2>&1 & wait
python - <<'P'
from PIL import Image,ImageDraw
T='168 169 170 175 181 184'.split(); S=Image.new('RGB',(6*330,4*330)); d=ImageDraw.Draw(S)
for i,t in enumerate(T):
    for j in range(4): S.paste(Image.open(f'anims/giao/tmp/h7/r/c4_{t}_{j}.jpg').resize((330,330)),(i*330,j*330)); d.text((i*330+5,j*330+5),t,fill='red')
S.save('anims/giao/tmp/h7/c4.jpg')
P
grep -E "^CK   [a-z]|noi |Danh4 \||Thu \|" anims/giao/tmp/h7/do.txt | grep -v "giat giao" | cut -c1-260
