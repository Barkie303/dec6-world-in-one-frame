#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
PAPER = (251, 240, 214)
PANEL = (255, 253, 245)
NAVY = (15, 42, 68)
GOLD = (201, 162, 39)
INK = (24, 28, 36)
GRAY = (92, 96, 104)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(draw, xy, s, font, fill=INK, anchor="la"):
    draw.text(xy, s, font=font, fill=fill, anchor=anchor)

def pill(draw, x, y, s, font, bg, fg=(255,255,255)):
    w = draw.textlength(s, font=font) + 18
    draw.rounded_rectangle([x, y, x+w, y+24], 12, fill=bg)
    draw.text((x+w/2, y+12), s, font=font, fill=fg, anchor="mm")
    return w
def panel(draw, box, accent):
    x0,y0,x1,y1 = box
    draw.rounded_rectangle(box, 10, fill=PANEL, outline=NAVY, width=2)
    draw.rounded_rectangle([x0, y0, x1, y0+8], 4, fill=accent)
    draw.rectangle([x0, y0+4, x1, y0+8], fill=accent)

def draw_lines(draw, x, y, lines, font, fill, lh, maxlines=None):
    if maxlines: lines = lines[:maxlines]
    for i, ln in enumerate(lines):
        draw.text((x, y+i*lh), ln, font=font, fill=fill)
    return y + len(lines)*lh

def fit_line(img, draw, x, y, s, font, fill, maxw):
    w = draw.textlength(s, font=font)
    if w <= maxw:
        draw.text((x, y), s, font=font, fill=fill); return
    tmp = Image.new("RGBA", (int(w)+4, 44), (0,0,0,0))
    ImageDraw.Draw(tmp).text((0, 2), s, font=font, fill=fill+(255,))
    tmp = tmp.resize((maxw, 44), Image.LANCZOS)
    img.paste(tmp, (x, y), tmp)

def mine(draw, cx, cy, r=11):
    for a in range(0, 360, 45):
        x = cx + (r+7)*math.cos(math.radians(a))
        y = cy + (r+7)*math.sin(math.radians(a))
        draw.line([cx, cy, x, y], fill=(30,30,36), width=3)
        draw.ellipse([x-3,y-3,x+3,y+3], fill=(30,30,36))
    draw.ellipse([cx-r,cy-r,cx+r,cy+r], fill=(30,30,36), outline=(255,255,255), width=2)
    draw.ellipse([cx-3,cy-3,cx+3,cy+3], fill=(220,60,40))

def jet(draw, x, y, s=1.0, col=(20,30,48)):
    draw.polygon([(x+4*s,y+10*s),(x+16*s,y-8*s),(x+26*s,y+9*s)], fill=col)
    draw.polygon([(x,y+14*s),(x+54*s,y+7*s),(x+90*s,y+15*s),(x+54*s,y+22*s),(x,y+21*s)], fill=col)
    draw.polygon([(x+34*s,y+20*s),(x+54*s,y+20*s),(x+46*s,y+36*s),(x+30*s,y+36*s)], fill=col)
    draw.ellipse([x+58*s,y+10*s,x+76*s,y+18*s], fill=(150,205,235))
    draw.polygon([(x,y+14*s),(x-10*s,y+17*s),(x,y+20*s)], fill=(240,130,40))
    draw.line([x-24*s,y+12*s,x-14*s,y+12*s], fill=(255,255,255), width=3)
    draw.line([x-22*s,y+22*s,x-13*s,y+22*s], fill=(255,255,255), width=3)
def lead_scene(draw, box):
    x0,y0,x1,y1 = box
    draw.rounded_rectangle(box, 8, fill=(168,206,232), outline=NAVY, width=2)
    sea_y = y0 + 118
    draw.rectangle([x0+2, sea_y, x1-2, y1-2], fill=(18,84,128))
    for i in range(6):
        yy = sea_y + 14 + i*16
        draw.line([x0+14+(i%3)*22, yy, x0+66+(i%3)*22, yy], fill=(90,160,205), width=3)
    # two coastlines leaving a strait channel
    draw.polygon([(x0+2,y0+70),(x0+92,y0+52),(x0+118,sea_y+22),(x0+2,y1-2)], fill=(214,178,110))
    draw.polygon([(x1-2,y0+64),(x1-98,y0+48),(x1-126,sea_y+24),(x1-2,y1-2)], fill=(198,160,96))
    draw.polygon([(x0+2,y0+70),(x0+92,y0+52),(x0+104,sea_y-8),(x0+2,sea_y+18)], fill=(232,200,132))
    draw.polygon([(x1-2,y0+64),(x1-98,y0+48),(x1-112,sea_y-10),(x1-2,sea_y+16)], fill=(222,188,120))
    jet(draw, x0+36, y0+22, 1.0)
    # pilot under parachute
    px, py = x0+196, y0+62
    draw.pieslice([px-30,py-28,px+30,py+22], 180, 360, fill=(225,70,45), outline=(255,255,255), width=2)
    for dx in (-26,-9,9,26):
        draw.line([px+dx, py-2, px, py+24], fill=(40,40,48), width=2)
    draw.ellipse([px-5,py+24,px+5,py+34], fill=(20,24,32))
    draw.line([px,py+34,px-6,py+46], fill=(20,24,32), width=3)
    draw.line([px,py+34,px+7,py+46], fill=(20,24,32), width=3)
    draw.line([px,py+28,px-10,py+34], fill=(20,24,32), width=3)
    draw.line([px,py+28,px+10,py+34], fill=(20,24,32), width=3)
    # small unmanned rescue boat (centre)
    bx, by = x0+168, y1-52
    draw.polygon([(bx,by),(bx+72,by),(bx+60,by+16),(bx+12,by+16)], fill=(245,245,245), outline=NAVY, width=2)
    draw.rectangle([bx+22,by-12,bx+50,by], fill=(245,245,245), outline=NAVY, width=2)
    draw.line([bx+36,by-12,bx+36,by-24], fill=NAVY, width=3)
    draw.ellipse([bx+32,by-29,bx+40,by-21], fill=(225,70,45))
    draw.line([bx-14,by+20,bx+86,by+20], fill=(255,255,255), width=3)
    # oil tanker (right)
    tx, ty = x1-148, y1-64
    draw.polygon([(tx,ty),(tx+118,ty),(tx+104,ty+20),(tx+14,ty+20)], fill=(34,38,48))
    draw.rectangle([tx+18,ty-16,tx+84,ty], fill=(150,52,38))
    draw.rectangle([tx+24,ty-11,tx+38,ty-4], fill=(255,210,90))
    draw.rectangle([tx+44,ty-11,tx+58,ty-4], fill=(90,160,205))
    draw.rectangle([tx+64,ty-11,tx+78,ty-4], fill=(120,200,140))
    draw.rectangle([tx+92,ty-22,tx+108,ty], fill=(240,240,240), outline=NAVY, width=1)
    mine(draw, x0+138, y1-28, 10)
    mine(draw, x0+282, y1-84, 9)
    mine(draw, x1-44, y1-28, 10)

def icon_box(draw, box, accent):
    draw.rounded_rectangle(box, 6, fill=(250,242,220), outline=accent, width=2)
def icon_mountain(d, b, a):
    x0,y0,x1,y1=b; cx=(x0+x1)//2
    d.polygon([(x0+6,y1-6),(cx,y0+6),(x1-6,y1-6)], fill=(120,130,140), outline=NAVY, width=2)
    d.polygon([(cx-8,y0+14),(cx,y0+6),(cx+8,y0+14),(cx+3,y0+18),(cx,y0+15),(cx-3,y0+18)], fill=(255,255,255))
    d.pieslice([cx-9,y1-20,cx+9,y1-2],180,360,fill=(30,26,22))
    d.rectangle([cx-9,y1-11,cx+9,y1-6],fill=(30,26,22))
    d.ellipse([x1-15,y0+8,x1-9,y0+14],fill=(255,205,60)); d.ellipse([x0+8,y0+10,x0+13,y0+15],fill=(255,205,60))

def icon_scales(d, b, a):
    x0,y0,x1,y1=b; cx=(x0+x1)//2
    d.line([cx,y0+6,cx,y1-8],fill=NAVY,width=3); d.line([x0+8,y0+11,x1-8,y0+11],fill=NAVY,width=3)
    d.ellipse([cx-4,y0+3,cx+4,y0+11],fill=GOLD)
    for sx in (x0+10, x1-10):
        d.line([sx,y0+11,sx-8,y0+24],fill=NAVY,width=2); d.line([sx,y0+11,sx+8,y0+24],fill=NAVY,width=2)
        d.pieslice([sx-11,y0+20,sx+11,y0+32],0,180,fill=a)
    d.line([cx-12,y1-6,cx+12,y1-6],fill=NAVY,width=4)

def icon_tunnel(d, b, a):
    x0,y0,x1,y1=b; cx=(x0+x1)//2
    d.pieslice([x0+8,y0+4,x1-8,y1+8],180,360,fill=(70,74,84),outline=NAVY,width=2)
    d.rectangle([x0+8,(y0+y1)//2,x1-8,y1-4],fill=(70,74,84))
    d.pieslice([cx-13,y0+14,cx+13,y1-2],180,360,fill=(24,22,26))
    d.polygon([(cx,y0+16),(cx+7,y0+28),(cx+3,y1-8),(cx-4,y1-8),(cx-7,y0+28)],fill=(240,110,25))
    d.polygon([(cx,y0+24),(cx+4,y0+31),(cx,y1-10),(cx-4,y0+31)],fill=(255,205,60))
def icon_helmet(d, b, a):
    x0,y0,x1,y1=b; cx=(x0+x1)//2
    d.pieslice([x0+10,y0+4,x1-10,y1+6],180,360,fill=(72,92,64),outline=NAVY,width=2)
    d.rectangle([x0+6,y1-14,x1-6,y1-8],fill=(72,92,64),outline=NAVY,width=2)
    d.line([x0+12,y1-4,x1-12,y1-4],fill=a,width=3)
    d.line([x0+18,y1-2,x0+24,y1-2],fill=NAVY,width=2); d.line([cx-3,y1-2,cx+3,y1-2],fill=NAVY,width=2)

def icon_bitcoin(d, b, a):
    x0,y0,x1,y1=b
    d.ellipse([x0+6,y0+4,x0+36,y0+34],fill=(247,147,26),outline=NAVY,width=2)
    d.text((x0+21,y0+19),"B",font=F(SANSB,22),fill=(255,255,255),anchor="mm")
    pts=[(x0+30,y0+5),(x0+40,y0+15),(x0+46,y0+11),(x1-5,y1-5)]
    d.line(pts,fill=(200,40,30),width=3)
    d.polygon([(x1-5,y1-5),(x1-14,y1-6),(x1-7,y1-14)],fill=(200,40,30))

def icon_city(d, b, a):
    x0,y0,x1,y1=b
    for i,(w,h) in enumerate([(10,18),(12,26),(9,14),(11,22)]):
        bx=x0+6+i*13; d.rectangle([bx,y1-5-h,bx+w,y1-5],fill=NAVY)
        d.rectangle([bx+2,y1-5-h+4,bx+5,y1-5-h+7],fill=(255,220,110))
    d.arc([x0+6,y0+1,x1-10,y0+28],180,360,fill=a,width=3)
    d.polygon([(x1-12,y0+13),(x1-4,y0+10),(x1-7,y0+18)],fill=a)
def main():
    img = Image.new("RGB", (W,H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0,0,W,10], fill=NAVY); d.rectangle([0,10,W,14], fill=GOLD)
    d.rectangle([0,H-6,W,H], fill=NAVY)
    # Masthead
    d.text((W//2, 18), "THE WORLD IN ONE FRAME", font=F(SERIF,44), fill=NAVY, anchor="ma")
    dw = d.textlength("Sunday 6 December 2026", font=F(SANSB,29)) + 44
    dx = (W-dw)//2
    d.rounded_rectangle([dx,70,dx+dw,104], 17, fill=NAVY)
    d.text((W//2,87), "Sunday 6 December 2026", font=F(SANSB,29), fill=(255,225,130), anchor="mm")
    d.line([20,110,1004,110], fill=NAVY, width=3); d.line([20,116,1004,116], fill=GOLD, width=2)
    # Lead panel
    lb = (20,124,1004,360); red=(180,35,24); panel(d, lb, red)
    pill(d, 36, 134, "STRAIT OF HORMUZ", F(SANSB,16), red)
    d.text((36,160), "HORMUZ CRISIS", font=F(SERIF,42), fill=NAVY)
    d.text((36,200), "DEEPENS", font=F(SERIF,42), fill=red)
    lead_body = ("Iran says it seized the US drone boat that rescued a downed "
                 "F-16 pilot, as mines strike tankers. Tehran retracts its "
                 "shootdown claim, blaming US friendly fire. Pilot safe; "
                 "cause under investigation.")
    yy = draw_lines(d, 36, 244, wrap(d, lead_body, F(SANS,21), 528), F(SANS,21), INK, 23, 4)
    d.text((36, yy+1), "Source: CENTCOM · BBC · UKMTO", font=F(SANSB,15), fill=GRAY)
    lead_scene(d, (584,134,988,346))
    stories = [
      ("PAKISTAN","8 HOSTAGES KILLED AT GOLD MINE",
       "Australian, 2 South Africans among 8 killed. 7 gunmen killed; 1,250+ rescued.",
       "Source: AP",(14,124,107),icon_mountain),
      ("UNITED STATES","FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD",
       "Nidal Hasan killed 13 in 2009. First US firing-squad execution since 1945.",
       "Source: AP",(139,30,63),icon_scales),
      ("CHINA","26 DIE IN TUNNEL BLAZE",
       "Truck fire in Jikeng tunnel, Fujian, killed 26, state media reported.",
       "Source: State media",(214,69,0),icon_tunnel),
      ("UKRAINE WAR","600,000+ RUSSIAN TROOPS KILLED",
       "MI6: 1.6m Russian casualties, 50k a month; just 0.3% of Ukraine taken.",
       "Source: AP",(37,99,168),icon_helmet),
      ("MARKETS","BITCOIN SLIDES BELOW $41,000",
       "Bitcoin halved in a month on AI fears. US shed 6,000 jobs; jobless 4%.",
       "Source: Labor Dept.",(183,121,31),icon_bitcoin),
      ("MIDDLE EAST","HOUTHIS THREATEN RIYADH",
       "Saudi-led coalition responds as Houthis threaten the Saudi capital.",
       "Source: Regional reports",(108,52,131),icon_city),
    ]
    gy, rh, cw = 368, 186, 488
    for i,(kick,head,body,src,acc,icon) in enumerate(stories):
        cx = 20 + (i%2)*(cw+8); cy = gy + (i//2)*(rh+8)
        box=(cx,cy,cx+cw,cy+rh); panel(d, box, acc)
        pill(d, cx+12, cy+13, kick, F(SANSB,15), acc)
        ib=(cx+cw-74,cy+11,cx+cw-12,cy+47); icon_box(d, ib, acc); icon(d, ib, acc)
        manual = [["8 HOSTAGES KILLED AT","GOLD MINE"],
          ["FORT HOOD GUNMAN","EXECUTED BY FIRING SQUAD"],
          ["26 DIE IN TUNNEL BLAZE"],["600,000+ RUSSIAN","TROOPS KILLED"],
          ["BITCOIN SLIDES BELOW","$41,000"],["HOUTHIS THREATEN","RIYADH"]]
        hl = manual[i]
        for j, ln in enumerate(hl):
            fit_line(img, d, cx+12, cy+50+j*31, ln, F(SERIF,30), NAVY, cw-24)
        yy = cy+50+len(hl)*31
        bl = wrap(d, body, F(SANS,20), cw-24)
        yy = draw_lines(d, cx+12, yy+2, bl, F(SANS,20), INK, 22, 2)
        d.text((cx+12, cy+rh-22), src, font=F(SANSB,14), fill=GRAY)
    ticker = ("Chelsea beat Liverpool 3–0 · China water-cannons Philippine coast guard vessel · "
              "Mike Waltz named White House press secretary · Ex-Trump adviser John Bolton jailed 6 months · "
              "Democrats seek leverage over Iran war in shutdown talks")
    d.rounded_rectangle([20,950,1004,1014], 8, fill=NAVY)
    d.text((64,982), "TICKER", font=F(SANSB,15), fill=(255,225,130), anchor="mm")
    d.line([110,958,110,1006], fill=GOLD, width=2)
    tl = wrap(d, ticker, F(SANS,16), 862)
    for i,ln in enumerate(tl[:3]):
        d.text((124, 956+i*19), ln, font=F(SANS,16), fill=(255,255,255))
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size, os.path.getsize("entry.png"))

if __name__ == "__main__":
    main()
