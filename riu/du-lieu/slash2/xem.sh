# $1 = danh sach khung, $2 = anh ra
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; B="$DVK_BLENDER"; F=$1
[ -n "$3" ] || "$B" -b --factory-startup --disable-autoexec $DVK/models/nhan-vat/blender/Knight_Rig.blend --python-exit-code 1 -P anims/riu/script/combo_04_xuong.py 2>&1 | grep -E "^CK|Error|line "
for i in 0 1 2; do L=$(python -c "print(','.join('$F'.split(',')[$i::3]))"); "$B" -b --factory-startup --disable-autoexec anims/riu/tmp/slash2/Combo.blend --python-exit-code 1 -P anims/riu/tmp/slash2/xem.py -- $L 2>&1 | grep -E "Error|line " & done; wait
python - "$F" "$2" <<'P'
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
F=[int(x) for x in sys.argv[1].split(',')]; ft=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',22); C=6; W,H=400,240; k=np.load('anims/riu/tmp/xuong/xuong.npz')['k']; o=Image.new('RGB',(C*W,-(-len(F)//C)*2*H))
for i,f in enumerate(F):
    x,y=i%C*W,i//C*2*H; r=Image.open(f'anims/riu/tmp/xuong/f/{f:03d}.jpg').convert('RGB'); c=int(np.clip(k[f-24,5:20,0].mean()-840,0,1994-1680)); r=r.crop((c,30,c+1680,1038)).point(lambda v:int(255*(v/255)**.6)).resize((W,H)); m=Image.open(f'anims/riu/tmp/slash2/x_{f:03d}.png').convert('RGB').resize((W,H)); ImageDraw.Draw(r).text((6,4),str(f),fill=(220,0,0),font=ft); o.paste(r,(x,y)); o.paste(m,(x,y+H))
o.save(sys.argv[2],quality=88)
P
