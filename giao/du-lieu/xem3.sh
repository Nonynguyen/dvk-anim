_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"
if [ -z "$2" ]; then for g in truoc cheo; do "$B" -b --factory-startup anims/giao/tmp/ghep/Combo_giao3.blend --python-exit-code 1 -P anims/giao/script/g2_render.py -- $1 $g 640 720 $g 5 2>&1 | grep -E "Error|line " & done; wait; fi
python -X utf8 - $1 <<'P'
import sys;ks=[int(q) for q in sys.argv[1].split(',')]
exec(open('anims/giao/script/g3_video.py',encoding='utf-8').read().split("with X(8)")[0]);[x(n) for n in ks]
c=2;o=Image.new('RGB',(1920,375*((len(ks)+1)//2)))
for i,n in enumerate(ks):
    a=Image.open(f'anims/giao/tmp/ghep/v/{n:04d}.jpg'); y0=0 if 104<n<128 else 160
    for k in range(3): o.paste(a.crop((640*k+60,y0,640*k+60+520,y0+560)).resize((320,345)) if 0 else a.crop((640*k+80,y0,640*k+560,y0+560)).resize((318,371)),(i%2*960+k*320,i//2*375))
    ImageDraw.Draw(o).text((i%2*960+4,i//2*375+4),f'{n}',font=F,fill='white')
o.crop((0,0,1920,o.height)).save('anims/giao/tmp/ghep/so2.jpg',quality=90)
P
