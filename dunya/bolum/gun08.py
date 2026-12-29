# BÖLÜM: yılbaşı ikramiyesi çıkan mahallenin borcunu öder (bakkal, teyze, muhtar, kadın, anne)
OUT='Ayse_Bileti_Kim_Koydu.mp4'
import json,os,random
SPANS=json.load(open('spans.json'))
load_voices()
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'..','sahne.py')).read())
COL.update(adam='ffc9a0',amca='9fd8ff',kadin='ffc2b4',teyze='e9c8ff')
floor=mekan.floor
def snow(c,seed=2,n=90):
    r=random.Random(seed)
    for k in range(n): ell(c,r.uniform(-200,1280),r.uniform(100,1340),r.uniform(3,7),r.uniform(3,7),'ffffff',0)
def gece(c,b):
    c.set_source_rgb(*rgb('1f2a4a'));c.paint();ell(c,900,330,60,60,'f4ecc4',0)
    for x,y,w,col,sg in[(-230,620,500,'6e5a66','FIRIN'),(285,540,520,'4f6470','BAKKAL'),(820,660,520,'6a6250','MUHTAR')]:
        box(c,x,y,w,1350-y,col,6,6)
        for k in range(3): box(c,x+35+k*(w-70)/3,y+45,(w-130)/3,150,'ffd97a',6,5)
        box(c,x+30,y+255,w-60,92,'2a2f45',10,5);text(c,sg,x+w/2,y+320,56,'f6ecd2')
        box(c,x+45,y+450,w*.5,1350-y-470,'e8b95a',6,5);box(c,x+w*.66,y+450,w*.27,1350-y-450,'4c3428',6,5)
    pts=[(-200+i*74,470+38*abs(math.sin(i*.8))) for i in range(21)];line(c,pts,4)
    for i,(x,y) in enumerate(pts): ell(c,x,y+18,13,16,('ff5a4f','ffd93e','5fd07a','6fb4ff')[i%4],4)
    floor(c,1350,'cfd6e4','aab3c8');snow(c)
def salon(c,b):
    mekan.kitchen(c,b)
    box(c,330,420,420,420,'1f2a4a',8,8);ell(c,660,510,46,46,'f4ecc4',0);line(c,[(540,420),(540,840)],8)
    r=random.Random(4)
    for k in range(28): ell(c,r.uniform(345,735),r.uniform(435,825),5,5,'ffffff',0)
    for x,d in((300,1),(780,-1)): poly(c,[(x,390),(x+d*110,390),(x+d*55,640),(x+d*90,860),(x,880)],'dd8660',5)
    line(c,[(270,390),(810,390)],14,rgb('7a5238'))
    ell(c,200,330,80,80,'f4ecd8',9);line(c,[(200,330),(200,272)],9);line(c,[(200,330),(184,278)],9)
    box(c,720,250,330,130,'b8332c',16,7);text(c,'31 ARALIK',885,335,52,'fff1d6')
def tv(last,note=False):
    def bg(c,b):
        c.set_source_rgb(*rgb('4a3a5c'));c.paint()
        for x in range(-300,1400,120): line(c,[(x,200),(x,1350)],30,rgb('554368'))
        box(c,110,230,860,640,'25222c',40,12);box(c,145,265,790,570,'b8332c',20,8)
        text(c,'YILBAŞI ÇEKİLİŞİ',540,385,66,'ffe28a')
        for k,d in enumerate(('7','3','1',last)):
            ell(c,255+k*190,590,82,82,'fff7e0',8);text(c,d,255+k*190,628,104,'b8332c' if (k==3 and d!='?') else '3b3049')
        text(c,'DİKKAT: NOT VAR!' if note else 'CANLI YAYIN',540,780,46,'ffffff')
        floor(c,1350,'8a6a52','755a46')
    return bg
BG.update(gece=gece,salon=salon,tv4=tv('?'),tv6=tv('6'),tv9=tv('9'),tvn=tv('9',True))
AY='ayse';AN='anne';TZ='teyze';AM='amca';AD='adam';KD='kadin'
def p(who,x,pose='down',mood='idle',look=0,s=.9,**kw): return a(who,x,pose,mood,look,s=s,**kw)
def D(loc,*acts,z=1.0,cy=930,**kw): return S(loc,(540,cy,.93 if z==1.0 and loc=='gece' else z),*acts,**kw)
def one(who,pose,mood,z=1.7,loc='salon',l=0,**kw): return CU(loc,a(who,540,pose,mood,l,**kw),z)
def say(k,i,cap,who,shot,**kw): L(k,i,cap,who,shot,**kw)
def B_(x=450,po='hold',mo='shock',**kw): return p(AY,x,po,mo,prop='bilet',**kw)
SFX['heart']=np.concatenate([tone(90,45,.16,.9,9),np.zeros(int(.07*SR)),tone(80,40,.2,.7,9),np.zeros(int(.25*SR))])
def crowd():
    return D('gece',p(TZ,90,'point','angry',.8,s=.82),p(AM,265,'up','shock',.6,s=.82),B_(470,look=0),p(KD,670,'point','happy',-.6,s=.82),p(AD,900,'point','angry',-.8))
# kanca
say('adam',0,'Tutun! Bilet onda!',AD,crowd(),gap=.08,sfx='boom')
say('teyze',0,'Kaçırmayın, borçlar ona!',TZ,one(TZ,'point','happy',loc='gece',l=.4),gap=.08,sfx='slap')
P(.9,one(AY,'hold','shock',z=2.1,loc='gece',prop='bilet'),sfx='heart',big='23:59')
say('n',0,'Bu dünyada yılbaşı ikramiyesi kime çıkarsa, mahallenin bütün borcunu o ödüyor.','n',D('gece',p(AM,200,'cheeks','sad',.6),p(AD,540,'hold','sly',0,prop='defter'),p(TZ,880,'cheeks','sad',-.6)),pre=.1,gap=.1,sfx='ding')
say('n',1,'Ve bugün Ayşe bu dünyada.','n',one(AY,'wave','happy',z=1.4),gap=.12,sfx='whoosh')
# evde
say('a',0,'Anne, cebimde bir bilet var!',AY,D('salon',p(AY,330,'hold','shock',.7,s=1.0,prop='bilet'),p(AN,760,'down','idle',-.7,s=1.0,walkin=1),z=1.1),gap=.1,sfx='ding')
say('anne',0,'Kim koydu onu oraya?',AN,one(AN,'cheeks','shock',z=1.9),gap=.15,sfx='heart')
say('anne',1,'Gece on iki olmadan kurtul ondan! Bizim borcumuz bize yetiyor!',AN,D('salon',p(AY,320,'hold','shock',.7,s=1.0,prop='bilet'),p(AN,740,'point','angry',-.8,s=1.0),z=1.2),gap=.15)
# sokuşturma 1: börek
say('a',1,'Teyzeciğim, böreklerin ne güzel olmuş.',AY,D('salon',p(AY,310,'one','sly',.8,s=1.0,prop='bilet'),p(TZ,750,'hold','happy',-.8,s=1.0,prop='tepsi'),z=1.15),pre=.3,gap=.1,sfx='pop')
say('a',2,'Al bakalım, artık senin.',AY,one(AY,'one','sly',z=1.9,prop='bilet',l=.6),gap=.1,sfx='squeak')
say('teyze',1,'Muhtar bey, buyur bir dilim börek.',TZ,D('gece',p(TZ,320,'hold','happy',.8,s=1.0,prop='tepsi'),p(AM,750,'one','happy',-.8,s=1.0,walkin=1),z=1.15),pre=.2,gap=.1,sfx='whoosh')
say('amca',0,'Oh, yağlı yağlı! Bakkal, şu kağıdı veresiyeden düş.',AM,D('gece',p(AM,350,'one','happy',.8,s=1.0,prop='biletyag'),p(AD,750,'explain','flat',-.8,s=1.0),z=1.2),gap=.1)
say('adam',1,'Kızım, al bakalım para üstün.',AD,D('gece',p(AY,330,'down','happy',.8,s=1.0),p(AD,720,'one','sly',-.8,s=1.0,prop='biletyag'),z=1.15),pre=.3,gap=.1,sfx='ding')
say('a',3,'Yine mi sen?!',AY,one(AY,'hold','shock',z=2.2,loc='gece',prop='biletyag'),gap=.15,sfx='boom')
say('adam',2,'Üç yıllık veresiye defteri de senin!',AD,D('gece',p(AY,330,'cheeks','shock',.8,s=1.0),p(AD,720,'hold','happy',-.8,s=1.0,prop='defter'),z=1.15),gap=.1,sfx='slap')
say('amca',1,'Kızım, bütün borçlarım sana emanet.',AM,one(AM,'chest','happy',z=1.7,loc='gece'),gap=.15)
# çekiliş
say('n',2,'Büyük ikramiye numaraları: yedi, üç, bir.','n',D('tv4',B_(300,s=.8),p(AN,540,'cheeks','shock',0,s=.8),p(TZ,800,'down','idle',-.4,s=.8),cy=900),pre=.2,gap=.1,sfx='ding')
say('kadin',0,'Ay, tutuyor, tutuyor!',KD,one(KD,'up','happy',z=1.6),gap=.05,sfx='pop')
say('n',3,'Ve son rakam, altı!','n',D('tv6',B_(540,mo='shock',s=.85),cy=900),pre=.7,gap=.15,sfx='heart')
say('a',4,'Dokuz! Bende dokuz var! Kurtuldum!',AY,one(AY,'up','happy',z=1.6),gap=.05,sfx='clap')
say('teyze',2,'Yazık, kimseye çıkmadı.',TZ,one(TZ,'cheeks','sad',z=1.8),gap=.15)
say('n',4,'Pardon sayın seyirciler, kağıdı ters tutmuşum. Dokuz!','n',D('tv9',p(AY,330,'cheeks','shock',.3,s=.85),p(TZ,760,'point','happy',-.8,s=.85),cy=900),pre=.3,gap=.1,sfx='boom')
P(.9,one(AY,'cheeks','shock',z=2.3),sfx='heart',big='EYVAH!')
# muhtar
say('a',5,'Al muhtar amca, bu da senin!',AY,D('salon',p(AY,340,'one','sly',.8,s=1.0,prop='bilet'),p(AM,740,'down','shock',-.8,s=1.0),z=1.15),gap=.1,sfx='whoosh')
say('amca',2,'Ah, kalbim!',AM,one(AM,'chest','shock',z=1.8),gap=.1,sfx='slap')
P(1.1,D('salon',p(AY,260,'cheeks','shock',.8,s=1.0),p(AM,640,'chest','closed',0,s=1.0,y=1860),z=1.0),sfx='boom',big='GÜM!')
say('teyze',3,'Üzülme muhtar, o fotokopi.',TZ,D('salon',p(AY,230,'down','shock',.8,s=.95),p(TZ,560,'explain','sly',0,s=1.0),p(AM,850,'down','shock',-.8,s=.9),z=1.05),pre=.2,gap=.15,sfx='ding')
# herkeste bilet
say('kadin',1,'Benim cebimden de çıktı!',KD,D('gece',p(AY,260,'down','shock',.8),p(KD,640,'one','shock',-.6,s=1.0,prop='bilet'),z=1.1),gap=.08,sfx='pop')
say('adam',3,'Bende de aynısı var!',AD,D('gece',p(AD,300,'one','shock',.8,s=1.0,prop='bilet'),p(KD,780,'one','shock',-.6,s=1.0,prop='bilet'),z=1.1),gap=.08,sfx='pop')
say('a',6,'Hangisi gerçek o zaman?!',AY,D('gece',p(TZ,110,'one','shock',.8,s=.82,prop='bilet'),p(AM,310,'one','shock',.6,s=.82,prop='bilet'),p(AY,540,'shrug','shock',0),p(KD,760,'one','shock',-.6,s=.82,prop='bilet'),p(AD,950,'one','shock',-.8,s=.82,prop='bilet')),gap=.2,sfx='heart')
# son darbe
say('n',5,'Bir not: gerçek biletin arkasında börek yağı var.','n',D('tvn',B_(360,mo='shock',s=.85),p(TZ,760,'down','sly',-.6,s=.85),cy=900),pre=.3,gap=.3,sfx='ding')
P(1.4,one(AY,'hold','shock',z=2.0,prop='bilet'),sfx='heart')
say('a',7,'Teyze, senin böreğin!',AY,D('salon',p(AY,310,'point','shock',.8,s=1.0),p(TZ,760,'hold','sly',-.8,s=1.0,prop='tepsi'),z=1.15),gap=.2,sfx='boom')
say('teyze',4,'Afiyet olsun kızım.',TZ,one(TZ,'hold','sly',z=1.9,prop='tepsi'),pre=.2,gap=.2,sfx='squeak')
P(1.8,D('gece',p(AD,120,'point','happy',.8,s=.8),p(AM,300,'up','happy',.6,s=.8),p(AY,540,'cheeks','shock',0,s=1.0),p(TZ,780,'hold','sly',-.6,s=.9,prop='tepsi'),p(KD,960,'up','happy',-.8,s=.8)),sfx='boom',big='00:00')
# biletin arkası (yağ lekesi)
_frame=frame
def frame(n):
    arr=np.array(_frame(n),copy=True);t=n/FPS
    i=next(k for k,b in enumerate(B) if b['k']=='n' and b['i']==5)+1
    if not(B[i]['t0']<=t<B[i]['t1']): return arr
    surf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=arr);c=C.Context(surf)
    c.set_source_rgba(.03,.03,.1,.6);c.rectangle(0,0,W,H);c.fill()
    k=min(1,.6+(t-B[i]['t0'])*1.5);c.translate(540,880);c.rotate(-.08);c.scale(k,k)
    box(c,-420,-270,840,540,'fff7e0',40,14);text(c,'BİLETİN ARKASI',0,-170,56,'8a7f70')
    for dx,dy,rx,ry in((40,40,230,150),(-130,100,90,70),(220,-30,60,55),(-240,-30,32,30)): ell(c,dx,dy,rx,ry,'e3bd5a',0)
    for dx,dy in((0,10),(80,60),(-40,90)): ell(c,dx,dy,34,22,'c99a34',0)
    c.identity_matrix();text(c,'YAĞLI!',540,1330,150,'ffd83d',30)
    surf.flush();return arr
build()
