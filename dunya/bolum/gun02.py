# GÜN 2: "beş dakikaya oradayım" diyen 5 dk sonra oraya ışınlanır
OUT='Ayse_Gun2_Bes_Dakika.mp4'
import json
SPANS=json.load(open('spans.json'))
load_voices()
# ---- mekânlar
def ev(c,b):
    c.set_source_rgb(*rgb('a9c0c4'));c.paint()
    for x in range(-500,1700,130): line(c,[(x,-200),(x,1260)],3,rgb('98b1b6'))
    box(c,120,430,300,240,'8a5f42',8,6);box(c,145,455,250,190,'e9dcc0',4,4);ell(c,270,550,70,50,'8fb093',4)
    box(c,720,380,300,420,'2f3d55',10,6);ell(c,940,480,40,40,'f4e3a1',0);line(c,[(870,380),(870,800)],10)
    box(c,-60,900,1200,300,'b9685a',90,6);box(c,30,1110,1020,140,'c97a6a',40,6);box(c,120,935,170,150,'e8c15a',36,5);box(c,790,935,170,150,'f2ecdc',36,5)
    c.set_source_rgb(*rgb('b08a64'));c.rectangle(-600,1260,2400,900);c.fill();line(c,[(-600,1260),(1700,1260)],6)
    ell(c,540,1520,620,160,'5d7a8a',6);ell(c,540,1520,480,118,'7896a4',0)
def kafe(c,b):
    c.set_source_rgb(*rgb('d9b48f'));c.paint()
    box(c,200,380,680,150,'3f5a4a',16,6);text(c,'KAFE',540,490,96,'f4ead0')
    for x in(120,760): box(c,x,620,220,420,'b9d3da',100,6);line(c,[(x+110,620),(x+110,1040)],8)
    for x in(420,660): line(c,[(x,200),(x,620)],6);poly(c,[(x-60,690),(x+60,690),(x+30,610),(x-30,610)],'e8c15a',5)
    c.set_source_rgb(*rgb('8a6248'));c.rectangle(-600,1260,2400,900);c.fill();line(c,[(-600,1260),(1700,1260)],6)
    for x in range(-600,1800,160): line(c,[(x,1270),(x-(540-x)*.45,1980)],3,rgb('74503a'))
def plaj(c,b):
    c.set_source_rgb(*rgb('a8dbe8'));c.paint();ell(c,860,430,110,110,'f7d774',6)
    c.set_source_rgb(*rgb('3fa7b5'));c.rectangle(-600,900,2400,400);c.fill();line(c,[(-600,900),(1700,900)],6)
    for y in(980,1070,1160):
        for x in range(-500,1600,260): line(c,[(x+y%200,y),(x+y%200+90,y)],8,rgb('d8f0f2'))
    c.set_source_rgb(*rgb('e9cf9a'));c.rectangle(-600,1240,2400,900);c.fill();line(c,[(-600,1240),(1700,1240)],6)
    line(c,[(150,1320),(230,900),(190,620)],46,INK);line(c,[(150,1320),(230,900),(190,620)],34,rgb('9a6a48'))
    for dx,dy in((-220,40),(-160,-90),(40,-140),(220,-40),(200,100)): poly(c,[(190,610),(190+dx*.6-20,620+dy-30),(190+dx,620+dy+30),(190+dx*.5,620+dy*.4+40)],'4f8a4a',5)
BG.update(ev=ev,kafe=kafe,plaj=plaj)
# ---- sahne yardımcıları
def cu(loc,who,mood,arm='down',look=0,z=2.3,**kw):
    return dict(loc=loc,cam=(540,955,z),actors=[A(who,540,1500,.92,mood,arm,look)],**kw)
def duo(loc,left,lm,la,am,aa,**kw):
    return dict(loc=loc,cam=(540,1055,1.3),actors=[A(left,270,1500,.92,lm,la,1),A('ayse',800,1500,.92,am,aa,-1)],**kw)
def solo(loc,mood,arm,**kw):
    return dict(loc=loc,cam=(540,1055,1.3),actors=[A('ayse',540,1500,.95,mood,arm,0)],**kw)
def phone(who,wm,wl,am,al='ev',aa='phone'):
    return split(dict(loc=wl,actor=A(who,540,1500,.92,wm,'phone',0)),dict(loc=al,actor=A('ayse',540,1500,.92,am,aa,0)))
def table(c,n):
    box(c,250,1420,580,60,'7c5238',14,6);box(c,290,1470,36,190,'6d4630',6,5);box(c,754,1470,36,190,'6d4630',6,5)
    pos=[(360,1400),(540,1402),(720,1400),(450,1346),(630,1346),(540,1290)]
    for k in range(n): borek(c,*pos[k])
def props(c,b,sh,u,z):
    a=sh['actors'][-1]
    if sh.get('glass'): glass(c,a['x'],1085)
    if sh.get('trays'): table(c,sh['trays'])
    if sh.get('dishes'):
        for k in range(6): ell(c,540,1200-k*30,105,22,'f4efe2',5)
        box(c,a['x']-150,1150,90,50,'e8c15a',12,5)

cafe2=lambda lm,la,am,aa,**kw:duo('kafe','elif_',lm,la,am,aa,**kw)
tz=lambda am,aa,tm='happy',ta='offer',**kw:duo('salon','teyze',tm,ta,am,aa,trays=6,**kw)
L('n',0,'Bu dünyada “beş dakikaya oradayım” diyen, tam beş dakika sonra oraya ışınlanır.','n',dict(loc='street',cam=(540,1055,1.3),actors=[A('elif_',270,1500,.82,'idle','phone',1),A('oglan1',800,1500,.82,'shock','cheeks',-1)]),gap=.05)
L('n',1,'Ve bugün Ayşe bu dünyada.','n',dict(loc='street',cam=(540,1070,1.45),actors=[A('ayse',540,1520,.95,'happy','down',0,walkin=1)]),gap=.3)
L('e',0,'Ayşe neredesin? Bir saattir seni bekliyorum.','elif_',phone('elif_','angry','kafe','tired'),pre=.3,sfx='pop')
L('a',0,'Yoldayım canım, trafik çok. Beş dakikaya oradayım.','ayse',phone('elif_','flat','kafe','sly'),gap=.3)
L('a',1,'Çayımı bitireyim, sonra hazırlanırım.','ayse',solo('ev','happy','offer',glass=1),gap=.3)
L('n',2,'Beş dakika sonra.','n',cu('ev','ayse','closed','offer',0,z=1.9,glass=1),gap=.2)
P(.9,cafe2('shock','cheeks','shock','offer',glass=1),sfx='boom',big='ŞAK!')
L('a',2,'Elif? Senin benim evimde ne işin var?','ayse',cafe2('flat','down','shock','offer',glass=1))
L('e',1,'Burası kafe Ayşe.','elif_',cu('kafe','elif_','flat','one',1),gap=.5)
P(.8,cu('kafe','ayse','shock','cheeks'),sfx='ding')
L('t',0,'Kızım börekler soğuyor, nerede kaldın?','teyze',phone('teyze','angry','salon','shock','kafe'),pre=.3,sfx='pop')
L('a',3,'Beş dakikaya oradayım teyzeciğim.','ayse',phone('teyze','happy','salon','happy','kafe'),gap=.4)
P(1.3,tz('shock','phone','happy','offer'),sfx='boom',big='ŞAK!')
L('t',1,'Oh, tam zamanında. İki tepsi koydum.','teyze',tz('shock','down'),gap=.4)
L('a',4,'Elif, bir şeyler oluyor. İki dakikada bir başka yerdeyim!','ayse',phone('elif_','idle','kafe','strain','salon'),pre=.3,sfx='pop')
L('e',2,'Sen yine “geliyorum” mu dedin?','elif_',phone('elif_','sly','kafe','shock','salon'),gap=.3)
L('a',5,'Dur bir dakika...','ayse',cu('salon','ayse','flat','one',z=2.55),gap=.6,sfx='ding')
L('a',6,'O zaman ben uçak biletine niye para veriyorum?','ayse',cu('salon','ayse','sly','explain'))
L('a',7,'Alo, Maldivler mi? Beş dakikaya oradayım!','ayse',cu('salon','ayse','happy','phone'),gap=.3)
P(1.6,solo('plaj','happy','up'),sfx='boom',big='ŞAK!')
L('a',8,'İşte hayat bu.','ayse',solo('plaj','closed','offer',glass=1),gap=.6)
L('m',0,'Kızım, bulaşıklar seni bekliyor. Geliyor musun?','anne',phone('anne','idle','kitchen','tired','plaj'),pre=.3,sfx='pop')
L('a',9,'Anne, ben hayatta “beş dakikaya oradayım” demem!','ayse',phone('anne','happy','kitchen','angry','plaj'),gap=.5)
P(1.0,cu('plaj','ayse','shock','cheeks',z=2.6),sfx='gasp')
P(1.3,duo('kitchen','anne','happy','down','shock','phone',dishes=1),sfx='boom',big='ŞAK!')
L('m',1,'Dedin bile. Sünger orada.','anne',duo('kitchen','anne','happy','explain','tired','down',dishes=1),gap=.3)
P(1.2,cu('kitchen','ayse','tired','down',z=2.3),sfx='squeak')
L('n',3,'Yarın Ayşe hangi dünyaya gitsin? Yorumlara yaz.','n',dict(loc='street',cam=(540,1070,1.45),actors=[A('ayse',540,1520,.95,'happy','down',0)]),gap=.5)
build()
