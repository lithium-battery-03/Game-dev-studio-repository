#!/usr/bin/env python3
"""Build the Formula Zero STUDIO 02 concept-art, mockup, sales, and MP4 package.

All assets are fictional concept work. The MP4 is a rendered animation of original
artwork, not footage from a playable game.
"""
from pathlib import Path
import math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib.colors import HexColor

OUT = Path(os.environ.get("STUDIO02_OUT", "02-art-and-video")).resolve()
for folder in ["art", "screens", "video", "sales", "docs"]:
    (OUT / folder).mkdir(parents=True, exist_ok=True)

NAVY = "#0B121C"
PANEL = "#121D2B"
PANEL2 = "#1A2736"
RED = "#F0443E"
RED_DARK = "#A91F2B"
WHITE = "#F3F5F7"
SILVER = "#B7C2CE"
BLUE = "#288FD0"
CYAN = "#54D9E8"
AMBER = "#FFC45B"
MUTED = "#8392A3"
GREEN = "#7DE0B0"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(size, bold=True):
    path = FONT_B if bold else FONT_R
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()

def gradient(w, h, top=(9,17,29), bottom=(74,48,43)):
    strip = Image.new("RGB", (1, h))
    p = strip.load()
    for y in range(h):
        t = y / max(1, h - 1)
        p[0,y] = tuple(int(top[i]*(1-t)+bottom[i]*t) for i in range(3))
    return strip.resize((w,h))

def text(d, xy, value, size, fill=WHITE, bold=True, anchor=None, stroke_width=0, stroke_fill=NAVY):
    d.text(xy, value, font=font(size,bold), fill=fill, anchor=anchor,
           stroke_width=stroke_width, stroke_fill=stroke_fill)

def panel(d, box, fill=PANEL, outline="#314154", radius=18, width=2):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def draw_car(d, cx, cy, scale=1.0, color=RED, number="04", angle=0):
    # Original rear three-quarter arcade Formula car silhouette.
    s=scale
    pts=[(-32,-66),(32,-66),(48,-38),(57,-8),(88,17),(86,46),(68,57),(-68,57),(-86,46),(-88,17),(-57,-8),(-48,-38)]
    def tr(p):
        x,y=p
        a=math.radians(angle)
        return (cx+(x*math.cos(a)-y*math.sin(a))*s, cy+(x*math.sin(a)+y*math.cos(a))*s)
    d.ellipse((cx-104*s,cy+37*s,cx+104*s,cy+76*s),fill="#05080D")
    for sx in [-1,1]:
        d.rounded_rectangle((cx+sx*61*s-16*s,cy-2*s,cx+sx*61*s+16*s,cy+54*s),radius=7*s,fill="#05070A")
        d.line((cx+sx*61*s,cy+8*s,cx+sx*61*s,cy+45*s),fill="#677381",width=max(1,int(3*s)))
    d.polygon([tr((-105,-2)),tr((105,-2)),tr((94,11)),tr((-94,11))],fill="#111820",outline=SILVER)
    d.polygon([tr((-31,-66)),tr((31,-66)),tr((57,-8)),tr((88,17)),tr((86,46)),tr((68,57)),tr((-68,57)),tr((-86,46)),tr((-88,17)),tr((-57,-8))],fill=color,outline=WHITE)
    d.polygon([tr((-22,-58)),tr((22,-58)),tr((39,12)),tr((-39,12))],fill="#F7F7F4")
    d.polygon([tr((-12,-53)),tr((12,-53)),tr((25,-1)),tr((-25,-1))],fill="#121B27")
    d.ellipse((cx-23*s,cy-43*s,cx+23*s,cy-9*s),fill="#101820",outline="#8B99A8",width=max(1,int(2*s)))
    d.ellipse((cx-15*s,cy-37*s,cx+15*s,cy-13*s),fill="#E5B66F")
    d.rectangle((cx-37*s,cy+30*s,cx+37*s,cy+42*s),fill="#141B24")
    d.line((cx-65*s,cy+21*s,cx-34*s,cy+30*s),fill=WHITE,width=max(1,int(5*s)))
    d.line((cx+65*s,cy+21*s,cx+34*s,cy+30*s),fill=WHITE,width=max(1,int(5*s)))
    text(d,(cx,cy+22*s),number,int(17*s),fill=NAVY,bold=True,anchor="mm")
    d.line((cx-52*s,cy+47*s,cx+52*s,cy+47*s),fill=AMBER,width=max(1,int(4*s)))

def draw_background(kind="night", w=1600, h=900, phase=0.0):
    if kind=="garage":
        im=gradient(w,h,(16,27,42),(8,13,21))
        d=ImageDraw.Draw(im)
        d.rectangle((0,int(h*.64),w,h),fill="#151D27")
        for x in range(-50,w+100,170):
            d.polygon([(x,0),(x+32,0),(x+4,int(h*.68)),(x-20,int(h*.68))],fill="#202E3E")
            d.line((x+16,0,x-6,int(h*.66)),fill="#405063",width=4)
        for x in [220,600,1000,1380]:
            d.ellipse((x-34,90,x+34,125),fill="#FFE6B2")
        d.rectangle((0,int(h*.66),w,int(h*.70)),fill=RED)
        for x in range(0,w,120):
            d.line((x,int(h*.68),x+80,int(h*.68)),fill=WHITE,width=5)
        text(d,(70,65),"APEX MOTORSPORTS // PIT GARAGE",30,SILVER)
        return im
    im=gradient(w,h,(9,19,33),(207,94,52) if kind=="coastal" else (46,43,49))
    d=ImageDraw.Draw(im)
    if kind=="coastal":
        d.polygon([(0,400),(170,330),(340,390),(520,310),(700,390),(920,320),(1110,390),(1330,315),(1600,380),(1600,570),(0,570)],fill="#283B4A")
        d.rectangle((0,475,w,610),fill="#344C59")
        for x in range(80,w,180):
            d.line((x,480,x-30,600),fill="#78909D",width=3)
    else:
        d.polygon([(0,410),(150,360),(310,410),(520,330),(710,405),(900,350),(1110,410),(1320,350),(1600,405),(1600,560),(0,560)],fill="#172737")
        d.rectangle((0,430,w,610),fill="#101B28")
        for x in range(100,w,190):
            d.rectangle((x,370,x+18,510),fill="#263646")
            d.ellipse((x-10,350,x+28,390),fill="#F6B76B")
    y0=int(h*.49)
    d.polygon([(int(w*.34),y0),(int(w*.66),y0),(w,int(h*.99)),(0,int(h*.99))],fill="#303943")
    d.polygon([(int(w*.325),y0),(int(w*.345),y0),(int(w*.06),h),(0,h)],fill=RED)
    d.polygon([(int(w*.655),y0),(int(w*.675),y0),(w,h),(int(w*.94),h)],fill=RED)
    d.line([(int(w*.34),y0),(0,h)],fill=WHITE,width=7)
    d.line([(int(w*.66),y0),(w,h)],fill=WHITE,width=7)
    shift=int((phase*260)%100)
    for i in range(8):
        y=int(h*.54)+i*70+shift
        if y<h:
            width=max(4,int((y-h*.45)*.045))
            d.line((w*.5,y,w*.5,y+30+i*2),fill="#E8E9E8",width=width)
    for side in [0,1]:
        x=int(w*.30) if side==0 else int(w*.70)
        d.line((x,y0,x-220 if side==0 else x+220,h*.94),fill="#8B98A5",width=9)
    for i in range(22):
        x=(i*79+int(phase*30))%w
        y=int(h*.34)+int(20*math.sin(i))
        d.ellipse((x-3,y-3,x+3,y+3),fill="#FFE6AD")
    return im

def draw_driver(name, accent, number, role, out):
    w,h=1200,900
    im=gradient(w,h,(13,23,36),(33,43,55))
    d=ImageDraw.Draw(im)
    d.polygon([(0,650),(360,470),(760,490),(1200,670),(1200,900),(0,900)],fill="#172332")
    d.polygon([(240,900),(300,660),(445,560),(600,540),(770,570),(925,660),(1000,900)],fill=accent,outline=WHITE)
    d.polygon([(440,610),(600,750),(770,610),(720,900),(470,900)],fill="#202B38")
    for y in [700,760,820]:
        d.line((455,y,745,y-2),fill=WHITE,width=5)
    d.ellipse((355,100,845,610),fill="#D6DCE1",outline=WHITE,width=12)
    d.ellipse((405,145,795,545),fill=accent,outline="#101923",width=18)
    d.rounded_rectangle((405,290,795,470),radius=80,fill="#0A1724",outline="#A8C1D3",width=10)
    d.polygon([(430,330),(735,305),(770,420),(460,445)],fill="#293F50")
    d.line((470,350,720,330),fill="#8DE5F0",width=11)
    d.polygon([(490,175),(610,132),(720,180),(600,225)],fill=WHITE)
    d.line((600,140,600,215),fill=accent,width=12)
    d.rounded_rectangle((330,330,410,450),radius=18,fill="#141E2B",outline=WHITE,width=6)
    d.rounded_rectangle((790,330,870,450),radius=18,fill="#141E2B",outline=WHITE,width=6)
    d.rounded_rectangle((300,700,470,785),radius=16,fill="#101A27",outline=WHITE,width=4)
    text(d,(385,743),number,46,WHITE,anchor="mm")
    text(d,(600,690),role,24,WHITE,anchor="mm")
    text(d,(600,55),name.upper(),52,WHITE,anchor="mm")
    text(d,(600,845),"FORMULA ZERO // DRIVER PROFILE",24,SILVER,anchor="mm")
    im.save(out)

def draw_track_art(out, kind):
    im=draw_background(kind,1600,900)
    d=ImageDraw.Draw(im)
    if kind=="night":
        draw_car(d,790,670,1.55,RED,"04")
        text(d,(70,70),"APEX NIGHT CIRCUIT",48,WHITE)
        text(d,(72,132),"STARTER TRACK CONCEPT",22,CYAN)
    elif kind=="garage":
        text(d,(70,750),"MENU / DRIVER STAGING BACKDROP",24,CYAN)
        draw_car(d,790,670,1.35,RED,"04")
    else:
        text(d,(70,70),"COASTLINE GP",48,WHITE)
        text(d,(72,132),"FUTURE TRACK CONCEPT",22,AMBER)
        draw_car(d,1000,670,1.25,BLUE,"18")
    im.save(out)

def art_logo(out):
    im=Image.new("RGBA",(1500,650),(8,15,24,255))
    d=ImageDraw.Draw(im)
    d.polygon([(70,480),(420,180),(610,180),(330,480)],fill=RED)
    d.polygon([(330,480),(570,180),(755,180),(520,480)],fill=WHITE)
    d.line((90,520,760,520),fill=RED,width=12)
    text(d,(820,205),"FORMULA",100,WHITE)
    text(d,(815,320),"ZERO",150,RED)
    text(d,(825,485),"SPEED IS ONLY HALF THE BATTLE.",30,SILVER)
    im.save(out)

def art_icon(out):
    im=Image.new("RGB",(1024,1024),NAVY)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((72,72,952,952),radius=185,fill="#121F30",outline="#5D7187",width=18)
    d.polygon([(160,710),(400,250),(560,250),(350,710)],fill=RED)
    d.polygon([(390,710),(620,250),(790,250),(565,710)],fill=WHITE)
    d.line((190,780,820,780),fill=CYAN,width=22)
    text(d,(512,865),"FZ",68,WHITE,anchor="mm")
    im.save(out)

def art_ad(out):
    im=draw_background("night",1600,900,0.5)
    d=ImageDraw.Draw(im)
    draw_car(d,960,640,1.55,RED,"04")
    draw_car(d,1220,570,1.05,BLUE,"18")
    panel(d,(65,95,740,680),fill="#0A111C",outline="#3B4C60",radius=32,width=3)
    text(d,(110,145),"FORMULA",76,WHITE)
    text(d,(110,220),"ZERO",132,RED)
    text(d,(115,390),"SPEED IS ONLY",37,WHITE)
    text(d,(115,440),"HALF THE BATTLE.",37,WHITE)
    d.rounded_rectangle((110,545,620,625),radius=18,fill=RED)
    text(d,(365,585),"RACE // ATTACK // OUTRUN",27,WHITE,anchor="mm")
    im.save(out)

def object_art(kind,out):
    im=gradient(1000,760,(12,24,39),(29,45,58))
    d=ImageDraw.Draw(im)
    d.ellipse((160,110,840,690),outline="#344D63",width=4)
    if kind=="missile":
        d.ellipse((290,230,710,630),fill="#213547",outline=CYAN,width=8)
        d.rounded_rectangle((425,205,575,545),radius=70,fill="#DCE3E8",outline=WHITE,width=7)
        d.polygon([(425,260),(500,100),(575,260)],fill=RED,outline=WHITE)
        d.polygon([(425,460),(335,580),(440,550)],fill=RED)
        d.polygon([(575,460),(665,580),(560,550)],fill=RED)
        d.rectangle((438,335,562,385),fill=RED)
        d.ellipse((450,265,550,305),fill="#152334")
        text(d,(500,665),"MISSILE PICKUP",35,WHITE,anchor="mm")
    else:
        d.ellipse((260,170,740,650),outline=CYAN,width=20)
        d.ellipse((315,225,685,595),outline="#A6F3F4",width=8)
        d.polygon([(500,260),(650,500),(500,600),(350,500)],fill="#2B8CA9",outline=WHITE)
        d.ellipse((435,365,565,495),fill="#D5FBFF",outline=CYAN,width=9)
        for x,y in [(260,300),(740,350),(300,580),(700,570)]:
            d.ellipse((x-14,y-14,x+14,y+14),fill=WHITE)
        text(d,(500,690),"ARC SHIELD",35,WHITE,anchor="mm")
    im.save(out)

def make_style_sheet(out):
    w,h=1600,1000
    im=gradient(w,h,(8,16,27),(22,34,48))
    d=ImageDraw.Draw(im)
    text(d,(70,48),"FORMULA ZERO // VISUAL STYLE SHEET",52,WHITE)
    text(d,(72,118),"SELECTED DIRECTION: APEX MOTORSPORT",28,RED)
    cards=[
        ("01  APEX MOTORSPORT","SELECTED",["#F0443E","#0B121C","#F3F5F7","#B7C2CE"],"Motorsport silhouettes, contrast, dramatic light."),
        ("02  VELOCITY WORKS","ALTERNATE",["#238BD2","#FF9D3B","#202B38","#F6F4EF"],"Electric blue/orange, playful motion graphics."),
        ("03  ZERO POINT","ALTERNATE",["#11151C","#F3D33D","#7E8A95","#F3F5F7"],"Industrial black/yellow, experimental hazard language.")
    ]
    for i,(title,status,colors,desc) in enumerate(cards):
        x=70+i*500
        panel(d,(x,190,x+450,560),fill="#121E2B",outline=RED if i==0 else "#3B4B5D",radius=22,width=5 if i==0 else 2)
        text(d,(x+24,215),title,28,WHITE)
        text(d,(x+24,262),status,18,RED if i==0 else MUTED)
        for j,c in enumerate(colors):
            d.rounded_rectangle((x+24+j*98,315,x+105+j*98,385),radius=12,fill=c,outline="#D4DCE4",width=2)
        desc_lines = [
            ("Motorsport silhouettes,", "contrast, dramatic light."),
            ("Electric blue/orange,", "playful motion graphics."),
            ("Industrial black/yellow,", "experimental hazard language.")
        ][i]
        text(d,(x+24,414),desc_lines[0],16,SILVER)
        text(d,(x+24,445),desc_lines[1],16,SILVER)
    text(d,(75,635),"CORE PALETTE",25,WHITE)
    palette=[("RACING RED",RED),("MATTE BLACK",NAVY),("PIT WHITE",WHITE),("SILVER",SILVER),("SIGNAL CYAN",CYAN),("WARNING AMBER",AMBER)]
    for i,(name,c) in enumerate(palette):
        x=75+i*245
        d.rounded_rectangle((x,685,x+205,770),radius=14,fill=c,outline="#607080",width=2)
        text(d,(x,790),name,18,SILVER)
    text(d,(75,865),"DISPLAY: DEJAVU SANS CONDENSED BOLD  //  BODY: CLEAN SANS-SERIF  //  UI: HIGH-CONTRAST DARK PANELS",18,WHITE)
    text(d,(75,920),"Keep the same red player car, blue rival, racing stripe language, HUD positions, and warning icons across every artifact.",18,CYAN)
    im.save(out)

def create_screen(kind,out):
    im=draw_background("night",1600,900,phase=0.1)
    d=ImageDraw.Draw(im)
    if kind=="menu":
        panel(d,(65,65,780,820),fill="#07111D",outline="#40546A",radius=26,width=3)
        text(d,(115,110),"V.L. ILLUSTRATIONS",24,SILVER)
        text(d,(105,190),"FORMULA",80,WHITE)
        text(d,(105,270),"ZERO",136,RED)
        text(d,(112,420),"SPEED IS ONLY HALF THE BATTLE.",25,SILVER)
        d.rounded_rectangle((110,520,620,605),radius=18,fill=RED)
        text(d,(365,562),"START RACE",32,WHITE,anchor="mm")
        panel(d,(110,635,620,710),fill="#1A2A3C",outline="#667A8E",radius=14)
        text(d,(365,672),"GARAGE     OPTIONS",22,WHITE,anchor="mm")
        text(d,(110,770),"ENTER / A  SELECT     ESC / B  BACK",18,SILVER)
        panel(d,(900,145,1490,355),fill="#07111D",outline="#40546A",radius=20,width=3)
        text(d,(940,175),"RACE RECORD",26,CYAN)
        text(d,(940,238),"BEST LAP  1:34.22",24,WHITE)
        text(d,(940,286),"LAST FINISH  P2 / 8",20,SILVER)
        text(d,(940,325),"READY FOR ANOTHER RUN",18,CYAN)
        draw_car(d,1190,665,1.2,RED,"04")
    else:
        draw_car(d,790,690,1.55,RED,"04")
        draw_car(d,1030,570,1.0,BLUE,"18")
        panel(d,(40,35,1560,150),fill="#08121E",outline="#405469",radius=18)
        text(d,(80,65),"LAP 2 / 3",28,WHITE)
        text(d,(490,65),"POSITION 2 / 8",30,AMBER)
        text(d,(1110,65),"SPEED 184 KM/H",28,WHITE)
        panel(d,(45,710,500,845),fill="#08121E",outline="#405469",radius=18)
        text(d,(80,745),"WASD / LEFT STICK  DRIVE",20,WHITE)
        text(d,(80,785),"SPACE / A  USE GADGET",20,CYAN)
        panel(d,(1240,710,1550,845),fill="#08121E",outline="#405469",radius=18)
        if kind=="normal":
            text(d,(1270,744),"MISSILE  x1",25,CYAN)
            text(d,(1270,790),"PICKUP READY",19,WHITE)
        else:
            d.ellipse((1250,170,1510,430),outline=RED,width=10)
            text(d,(1380,245),"INCOMING",29,RED,anchor="mm")
            text(d,(1380,300),"MISSILE!",34,WHITE,anchor="mm")
            text(d,(1270,744),"ARC SHIELD",25,CYAN)
            text(d,(1270,790),"SHIFT / B  DODGE",19,WHITE)
            d.line((750,540,850,470),fill=AMBER,width=10)
            d.polygon([(850,470),(820,475),(840,500)],fill=AMBER)
    d.rectangle((0,860,1600,900),fill="#050A10")
    text(d,(800,880),"GAME IDEA — NOT ACTUAL GAMEPLAY",20,WHITE,anchor="mm")
    im.save(out)

def thumb(title, subtitle, out, variant):
    im=draw_background("coastal" if variant else "night",1280,720,phase=.4)
    d=ImageDraw.Draw(im)
    draw_car(d,790,520,1.35,RED,"04")
    draw_car(d,1000,445,.9,BLUE,"18")
    d.rounded_rectangle((30,35,690,300),radius=22,fill="#07111D",outline="#536679",width=3)
    text(d,(70,65),"FORMULA ZERO",35,RED)
    title_size = 44 if len(title) > 18 else 56
    text(d,(70,120),title,title_size,WHITE)
    text(d,(72,205),subtitle,25,CYAN)
    d.rectangle((0,668,1280,720),fill="#060C14")
    text(d,(35,685),"AI GAMEPLAY CONCEPT — NOT A PLAYABLE GAME",18,WHITE)
    text(d,(1230,685),"40 SEC",18,SILVER,anchor="ra")
    im.save(out)

def build_video(video_path):
    width,height,fps=960,540,24
    frames=OUT/"video"/"frames"
    frames.mkdir(parents=True,exist_ok=True)
    total=5*8*fps
    for idx in range(total):
        shot=idx//(8*fps)
        p=(idx%(8*fps))/(8*fps-1)
        t=idx/fps
        im=draw_background("night" if shot!=4 else "coastal",width,height,phase=t*.6)
        d=ImageDraw.Draw(im)
        for i in range(9):
            y=int(height*.48+i*44+(t*100)%44)
            if y<height:
                x=int(width*.5)
                d.line((x,y,x,y+18+i*2),fill="#E7E9E9",width=max(2,int((y-height*.42)*.035)))
        if shot==0:
            px=430+int(p*45); py=390; bx=590; by=345
            title="01  LIGHTS OUT"
            caption="Launch clean. Claim the racing line."
            if p<.28:
                d.ellipse((420,100,540,220),fill=RED,outline=WHITE,width=4)
                text(d,(480,160),"3",60,WHITE,anchor="mm")
            else:
                d.ellipse((420,100,540,220),fill=GREEN,outline=WHITE,width=4)
                text(d,(480,160),"GO",44,NAVY,anchor="mm")
        elif shot==1:
            px=420+int(35*math.sin(p*math.pi*1.3)); py=395; bx=600-int(p*30); by=350
            title="02  HOLD THE LINE"
            caption="Steer through the sweeping corner."
        elif shot==2:
            px=430; py=395; bx=615; by=340
            title="03  TAKE THE PICKUP"
            caption="Fire now for pressure - or save the missile."
            ix=250+int(150*p); iy=305
            d.ellipse((ix-36,iy-36,ix+36,iy+36),outline=CYAN,width=7)
            d.rounded_rectangle((ix-12,iy-32,ix+12,iy+32),radius=10,fill=WHITE,outline=RED,width=4)
            d.polygon([(ix-12,iy-28),(ix,iy-53),(ix+12,iy-28)],fill=RED)
            if p>.62:
                text(d,(ix,iy-75),"PICKUP!",22,CYAN,anchor="mm")
        elif shot==3:
            px=430-int(90*math.sin(p*math.pi)); py=395; bx=630; by=345
            title="04  DODGE THE ATTACK"
            caption="Directional warning. Shift left. Shield up."
            mx=720-int(310*p); my=290+int(95*p)
            d.line((mx+40,my-25,mx-15,my+28),fill=AMBER,width=9)
            d.polygon([(mx-18,my+29),(mx-2,my+2),(mx+10,my+25)],fill=AMBER)
            if p>.42:
                d.arc((px-105,py-155,px+105,py+55),190,350,fill=CYAN,width=14)
                d.ellipse((px-18,py-122,px+18,py-86),fill=CYAN)
            if p>.76:
                d.ellipse((mx-45,my-45,mx+45,my+45),outline=AMBER,width=7)
                text(d,(mx,my-70),"BURST",19,WHITE,anchor="mm")
        else:
            px=410+int(210*p); py=395; bx=600-int(200*p); by=345
            title="05  TAKE P1"
            caption="Overtake. Cross the line. Own the result."
            if p>.66:
                panel(d,(650,175,900,270),fill="#07111E",outline=AMBER,radius=16,width=3)
                text(d,(775,210),"POSITION 1",32,AMBER,anchor="mm")
        draw_car(d,px,py,.76,RED,"04")
        draw_car(d,bx,by,.63,BLUE,"18")
        panel(d,(24,18,936,84),fill="#07111D",outline="#44586C",radius=12,width=2)
        text(d,(48,36),"LAP 2 / 3",20,WHITE)
        text(d,(340,36),"FORMULA ZERO // APEX NIGHT CIRCUIT",18,SILVER)
        text(d,(785,36),"184 KM/H",20,WHITE)
        panel(d,(22,448,938,505),fill="#07111D",outline="#44586C",radius=10,width=2)
        text(d,(44,461),caption,19,WHITE)
        text(d,(920,461),"FIRE: SPACE   DODGE: SHIFT",15,CYAN,anchor="ra")
        d.rectangle((0,514,width,height),fill="#03070C")
        text(d,(width//2,526),"AI GAMEPLAY CONCEPT — NOT A PLAYABLE GAME",16,WHITE,anchor="mm")
        d.rounded_rectangle((24,96,190,132),radius=10,fill=RED)
        text(d,(107,114),title,15,WHITE,anchor="mm")
        im.save(frames/f"frame_{idx:04d}.png",optimize=True)
    seconds=40
    sr=48000
    n=seconds*sr
    x=np.arange(n,dtype=np.float32)/sr
    pulse=(0.55+0.45*np.sin(2*np.pi*1.7*x))**2
    engine=np.sin(2*np.pi*(48+9*np.sin(2*np.pi*.13*x))*x)*.10
    bass=np.sin(2*np.pi*55*x)*.13*pulse + np.sin(2*np.pi*110*x)*.045
    lead=np.sin(2*np.pi*(220+18*np.sin(2*np.pi*.22*x))*x)*.035
    beat=np.zeros(n,dtype=np.float32)
    for sec in np.arange(0,seconds,0.5):
        a=int(sec*sr); length=min(int(.12*sr),n-a)
        if length>0:
            env=np.linspace(1,0,length,dtype=np.float32)
            beat[a:a+length]+=.10*np.sin(2*np.pi*65*np.arange(length)/sr)*env
    mono=np.clip(engine+bass+lead+beat,-.8,.8)
    stereo=np.stack([mono,mono],axis=1)
    wav_path=OUT/"video"/"concept-soundtrack.wav"
    with wave.open(str(wav_path),"wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((stereo*32767).astype("<i2").tobytes())
    cmd=["ffmpeg","-y","-framerate",str(fps),"-i",str(frames/"frame_%04d.png"),"-i",str(wav_path),
         "-c:v","libx264","-preset","veryfast","-crf","24","-pix_fmt","yuv420p",
         "-c:a","aac","-b:a","128k","-shortest","-movflags","+faststart",str(video_path)]
    subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    for f in frames.glob("*.png"): f.unlink()
    frames.rmdir()
    wav_path.unlink()

def pdf_store(out_pdf, ad_path, thumb_path, icon_path):
    p=canvas.Canvas(str(out_pdf),pagesize=(792,612))
    p.setFillColor(HexColor(NAVY)); p.rect(0,0,792,612,fill=1,stroke=0)
    p.setFillColor(HexColor(RED)); p.setFont("Helvetica-Bold",12); p.drawString(34,575,"V.L. ILLUSTRATIONS  /  FICTIONAL GAME STORE LISTING")
    p.setFillColor(HexColor(WHITE)); p.setFont("Helvetica-Bold",34); p.drawString(34,528,"FORMULA ZERO")
    p.setFillColor(HexColor(SILVER)); p.setFont("Helvetica",14); p.drawString(36,504,"Speed is only half the battle.")
    p.setFillColor(HexColor(WHITE)); p.setFont("Helvetica",9.5)
    p.drawString(36,484,"All-ages arcade circuit racing with tactical missiles and defensive gadgets.")
    p.drawString(36,468,"Collect, choose your moment, dodge incoming attacks, and race to the finish.")
    p.drawImage(str(ad_path),34,225,width=455,height=230,preserveAspectRatio=True,anchor="c",mask="auto")
    p.drawImage(str(thumb_path),510,390,width=245,height=138,preserveAspectRatio=True,anchor="c",mask="auto")
    p.setFillColor(HexColor(CYAN)); p.setFont("Helvetica-Bold",12); p.drawString(512,370,"40-SECOND CONCEPT VIDEO")
    p.setFillColor(HexColor(WHITE)); p.setFont("Helvetica-Bold",17); p.drawString(512,330,"WHY PLAY")
    p.setFont("Helvetica",12)
    lines=["Fast circuit racing with arcade handling.",
           "Tactical missiles and defensive gadgets.",
           "Readable warnings; driving skill stays key."]
    y=305
    for line in lines:
        p.setFillColor(HexColor(RED)); p.circle(519,y+3,3,fill=1,stroke=0)
        p.setFillColor(HexColor(WHITE)); p.drawString(530,y,line); y-=24
    p.setFillColor(HexColor(SILVER)); p.setFont("Helvetica-Bold",12); p.drawString(512,210,"PLANNED DEVICE")
    p.setFillColor(HexColor(WHITE)); p.setFont("Helvetica",13); p.drawString(512,190,"PC  /  CONSOLES")
    p.drawImage(str(icon_path),520,45,width=95,height=95,mask="auto")
    p.setFillColor(HexColor(SILVER)); p.setFont("Helvetica",9); p.drawString(34,24,"Concept listing only. Not a released product. Store details and features are proposed, not promises.")
    p.save()

def pdf_press(out_pdf, logo_path, ad_path, driver_path, item_path):
    p=canvas.Canvas(str(out_pdf),pagesize=(612,792))
    p.setFillColor(HexColor(NAVY)); p.rect(0,0,612,792,fill=1,stroke=0)
    p.setFillColor(HexColor(RED)); p.setFont("Helvetica-Bold",10); p.drawString(34,758,"V.L. ILLUSTRATIONS  //  PRESS SHEET")
    p.drawImage(str(logo_path),34,620,width=340,height=120,mask="auto")
    p.setFillColor(HexColor(SILVER)); p.setFont("Helvetica",11); p.drawString(36,598,"Built on imagination. Driven by speed.")
    p.drawImage(str(ad_path),34,390,width=544,height=190,mask="auto")
    p.setFillColor(HexColor(WHITE)); p.setFont("Helvetica-Bold",18); p.drawString(34,358,"THE GAME")
    p.setFont("Helvetica",10.5)
    desc="Formula Zero is an all-ages arcade racer for PC and consoles. Drivers race short circuits, collect limited-use gadgets, and decide when to attack, dodge, or save an item. The racing remains the main event: readable warnings and defensive counterplay keep the result skill-focused."
    words=desc.split(); lines=[]; line=""
    for word in words:
        test=(line+" "+word).strip()
        if p.stringWidth(test,"Helvetica",10.5)>540:
            lines.append(line); line=word
        else: line=test
    if line: lines.append(line)
    y=338
    for line in lines:
        p.drawString(36,y,line); y-=15
    p.setFillColor(HexColor(CYAN)); p.setFont("Helvetica-Bold",12); p.drawString(34,260,"PLANNED FIRST-RELEASE FEATURES")
    bullets=["Responsive arcade driving and clear race flow",
             "A small balanced missile / gadget set with cooldowns",
             "AI rivals, laps, finish order, results, and restart",
             "Readable pickup, warning, hit, lap, and position feedback"]
    p.setFillColor(HexColor(WHITE)); p.setFont("Helvetica",10.5)
    y=240
    for item in bullets:
        p.setFillColor(HexColor(RED)); p.circle(39,y+3,2.5,fill=1,stroke=0)
        p.setFillColor(HexColor(WHITE)); p.drawString(49,y,item); y-=17
    p.drawImage(str(driver_path),34,65,width=155,height=116,mask="auto")
    p.drawImage(str(item_path),207,65,width=155,height=116,mask="auto")
    p.setFillColor(HexColor(SILVER)); p.setFont("Helvetica-Bold",9); p.drawString(385,160,"CONTACT")
    p.setFillColor(HexColor(WHITE)); p.setFont("Helvetica",10); p.drawString(385,142,"press@vl-illustrations.example")
    p.setFillColor(HexColor(SILVER)); p.setFont("Helvetica",8); p.drawString(385,120,"Fictional placeholder only")
    p.drawString(34,30,"Concept art and proposed design. No playable game or release date is being claimed.")
    p.save()

def make_store_html(path):
    html="""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Formula Zero — Concept Store Page</title>
<style>body{margin:0;background:#0b121c;color:#f3f5f7;font:16px/1.5 Arial,sans-serif}main{max-width:1100px;margin:auto;padding:32px}h1{font-size:58px;line-height:1;margin:8px 0;color:#f0443e}h2{margin:0 0 12px}.muted{color:#b7c2ce}.hero{width:100%;border-radius:16px}.cols{display:grid;grid-template-columns:2fr 1fr;gap:24px;margin:24px 0}.card{background:#121d2b;border:1px solid #314154;border-radius:14px;padding:20px}.thumb{width:100%;border-radius:10px}.tag{color:#54d9e8;font-weight:bold}video{width:100%;border-radius:12px;background:#000}footer{color:#8392a3;font-size:13px;margin-top:28px}@media(max-width:700px){.cols{grid-template-columns:1fr}}</style></head><body><main>
<p class="tag">V.L. ILLUSTRATIONS · CONCEPT STORE LISTING</p><h1>FORMULA ZERO</h1><p class="muted">Speed is only half the battle.</p><p>Formula Zero is an all-ages arcade racer. Race short circuits, collect limited-use gadgets, then choose when to attack, dodge, or save an item. Driving skill stays at the center.</p>
<img class="hero" src="../art/03-wide-ad.png" alt="Formula Zero wide racing concept art">
<div class="cols"><section class="card"><h2>40-second concept video</h2><video controls poster="../video/thumbnail-01.png"><source src="../video/gameplay-concept.mp4" type="video/mp4">Your browser does not support MP4 playback.</video><p class="tag">AI GAMEPLAY CONCEPT — NOT A PLAYABLE GAME</p></section>
<aside class="card"><h2>Why play?</h2><p>Fast circuit racing with responsive arcade handling.</p><p>Tactical missiles and defensive gadgets create exciting choices.</p><p>Clear attack warnings keep driving skill at the center.</p><hr><p><b>Planned device:</b><br>PC and consoles</p><p><b>Genre:</b><br>Arcade racing / vehicle combat</p></aside></div>
<h2>Key concept art</h2><div class="cols"><img class="thumb" src="../screens/02-normal-play.png" alt="Normal play mockup"><img class="thumb" src="../screens/03-tense-moment.png" alt="Tense moment mockup"></div>
<footer>Concept listing only. No playable game, release date, price, or final product features are being claimed.</footer></main></body></html>"""
    path.write_text(html,encoding="utf-8")

def write_docs():
    (OUT/"style-sheet.md").write_text("""# Formula Zero — STUDIO 02 style sheet

## Three style directions considered
1. **Apex Motorsport (selected):** racing red #F0443E, matte navy/black #0B121C, pit white #F3F5F7, silver #B7C2CE, signal cyan #54D9E8, warning amber #FFC45B. Realistic-looking Formula car silhouettes with cinematic light, hard edges, and broadcast-style HUD.
2. **Velocity Works (alternate):** electric blue, orange, charcoal, playful motion graphics.
3. **Zero Point (alternate):** industrial black, yellow, silver, experimental hazard language.

## Selected visual rules
- Display text: bold condensed sans-serif. Body/UI: clean sans-serif with strong contrast.
- Player identity remains the red #04 car; rival identity remains the blue #18 car.
- Dark panels hold white text. Red marks player/action; cyan marks pickups or defensive systems; amber marks danger. Never communicate a warning through color alone.
- Racing stripes, low rear camera, track perspective, and a compact top HUD repeat across art, mock screens, thumbnails, and video.
- Combat effects are stylized and non-graphic: warning chevrons, bright shield arcs, sparks, smoke puffs, and light bursts.
- Avoid third-party logos, licensed team marks, real sponsors, or copied vehicle liveries.

## Why continuity matters
A consistent art system helps a player recognize the same game across the menu, gameplay mockups, promotional art, and trailer. The red player car, blue rival, matching HUD, and repeated signal colors make actions and feedback easier to understand.
""",encoding="utf-8")
    (OUT/"video"/"storyboard-and-prompts.md").write_text("""# Formula Zero — 40-second concept-video shot plan

**Total duration:** 40 seconds · **Format:** 16:9 MP4 · **Shots:** 5 × 8 seconds  
**Continuity lock for every shot:** same red #04 player car, same blue #18 rival, Apex Night Circuit, realistic-looking open-wheel silhouettes, navy/red/white/cyan/amber palette, third-person chase camera, same compact top HUD. Keep effects non-graphic.

> The delivered MP4 is an animated concept-art sequence rendered from original artwork because no text-to-video generator is connected in this workspace. It is not captured gameplay and it is not a playable build.

## Shot 1 — Lights out (0:00–0:08)
**Action:** Start lights change from red to green; the red player car launches from the grid.  
**Choice:** Clean launch for a stable line, or aggressive launch for early position.  
**Feedback:** Start light, GO cue, rising engine note, position HUD.  
**Result:** Red car claims space behind the blue rival.  
**Video prompt:** “Cinematic third-person motorsport concept scene, red Formula-style #04 car launching from a night-race grid beside a blue #18 rival, red start lights switch to green, camera pushes forward low behind the red car, stadium lights and wet asphalt reflections, realistic arcade-racing art direction, no real-world logos, no injury, 16:9.”

## Shot 2 — Hold the line (0:08–0:16)
**Action:** Red player car steers through a sweeping corner while the blue rival stays just ahead.  
**Choice:** Take the inside line or stay wide to preserve speed.  
**Feedback:** Steering movement, tire trail, speed and lap HUD.  
**Result:** Player exits the bend close enough to challenge.  
**Video prompt:** “Continue the exact same red #04 player car and blue #18 rival on the same night circuit; low chase camera follows the red car through a sweeping bend, subtle suspension movement and road streaks, blue rival remains ahead, consistent dark broadcast HUD and red/white/cyan palette, no camera jump.”

## Shot 3 — Take the pickup (0:16–0:24)
**Action:** A glowing missile pickup appears at the track edge and the player collects it.  
**Choice:** Fire immediately to pressure the rival or save the missile for a better straight.  
**Feedback:** Pickup glow, item icon fills, MISSILE READY message.  
**Result:** One missile is available; timing is now the player's decision.  
**Video prompt:** “Same race continuity and cars. A stylized floating missile pickup rotates beside the racing line; red #04 passes through it, a cyan flash confirms collection, HUD item slot illuminates with MISSILE READY, blue #18 remains in range. Keep the camera, proportions, and screen layout consistent.”

## Shot 4 — Dodge the attack (0:24–0:32)
**Action:** Directional incoming-missile warning flashes; player shifts left and activates the arc shield.  
**Choice:** Dodge left to preserve momentum or brake and risk losing position.  
**Feedback:** Directional warning, beep, cyan shield arc, harmless burst behind the car.  
**Result:** Attack misses; red car keeps speed and prepares an overtake.  
**Video prompt:** “Same red #04 player car and blue #18 rival. Amber directional incoming-missile warning appears before a stylized projectile crosses the previous racing line; red car darts left, cyan arc shield flashes, bright non-graphic burst blooms behind the cars, brief controlled camera shake, no damage or injury.”

## Shot 5 — Take P1 (0:32–0:40)
**Action:** Red car accelerates past blue rival and crosses the finish marker.  
**Choice:** Commit to the overtake or protect the inside line.  
**Feedback:** Position HUD changes to POSITION 1, finish lights flare, result panel appears.  
**Result:** A clear first-place concept result.  
**Video prompt:** “Continue from the shield dodge without changing cars, track, lighting, or HUD. Red #04 accelerates alongside and overtakes blue #18, crosses the checkered finish marker, broadcast HUD confirms POSITION 1, camera settles behind the red car, celebratory stadium lights, polished arcade-racing concept footage, no real logos.”

## Editing and delivery notes
- Use the five shots in the order above. Keep the disclosure visible throughout: **AI GAMEPLAY CONCEPT — NOT A PLAYABLE GAME**.
- Audio: original synthesized electronic/engine-style bed; no licensed music.
- Do not remove the disclaimer, add fake release claims, or present this concept animation as playable footage.
""",encoding="utf-8")
    (OUT/"playtest-feedback.md").write_text("""# STUDIO 02 — classmate feedback record

**Status: Awaiting a real classmate review.** No classmate feedback is claimed in this file.

Show the three mock screens and 40-second concept video to one classmate. Ask:
1. What does the player do during a race?
2. What choice does the player make when a gadget is ready or an attack is incoming?
3. What makes you want to try this game?

Record the classmate's words or a faithful short summary:
- Classmate identifier (first name or initials only):
- Date:
- What they understood:
- What confused them:
- What made them interested:

## Improvement already built into this draft (pre-playtest self-review)
The incoming attack now uses both an amber directional marker and the words INCOMING MISSILE, while the defensive response has a separate cyan ARC SHIELD label. This avoids relying on color alone and makes the action/feedback easier to read. The mock screens and trailer also keep the same red player car, blue rival, and HUD layout.

## After the classmate review
Write the one specific change made because of their feedback here, then update the relevant screen/art/video file. Do not fill this section until a classmate has actually reviewed the work.
""",encoding="utf-8")
    (OUT/"README.md").write_text("""# STUDIO 02 — Formula Zero art and video

This folder extends the STUDIO 01 plan for Formula Zero by V.L. Illustrations. It is concept presentation material, not a playable game.

## Main deliverables
- style-sheet.png and style-sheet.md — three directions considered; Apex Motorsport selected.
- art/ — nine separate original pieces: logo, icon, wide ad, two drivers, two gadgets, and two backgrounds.
- screens/ — menu, normal play, and tense-moment mockups. Each says Game idea — not actual gameplay.
- video/gameplay-concept.mp4 — 40-second moving concept animation, with AI GAMEPLAY CONCEPT — NOT A PLAYABLE GAME visible throughout.
- video/storyboard-and-prompts.md — five-shot timing, player action/choice/feedback/result, and individual video prompts.
- video/thumbnail-01.png and video/thumbnail-02.png — two concept-video thumbnails.
- sales/store-page.html and sales/store-page.pdf — fictional store listing with video, images, short pitch, three reasons to play, and PC/console device.
- sales/press-sheet.pdf — one-page press sheet with game/studio, description, key images, features, and a fake contact placeholder.
- playtest-feedback.md — prepared for one real classmate review. This review is not yet claimed as completed.

## Visual direction
Apex Motorsport: cinematic open-wheel racing silhouettes, racing red, matte navy/black, pit white, silver, cyan pickup/defense cues, and amber threat cues. The same red #04 player car, blue #18 rival, typography, camera, and HUD repeat across assets.

## Honest production note
No AI text-to-video generator was connected in this workspace. The MP4 is a rendered animation of original concept artwork and moving game-like scenes, not footage from a playable build. It uses an original synthesized sound bed. All gameplay and features remain proposed.

## First-release scope preserved
Responsive arcade driving; small balanced missile/gadget set; race structure and AI rivals; readable track/combat feedback; complete race/results/restart flow. More cars, career progression, and extra tracks remain later ideas; open-world driving and a branching story campaign remain cut from first release.
""",encoding="utf-8")

def main():
    art=OUT/"art"; screens=OUT/"screens"; sales=OUT/"sales"; video=OUT/"video"
    art_logo(art/"01-game-logo.png")
    art_icon(art/"02-square-icon.png")
    art_ad(art/"03-wide-ad.png")
    draw_driver("ARI VEGA",RED,"04","PLAYER // PRECISION DRIVER",art/"04-character-ari-vega.png")
    draw_driver("KADE MERCER",BLUE,"18","RIVAL // LATE-BRAKING ACE",art/"05-character-kade-mercer.png")
    object_art("missile",art/"06-object-missile-pickup.png")
    object_art("shield",art/"07-object-arc-shield.png")
    draw_track_art(art/"08-background-apex-night-circuit.png","night")
    draw_track_art(art/"09-background-pit-garage.png","garage")
    make_style_sheet(OUT/"style-sheet.png")
    create_screen("menu",screens/"01-menu.png")
    create_screen("normal",screens/"02-normal-play.png")
    create_screen("tense",screens/"03-tense-moment.png")
    thumb("MISSILE MAYHEM","THE RACE IS JUST THE START",video/"thumbnail-01.png",False)
    thumb("DODGE. STRIKE. TAKE P1.","ONE MOVE CHANGES THE ORDER",video/"thumbnail-02.png",True)
    final_video = video/"gameplay-concept.mp4"
    if final_video.exists():
        print("Preserving existing video file:", final_video)
    else:
        print("No submitted video found; generating concept-animation fallback.")
        build_video(final_video)
    pdf_store(sales/"store-page.pdf",art/"03-wide-ad.png",video/"thumbnail-01.png",art/"02-square-icon.png")
    pdf_press(sales/"press-sheet.pdf",art/"01-game-logo.png",art/"03-wide-ad.png",art/"04-character-ari-vega.png",art/"06-object-missile-pickup.png")
    make_store_html(sales/"store-page.html")
    write_docs()
    print("STUDIO 02 assets generated:",OUT)
    print("Art pieces:",len(list(art.glob("*.png"))))
    print("Screens:",len(list(screens.glob("*.png"))))
    print("MP4 bytes:",(video/"gameplay-concept.mp4").stat().st_size)
if __name__=="__main__":
    main()
