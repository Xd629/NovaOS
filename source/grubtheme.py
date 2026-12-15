import sys
from PIL import Image, ImageDraw, ImageFont
T=sys.argv[1]
src=Image.open('art30/boot30.png').convert('RGBA')
bg=Image.open('art35/grub-bg.png').convert('RGBA')
logo=src.crop((872,328,1048,502)).resize((120,119),Image.LANCZOS)
# mask the logo to rounded square
m=Image.new('L',(120,119),0); ImageDraw.Draw(m).rounded_rectangle((3,3,116,115),radius=28,fill=255)
bg.paste(logo,(900,150),m)
d=ImageDraw.Draw(bg)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',46)
w=d.textlength("NovaOS",font=f); d.text((960-w/2,285),"NovaOS",font=f,fill=(255,255,255))
f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
t="Wybierz system  ·  strzałki ↑ ↓ i Enter"
w=d.textlength(t,font=f2); d.text((960-w/2,350),t,font=f2,fill=(190,200,240))
# panel behind the menu
p=Image.new('RGBA',bg.size,(0,0,0,0)); ImageDraw.Draw(p).rounded_rectangle((540,410,1380,830),radius=28,fill=(10,14,40,150),outline=(255,255,255,40),width=2)
bg=Image.alpha_composite(bg,p)
bg.convert('RGB').save(f'{T}/background.png')
# selection box (9-slice): accent gradient-ish
def piece(name,size,draw):
    im=Image.new('RGBA',size,(0,0,0,0)); draw(ImageDraw.Draw(im)); im.save(f'{T}/{name}.png')
c=(70,110,255,235); r=10
big=Image.new('RGBA',(60,60),(0,0,0,0)); ImageDraw.Draw(big).rounded_rectangle((0,0,59,59),radius=r,fill=c)
for n,box in {'nw':(0,0,r,r),'n':(r,0,r+1,r),'ne':(60-r,0,60,r),'w':(0,r,r,r+1),'c':(r,r,r+1,r+1),'e':(60-r,r,60,r+1),'sw':(0,60-r,r,60),'s':(r,60-r,r+1,60),'se':(60-r,60-r,60,60)}.items():
    big.crop(box).save(f'{T}/select_{n}.png')
