# soichan.sh : dung + do + anh can (bo vay) cua ban hien tai
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
B="$DVK_BLENDER"; bash anims/giao/tmp/h7/dung.sh | grep -E "Error|line|CK chan|Chuoi 4" | tail -14 | cut -c1-420; rm -f anims/giao/tmp/h7/ta.blend; cp anims/giao/tmp/h7/Danh.blend anims/giao/tmp/h7/ta.blend
for T in $1 $2; do "$B" -b --factory-startup anims/giao/tmp/h7/ta.blend -P anims/giao/tmp/h7/canchan.py -- ta $T 2>&1 | grep Error & done
[ -n "$3" ] && for T in $1 $2; do "$B" -b --factory-startup anims/giao/tmp/h7/luu/Danh_ban11.blend -P anims/giao/tmp/h7/canchan.py -- cu $T 2>&1 | grep Error & done
BUOC=1 "$B" -b --factory-startup anims/giao/tmp/h7/ta.blend -P anims/giao/tmp/h7/chan.py -- x 2>&1 | grep -E "^CK|Error" | sed 's/^CK //' > anims/giao/tmp/h7/chan.txt & wait
[ -n "$3" ] && cp anims/giao/tmp/h7/luu/r/cc_cu_* anims/giao/tmp/h7/r/
python anims/giao/tmp/h7/ghepchan.py anims/giao/tmp/h7/cc1.jpg $1 cu ta; python anims/giao/tmp/h7/ghepchan.py anims/giao/tmp/h7/cc2.jpg $2 cu ta
python - <<'P'
import re
for l in open('anims/giao/tmp/h7/chan.txt',encoding='utf-8',errors='ignore'):
    m=re.match(r'(\S+) (\w) t([\d.]+): (-?\d+) \| (-?\d+) (-?\d+) \| (\S+) (\S+) \| (-?\d+) (-?\d+) \| (\S+) \| (\S+) (\d+)',l)
    if m:
        g=m.groups(); tw,x,y=map(int,g[3:6]); bz=float(g[7]); x_=int(g[12]); 
        if abs(tw)>32 or abs(y)>36 or bz<0 or (bz<.05 and x_>25) or x_>58: print(' '.join(g[:3]),'van',tw,'gap',x,'lat',y,'ball',bz,'xoay/khung',x_)
P
