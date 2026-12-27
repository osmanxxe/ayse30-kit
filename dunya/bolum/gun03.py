# BÖLÜM 3 (v2, gerilim+komedi): herkesin kafasında şarj yazıyor, sadece dedikoduyla doluyor
OUT='Ayse_Sarj_Dunyasi.mp4'
import json,os
SPANS=json.load(open('spans.json'))
load_voices()
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'..','sahne.py')).read())
COL.update(kadin='ffc2b4',genc='9fd8ff')
TZ='teyze';AN='anne';AY='ayse';KD='kadin';GC='genc'
def bub(c,A,bk,t,cam=None):
    """pil göstergesi"""
    if A.get('val') is None: return
    v=A['val'];old=A.get('old');x=A['x'];age=9;delta=None
    if A.get('walkin') and t-bk['t0']<1.3: x+=A['walkin']*430*(1-smooth((t-bk['t0'])/1.3))
    if old is not None:
        u=t-bk['t0']-A.get('at',.35)
        if u<0: v=old
        else: v=int(round(old+(A['val']-old)*smooth(u/.9)));delta=A['val']-old;age=u
    s=.95*A['s'];hy=A['y']-985*A['s']
    if cam: m=(540-185*cam[2]*.95)/cam[2];x=max(cam[0]-m,min(cam[0]+m,x))
    col='e0453c' if v<20 else ('eda93a' if v<60 else '3fae66')
    k=1+(.28*max(0,1-age/.45) if age<.45 else 0)
    if v<10: k*=1+.06*math.sin(t*11)
    c.save();c.translate(x,hy);c.scale(s*k,s*k)
    insan.poly(c,[(-22,30),(22,30),(0,66)],col,6) if hasattr(insan,'poly') else None
    insan.box(c,-150,-52,286,100,'f6f1e6',26,7);insan.box(c,136,-24,24,44,'f6f1e6',8,6)
    if v>0: insan.box(c,-138,-40,max(14,262*v/100),76,col,16,0 if v<8 else 3)
    insan.text(c,'%'+str(v),-6,20,58,'ffffff',12)
    c.restore()
    if delta and age<1.3: insan.text(c,f"{delta:+}",x+110*s,hy-70*s-age*45,56*s,'7ee08f' if delta>0 else 'ff6b61',11)
def off(who,x,v=0,**kw): return a(who,x,'down','closed',0,v,tilt=.24,**kw)
def two(loc,l,r,cam=(540,930,1.18),**kw): return S(loc,cam,l,r,**kw)
def one(loc,act,z=1.75): return CU(loc,act,z)
def kit(ay,an): d=two('kitchen',ay,an);d['table']=1;return d
SFX['heart']=np.concatenate([tone(90,45,.16,.9,9),np.zeros(int(.07*SR)),tone(80,40,.2,.7,9),np.zeros(int(.25*SR))])
SFX['tick']=np.concatenate([tone(1900,1700,.05,.3,30),np.zeros(int(.4*SR)),tone(1400,1300,.05,.3,30)])
def ring(av,am='shock',ap='cheeks',tm='angry',tp='point',old=None,z=1.0):
    kw=dict(old=old,at=.1) if old is not None else {}
    return S('street',(540,940,z),a(KD,110,'cross','angry',.9,70,s=.86),a(GC,975,'cross','flat',-.9,88,s=.86),a(TZ,815,tp,tm,-.8,58,s=.9,y=1545),a(AY,400,ap,am,.3,av,y=1570,**kw))
def cu(v,am,old=None,z=2.0,ap='cheeks'):
    kw=dict(old=old,at=.05) if old is not None else {}
    return one('street',a(AY,540,ap,am,0,v,**kw),z)
def pair(am,ap,av,tm,tp,tv,**kw): return two('street',a(AY,330,ap,am,.8,av,**kw),a(TZ,780,tp,tm,-.8,tv))
def call(am,nm,av,**kw): return SPLIT(half('kitchen',a(AN,790,'phone',nm,-.3,93,prop='phone')),half('street',a(AY,540,'phone',am,.3,av,prop='phone',**kw)))
# 0) kanca: en tehlikeli an
L('teyze2',0,'Kim söyledi sana o zumbayı? İsim ver!',TZ,one('street',a(TZ,780,'point','angry',-.3,58),2.1),gap=.1,sfx='boom')
L('a2',0,'Yüzde üç! Biri bana bir şey anlatsın, ne olur!',AY,ring(3),gap=.1,sfx='tick')
P(.7,cu(2,'shock',3),sfx='heart')
P(.9,cu(1,'shock',2,2.3),sfx='heart')
P(1.0,one('kitchen',a(AY,540,'down','tired',0,9),1.6),sfx='boom',big='BU SABAH')
L('n',0,'Bu dünyada herkesin kafasının üstünde şarjı yazıyor, biten olduğu yerde kapanıyor.','n',
  S('street',(540,980,1.02),a(GC,170,'phone','tired',.6,34,prop='phone',s=.92,walkin=-1),off(KD,540,s=.95),a('adam',910,'explain','happy',-.6,77,s=.92,walkin=1)),pre=.15,gap=.15,sfx='whoosh')
L('n',1,'Ve bugün Ayşe bu dünyada.','n',S('street',(540,900,1.35),a(AY,540,'wave','happy',0,9,walkin=-1)),gap=.3)
# 1) ev
L('a',1,'Anne, kafamda pil var. Yüzde dokuz yazıyor.',AY,one('kitchen',a(AY,540,'one','tired',0,9)),gap=.15,sfx='pop')
L(AN,1,'Dokuz mu? Gece yine kimseyi çekiştirmeden mi yattın?',AN,kit(a(AY,300,'down','flat',.8,9),a(AN,790,'hips','angry',-.8,96,walkin=1)),pre=.15,gap=.15)
L('a',2,'Ne alakası var ya? Şarj aletim nerede?',AY,kit(a(AY,300,'shrug','angry',.8,8,old=9),a(AN,790,'hips','flat',-.8,96)),gap=.15,sfx='tick')
L(AN,2,'Ne aleti kızım? Git ekmek al, yolda dolarsın.',AN,one('kitchen',a(AN,790,'explain','sly',-.5,96)),gap=.3)
# 2) sokak: tükeniş
def st(ay,kd,gc): return S('street',(540,940,1.05),a(KD,185,kd[0],kd[1],.8,kd[2],s=.95),ay,a(GC,900,gc[0],gc[1],-.8,gc[2],s=.95))
L(KD,0,'Duydun mu, fırıncının oğlu nişanı atmış!',KD,st(a(AY,540,'down','tired',-.6,7,y=1540),('explain','sly',81),('hold','shock',68)),pre=.15,gap=.1,sfx='ding')
L(GC,0,'Yok artık! Anlat anlat, doluyorum!',GC,st(a(AY,540,'down','tired',.6,6,y=1540),('explain','happy',81),('cheeks','happy',95)),gap=.15)
L('a',3,'Bana ne fırıncının oğlundan ya.',AY,cu(5,'flat',6,1.75,'cross'),gap=.2,sfx='tick')
L(KD,1,'Ne duydun, kimi gördün? Boş geldiysen git.',KD,two('street',a(KD,300,'point','angry',.8,81),a(AY,760,'down','tired',-.8,4)),gap=.15)
L('a',4,'Abla... ben hiçbir şey duymadım.',AY,cu(3,'sad',4,1.9,'down'),gap=.1,sfx='heart')
P(.7,cu(2,'sad',3,2.1,'down'),sfx='heart')
P(.8,cu(1,'tired',2,2.3,'down'),sfx='heart')
P(1.3,one('street',off(AY,540,0,old=1,at=.1),1.6),sfx='boom',big='KAPANDI!')
# 3) kurtuluş
L(TZ,1,'Vah yavrum, kapanmış. Senin annen var ya, komşunun tepsisini hâlâ geri vermemiş.',TZ,two('street',off(AY,330),a(TZ,780,'explain','sly',-.8,64,walkin=1)),pre=.2,gap=.1,sfx='whoosh')
L('a',5,'Ne?! Bizim evdeki tepsi mi o?!',AY,pair('shock','cheeks',46,'sly','hold',64,old=0,at=.15),gap=.2,sfx='ding')
L('a',6,'Dur bir dakika ya... Bu şey dedikoduyla doluyor!',AY,cu(46,'sly',None,2.0,'one'),pre=.25,gap=.25,sfx='ding')
L('a',7,'Duydun mu? Bakkal amca saçını boyatıyormuş.',AY,two('street',a(AY,330,'explain','sly',.8,72,old=46,at=.8),a(GC,780,'hold','idle',-.8,30)),pre=.2,gap=.1,sfx='pop')
L(GC,1,'Oha! Devam et, sakın durma!',GC,two('street',a(AY,330,'hips','happy',.8,72),a(GC,780,'cheeks','shock',-.8,90,old=30,at=.1)),gap=.2,sfx='ding')
L('a',8,'Yüzde yüz! Ben bu mahallenin santraliyim!',AY,S('street',(540,940,1.0),a(KD,120,'hold','sweet',.9,70,s=.86),a(GC,965,'hold','happy',-.9,88,s=.86),a(AN,800,'hold','shock',-.8,93,s=.82,y=1545),a(AY,430,'up','happy',.3,100,y=1570,old=72,at=.2)),gap=.3,sfx='boom')
# 4) büyük hata
L(TZ,2,'Hadi kızım, bana da bir tane patlat.',TZ,pair('happy','hips',100,'sweet','pray',3),pre=.15,gap=.15,sfx='pop')
L('a',9,'Bak bu bomba. Yetmişlik bir teyze, gizlice zumbaya gidiyormuş.',AY,pair('sly','explain',100,'happy','hold',58),gap=.1)
P(.8,one('street',a(TZ,780,'hold','flat',-.3,58),1.9),sfx='heart')
P(.8,one('street',a(TZ,780,'hold','flat',-.3,58),2.4),sfx='heart')
L(TZ,3,'O teyze benim.',TZ,one('street',a(TZ,780,'cross','angry',0,58),2.6),gap=.3,sfx='boom')
L('a',10,'Çok da güzel oynuyormuş ama.',AY,pair('shy','hold',100,'angry','cross',58),pre=.2,gap=.15,sfx='squeak')
L(TZ,4,'Sana bu mahallede bir daha laf yok!',TZ,ring(60,'shock','cheeks','angry','point',old=100),gap=.2,sfx='boom')
P(1.1,ring(30,old=60,z=1.12),sfx='tick',big='SESSİZLİK...')
L('teyze2',0,'Kim söyledi sana o zumbayı? İsim ver!',TZ,one('street',a(TZ,780,'point','angry',-.3,58),2.2),gap=.1,sfx='heart')
L('a2',0,'Yüzde üç! Biri bana bir şey anlatsın, ne olur!',AY,ring(3,old=30),gap=.15,sfx='tick')
L('a',11,'Anne! Acil bir dedikodu lazım!',AY,call('shock','flat',2),gap=.15,sfx='heart')
# 5) final
L('anne2',0,'Var bir tane... ama senin hakkında. Otur istersen.',AN,call('shock','sly',1,old=2,at=.3),pre=.3,gap=.1,sfx='heart')
P(.8,cu(1,'shock',None,2.2),sfx='heart')
L('anne2',1,'Bu akşam seni istemeye geliyorlar.',AN,one('kitchen',a(AN,790,'phone','sly',-.3,93,prop='phone'),2.0),gap=.15,sfx='tick')
L('a2',1,'Ne?! Kim istemeye geliyor?!',AY,cu(500,'shock',1,1.6,'up'),gap=.2,sfx='boom')
P(.8,cu(500,'shock',None,2.0),sfx='heart')
L('anne2',2,'Teyzenin oğlu.',AN,one('kitchen',a(AN,790,'phone','happy',-.3,93,prop='phone'),2.3),gap=.3,sfx='ding')
L('teyze2',1,'Merhaba gelinim. Artık zumbaya beraber gideriz.',TZ,two('street',a(AY,330,'cheeks','shock',.8,500),a(TZ,780,'wave','sweet',-.8,100,walkin=1)),pre=.2,gap=.2,sfx='whoosh')
L('a2',2,'Anne... kapat beni. Ne olur kapat.',AY,call('sad','happy',500),gap=.2)
P(1.5,one('street',off(AY,540,0,old=500,at=.1),1.6),sfx='boom',big='KAPATTI!')
L('n',2,'Yarın Ayşe hangi dünyaya gitsin? Yorumlara yaz.','n',S('street',(540,900,1.35),a(AY,540,'shrug','happy',0,5)),pre=.15,gap=.6)
for q in B:
    if q['k']: q['gap']*=.6;q['pre']*=.6
    else: q['dur']*=.85
build()
