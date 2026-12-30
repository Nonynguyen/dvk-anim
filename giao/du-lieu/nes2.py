
from PIL import Image,ImageDraw
import sys
D='anims/giao/tmp/luot/'; KH=dict(Ne_lui=(47,[47,50,52,53,54,56,60,68,72,74,76,78,79,81,83,85,88,91,95,99,103,109]),Ne_toi=(108,[108,111,112,113,114,115,117,119,122,124,125,126,127,128,130,133,137,147]),Ne_trai=(149,[149,152,154,156,159,162,163,164,165,166,168,172,176,181]),Ne_phai=(181,[181,183,184,185,186,188,189,190,191,193,196,200,206,211]))
if __name__=='__main__':
    for t in sys.argv[1:]:
        a,k=KH[t]; n=8 if len(k)>14 else 7; w=330; r=(len(k)+n-1)//n; o=Image.new('RGB',(n*w,r*w*2))
        for i,f in enumerate(k):
            x=(i%n)*w; y=i//n*w*2; b=(400,184,1060,844) if not(t=='Ne_toi' and f<121) else (560,184,1220,844)
            o.paste(Image.open(D+f'f{f:03d}.jpg').crop(b).resize((w,w)),(x,y)); ImageDraw.Draw(o).text((x+4,y+4),str(f),fill='red',font_size=24); o.paste(Image.open(D+f'r/s_{t}/{(f-a)*2:04d}.jpg').crop((50,60,430,440)).resize((w,w)),(x,y+w))
        o.save(D+f'r/{t}.jpg',quality=90)
