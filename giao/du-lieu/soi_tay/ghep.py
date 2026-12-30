from PIL import Image,ImageDraw
T=[164,165,166,167,168,168.5,169,169.5,170,172,176,180,181,181.5,182,183]
for k in range(0,16,4):
    im=Image.new('RGB',(7*250,8*250))
    d=ImageDraw.Draw(im)
    for i,t in enumerate(T[k:k+4]):
        for j,n in enumerate(('cu','moi')):
            for c in range(7):
                im.paste(Image.open(f'r/{n}_{t}_{c}.jpg').resize((250,250)),(c*250,(2*i+j)*250))
            d.text((5,(2*i+j)*250+5),f'{n} t{t}',fill=(255,255,0),font_size=26)
    im.save(f'can_{k//4}.jpg')
