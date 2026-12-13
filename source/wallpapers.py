import numpy as np, math, sys
from PIL import Image, ImageFilter, ImageDraw
out=sys.argv[1]; W,H=2560,1440
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def mesh(blobs, base):
    img=np.zeros((H,W,3),np.float32); ws=np.zeros((H,W),np.float32)+1e-3
    for bx,by,r,c in blobs:
        w=np.exp(-(((xx-bx*W)**2+(yy-by*H)**2)/(2*(r*W)**2)))
        img+=w[...,None]*np.array(c,np.float32); ws+=w
    t=np.clip(ws,0,1)[...,None]
    return img/ws[...,None]*t+np.array(base,np.float32)*(1-t)
def petals(canvas, cx, cy, n, R, cols, light):
    S=2; w,h=W//S,H//S; cx/=S; cy/=S; R/=S
    lay=Image.new("RGBA",(w,h),(0,0,0,0))
    order=list(range(n))
    for k in order:
        a=k*2*math.pi/n+0.3
        c=cols[k%len(cols)]
        p=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(p)
        L=R*0.62; Wd=R*0.2
        px,py=cx+L*0.55,cy
        for s in range(60,0,-1):
            f=s/60
            cc=tuple(int(c[i]+(255-c[i])*(1-f)*0.55) for i in range(3))
            al=int(150*(1-f)**0.6+40)
            d.ellipse([px-L*0.55*f-L*0.05*(1-f),py-Wd*f,px+L*0.55*f,py+Wd*f],fill=cc+(al,))
        d.ellipse([px-L*0.55,py-Wd,px+L*0.55,py+Wd],outline=(255,255,255,90),width=2)
        p=p.rotate(-math.degrees(a),center=(cx,cy),resample=Image.BICUBIC)
        lay=Image.alpha_composite(lay,p)
    lay=lay.resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(2))
    glow=lay.filter(ImageFilter.GaussianBlur(90))
    canvas=Image.alpha_composite(canvas,glow); canvas=Image.alpha_composite(canvas,glow)
    lay.putalpha(lay.getchannel("A").point(lambda v:int(v*0.92)))
    return Image.alpha_composite(canvas,lay)
def save(arr,name,petal=None,light=False):
    im=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA")
    if petal: im=petals(im,*petal,light=light)
    noise=(np.random.rand(H,W,1)*6-3)
    a=np.asarray(im.convert("RGB"),np.float32)+noise
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f"{out}/{name}.png")
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((320,180),Image.LANCZOS).save(f"{out}/{name}-thumb.png")
np.random.seed(3)
save(mesh([(0.2,0.25,0.35,(16,40,140)),(0.85,0.2,0.3,(90,30,170)),(0.75,0.9,0.35,(0,110,200)),(0.15,0.95,0.3,(40,20,110))],(8,12,40)),"nova-dark",(W*0.62,H*0.55,8,W*0.42,[(60,140,255),(130,90,255),(0,200,255)]))
save(mesh([(0.2,0.2,0.4,(205,225,255)),(0.85,0.25,0.35,(225,210,255)),(0.7,0.9,0.4,(190,235,255)),(0.1,0.9,0.3,(235,230,255))],(240,244,252)),"nova-light",(W*0.62,H*0.55,8,W*0.42,[(40,120,255),(110,90,255),(0,170,240)]),light=True)
save(mesh([(0.3,0.3,0.35,(0,120,110)),(0.75,0.25,0.3,(20,60,160)),(0.6,0.85,0.35,(60,20,120)),(0.1,0.8,0.3,(0,60,90))],(4,14,30)),"aurora",(W*0.5,H*0.6,6,W*0.5,[(0,230,180),(40,160,255),(120,90,255)]))
save(mesh([(0.2,0.3,0.35,(255,120,90)),(0.8,0.2,0.35,(200,60,140)),(0.7,0.85,0.35,(90,40,150)),(0.15,0.9,0.3,(255,170,90))],(40,20,60)),"sunset",(W*0.38,H*0.58,7,W*0.42,[(255,190,120),(255,110,150),(180,90,255)]))
