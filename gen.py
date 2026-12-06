from PIL import Image, ImageDraw, ImageFont
import math, os
W=H=1024
img=Image.new('RGB',(W,H),(244,236,216)); d=ImageDraw.Draw(img)
def F(sz,b=False,serif=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf' if serif else ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
    return ImageFont.truetype(p,sz)
def wrap(t,f,mw):
    words=t.split(); lines=[]; cur=''
    for w in words:
        s=(cur+' '+w).strip()
        if d.textlength(s,font=f)<=mw: cur=s
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,f,fill,mw,lh=None,maxl=9):
    lh=lh or int(f.size*1.12)
    for i,ln in enumerate(wrap(t,f,mw)[:maxl]): d.text((x,y+i*lh),ln,font=f,fill=fill)
    return y+min(len(wrap(t,f,mw)),maxl)*lh
def pill(x,y,t,c):
    f=F(10,True); w=d.textlength(t,font=f)+14
    d.rounded_rectangle([x,y,x+w,y+18],9,fill=c); d.text((x+7,y+3),t,font=f,fill=(255,255,255)); return x+w
COL={'CONFIRMED':(18,110,70),'REPORTED':(185,105,10),'CLAIM':(170,35,45),'SCHEDULED':(70,70,160)}
# masthead dark teal, date right
d.rectangle([0,0,1024,96],fill=(13,42,46))
d.text((22,12),'THE WORLD',font=F(42,True,True),fill=(255,244,200))
d.text((24,60),'IN ONE PAGE  •  24 STORIES  •  13 PICTURED',font=F(13,True),fill=(170,220,210))
d.text((1024-22-d.textlength('Saturday 5 December 2026',font=F(30,True,True)),18),'Saturday 5 December 2026',font=F(30,True,True),fill=(255,255,255))
d.text((1024-22-d.textlength('Labels: CONFIRMED / REPORTED / CLAIM / SCHEDULED',font=F(12,True)),60),'Labels: CONFIRMED / REPORTED / CLAIM / SCHEDULED',font=F(12,True),fill=(255,205,120))
# ticker
d.rectangle([0,96,1024,122],fill=(178,28,36))
d.text((18,101),'LIVE  Gambia votes  •  Kyiv barrage  •  Fort Hood execution set  •  Hormuz jet down  •  Bitcoin below $50k',font=F(15,True),fill=(255,255,255))
def scene(ox,oy,ow,oh,kind,seed):
    global d
    tmp=Image.new('RGB',(320,120),(255,255,255)); real=d; d=ImageDraw.Draw(tmp)
    x,y,w,h=0,0,320,120
    cols=[(135,190,220),(250,205,130),(180,215,170),(245,180,160),(190,200,240),(240,225,170)]
    d.rectangle([x,y,x+w,y+h],fill=cols[seed%len(cols)])
    d.ellipse([x+w-52,y+8,x+w-18,y+42],fill=(255,220,90))
    # ground / skyline
    for i in range(6):
        bx=x+8+i*(w-16)//6; bh=18+((seed*13+i*17)%34)
        d.rectangle([bx,y+h-bh,bx+(w//8),y+h],fill=(70,85,95))
    cx,cy=x+w//2,y+h//2
    if kind=='ballot':
        d.rectangle([cx-42,cy-8,cx+42,cy+42],fill=(250,250,245),outline=(30,30,30),width=3)
        d.rectangle([cx-30,cy-16,cx+30,cy-8],fill=(30,30,30)); d.ellipse([cx-12,cy-48,cx+12,cy-24],fill=(210,40,50))
        d.text((cx-24,cy+12),'VOTE',font=F(16,True),fill=(20,60,90))
    elif kind=='drone':
        for dx,dy in [(-55,-25),(0,-38),(55,-20),(-25,5),(35,8)]:
            d.ellipse([cx+dx-16,cy+dy-7,cx+dx+16,cy+dy+7],fill=(35,40,50))
            d.line([cx+dx-24,cy+dy-14,cx+dx+24,cy+dy-14],fill=(35,40,50),width=3)
        d.polygon([(cx-8,cy+45),(cx+10,cy+18),(cx+28,cy+45)],fill=(230,90,30))
    elif kind=='clock':
        d.ellipse([cx-42,cy-42,cx+42,cy+42],fill=(255,252,240),outline=(40,40,60),width=5)
        d.line([cx,cy,cx,cy-30],fill=(40,40,60),width=5); d.line([cx,cy,cx+22,cy+8],fill=(190,30,40),width=5)
    elif kind=='jet':
        d.polygon([(cx-70,cy+18),(cx+20,cy-22),(cx+72,cy-6),(cx+18,cy+8),(cx+30,cy+34),(cx-5,cy+18)],fill=(55,70,90))
        d.ellipse([cx+8,cy-18,cx+34,cy-6],fill=(170,220,250))
    elif kind=='fire':
        for i,dx in enumerate([-36,0,36]):
            d.polygon([(cx+dx-24,cy+42),(cx+dx,cy-42-i*6),(cx+dx+24,cy+42)],fill=(230,80,25) if i%2 else (250,160,35))
    elif kind=='coin':
        d.ellipse([cx-40,cy-40,cx+40,cy+40],fill=(245,180,35),outline=(160,105,10),width=5)
        d.text((cx-11,cy-24),'B',font=F(44,True),fill=(120,75,5))
        d.line([cx-58,cy-30,cx+58,cy+34],fill=(190,30,40),width=6)
    elif kind=='mine':
        d.polygon([(cx-75,cy+42),(cx-20,cy-38),(cx+25,cy+42)],fill=(120,95,70))
        d.polygon([(cx-10,cy+42),(cx+38,cy-28),(cx+78,cy+42)],fill=(95,80,65))
        d.rectangle([cx-14,cy+8,cx+14,cy+42],fill=(35,30,25))
    elif kind=='bolt':
        d.polygon([(cx+8,cy-48),(cx-28,cy+8),(cx-2,cy+8),(cx-12,cy+48),(cx+34,cy-10),(cx+6,cy-10)],fill=(250,200,30),outline=(160,110,0))
    elif kind=='ship':
        d.polygon([(cx-68,cy+22),(cx+68,cy+22),(cx+42,cy+44),(cx-42,cy+44)],fill=(45,65,85))
        d.rectangle([cx-28,cy-28,cx+28,cy+22],fill=(235,235,230)); d.rectangle([cx+34,cy-12,cx+48,cy+22],fill=(190,60,50))
    elif kind=='talk':
        d.rounded_rectangle([cx-62,cy-36,cx+62,cy+22],14,fill=(255,255,250),outline=(60,60,80),width=3)
        d.polygon([(cx-20,cy+22),(cx-6,cy+44),(cx+14,cy+22)],fill=(255,255,250))
        for i in range(3): d.line([cx-44,cy-18+i*16,cx+44,cy-18+i*16],fill=(90,110,140),width=5)
    elif kind=='missile':
        d.line([cx-65,cy+38,cx+45,cy-30],fill=(200,50,40),width=8)
        d.polygon([(cx+45,cy-30),(cx+72,cy-44),(cx+58,cy-14)],fill=(60,60,70))
        d.ellipse([cx-78,cy+24,cx-48,cy+52],fill=(250,170,60))
    elif kind=='blast':
        for a in range(0,360,30):
            r=52; d.line([cx,cy,cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))],fill=(225,90,25),width=7)
        d.ellipse([cx-24,cy-24,cx+24,cy+24],fill=(255,210,70))
    else:
        d.ellipse([cx-38,cy-38,cx+38,cy+38],fill=(255,255,255),outline=(60,80,100),width=4)
        d.text((cx-8,cy-16),'?',font=F(38,True),fill=(60,80,100))
    d=real; img.paste(tmp.resize((ow,oh)),(ox,oy))
heroes=[
(1,'AFRICA • VOTE','Gambia votes: Barrow seeks a 3rd term','1.15M voters, 7 candidates, marbles decide. WHY: a rare test of incumbency at the ballot box.','CONFIRMED','ballot','Wire + top-20 consensus'),
(2,'EUROPE • WAR','Russian barrage hits Kyiv and Kaniv','123 drones, 25 cruise missiles, 4 killed. WHY: winter grid pressure.','CONFIRMED','drone','Wire + top-20 consensus'),
(3,'AMERICAS • JUSTICE','Fort Hood: Hasan firing squad set 1pm CST','First since 1961; 2009 killed 13. WHY: historic scheduled execution.','SCHEDULED','clock','Wire + top-20 consensus'),
]
# heroes unequal widths, order as listed
xs=[14,404,714]; ws=[380,300,296]
for idx,(n,kick,title,body,lab,kind,src) in enumerate(heroes):
    x=xs[idx]; w=ws[idx]; y=130
    d.rounded_rectangle([x,y,x+w,y+252],10,fill=(255,252,242),outline=(90,80,60),width=2)
    scene(x+8,y+8,w-16,104,kind,n)
    d.ellipse([x+14,y+14,x+46,y+46],fill=(178,28,36)); d.text((x+22 if n<10 else x+18,y+20),str(n),font=F(18,True),fill=(255,255,255))
    d.text((x+12,y+118),kick,font=F(11,True),fill=(150,70,20))
    yy=text(x+12,y+134,title,F(20,True,True),(20,25,30),w-24,23,3)
    yy=text(x+12,yy+2,body,F(13),(55,55,55),w-24,16,4)
    pill(x+12,y+222,lab,COL[lab]); d.text((x+118,y+225),src,font=F(10),fill=(110,110,110))
# KPI strip
d.rectangle([14,390,1010,438],fill=(35,55,70))
kpis=[('1.15M','Gambia voters'),('123','drones'),('25','cruise missiles'),('4','killed Kyiv/Kaniv'),('26','Fujian tunnel'),('5 + ~30','Reko Diq'),('1961','last execution')]
for i,(v,l) in enumerate(kpis):
    x=28+i*141; d.text((x,394),v,font=F(24,True),fill=(255,215,110)); d.text((x,422),l,font=F(11,True),fill=(220,235,240))
cards=[
(4,'MIDDLE EAST','Houthi missile downed over Riyadh, 3rd night','REPORTED','missile'),
(5,'MIDDLE EAST','Farasan pier hit, limited damage','REPORTED','ship'),
(6,'GULF • AIR','US F-16 down off Oman; pilot rescued by drone boat','CLAIM','jet'),
(7,'ASIA • DISASTER','Fujian tunnel truck fire kills 26','CONFIRMED','fire'),
(8,'ASIA • ATTACK','Reko Diq mine attack: 5 killed, ~24-30 hostages incl. foreigners','REPORTED','mine'),
(9,'MARKETS','Bitcoin below $50k, ~$41-45k intraday range','REPORTED','coin'),
(10,'EUROPE • ENERGY','Ukraine all-day power cuts after grid strikes','CONFIRMED','bolt'),
(11,'DIPLOMACY','Doha Forum opens amid Iran/US stalemate','REPORTED','talk'),
(12,'GULF • SHIPPING','Tankers hit / on fire off Fujairah near Hormuz','REPORTED','ship'),
(13,'EUROPE • BLAST','Sarov explosion: 5 dead, radiation normal','REPORTED','blast'),
]
# map left middle, cards right grid 2 cols x5
mx,my,mw,mh=14,446,300,330
d.rounded_rectangle([mx,my,mx+mw,my+mh],10,fill=(205,228,238),outline=(70,100,120),width=2)
d.text((mx+14,my+10),'WORLD MAP — PINS = STORY No.',font=F(13,True),fill=(20,55,80))
# crude continents
for poly in [[(35,70),(105,55),(125,95),(90,125),(55,150),(40,110)],[(95,165),(130,165),(120,235),(95,250),(82,200)],[(150,65),(205,55),(220,90),(185,105),(155,95)],[(155,115),(205,110),(215,175),(180,215),(158,165)],[(215,60),(285,70),(275,125),(230,140),(210,100)],[(235,185),(280,180),(285,220),(245,225)]]:
    d.polygon([(mx+a,my+b) for a,b in poly],fill=(140,185,140),outline=(90,130,90))
pins={1:(150,150),2:(185,82),3:(70,105),4:(205,125),5:(198,140),6:(222,118),7:(262,112),8:(238,122),9:(120,80),10:(190,92),11:(214,132),12:(228,128),13:(205,70)}
for n,(px,py) in pins.items():
    d.ellipse([mx+px-11,my+py-11,mx+px+11,my+py+11],fill=(178,28,36),outline=(255,255,255),width=2)
    d.text((mx+px-(4 if n<10 else 7),my+py-7),str(n),font=F(11,True),fill=(255,255,255))
text(mx+14,my+272,'Pins match pictured stories 1-13. Hormuz cluster: 6 + 12. Kyiv/Kaniv: 2 + 10.',F(12),(40,60,75),mw-28,15,3)
for i,(n,kick,title,lab,kind) in enumerate(cards):
    col=i%2; row=i//2; x=326+col*346; y=446+row*67; w=334; h=61
    d.rounded_rectangle([x,y,x+w,y+h],8,fill=(255,252,242),outline=(150,140,115),width=1)
    scene(x+6,y+6,86,49,kind,n)
    d.ellipse([x+8,y+8,x+32,y+32],fill=(13,42,46)); d.text((x+14 if n<10 else x+11,y+12),str(n),font=F(13,True),fill=(255,255,255))
    d.text((x+100,y+6),kick,font=F(10,True),fill=(150,70,20))
    yy=text(x+100,y+20,title,F(14,True),(25,25,25),w-108,16,2)
    pill(x+w-92,y+4,lab,COL[lab])
# ALSO light panel bottom left + DATE CHECK dark right
also=[
(14,'Waltz named White House press secretary','REPORTED'),(15,'Hezbollah: Qassem protest campaign','REPORTED'),
(16,'China-linked hackers / Artex claim; China denies','CLAIM'),(17,'Kaniv dam hit, traffic closed','CLAIM'),
(18,'Reko Diq: 950+ people secured','REPORTED'),(19,'Araghchi at Doha Forum','REPORTED'),
(20,'Hormuz pilot ejected, rescued by drone boat','REPORTED'),(21,'Hormuz cause disputed: friendly-fire vs SAM belief','CLAIM'),
(22,'Quantum / AI encryption fears hit Bitcoin','REPORTED'),(23,'Gambia: marbles, 7 candidates, 1.15M voters','CONFIRMED'),
(24,'Fort Hood context: 2009 attack killed 13','CONFIRMED')]
d.rounded_rectangle([14,784,660,1008],10,fill=(255,248,225),outline=(160,130,70),width=2)
d.text((28,792),'ALSO TODAY — NUMBERED BRIEFS',font=F(16,True),fill=(120,70,10))
for i,(n,t,lab) in enumerate(also):
    col=0 if i<6 else 1; row=i%6; x=28+col*322; y=818+row*31
    d.text((x,y),f'{n}.',font=F(13,True),fill=(178,28,36))
    text(x+34,y,t,F(12,True),(35,35,35),205,14,2)
    d.text((x+244,y),lab,font=F(9,True),fill=COL[lab])
d.rounded_rectangle([672,784,1010,1008],10,fill=(35,35,55))
d.text((688,792),'DATE CHECK',font=F(18,True),fill=(255,215,110))
text(688,820,'4 Dec finals, left out of leads: Bolton 6 months prison; US jobs -6,000 in Nov; Tunisia migrants 23 dead.',F(14),(255,255,255),306,18,5)
text(688,916,'CLAIM, not settled: Hormuz jet cause + Kaniv dam hit. Sarov reported 4-5 Dec — labelled REPORTED.',F(13),(220,225,255),306,17,4)
d.text((688,982),'Sources: wire/agregator + top-20 consensus',font=F(11,True),fill=(170,200,220))
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png'))
print('saved entry.png')
