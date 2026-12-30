import sys
from PIL import Image,ImageDraw
T=sys.argv[1:]; S=Image.new('RGB',(1650,330*len(T)))
for y,t in enumerate(T):
    for x in range(5): S.paste(Image.open(f'anims/giao/tmp/h7/r/th_{t}_{x}.jpg'),(330*x,330*y))
    ImageDraw.Draw(S).text((4,330*y+4),t,fill='yellow')
S.save('anims/giao/tmp/h7/th.jpg')
