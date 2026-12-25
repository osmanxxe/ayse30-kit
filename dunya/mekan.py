"""Ayrıntılı mekânlar (v2)."""
from draw import *
import insan,random
def floor(c,y,col,ln):
    c.set_source_rgb(*rgb(col));c.rectangle(-700,y,2500,900);c.fill();line(c,[(-700,y),(1800,y)],6)
    for x in range(-700,1900,170): line(c,[(x,y+8),(x-(540-x)*.55,2100)],3,rgb(ln))
def street(c,b):
    c.set_source_rgb(*rgb('bfe0e8'));c.paint();random.seed(5)
    for x,h in[(-260,900),(20,1060),(300,820),(640,1150),(900,900),(1180,1040)]:
        box(c,x,1350-h,230,h,'c3d2d4',4,4)
    for x,y,w,col,sg,aw in[(-230,620,500,'d9a679','FIRIN','a9504a'),(285,520,520,'a9bda0','ÇEYİZCİ','3f6f7a'),(820,660,520,'e2c48e','BAKKAL','5f8a4a')]:
        box(c,x,y,w,1350-y,col,6,6)
        for k in range(3):
            wx=x+35+k*(w-70)/3;box(c,wx,y+45,(w-130)/3,150,'7b9aa6',6,5);line(c,[(wx+(w-130)/6,y+45),(wx+(w-130)/6,y+195)],4);box(c,wx-8,y+195,(w-112)/3,18,dk(col,.82),4,4)
            ell(c,wx+40,y+190,24,18,'6f9a5a',4)
        box(c,x+30,y+255,w-60,92,'34425a',10,5);text(c,sg,x+w/2,y+320,56,'f6ecd2')
        for k in range(9): box(c,x+22+k*(w-44)/9,y+355,(w-44)/9,72,aw if k%2==0 else 'f4eee0',20,4)
        box(c,x+45,y+450,w*.52,1350-y-470,'9bb8c0',6,5);box(c,x+w*.66,y+450,w*.27,1350-y-450,'7c5238',6,5)
    floor(c,1350,'cfc3b3','b3a693')
def kitchen(c,b):
    c.set_source_rgb(*rgb('e9d9b4'));c.paint()
    for x in range(-400,1500,110): line(c,[(x,620),(x,1120)],3,rgb('d3c093'))
    for y in range(620,1121,100): line(c,[(-400,y),(1500,y)],3,rgb('d3c093'))
    box(c,330,420,420,420,'bfe3ea',8,8);line(c,[(540,420),(540,840)],8);ell(c,660,510,46,46,'f7dc7a',0)
    for x,d in((300,1),(780,-1)): poly(c,[(x,390),(x+d*110,390),(x+d*55,640),(x+d*90,860),(x,880)],'dd8660',5)
    line(c,[(270,390),(810,390)],14,rgb('7a5238'))
    box(c,-150,430,400,330,'b07a4f',10,6);line(c,[(50,430),(50,760)],6);ell(c,25,610,9,9,'e2b84e',4);ell(c,75,610,9,9,'e2b84e',4)
    box(c,860,520,330,700,'e9ecee',26,7);line(c,[(860,790),(1190,790)],6);line(c,[(895,620),(895,740)],12);box(c,960,590,90,70,'f2d36b',8,4);box(c,1070,650,70,90,'e8948a',8,4)
    box(c,-200,1080,1070,270,'7fa596',8,6)
    for x in range(-180,860,210): box(c,x,1120,180,190,'729888',10,4);ell(c,x+90,1150,10,10,'e2b84e',4)
    box(c,-200,1055,1080,40,'d8c9ad',8,5)
    for x in(120,200): box(c,x,990,60,66,'f2efe6',12,4)
    ell(c,700,1045,90,18,'c9c4bc',4);box(c,640,960,120,80,'9aa0aa',20,5);box(c,670,900,60,66,'b3b8c0',18,5)
    floor(c,1350,'bd9168','a57a52')
def table(c,x=540,y=1330):
    for d in(-1,1): line(c,[(x+d*250,y),(x+d*262,y+240)],26,INK);line(c,[(x+d*250,y),(x+d*262,y+240)],16,rgb('8a5c3c'))
    box(c,x-310,y-34,620,62,'f3eee2',22,6)
    for k in range(9): line(c,[(x-270+k*66,y-28),(x-270+k*66,y+24)],10,rgb('a9cbc4'))
    ell(c,x-170,y-52,70,18,'f4efe2',4);ell(c,x-170,y-66,40,18,'d99a44',5);ell(c,x-170,y-68,15,6,'f3eee2',3)
    for dx in(-30,0,30): ell(c,x+40+dx,y-48,15,12,'2f2a30',3)
    for gx in(150,240):
        c.move_to(x+gx-24,y-112);c.curve_to(x+gx-6,y-84,x+gx-30,y-60,x+gx-18,y-40);c.line_to(x+gx+18,y-40);c.curve_to(x+gx+30,y-60,x+gx+6,y-84,x+gx+24,y-112);c.close_path();fs(c,'b0402a',4)
def bus(c,b):
    """minibüs içi: camlar, tutamaklar, arkada kalabalık"""
    c.set_source_rgb(*rgb('efe4cb'));c.paint()
    box(c,-600,-400,2300,800,'e6d8ba',0,6);box(c,-600,400,2300,46,'c9902f',8,6)
    for k in range(34): line(c,[(-560+k*66,446),(-560+k*66,476)],7,rgb('a9742a'))
    for x,t,col in((-150,'SABİT DURUNUZ','c8564a'),(330,'İNECEK VAR!','34425a'),(830,'GÜLE GÜLE','5f8a4a')):
        box(c,x,240,420,100,col,16,6);text(c,t,x+210,308,44,'f6ecd2')
    random.seed(11)
    for i,x in enumerate((-430,-10,410,830,1250)):
        box(c,x,500,380,470,'55606a',34,8)
        c.save();rr(c,x+18,518,344,434,22);c.clip()
        c.set_source_rgb(*rgb('bfe0e8'));c.paint()
        for k in range(4):
            h=random.randint(180,360);bx=x+10+k*92;box(c,bx,952-h,90,h,random.choice(['d9a679','a9bda0','e2c48e','c9b6c4','b9c9cc']),4,4)
            for r in range(3): box(c,bx+18,952-h+30+r*70,22,38,'7b9aa6',3,3);box(c,bx+52,952-h+30+r*70,22,38,'7b9aa6',3,3)
        line(c,[(x+60,952),(x+250,518)],40,(1,1,1) ) if False else None
        c.restore()
        line(c,[(x+190,518),(x+190,952)],10)
    box(c,-600,985,2300,370,'5f8f8c',0,6);box(c,-600,1010,2300,30,'e9dcc0',0,4)
    # arka sıra yolcular
    for x,who,val,sc,md in((-90,'genc',850,.8,'tired'),(250,'kadin',12400,.78,'flat'),(650,'adam',63,.8,'idle'),(1010,'genc',4700,.76,'sly'),(1200,'kadin',210,.78,'idle')):
        insan.person(c,insan.CH[who],x,1370,sc,md,0,.5 if x<540 else -.5,False,insan.POSE['hold'])
        insan.bubble(c,x,1370-985*sc,val,.62)
    for x in(70,430,780,1140):
        line(c,[(x,446),(x,560)],12,rgb('4c4650'));poly(c,[(x-34,626),(x+34,626),(x,560)],'e9e3d6',7)
    for x in(-170,1000): line(c,[(x,420),(x,1420)],30,INK);line(c,[(x,420),(x,1420)],20,rgb('e8b93e'))
    floor(c,1350,'a9a6a8','8f8b90')
def seat(c,x,y=1500,col='4d7f95'):
    """oturan karakterin arkasına koltuk"""
    box(c,x-135,y-520,270,330,col,60,7);box(c,x-105,y-490,210,240,dk(col,.88),45,4)
    box(c,x-145,y-215,290,70,col,26,7)
    for d in(-1,1): line(c,[(x+d*110,y-150),(x+d*118,y)],20,INK);line(c,[(x+d*110,y-150),(x+d*118,y)],11,rgb('8d8f99'))
