# BÖLÜM 4: 50 bin lirayla 2009 (para balonu harcadıkça azalır, dolap geri sayar)
OUT='Ayse_2009_Dunyasi.mp4'
import json,os
SPANS=json.load(open('spans.json'))
load_voices()
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'..','sahne.py')).read())
COL.update(adam='9fd8ff')
AN='anne';AY='ayse';TZ='teyze';AM='amca';GA='adam'
# --- mekânlar
def portal(c,b):
    mekan.kitchen(c,b)
    for r,col in((330,'d9f2ff'),(285,'b8e4ff'),(250,'8fd0ff')): ell(c,540,930,r,r*1.45,col,0)
    box(c,330,560,420,800,'7c5238',14,9)
    box(c,365,600,165,720,'8f6244',8,5);box(c,550,600,165,720,'8f6244',8,5)
    line(c,[(540,590),(540,1330)],14,rgb('fff3a8'));ell(c,505,960,13,13,'e2b84e',4);ell(c,575,960,13,13,'e2b84e',4)
    text(c,'2009',540,540,90,'ffd83d',18)
def shop(c,b,sign,goods):
    mekan.street(c,b)
    box(c,90,520,900,150,'34425a',24,8);text(c,sign,540,625,90,'ffd83d',14)
    for k in range(10): box(c,90+k*90,670,90,80,'c4533f' if k%2==0 else 'f4eee0',26,5)
    goods(c)
def g_bak(c):
    box(c,-60,1190,1200,230,'b07a4f',16,8)
    for r in range(2):
        for k in range(9):
            x=20+k*125+r*55;y=1150+r*75
            box(c,x,y,100,52,'dc9b45',10,4);line(c,[(x+12,y+26),(x+88,y+26)],6,rgb('a96c2a'));ell(c,x+50,y+16,14,9,'7fa84a',0)
def g_gold(c):
    box(c,-60,1190,1200,230,'6d4a73',16,8)
    for r,n in((0,7),(1,8)):
        for k in range(n):
            x=40+k*135+(60 if r==0 else 0);y=1150+r*80
            poly(c,[(x,y+55),(x+18,y),(x+92,y),(x+110,y+55)],'f2c14e',5);line(c,[(x+28,y+14),(x+60,y+14)],7,rgb('fff0b0'))
def car(c,x,y,col):
    poly(c,[(x+70,y),(x+120,y-95),(x+290,y-95),(x+350,y)],col,8);poly(c,[(x+112,y-8),(x+142,y-75),(x+200,y-75),(x+200,y-8)],'bfe3ea',5);poly(c,[(x+218,y-8),(x+218,y-75),(x+275,y-75),(x+315,y-8)],'bfe3ea',5)
    box(c,x,y,420,110,col,44,8);ell(c,x+400,y+40,16,20,'fff3a8',4)
    for dx in(90,330): ell(c,x+dx,y+110,52,52,'2e2a37',6);ell(c,x+dx,y+110,22,22,'c9ccd4',3)
def gallery(c,b):
    shop(c,b,'OTO GALERİ',lambda c:(car(c,-40,1190,'c4453c'),car(c,700,1190,'3f7fb0')))
BG.update(portal=portal,bak=lambda c,b:shop(c,b,'BAKLAVA',g_bak),gold=lambda c,b:shop(c,b,'KUYUMCU',g_gold),gal=gallery)
SFX['heart']=np.concatenate([tone(90,45,.16,.9,9),np.zeros(int(.07*SR)),tone(80,40,.2,.7,9),np.zeros(int(.25*SR))])
SFX['tick']=np.concatenate([tone(1900,1700,.05,.3,30),np.zeros(int(.4*SR)),tone(1400,1300,.05,.3,30)])
# --- üst katman: geri sayım ve banknot
_frame=frame
def frame(n):
    arr=_frame(n);t=n/FPS;b=[b for b in B if b['t0']<=t][-1];sh=b['shot']
    if sh.get('timer') is None and not sh.get('note'): return arr
    s=C.ImageSurface.create_for_data(arr,C.FORMAT_RGB24,W,H);c=C.Context(s)
    if sh.get('timer') is not None:
        v=max(0,int(math.ceil(sh['timer']-(t-b['t0']))));red=v<=60;k=1+(.07*max(0,math.sin(t*12)) if red else 0)
        c.save();c.translate(870,170);c.scale(k,k);box(c,-150,-62,300,120,'e0453c' if red else '34425a',34,8);text(c,f'{v//60:02d}:{v%60:02d}',0,28,78,'ffffff',8);c.restore()
    if sh.get('note'):
        u=smooth((t-b['t0'])/.3);c.save();c.translate(540,1240);c.rotate(-.06);c.scale(.6+.4*u,.6+.4*u)
        box(c,-390,-180,780,360,'c79bd6',26,10);box(c,-360,-150,720,300,'e3c8ea',18,4)
        text(c,'200',-220,30,150,'7a3f8c',10);text(c,'TÜRK LİRASI',-190,115,44,'7a3f8c')
        line(c,[(60,30),(100,-20),(130,40),(170,-30),(210,30),(260,0),(300,20)],9,rgb('2b2340'))
        ell(c,180,5,175,95,'e0453c',0) if False else None
        c.set_source_rgb(*rgb('e0453c'));c.set_line_width(12);c.new_sub_path();c.arc(180,5,150,0,6.283);c.stroke()
        text(c,'???',180,-65,90,'e0453c',12);c.restore()
    s.flush();return arr
def T(shot,sec): shot['timer']=sec;return shot
def one(loc,act,z=1.75): return CU(loc,act,z)
def two(loc,l,r,cam=(540,930,1.18),**kw): return S(loc,cam,l,r,**kw)
def me(x=540,pose='down',mood='idle',look=0,v=None,old=None,at=.3,**kw):
    if old is not None: kw.update(old=old,at=at)
    return a(AY,x,pose,mood,look,v,**kw)
def crowd(am='shock',ap='cheeks',v=None,timer=30,**kw):
    d=S('gold',(540,940,1.0),a(AM,120,'point','angry',.9,s=.88),a(GA,975,'cross','flat',-.9,s=.86),a(TZ,815,'point','angry',-.8,s=.9,y=1545),me(400,ap,am,.3,v,y=1570),**kw)
    return T(d,timer) if timer is not None else d
# 0) kanca
d=one('gold',a(AM,540,'point','angry',0),1.9);d['note']=1
L('amca',0,'Bu para sahte! Üstündeki imzayı kimse tanımıyor!','amca',T(d,31),gap=.1,sfx='boom')
L('a',0,'Sahte değil amca, sadece daha basılmadı!',AY,crowd(timer=28),gap=.15,sfx='tick')
P(1.0,T(one('gold',me(540,'cheeks','shock'),2.1),24),sfx='heart')
P(1.0,one('kitchen',me(540,'down','tired',v=50000),1.6),sfx='boom',big='BU SABAH')
# 1) ev
L('a',1,'Anne bak, elli bin liram var!',AY,one('kitchen',me(540,'up','happy',v=50000)),gap=.15,sfx='ding')
L('anne',0,'Aferin. Bir koltuk takımı alırsın, sehpası hariç.',AN,two('kitchen',me(300,'down','sad',.8,50000),a(AN,790,'hips','sly',-.8)),gap=.3,sfx='squeak')
L('a',2,'Bu dolap niye parlıyor?',AY,two('portal',me(230,'point','shock',.8,50000,s=.95),a(AN,900,'cheeks','shock',-.8,s=.95),(540,930,1.1)),pre=.3,gap=.15,sfx='whoosh')
L('n2',0,'Bu dünyada elli bin liran varsa ve yıl 2009 ise, mahallenin en zengini sensin.','n',one('portal',me(540,'up','happy',v=50000,walkin=-1),1.35),gap=.1,sfx='whoosh')
L('n',1,'Ve bugün Ayşe bu dünyada.','n',one('bak',me(540,'wave','happy',v=50000),1.35),gap=.2)
L('n2',1,'Ama dikkat! Dolap on dakika sonra kapanacak.','n',T(one('portal',me(540,'cheeks','shock',v=50000),1.5),600),gap=.2,sfx='tick')
# 2) baklava
L('amca',1,'Buyur kızım, baklavanın kilosu on beş lira.',AM,T(two('bak',me(330,'down','idle',.8,50000),a(AM,790,'explain','happy',-.8)),480),gap=.15,sfx='pop')
P(.8,T(one('bak',me(540,'down','shock',v=50000),2.1),470),sfx='heart')
L('a',3,'Kaç lira?! Hepsini sar!',AY,T(one('bak',me(540,'up','happy',v=48500,old=50000,at=.9),1.8),465),gap=.2,sfx='boom')
L('amca',2,'Hepsini mi? Çırak, su getir, fenalaşıyorum!',AM,T(two('bak',me(330,'hips','happy',.8,48500),a(AM,790,'cheeks','shock',-.8,tilt=.16)),455),gap=.15,sfx='squeak')
# 3) araba
L('gal',0,'Sıfır araba abla, hangi renk olsun?',GA,T(two('gal',me(330,'down','sly',.8,48500),a(GA,790,'explain','happy',-.8,walkin=1)),330),pre=.2,gap=.15,sfx='whoosh')
L('a',5,'Arabadan iki tane ver. Biri yedek.',AY,T(one('gal',me(540,'one','sly',v=8500,old=48500,at=1.0),1.7),320),gap=.2,sfx='ding')
L('gal',1,'Abla sen benim dualarımın cevabısın!',GA,T(two('gal',me(330,'hips','happy',.8,8500),a(GA,790,'pray','happy',-.8)),305),gap=.15,sfx='pop')
# 4) ün
L('teyze',0,'Zengin gelin gelmiş! Oğlum, ceketini giy, koş!',TZ,T(two('gal',a(TZ,330,'point','happy',.8),a('genc',790,'explain','shy',-.8,walkin=1)),200),pre=.2,gap=.15,sfx='boom')
L('a',6,'Ne gelini ya, ben daha bugün geldim!',AY,T(one('gal',me(540,'shrug','angry',v=8500),1.8),190),gap=.2,sfx='tick')
# 5) altın ve yakalanma
L('a3',0,'Amca, kalan parayla da altın ver. Poşete koy.',AY,T(two('gold',me(330,'money','happy',.8,0,old=8500,at=1.6),a(AM,790,'hold','happy',-.8)),90),pre=.2,gap=.2,sfx='ding')
P(.9,T(one('gold',a(AM,540,'hold','flat',0),2.0),75),sfx='heart')
d=one('gold',a(AM,540,'point','angry',0),1.9);d['note']=1
L('amca',0,'Bu para sahte! Üstündeki imzayı kimse tanımıyor!','amca',T(d,50),gap=.1,sfx='boom')
L('teyze',1,'Yakalayın! Oğlumu kandıracaktı!',TZ,crowd(v=None,timer=40),gap=.15,sfx='boom')
L('a',0,'Sahte değil amca, sadece daha basılmadı!',AY,T(one('gold',me(540,'cheeks','shock'),2.1),30),gap=.1,sfx='heart')
P(.9,T(one('portal',me(540,'cheeks','shock',walkin=-1),1.4),12),sfx='tick',big='KOŞ!')
L('a',7,'Anne, bu altınlar sana emanet! Sakın dokunma!',AY,T(two('kitchen',me(300,'money','shock',.8),a(AN,790,'down','shock',-.8)),9),gap=.15,sfx='heart')
L('anne',1,'Sen kimsin kızım? Benim kızım daha altı yaşında... ama ver bakalım altınları.',AN,T(one('kitchen',a(AN,790,'hold','sly',-.3),1.85),4),gap=.15,sfx='squeak')
P(1.1,one('portal',me(540,'up','shock'),1.6),sfx='boom',big='2026')
# 6) final
L('a',8,'Anne! İki bin dokuzda sana verdiğim altınlar nerede?',AY,two('kitchen',me(300,'point','happy',.8,walkin=-1),a(AN,790,'down','flat',-.8)),gap=.2,sfx='whoosh')
P(.9,one('kitchen',a(AN,790,'down','flat',-.3),2.1),sfx='heart')
L('anne',2,'O deli kızın altınları mı?',AN,one('kitchen',a(AN,790,'one','shock',-.3),2.0),gap=.4,sfx='heart')
L('anne',3,'Teyzenin oğlunun düğününde taktık.',AN,one('kitchen',a(AN,790,'shrug','happy',-.3),2.3),pre=.3,gap=.3,sfx='ding')
L('a3',1,'Altınların hepsini mi taktınız?!',AY,one('kitchen',me(300,'cheeks','shock'),2.2),gap=.15,sfx='boom')
L('anne',4,'Elimiz boş mu gidelim?',AN,one('kitchen',a(AN,790,'hips','angry',-.3),1.9),gap=.2,sfx='pop')
L('teyze',2,'Gel gelinim, seni yedek arabanla gezdireceğiz.',TZ,two('gal',a(TZ,330,'wave','sweet',.8),a('genc',790,'wave','happy',-.8)),pre=.2,gap=.2,sfx='whoosh')
L('a',10,'Dolap nerede? Beni geri yolla!',AY,one('kitchen',me(540,'cheeks','sad'),2.0),gap=.2,sfx='squeak')
L('n',2,'Yarın Ayşe hangi dünyaya gitsin? Yorumlara yaz.','n',one('kitchen',me(540,'shrug','happy'),1.35),pre=.15,gap=.6)
for q in B:
    if q['k']: q['gap']*=.6;q['pre']*=.6
    else: q['dur']*=.85
build()
