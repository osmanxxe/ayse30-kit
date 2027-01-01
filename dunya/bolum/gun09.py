# BÖLÜM 9: okula en geç gelen alkışlanır, erken gelen kapıda ceza bekler (okul kapısı, müdür, öğretmen, bekçi, veli)
OUT='Ayse_Gec_Gelen_Alkis.mp4'
import json,os,random
SPANS=json.load(open('spans.json'))
load_voices()
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'..','sahne.py')).read())
COL.update(adam='ffc9a0',amca='9fd8ff',kadin='ffc2b4',teyze='e9c8ff')
floor=mekan.floor
def cali(c,x,y,s=1.0):
    ell(c,x,y,110*s,80*s,'3f8a4a',5);ell(c,x-60*s,y+20*s,70*s,55*s,'4aa05a',5);ell(c,x+70*s,y+25*s,75*s,55*s,'357a40',5)
def okul(c,b,zil=False):
    c.set_source_rgb(*rgb('a9dcf5'));c.paint();ell(c,900,260,70,70,'fff3a0',0)
    box(c,-60,520,1200,560,'d9a66b',8,8)
    for k in range(5): box(c,20+k*215,600,150,170,'8fd0f0',6,5)
    box(c,300,330,480,180,'b8332c',16,7);text(c,'ATATÜRK İLKOKULU' if False else 'İLKOKUL',540,450,84,'fff1d6')
    box(c,440,790,200,290,'5a3a28',8,6)
    floor(c,1350,'9bc27a','7fa862')
    box(c,0,1080,1080,30,'7b7b7b',0,0)
def cal_bg(c,b):
    okul(c,b);cali(c,110,1150,1.3);cali(c,960,1160,1.4)
BG.update(okul=okul,cal=cal_bg)
AY='ayse';AN='anne';TZ='teyze';AM='amca';AD='adam';KD='kadin'
def p(who,x,pose='down',mood='idle',look=0,s=.9,**kw): return a(who,x,pose,mood,look,s=s,**kw)
def D(loc,*acts,z=1.0,cy=930,**kw): return S(loc,(540,cy,z),*acts,**kw)
def one(who,pose,mood,z=1.7,loc='okul',l=0,**kw): return CU(loc,a(who,540,pose,mood,l,**kw),z)
def say(k,i,cap,who,shot,**kw): L(k,i,cap,who,shot,**kw)
SFX['heart']=np.concatenate([tone(90,45,.16,.9,9),np.zeros(int(.07*SR)),tone(80,40,.2,.7,9),np.zeros(int(.25*SR))])
# kanca: çalıda saklanan kalabalık
say('amca',0,'Çalıya saklanın, beni görmesinler!',AM,D('cal',p(AM,180,'cheeks','shock',.8,s=.9),p(TZ,420,'down','shock',.6,s=.85),p(KD,690,'cheeks','shock',-.6,s=.85),p(AY,930,'hold','shock',-.8)),gap=.08,sfx='boom')
say('teyze',0,'Müdür bey, siz de mi saklanıyorsunuz?',TZ,one(TZ,'point','shock',loc='cal',l=.3),gap=.08,sfx='slap')
say('a',0,'Kimse girmesin, ilk giren kaybeder!',AY,one(AY,'up','shock',z=2.0,loc='cal'),gap=.1,sfx='heart')
say('n',0,'Bu dünyada okula en geç gelen alkışlanıyor, erken gelen kapıda ceza bekliyor.','n',D('okul',p(AD,200,'hold','sad',.6,s=.9),p(AM,560,'point','angry',0,s=.95),p(TZ,880,'cheeks','shock',-.6,s=.9)),pre=.1,gap=.1,sfx='ding')
say('n',1,'Ve bugün Ayşe bu dünyada.','n',one(AY,'wave','happy',z=1.4),gap=.12,sfx='whoosh')
# evde
say('anne',0,'Kızım, sakın erken çıkma! Geç kalmaya bak, geç kalmaya!',AN,D('kitchen',p(AY,330,'down','shock',.7,s=1.0),p(AN,760,'point','angry',-.7,s=1.0),z=1.1),gap=.12,sfx='ding')
say('a',1,'Anne, erken gidersem cezalı mıyım yani?',AY,one(AY,'shrug','shock',z=1.9,loc='kitchen'),gap=.1,sfx='pop')
# kapıda
say('amca',1,'Erkenci misin sen? Kapıda dur bakalım, ceza!',AM,D('okul',p(AY,300,'down','shock',.8,s=1.0),p(AM,760,'point','angry',-.8,s=1.0),z=1.15),pre=.2,gap=.1,sfx='slap')
say('adam',0,'Ben sabah altıdan beri buradayım, kimse bana bakmıyor!',AD,one(AD,'cheeks','sad',z=1.8),gap=.15,sfx='squeak')
say('a',2,'Tamam, ben de gidip saklanayım.',AY,D('cal',p(AY,300,'one','sly',.8,s=1.0),p(KD,760,'up','happy',-.8,s=1.0),z=1.1),pre=.2,gap=.1,sfx='whoosh')
say('kadin',0,'Ayşe, yanıma gelme, yerimizi belli edersin!',KD,one(KD,'point','angry',z=1.7,loc='cal'),gap=.1,sfx='pop')
P(.8,one(AY,'cheeks','shock',z=2.1,loc='cal'),sfx='heart',big='ZİL!')
say('teyze',1,'Siz girmeden ben giremem, bana ceza yazarlar!',TZ,D('cal',p(TZ,250,'hold','shock',.8,s=.95),p(AM,780,'cheeks','shock',-.8,s=.95),z=1.05),pre=.2,gap=.1,sfx='slap')
say('amca',2,'Ben girersem ilk girmiş olurum, önce siz girin!',AM,one(AM,'point','angry',z=1.8,loc='cal'),gap=.12,sfx='boom')
say('n',2,'Saat on iki. Okulda kimse yok.','n',D('okul',p(AD,540,'down','sad',0,s=.9),z=1.0),pre=.4,gap=.3,sfx='ding')
say('a',3,'Dur bir dakika ya... Geri geri girin, kimse ilk girmiş olmaz!',AY,one(AY,'point','sly',z=1.9,loc='cal'),pre=.2,gap=.1,sfx='ding')
say('kadin',1,'Dahice bir fikir bu!',KD,one(KD,'up','happy',z=1.6,loc='cal'),gap=.05,sfx='pop')
P(1.1,D('okul',p(AD,120,'down','shock',-.8,s=.8),p(AM,340,'cheeks','shock',.8,s=.85,y=1500),p(TZ,560,'cheeks','shock',.8,s=.85),p(KD,780,'cheeks','shock',.8,s=.85),p(AY,980,'cheeks','shock',.8,s=.85)),sfx='boom',big='GÜM!')
say('teyze',2,'Herkes geri geri girdi, kapıya sıkıştık!',TZ,D('okul',p(TZ,300,'up','shock',.8,s=1.0),p(AM,740,'cheeks','shock',-.8,s=1.0),z=1.1),gap=.15,sfx='slap')
# akşam
say('n',3,'Akşam beş. Kapıda biri var.','n',D('okul',p(AN,540,'down','idle',0,s=1.0,walkin=1)),pre=.3,gap=.3,sfx='ding')
say('amca',3,'Ve bugünün en geç gelen velisi! Alkışlar!',AM,D('okul',p(AM,200,'up','happy',.8,s=.95),p(AN,540,'cheeks','shock',0,s=1.0),p(TZ,860,'up','happy',-.8,s=.9),p(AD,980,'up','happy',-.8,s=.8)),pre=.2,gap=.1,sfx='clap')
say('anne',1,'Ben sadece kızımı almaya geldim!',AN,one(AN,'cheeks','shock',z=1.8),gap=.2,sfx='squeak')
P(1.0,D('okul',p(AM,300,'hold','happy',.8,s=1.0),p(AN,640,'cheeks','shock',-.6,s=1.0),p(AY,900,'down','flat',-.8,s=.95)),sfx='clap')
say('a',4,'Anne, sen zaten hep geç kalırsın.',AY,one(AY,'shrug','flat',z=1.9),pre=.2,gap=.3,sfx='squeak')
build()
