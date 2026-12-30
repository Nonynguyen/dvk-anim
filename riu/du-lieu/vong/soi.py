from PIL import Image, ImageDraw
F=list(range(93,101))+list(range(109,117)); o=Image.new('RGB',(2560,1440))
for i,f in enumerate(F): im=Image.open(f'anims/riu/tmp/vong/R_{f:03d}.png').crop((300,60,1000,660)).resize((640,548)).crop((0,0,640,360) if 0 else (0,40,640,400)); ImageDraw.Draw(im).text((5,5),str(f-74),fill='red',font_size=28); o.paste(im,(i%4*640,i//4*360))
o.save('anims/riu/tmp/vong/soi.jpg',quality=88)
