import sys
from PIL import Image,ImageDraw
t=[float(x) for x in sys.argv[1].split(',')]; c=sys.argv[2].split(','); S=230; D=Image.new('RGB',(S*len(t),S*len(c)))
for i,x in enumerate(t):
    for v,n in enumerate(c): D.paste(Image.open(f'kiem2/r/Chuoi/{n}_{int((x-78)*2):04d}.jpg').resize((S,S)),(S*i,S*v))
    ImageDraw.Draw(D).text((S*i+4,4),f'{x:g}',fill='yellow')
D.save(sys.argv[3])
