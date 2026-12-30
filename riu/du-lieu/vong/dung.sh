_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; BL="$DVK_BLENDER"
"$BL" -b --factory-startup --disable-autoexec $DVK/models/nhan-vat/blender/Knight_Rig.blend --python-exit-code 1 -P anims/riu/script/combo_07_vong.py > anims/riu/tmp/vong/dung.log 2>&1 || { grep -E "Error|line " anims/riu/tmp/vong/dung.log; exit 1; }; grep "^CK" anims/riu/tmp/vong/dung.log
F=${1:-0,5,11,15,17,18,19,20,21,22,23,24,27,30,32,34,35,36,37,38,39,40,42,46}
for j in 0 1 2; do L=$(python -c "print(','.join('$F'.split(',')[$j::3]))"); "$BL" -b --factory-startup --disable-autoexec anims/riu/tmp/vong/Combo.blend --python-exit-code 1 -P anims/riu/tmp/vong/xem.py -- A,B $L 2>&1 | grep -E "Error|line " & done; wait
anims/riu/tmp/xuong/venv/Scripts/python.exe - $F <<'P'
import cv2, numpy as np, sys
D=np.load('anims/riu/tmp/xuong_b/D.npy'); import os; sys.path.insert(0,os.path.abspath('anims/riu/tmp/xuong_b')); os.chdir('anims/riu/tmp/xuong_b'); import sua; Q=[]; C={44:24.3,59:39.6,**sua.CHINH}; U=[(C.get(f,sua.pha(f)),f) for f in range(1,174) if D[f,f-1]>=.25]
for p in [int(x) for x in sys.argv[1].split(',')]:
    f=min(U,key=lambda q:abs(q[0]-p*sua.T/50))[1]; a=cv2.resize(cv2.imread(f'f/{f:03d}.jpg'),(582,434)); cv2.putText(a,f'{p}',(8,40),0,1.3,(0,0,255),3); Q.append(np.hstack([a[:400,:520],cv2.imread(f'../vong/xA_{p:02d}.png')[:400,:520],cv2.imread(f'../vong/xB_{p:02d}.png')[:400,60:520]]))
cv2.imwrite('../vong/so.jpg',cv2.resize(np.vstack([np.hstack(Q[i:i+3]) for i in range(0,len(Q)-len(Q)%3,3)]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
P
