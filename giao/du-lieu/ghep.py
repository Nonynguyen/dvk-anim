from PIL import Image
import sys
def sheet(fs,h,out):
    a=[Image.open(f).convert('RGB') for f in fs]; a=[i.resize((int(i.width*h/i.height),h),Image.LANCZOS) for i in a]; o=Image.new('RGB',(sum(i.width for i in a)+8*(len(a)-1),h)); x=0
    for i in a: o.paste(i,(x,0)); x+=i.width+8
    o.save(out)
sheet(['tex_q34.png','tex_hub.png','tex_mid.png','tex_foot.png'],1100,'s_tex.png'); sheet(['both_duo.png','both_duohead.png'],1100,'s_both.png')
