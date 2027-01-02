# BÖLÜM 10: misafir gelince ev sahibi ağırlanır; misafir yemeği, çayı, bulaşığı yapar (salon, mahalle, mutfak, bulaşık dağı)
OUT='Ayse_Misafir_Dunyasi.mp4'
import json,os,random
SPANS=json.load(open('spans.json'))
load_voices()
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'..','sahne.py')).read())
COL.update(kadin='ffc2b4',amca='9fd8ff',teyze='e9c8ff')
floor=mekan.floor
def tabak(c,x,y,n,s=1.0):
    for k in range(n):
        ell(c,x+(k%3-1)*6*s,y-k*16*s,74*s,16*s,'f4efe2' if k%2 else 'dfe9f0',4)
def bulasik(c,b):
    mekan.kitchen(c,b)
    for x,n,s in((60,14,1.5),(250,9,1.2),(800,16,1.6),(1000,10,1.2),(440,6,1.0),(660,7,1.0)): tabak(c,x,1330,n,s)
    for x in(140,900): box(c,x-60,1080,120,90,'b9bdc4',10,6)
BG['bulasik']=bulasik
AY='ayse';AN='anne';TZ='teyze';AM='amca';KD='kadin'
def p(who,x,pose='down',mood='idle',look=0,s=.9,**kw): return a(who,x,pose,mood,look,s=s,**kw)
def D(loc,*acts,z=1.0,cy=930,**kw): return S(loc,(540,cy,z),*acts,**kw)
def one(who,pose,mood,z=1.75,loc='salon',l=0,**kw): return CU(loc,a(who,540,pose,mood,l,**kw),z)
def say(k,i,cap,who,shot,**kw): L(k,i,cap,who,shot,**kw)
SFX['heart']=np.concatenate([tone(90,45,.16,.9,9),np.zeros(int(.07*SR)),tone(80,40,.2,.7,9),np.zeros(int(.25*SR))])
# kanca: ev sahibi bardağa uzanınca herkes üstüne çullanıyor
say('amca',0,'Ayşe kızım, o bardağa dokunma, rezil oluruz!',AM,D('salon',p(TZ,140,'up','shock',.8,s=.9,prop='tepsi'),p(AM,400,'point','angry',.8,s=.95),p(AY,680,'hold','shock',-.8,s=1.0),p(KD,930,'cheeks','shock',-.8,s=.9)),gap=.08,sfx='boom')
say('teyze',0,'Ev sahibi bulaşık yıkarsa misafir yüzsüz olur!',TZ,one(TZ,'point','angry',z=1.7),gap=.08,sfx='slap')
say('a',0,'Ben sadece su dolduracaktım!',AY,one(AY,'up','shock',z=2.0),gap=.1,sfx='heart')
say('n',0,'Bu dünyada misafir gelince ev sahibi ağırlanıyor. Yemeği, çayı, bulaşığı misafir yapıyor.','n',D('salon',p(AY,540,'down','flat',0,s=1.0),p(TZ,170,'hold','happy',.8,s=.85,prop='tepsi'),p(AM,900,'hold','happy',-.8,s=.85)),pre=.1,gap=.1,sfx='ding')
say('n',1,'Ve bugün Ayşe bu dünyada.','n',one(AY,'wave','happy',z=1.4),gap=.12,sfx='whoosh')
# mutfakta anne
say('anne',0,'Kızım, akşama Hacer gelecek. Geçen sefer ekmeği tost yaptı, üç gün aç kaldık!',AN,D('kitchen',p(AY,330,'down','shock',.7,s=1.0),p(AN,760,'cheeks','shock',-.7,s=1.0),z=1.1),gap=.12,sfx='slap')
say('a',1,'O zaman akşam yemeğini kim pişirsin?',AY,one(AY,'shrug','shock',z=1.9,loc='kitchen'),gap=.1,sfx='pop')
say('anne',1,'Nermin Teyze\'yi kapmak lazım. Ama bütün mahalle peşinde!',AN,one(AN,'point','angry',z=1.8,loc='kitchen'),gap=.12,sfx='ding')
# mahalle: kapışma
say('kadin',0,'Nermin\'ciğim, bize misafir gel, sana halı vereyim!',KD,D('street',p(TZ,540,'hold','happy',-.3,s=1.0),p(KD,190,'up','happy',.8,walkin=-1,s=.95),p(AM,880,'point','angry',-.8,s=.95)),pre=.2,gap=.1,sfx='whoosh')
say('amca',1,'Ben halıyla birlikte dükkanı da veririm!',AM,D('street',p(KD,140,'cross','angry',.8,s=.85),p(TZ,420,'hold','shock',.3,s=.95),p(AM,700,'up','shock',-.7,walkin=1,s=.95),p(AN,960,'cheeks','shock',-.8,s=.85)),gap=.1,sfx='slap')
say('teyze',1,'Kapışmayın çocuklar, ben en iyi teklife giderim!',TZ,one(TZ,'explain','happy',z=1.7,loc='street'),gap=.15,sfx='pop')
P(.7,one(AY,'cheeks','shock',z=2.0,loc='street'),sfx='heart')
say('a',2,'Dur bir dakika ya... Teyzeciğim, bu akşam bize gel, yarın ben sana misafir olurum, bulaşığın hepsi bende!',AY,one(AY,'point','sly',z=1.9,loc='street'),pre=.2,gap=.1,sfx='ding')
say('teyze',2,'Anlaştık kızım! Yarın sabah altıda kapıdasın!',TZ,one(TZ,'up','happy',z=1.7,loc='street'),gap=.08,sfx='pop')
say('kadin',1,'Bu hile! Bulaşıkçı vermek yasak!',KD,D('street',p(KD,200,'up','angry',.8,s=.95),p(TZ,520,'up','happy',.3,s=1.0),p(AY,780,'hold','happy',-.5,s=1.0),p(AM,990,'cheeks','shock',-.8,s=.85)),gap=.1,sfx='slap')
B[-1]['big']='HİLE!'
# akşam
say('n',2,'Akşam sekiz. Mutfakta Nermin Teyze, yanında Hacer.','n',D('kitchen',p(TZ,380,'explain','happy',.8,s=1.0,prop='tepsi'),p(KD,780,'cheeks','shock',-.8,s=1.0,prop='ekmek'),z=1.1),pre=.3,gap=.25,sfx='ding')
say('kadin',2,'Ekmeği dilimledim ama biraz tost oldu.',KD,one(KD,'shrug','sad',z=1.8,loc='kitchen',prop='ekmek'),gap=.2,sfx='squeak')
say('anne',2,'Kızım, sen bir lokma al da yarın gücün olsun.',AN,D('salon',p(AN,230,'hold','happy',.8,s=.95),p(AY,560,'down','happy',-.3,s=1.0),p(AM,880,'up','happy',-.8,s=.9),z=1.05),gap=.15,sfx='clap')
say('a',3,'Ne kadar çok olabilir ki?',AY,one(AY,'shrug','happy',z=1.9),gap=.2,sfx='pop')
say('n',3,'Ertesi sabah, altı.','n',D('street',p(AY,300,'down','tired',.5,s=1.0,walkin=1)),pre=.3,gap=.25,sfx='ding')
say('teyze',3,'Hoş geldin kızım! Dün gece bizde kırk kişi vardı. Bulaşığa kimse dokunmadı, misafir geliyor ya!',TZ,D('bulasik',p(TZ,780,'point','happy',-.5,s=1.0),p(AY,300,'cheeks','shock',.6,s=1.0),z=1.0),pre=.2,gap=.2,sfx='boom')
P(1.0,D('bulasik',p(AY,540,'cheeks','shock',0,s=1.0),z=1.0),sfx='heart',big='KIRK KİŞİLİK!')
say('a',4,'Bari önce bir çay içeyim.',AY,one(AY,'pray','sad',z=1.9,loc='bulasik'),pre=.2,gap=.25,sfx='squeak')
say('teyze',4,'Çayı da sen demle kızım, misafir sensin!',TZ,D('bulasik',p(TZ,780,'one','happy',-.6,s=1.0),p(AY,300,'down','flat',.6,s=1.0),z=1.0),gap=.3,sfx='ding')
P(1.0,D('bulasik',p(AY,540,'cheeks','shock',0,s=1.0),z=1.0),sfx='boom')
build()
