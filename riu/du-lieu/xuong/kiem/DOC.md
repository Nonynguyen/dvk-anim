# Kiem tra xuong mau (doc ky truoc khi lam)
Folder: anims/riu/tmp/xuong . Python: venv/Scripts/python.exe (run from this folder). Local only, upload nothing.
- f/NNN.jpg : reference video frame NNN (1994x1122), frames 24..231. The character is a hooded heavy knight with a long two-handed axe.
- xuong.npz : current skeleton. index = frame-24. k (208,26,2) pixel joints; ax (208,4) = butt x,y, head x,y of the axe; lap = True if frame duplicates the previous one (skip those); may (208,5) per limb [RA,LA,RL,LL,T]: 1 machine, 2 manual, 0 interpolated guess.
- Limbs, ANATOMICAL left/right of the character (not screen side): RA = R shoulder, elbow, wrist (idx 6,8,10); LA = 5,7,9; RL = R hip, knee, ankle (12,14,16); LL = 11,13,15; T = head top, neck base, mid-hip (17,18,19).
- Tools: `venv/Scripts/python.exe ve3.py 58,59,60 3 kiem/<you>_a.jpg 640` = overlay (blue=R, orange=L, green=torso, magenta=axe, circle=head, dashed=guess).
  `venv/Scripts/python.exe luoi.py 58,59,60,61 kiem/<you>_b.jpg` = clean brightened frames with a labelled 100 px grid, multiples of 4 frames. For small detail write your own crop (cv2) at 1:1 or larger with a fine grid.
- Do NOT modify any existing file. Write only kiem/<you>*.
## Output: kiem/<you>.json
{"<frame>": {
  "RA":[[x,y],[x,y],[x,y]], ... only limbs you CORRECT (all 3 points, full-image pixels),
  "axe":{"butt":[x,y],"head":[x,y],"blade":[dx,dy],"depth":-1..1,"conf":0..1},
     head = point where the shaft meets the axe-head (extrapolate if outside the picture); blade = screen direction the cutting edge points from the shaft ([0,0] if edge-on to camera);
     depth = how much the HEAD is nearer the camera than the butt, as sin(angle): +1 straight at camera, 0 in picture plane, -1 away
  "grip":{"R":0..1,"L":0..1}  position of each hand along the shaft, 0 butt .. 1 head; null if that hand is off the shaft
  "yaw":{"pelvis":deg,"chest":deg}  facing: 0 = toward the camera, 90 = toward screen right, -90 = screen left, 180 = back to camera
  "depth":{"RA":[e,w],"LA":[e,w],"RL":[k,a],"LL":[k,a],"T":n}  sin-like -1..1 for each segment (shoulder->elbow, elbow->wrist; hip->knee, knee->ankle; mid-hip->neck): + means the far end is nearer the camera
  "plant":"R|L|RL|none"  foot/feet in ground contact (a kneeling knee counts)
  "conf":{"RA":0..1,...}, "note":"what is hidden and how you inferred it"
}}
Every non-duplicate frame in fast motion, about every 3-5 frames in slow motion; include axe, grip, yaw, depth, plant for every frame you list, even when the limbs are fine.
