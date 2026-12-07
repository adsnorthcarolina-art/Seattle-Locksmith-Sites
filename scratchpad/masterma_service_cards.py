import sys
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]
INK=(27,42,18); G=(109,179,63); W=(255,255,255); D=(18,32,11)
S=1000
def base(title):
    im=Image.new('RGB',(S,S),INK); d=ImageDraw.Draw(im)
    for y in range(S):
        t=y/S; d.line([(0,y),(S,y)],fill=tuple(int(INK[i]*(1-t)+D[i]*t) for i in range(3)))
    for x in range(-S,S,90): d.line([(x,S),(x+S,0)],fill=(32,50,22),width=18)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',62)
    y=70
    for line in title.split('\n'): d.text((70,y),line,font=f,fill=W); y+=78
    d.rectangle((70,y+14,230,y+26),fill=G)
    return im,d
def rr(d,box,r,**k): d.rounded_rectangle(box,radius=r,**k)
def smart():
    im,d=base('Smart Lock\nInstallation')
    rr(d,(360,300,640,860),50,outline=G,width=20)
    for r in range(4):
        for c in range(3):
            x=430+c*70; y=380+r*70; d.ellipse((x-18,y-18,x+18,y+18),fill=W)
    rr(d,(440,690,760,750),30,fill=G); d.ellipse((450,660,570,780),outline=G,width=20,fill=INK)
    for i,r in enumerate((60,100,140)): d.arc((720-r,330-r,720+r,330+r),300,30,fill=W,width=14)
    return im
def access():
    im,d=base('Commercial Locksmith\n& Access Control')
    rr(d,(330,330,600,840),40,outline=G,width=20)
    d.ellipse((415,400,515,500),outline=W,width=16); 
    for r in range(3):
        for c in range(3): 
            x=400+c*65; y=570+r*65; rr(d,(x-20,y-20,x+20,y+20),8,fill=W)
    rr(d,(640,560,880,720),24,outline=W,width=16); d.rectangle((640,600,880,636),fill=W)
    for r in (50,90): d.arc((640-r,480-r,640+r,480+r),290,20,fill=G,width=14)
    return im
def safe():
    im,d=base('Safe Opening\n& Safe Lockout')
    rr(d,(250,320,750,820),40,outline=G,width=24); rr(d,(310,380,690,760),20,outline=G,width=12)
    d.ellipse((400,470,560,630),outline=W,width=18)
    import math
    for a in range(0,360,45):
        x=480+95*math.cos(math.radians(a)); y=550+95*math.sin(math.radians(a)); d.ellipse((x-9,y-9,x+9,y+9),fill=W)
    d.line((480,550,480,490),fill=W,width=14)
    rr(d,(610,500,640,640),12,fill=W)
    d.rectangle((300,820,360,860),fill=G); d.rectangle((640,820,700,860),fill=G)
    return im
def panic():
    im,d=base('Panic Bar & Exit\nDevice Installation')
    rr(d,(330,400,670,880),16,outline=G,width=22)
    rr(d,(360,620,640,680),28,fill=W); rr(d,(360,605,410,695),12,fill=G)
    rr(d,(400,290,600,370),14,fill=G)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',52); d.text((428,298),'EXIT',font=f,fill=INK)
    return im
def deadbolt():
    im,d=base('Deadbolt & Lock\nInstallation')
    d.rectangle((300,300,340,880),fill=G)
    d.ellipse((400,360,640,600),outline=G,width=24); d.ellipse((490,440,550,500),fill=W); d.polygon([(505,490),(535,490),(545,560),(495,560)],fill=W)
    rr(d,(220,455,330,505),8,fill=W)
    d.ellipse((440,680,600,840),outline=G,width=22); rr(d,(520,740,760,780),18,fill=G)
    return im
def store():
    im,d=base('Commercial\nLockout Service')
    d.rectangle((230,430,770,860),outline=G,width=22)
    d.polygon([(200,430),(800,430),(760,340),(240,340)],fill=G)
    d.rectangle((420,540,580,860),outline=W,width=16); d.ellipse((545,690,565,710),fill=W)
    d.rectangle((270,540,380,720),outline=G,width=12); d.rectangle((620,540,730,720),outline=G,width=12)
    rr(d,(455,610,545,680),10,fill=W); d.arc((470,565,530,640),180,360,fill=W,width=12)
    return im
for n,fn in (('smart',smart),('access',access),('safe',safe),('panic',panic),('deadbolt',deadbolt),('store',store)):
    fn().save(f'{out}/i_{n}.jpg',quality=92)
