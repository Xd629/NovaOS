from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
im=Image.open('art30/boot30.png').convert('RGB'); a=np.array(im).astype(float)
# erase old "3.0" by interpolating between rows above/below
y0,y1,x0,x1=612,668,880,1040
top=a[y0-1,x0:x1]; bot=a[y1,x0:x1]
for y in range(y0,y1):
    t=(y-y0)/(y1-y0); a[y,x0:x1]=top*(1-t)+bot*t
im=Image.fromarray(a.astype(np.uint8))
d=ImageDraw.Draw(im)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',30)
t="3.5  ·  New era of apps"
w=d.textlength(t,font=f); d.text((960-w/2,622),t,font=f,fill=(205,215,255))
im.save('art35/boot35.png')
# GRUB theme background: no text, softer
g=Image.open('art30/boot30.png').convert('RGB')
ga=np.array(g).astype(float)
ga[300:700,780:1140]=0  # placeholder, replaced by blur below
bg=Image.open('art30/nova-dark.png').convert('RGB').resize((1920,1080)).filter(ImageFilter.GaussianBlur(18))
bg=Image.eval(bg,lambda v:int(v*0.55))
bg.save('art35/grub-bg.png')
