# BÖLÜM 2 (kullanıcı onayladı, YENİ ŞABLON): herkesin kafasında hesabındaki para yazıyor
# Sesler ses.py ile 1.07x hızlandırılır; spans.json ses klasöründe.
OUT='Ayse_Para_Dunyasi.mp4'
import json,os
SPANS=json.load(open('spans.json'))
load_voices()
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'..','sahne.py')).read())
# ---------- 0) kanca
def hook(am_s,am_a,am_m='sweet',sm='sweet',am='shock'):
    return S('bus',(540,915,1.18),a(R,200,am_s,sm,.8,460,s=.93),a(AY,540,'hold',am,0,rich,y=1530),a(AM,885,am_a,am_m,-.8,9300,s=.93))
L(R,0,'Abla gel, gel, en öne otur. Cam kenarı senin.',R,hook('explain','hold'),gap=.1,sfx='pop')
L(AM,0,'Kızım ayakta kalma, ben kalkarım.',AM,hook('hold','explain'),gap=.1)
L('a',0,'Amca... daha demin ayağıma bastın sen.',AY,CU('bus',a(AY,540,'explain','flat',.7,rich),1.85),gap=.35)
# ---------- 1) kural
L('n',0,'Bu dünyada herkesin kafasının üstünde, hesabında kaç lirası olduğu yazıyor.','n',
  S('street',(540,980,1.02),a('genc',175,'phone','tired',.6,48,prop='phone',s=.92,walkin=-1),a('kadin',540,'hips','sly',0,3250000,s=.95),a('adam',905,'shrug','sad',-.6,7,s=.92,walkin=1)),pre=.15,gap=.15,sfx='whoosh')
L('n',1,'Ve bugün Ayşe bu dünyada.','n',S('street',(540,900,1.35),a(AY,540,'wave','happy',0,37,walkin=-1)),gap=.45)
# ---------- 2) ev
L('a',1,'Anne ya, kafamda bir şey var. Otuz yedi yazıyor.',AY,CU('kitchen',a(AY,540,'one','tired',0,37),1.75),gap=.2,sfx='pop')
def ev(am,ap,nm,np_,nv=182400,av=37,**kw):
    d=S('kitchen',(540,930,1.18),a(AY,300,ap,am,.8,av),a(AN,790,np_,nm,-.8,nv,**kw));d['table']=1;return d
L(AN,0,'Ayın on beşinde otuz yedi lira mı? Yazıklar olsun kızım.',AN,ev('flat','down','angry','hips',walkin=1),pre=.25,gap=.2)
L('a',2,'Anne! Senin kafanda yüz seksen iki bin yazıyor!',AY,ev('shock','point','shock','chest'),gap=.15,sfx='ding')
L(AN,1,'Sus, bağırma! Baban duyacak.',AN,CU('kitchen',a(AN,790,'one','shock',-.6,182400),1.9),gap=.25)
L('a',3,'E dün benden ekmek parası istedin!',AY,ev('angry','shrug','flat','hold'),gap=.45)
L(AN,2,'O ayrı kızım... o ekmek parası.',AN,CU('kitchen',a(AN,790,'explain','sly',-.5,182400),1.9),pre=.35,gap=.5)
# ---------- 3) minibüs
def bus(ay,soz='hold',som='flat',sv=460,extra=None,av=37):
    l=[a(R,190,soz,som,.8,sv,True,s=.95),ay]
    if extra: l.append(extra)
    return S('bus',(540,930,1.18),*l)
L('a',4,'Kaptan, bir kişi uzatır mısın?',AY,bus(a(AY,720,'money','idle',-.8,37,prop='money')),pre=.4,gap=.25,sfx='whoosh')
P(1.5,bus(a(AY,720,'down','sad',-.6,12,old=37,at=.25),'hold','shock'),sfx='slap')
L(R,1,'On iki lira kaldı... Abla sen arkaya geç de moralim bozulmasın.',R,bus(a(AY,800,'hold','sad',-.8,12),'explain','sad'),gap=.35)
TZV=2450000
L(R,2,'Ooo teyzem! Gel, istersen benim koltuğa otur.',R,bus(a(AY,620,'hold','shock',.8,12,s=.95),'explain','happy',extra=a(TZ,900,'hold','sweet',-.8,TZV,walkin=1,s=.93)),pre=.3,gap=.2,sfx='ding',)
L(TZ,0,'Yok evladım, ben ayakta da giderim.',TZ,CU('bus',a(TZ,880,'chest','sweet',-.6,TZV,s=.93),1.9),gap=.2)
def trio(am,ap,av,tm,tp,mm,mp):
    return S('bus',(540,930,1.18),a(AM,185,mp,mm,.8,9300,s=.95),a(AY,540,ap,am,av,12),a(TZ,890,tp,tm,-.8,TZV,s=.93))
L(AM,1,'Olur mu öyle şey! Kızım, teyzene yol ver.',AM,trio('flat','down',-.8,'sweet','hold','angry','point'),gap=.15)
L('a',5,'E ben zaten ayaktayım amca.',AY,trio('flat','shrug',-.8,'idle','hold','angry','hips'),gap=.2)
L(AM,2,'O zaman biraz daha kenarda ayakta dur.',AM,trio('shock','down',-.8,'sly','hold','flat','explain'),gap=.55)
L('a',6,'Dur bir dakika ya... Bunlar bana değil, rakama bakıyor.',AY,CU('bus',a(AY,540,'one','sly',0,12),2.1),pre=.3,gap=.35,sfx='ding')
L('a',7,'Anneciğim, canım annem... bir saatliğine paranı bana yollasana.',AY,
  SPLIT(half('kitchen',a(AN,790,'phone','flat',-.4,182400,prop='phone')),half('bus',a(AY,540,'phone','sweet',.3,12,prop='phone'))),gap=.3,sfx='pop')
L(AN,3,'Bir saat. Bir dakika geçerse terliği yersin.',AN,
  SPLIT(half('kitchen',a(AN,790,'phone','angry',-.3,182400,prop='phone')),half('bus',a(AY,540,'phone','happy',.3,12,prop='phone'))),gap=.3)
# ---------- 4) zengin
P(1.8,CU('bus',a(AY,540,'hips','happy',0,rich,old=12,at=.3),1.7),sfx='boom',big='DIRIRING!')
def lux(rm,rp,mm,mp,am='happy',ap='hips'):
    return S('bus',(540,930,1.18),a(R,195,rp,rm,.8,460,s=.95),a(AY,540,ap,am,0,rich),a(AM,885,mp,mm,-.8,9300,s=.95))
L(R,3,'Hanımefendi! Siz ayakta mısınız? Kalk amca, kalk!',R,lux('shock','point','shock','cheeks'),gap=.12)
L(AM,3,'Kalktım bile. Buyur kızım, sıcacık bıraktım.',AM,lux('sweet','hold','sweet','explain'),gap=.25)
def sit(am,ap,tm,tp): return S('bus',(540,960,1.2),a(AY,350,ap,am,.7,rich,True),a(TZ,780,tp,tm,-.9,TZV,s=.93))
L(TZ,1,'Maşallah, ne güzel kızsın sen. Benim bir oğlan var, mühendis.',TZ,sit('shy','hold','sweet','explain'),gap=.3)
L('a',8,'Oh be. İşte hayat bu.',AY,CU('bus',a(AY,350,'hips','happy',0,rich,True),1.85),gap=.4)
def crowd(am,ap,who=None,**k):
    p=dict(r=('hold','sweet'),m=('hold','sweet'),t=('hold','sweet'))
    if who: p[who]=('explain',k.get('m','sweet'))
    return S('bus',(540,940,1.0),a(R,110,p['r'][0],p['r'][1],.9,460,s=.86),a(AM,970,p['m'][0],p['m'][1],-.9,9300,s=.86),
             a(TZ,800,p['t'][0],p['t'][1],-.8,TZV,s=.84,y=1540),a(AY,430,ap,am,.3,rich,True,y=1570))
L(AM,4,'Kızım, laf açılmışken... elli bin borç versen?',AM,crowd('flat','hold','m',m='sly'),gap=.15,sfx='pop')
L(R,4,'Abla, benim de minibüsün taksidi vardı...',R,crowd('shock','hold','r',m='shy'),gap=.12,sfx='pop')
L(TZ,2,'Düğün bizden, sen bir araba al yeter.',TZ,crowd('shock','cheeks','t',m='happy'),gap=.12,sfx='pop')
L('a',9,'Ya bir durun! Para benim değil!',AY,CU('bus',a(AY,430,'up','shock',0,rich,True),1.5),gap=.3,sfx='gasp')
def call(am,nm): return SPLIT(half('kitchen',a(AN,790,'phone',nm,-.3,prop='phone')),half('bus',a(AY,540,'phone',am,.3,rich,prop='phone')))
L(AN,4,'Süre doldu. Parayı yolla.',AN,call('shock','flat'),pre=.45,gap=.2,sfx='ding')
L('a',10,'Anne ne olur, beş dakika daha!',AY,call('sad','flat'),gap=.3)
L(AN,5,'Terlik.',AN,CU('kitchen',a(AN,790,'hips','angry',0,None),2.1),pre=.3,gap=.5,sfx='slap')
P(1.9,CU('bus',a(AY,540,'down','tired',0,12,old=rich,at=.35),1.7),sfx='squeak')
def poor(am,ap,av,rm,rp,tm,tp,av_=12):
    return S('bus',(540,930,1.18),a(R,195,rp,rm,.8,460,s=.95),a(AY,540,ap,am,av,av_),a(TZ,890,tp,tm,-.8,TZV,s=.93))
L(R,5,'Kalk abla, orası amcanın yeri.',R,poor('sad','hold',-.8,'angry','point','flat','hold'),gap=.25)
L(TZ,3,'Benim oğlan zaten nişanlıydı.',TZ,poor('shock','down',.8,'flat','cross','flat','cross'),gap=.25)
L('a',11,'Teyze, iki dakika önce bekârdı!',AY,poor('angry','shrug',.8,'flat','cross','flat','cross'),gap=.6)
# ---------- 5) son
L(AN,6,'Kızım, hazır elin değmişken şu on iki lirayı da yolla. Faiz.',AN,
  SPLIT(half('kitchen',a(AN,790,'phone','sweet',-.3,182400,prop='phone')),half('street',a(AY,540,'phone','tired',.3,12,prop='phone'))),pre=.4,gap=.3,sfx='pop')
P(1.4,CU('street',a(AY,540,'down','shock',0,0,old=12,at=.15),1.75),sfx='boom')
L('a',12,'Anne!',AY,CU('street',a(AY,540,'up','angry',0,0),1.45),gap=.6)
L('n',2,'Yarın Ayşe hangi dünyaya gitsin? Yorumlara yaz.','n',S('street',(540,900,1.35),a(AY,540,'shrug','happy',0,0)),gap=.7)
for q in B:
    if q['k']: q['gap']*=.6;q['pre']*=.6
    else: q['dur']*=.8
build()
