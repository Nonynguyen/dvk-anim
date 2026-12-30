import sys
from PIL import Image,ImageDraw
t=sys.argv[1]; ts=sys.argv[2].split(','); S=Image.new('RGB',(300*len(ts),900))
for i,x in enumerate(ts):
    for j in range(3): S.paste(Image.open(f'anims/giao/tmp/h7/r/lt_{t}_{i}_{j}.jpg'),(300*i,300*j))
    ImageDraw.Draw(S).text((300*i+4,4),x,fill='yellow')
S.save(f'anims/giao/tmp/h7/lt_{t}.jpg')
