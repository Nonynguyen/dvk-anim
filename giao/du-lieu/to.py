import sys;from PIL import Image,ImageDraw
d,fs=sys.argv[1],[int(x) for x in sys.argv[2].split(',')];w=480;o=Image.new('RGB',(w*4,w*((len(fs)+3)//4)))
for i,f in enumerate(fs): a=Image.open(f'anims/giao/tmp/ghep/{d}/{f:04d}.jpg').resize((w,w));ImageDraw.Draw(a).text((8,8),str(f),fill='white');o.paste(a,(i%4*w,i//4*w))
o.save(f'anims/giao/tmp/ghep/to_{d}.jpg',quality=88)
