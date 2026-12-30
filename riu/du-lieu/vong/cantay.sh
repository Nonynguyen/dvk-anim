_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; mkdir -p anims/riu/tmp/vong/ct
"$DVK_BLENDER" -b --factory-startup --disable-autoexec ${1:-tmp/vong/Combo.blend} -P anims/riu/tmp/vong/cantay.py -- ${2:-r} 2>&1 | grep -E "Error|line [0-9]"
python - ${2:-r} <<'P'
import sys,glob
from PIL import Image,ImageDraw
s=sys.argv[1]; F=sorted({int(g[-8:-6]) for g in glob.glob(f'anims/riu/tmp/vong/ct/{s}*.png')}); W=Image.new('RGB',(260*8,260*-(-len(F)//4)))
for i,f in enumerate(F):
    for k in (0,1): im=Image.open(f'anims/riu/tmp/vong/ct/{s}{f:02d}_{k}.png').convert('RGB'); ImageDraw.Draw(im).text((5,5),str(f),fill='red'); W.paste(im,((i%4*2+k)*260,i//4*260))
W.save('anims/riu/tmp/vong/ct.jpg')
P
