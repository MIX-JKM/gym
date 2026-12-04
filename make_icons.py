# Generates the MOT Gym app icons (dark, bold). Run: python3 make_icons.py
from PIL import Image, ImageDraw, ImageFont
BG=(13,15,18); ACC=(198,255,0); WHITE=(245,245,245)
FONT="/usr/share/fonts/truetype/sand-box/google/Montserrat/Montserrat-VariableFont_wght.ttf"
def font(sz):
    f=ImageFont.truetype(FONT,sz)
    try: f.set_variation_by_name('Black')
    except Exception: pass
    return f
def icon(S, maskable=False, rounded=False):
    im=Image.new("RGBA",(S,S),BG+(255,)); d=ImageDraw.Draw(im)
    k=0.78 if maskable else 1.0          # maskable icons keep art inside the safe zone
    c=S/2; u=S*k/100                      # 1 unit = 1% of the drawable area
    # barbell: bar, two big plates, two small plates, collars
    cy=c-17*u
    d.rounded_rectangle([c-40*u,cy-2*u,c+40*u,cy+2*u],radius=2*u,fill=WHITE)
    for sgn in (-1,1):
        x=c+sgn*24*u
        d.rounded_rectangle([x-4*u,cy-19*u,x+4*u,cy+19*u],radius=2.5*u,fill=ACC)
        x2=c+sgn*32*u
        d.rounded_rectangle([x2-3*u,cy-12*u,x2+3*u,cy+12*u],radius=2*u,fill=ACC)
    f=font(int(27*u)); t="MOT"
    w=d.textlength(t,font=f); d.text((c-w/2,c+5*u),t,font=f,fill=WHITE)
    f2=font(int(10*u)); t2="GYM"
    w2=d.textlength(t2,font=f2); d.text((c-w2/2,c+32*u),t2,font=f2,fill=ACC)
    return im.convert("RGB")
for s in (192,512): icon(s).save(f"icons/icon-{s}.png")
icon(512,maskable=True).save("icons/icon-maskable-512.png")
icon(180).save("icons/apple-touch-icon.png")
icon(32).save("icons/favicon-32.png")
print("ok")
