from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, sys
out=sys.argv[1]
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FL="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(s,b=True): return ImageFont.truetype(FB if b else FL, s)
def grad(S,c1,c2):
    g=Image.new("RGBA",(S,S)); p=g.load()
    for y in range(S):
        for x in range(S):
            t=(x+y)/(2*S); p[x,y]=tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3))+(255,)
    return g
def logo(size):
    S=512; im=Image.new("RGBA",(S,S),(0,0,0,0))
    m=Image.new("L",(S,S),0); ImageDraw.Draw(m).rounded_rectangle([20,20,S-20,S-20],radius=130,fill=255)
    im.paste(grad(S,(0,200,255),(150,70,255)),(0,0),m)
    d=ImageDraw.Draw(im)
    # orbit ring + planet
    d.ellipse([110,170,402,342],outline=(255,255,255,230),width=22)
    d.ellipse([176,146,336,306],fill=(255,255,255,255))
    d.ellipse([360,130,410,180],fill=(255,255,255,255))
    return im.resize((size,size),Image.LANCZOS)
for s in (512,256,128,64,48,32): logo(s).save(f"{out}/v3-logo-{s}.png")
W,H=1920,1080
small=Image.new("RGB",(48,27)); p=small.load()
blobs=[(0.15,0.2,(10,40,120)),(0.85,0.15,(110,40,200)),(0.7,0.85,(0,150,210)),(0.2,0.9,(60,20,140)),(0.5,0.5,(20,30,90))]
for y in range(27):
    for x in range(48):
        acc=[0,0,0]; ws=0
        for bx,by,c in blobs:
            dd=((x/48-bx)**2+(y/27-by)**2)+0.02; w=1/dd**2; ws+=w
            for i in range(3): acc[i]+=c[i]*w
        p[x,y]=tuple(int(a/ws) for a in acc)
bg=small.resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(40)).convert("RGBA")
lay=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
for k in range(5):
    pts=[(x,H*(0.62+0.05*k)+70*math.sin(x/330+k*0.9)) for x in range(-20,W+40,20)]
    d.line(pts,fill=(255,255,255,40-k*6),width=3)
bg=Image.alpha_composite(bg,lay.filter(ImageFilter.GaussianBlur(2)))
bg.convert("RGB").save(f"{out}/v3-wallpaper.png")
lb=bg.copy(); lb.alpha_composite(logo(180),(W//2-90,H//2-190)); dd=ImageDraw.Draw(lb)
for t,f,y,c in (("NovaOS",font(70),H//2+20,(255,255,255,245)),("2.0",font(30,False),H//2+110,(190,220,255,220))):
    tw=dd.textlength(t,font=f); dd.text(((W-tw)/2,y),t,font=f,fill=c)
lb.convert("RGB").save(f"{out}/v3-boot.png")
sp=Image.new("RGBA",(440,150),(0,0,0,0)); dd=ImageDraw.Draw(sp); sp.alpha_composite(logo(130),(0,10))
dd.text((155,42),"NovaOS",font=font(58),fill=(255,255,255,255)); sp.save(f"{out}/v3-watermark.png")
