import sys
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('arial.ttf',30); a,b,st,ra,o1,o2=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]),int(sys.argv[6])
R=list(range(a,b,st)); cot=6; h=[]
for i in range(0,len(R),cot):
    o=Image.new('RGB',(cot*320,3*200))
    for j,n in enumerate(R[i:i+cot]):
        for k,of in enumerate((0,o1,o2)):
            m=Image.open(f'f/f{min(557,n+of):04d}.jpg').crop((150,30,1750,1030)).resize((320,200)); d=ImageDraw.Draw(m); d.text((3,0),str(n+of),'red',F); o.paste(m,(j*320,k*200))
    h.append(o)
z=Image.new('RGB',(cot*320,606*len(h)))
for i,o in enumerate(h): z.paste(o,(0,606*i))
z.save(ra,quality=88)
