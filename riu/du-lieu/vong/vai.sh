_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; BL="$DVK_BLENDER"; cp anims/riu/tmp/vong/Combo_v6.blend anims/riu/tmp/vong/Combo.blend
"$BL" -b --factory-startup --disable-autoexec anims/riu/tmp/vong/Combo.blend --python-exit-code 1 -P anims/riu/script/combo_10_vai.py 2>&1 | grep -E "^CK|Error|line [0-9]"
(for x in xuyenvai cotay; do "$BL" -b --factory-startup --disable-autoexec anims/riu/tmp/vong/Combo.blend -P anims/riu/tmp/vong/$x.py 2>&1 | grep -E "^CK|Error" & done; F=0,5,10,15,18,20,21,22,23,24,26,28,30,32,35,38,40,42,45,48,49; for j in 0 1 2; do L=$(python -c "print(','.join('$F'.split(',')[$j::3]))"); "$BL" -b --factory-startup --disable-autoexec anims/riu/tmp/vong/Combo.blend -P anims/riu/tmp/vong/xem.py -- A,B $L 2>&1 | grep -E "Error|line [0-9]" & done; wait)
python - <<'P'
from PIL import Image,ImageDraw
F=[0,5,10,15,18,20,21,22,23,24,26,28,30,32,35,38,40,42,45,48,49]; W=Image.new('RGB',(2076,7*266))
for i,p in enumerate(F):
    for k,c in enumerate('AB'): im=Image.open(f'anims/riu/tmp/vong/x{c}_{p:02d}.png').convert('RGB'); im=im.resize((346,int(im.height*346/im.width))).crop((0,0,346,266)); ImageDraw.Draw(im).text((6,6),str(p),fill='red'); W.paste(im,((i%3*2+k)*346,i//3*266))
W.save('anims/riu/tmp/vong/vai.jpg')
P
