# BÖLÜM 3: herkesin kafasında şarj yazıyor, sadece dedikoduyla doluyor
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
# kanca
def hk(am,ap,mm,mp,tm,tp): return S('street',(540,930,1.1),a(TZ,200,tp,tm,.8,2,s=.95),a(AY,540,ap,am,0,100,y=1540),a(AN,890,mp,mm,-.8,88,s=.95))
L(TZ,0,'Anlat kız, anlat! Yüzde ikideyim!',TZ,hk('shock','hold','shock','chest','sad','pray'),gap=.1,sfx='pop')
L('a',0,'Teyze, ben daha kimseyi tanımıyorum ki!',AY,hk('shock','shrug','flat','hold','sad','pray'),gap=.1)
L(AN,0,'Uydur o zaman, kadın kapanıyor!',AN,hk('shock','hold','angry','point','closed','down'),gap=.35,sfx='pop')
L('n',0,'Bu dünyada herkesin kafasının üstünde şarjı yazıyor, biten olduğu yerde kapanıyor.','n',
  S('street',(540,980,1.02),a(GC,170,'phone','tired',.6,34,prop='phone',s=.92,walkin=-1),off(KD,540,s=.95),a('adam',910,'explain','happy',-.6,77,s=.92,walkin=1)),pre=.2,gap=.2,sfx='whoosh')
L('n',1,'Ve bugün Ayşe bu dünyada.','n',S('street',(540,900,1.35),a(AY,540,'wave','happy',0,9,walkin=-1)),gap=.4)
# ev
L('a',1,'Anne, kafamda pil var. Yüzde dokuz yazıyor.',AY,one('kitchen',a(AY,540,'one','tired',0,9)),gap=.2,sfx='pop')
L(AN,1,'Dokuz mu? Gece yine kimseyi çekiştirmeden mi yattın?',AN,kit(a(AY,300,'down','flat',.8,9),a(AN,790,'hips','angry',-.8,96,walkin=1)),pre=.2,gap=.2)
L('a',2,'Ne alakası var ya? Şarj aletim nerede?',AY,kit(a(AY,300,'shrug','angry',.8,9),a(AN,790,'hips','flat',-.8,96)),gap=.2)
L(AN,2,'Ne aleti kızım? Git ekmek al, yolda dolarsın.',AN,one('kitchen',a(AN,790,'explain','sly',-.5,96)),gap=.45)
# sokak
def st(ay,kd,gc): return S('street',(540,940,1.05),a(KD,185,kd[0],kd[1],.8,kd[2],s=.95,old=kd[3],at=.6) if len(kd)>3 else a(KD,185,kd[0],kd[1],.8,kd[2],s=.95),ay,
    a(GC,900,gc[0],gc[1],-.8,gc[2],s=.95,old=gc[3],at=.6) if len(gc)>3 else a(GC,900,gc[0],gc[1],-.8,gc[2],s=.95))
L(KD,0,'Duydun mu, fırıncının oğlu nişanı atmış!',KD,st(a(AY,540,'down','tired',-.6,7,y=1540),('explain','sly',81,40),('hold','shock',68,22)),pre=.2,gap=.15,sfx='ding')
L(GC,0,'Yok artık! Anlat anlat, doluyorum!',GC,st(a(AY,540,'down','tired',.6,7,y=1540),('explain','happy',81),('cheeks','happy',95,68)),gap=.2)
L('a',3,'Bana ne fırıncının oğlundan ya.',AY,one('street',a(AY,540,'cross','flat',0,3,old=7,at=.5)),gap=.35,sfx='squeak')
L(KD,1,'Ne duydun, kimi gördün? Boş geldiysen git.',KD,two('street',a(KD,300,'point','angry',.8,81),a(AY,760,'down','tired',-.8,2)),gap=.2)
L('a',4,'Abla... ben hiçbir şey duymadım.',AY,one('street',a(AY,540,'down','sad',-.4,1,old=2,at=.6)),gap=.2)
P(1.9,one('street',off(AY,540,0,old=1,at=.1),1.6),sfx='boom',big='KAPANDI!')
def tz(am,ap,av,tm,tp,**kw): return two('street',a(AY,330,ap,am,.8,av,**kw),a(TZ,780,tp,tm,-.8,64))
L(TZ,1,'Vah yavrum, kapanmış. Senin annen var ya, komşunun tepsisini hâlâ geri vermemiş.',TZ,two('street',off(AY,330),a(TZ,780,'explain','sly',-.8,64,walkin=1)),pre=.3,gap=.15,sfx='whoosh')
L('a',5,'Ne?! Bizim evdeki tepsi mi o?!',AY,tz('shock','cheeks',46,'sly','hold',old=0,at=.15),gap=.3,sfx='ding')
L('a',6,'Dur bir dakika ya... Bu şey dedikoduyla doluyor!',AY,one('street',a(AY,540,'one','sly',0,46),2.0),pre=.35,gap=.35,sfx='ding')
# güç
L('a',7,'Duydun mu? Bakkal amca saçını boyatıyormuş.',AY,two('street',a(AY,330,'explain','sly',.8,72,old=46,at=.8),a(GC,780,'hold','idle',-.8,30)),pre=.3,gap=.15,sfx='pop')
L(GC,1,'Oha! Devam et, sakın durma!',GC,two('street',a(AY,330,'hips','happy',.8,72),a(GC,780,'cheeks','shock',-.8,90,old=30,at=.1)),gap=.3,sfx='ding')
def kal(am,ap,av,old=None):
    extra=dict(old=old,at=.2) if old is not None else {}
    return S('street',(540,940,1.0),a(KD,120,'hold','sweet',.9,70,s=.86),a(GC,965,'hold','happy',-.9,88,s=.86),a(AN,800,'hold','shock',-.8,93,s=.82,y=1545),a(AY,430,ap,am,.3,av,y=1570,**extra))
L('a',8,'Yüzde yüz! Ben bu mahallenin santraliyim!',AY,kal('happy','up',100,72),gap=.45,sfx='boom')
def pair(am,ap,av,tm,tp,tv,**kw): return two('street',a(AY,330,ap,am,.8,av,**kw),a(TZ,780,tp,tm,-.8,tv))
L(TZ,2,'Hadi kızım, bana da bir tane patlat.',TZ,pair('happy','hips',100,'sweet','pray',3),pre=.2,gap=.2,sfx='pop')
L('a',9,'Bak bu bomba. Yetmişlik bir teyze, gizlice zumbaya gidiyormuş.',AY,pair('sly','explain',100,'happy','hold',58),gap=.2)
L(TZ,3,'O teyze benim.',TZ,one('street',a(TZ,780,'cross','flat',-.3,58),2.1),pre=.9,gap=.5,sfx='slap')
L('a',10,'Çok da güzel oynuyormuş ama.',AY,pair('shy','hold',100,'angry','cross',58),pre=.3,gap=.25,sfx='squeak')
L(TZ,4,'Sana bu mahallede bir daha laf yok!',TZ,pair('shock','cheeks',2,'angry','point',58,old=100,at=.7),gap=.35,sfx='boom')
def call(am,nm,av,**kw): return SPLIT(half('kitchen',a(AN,790,'phone',nm,-.3,93,prop='phone')),half('street',a(AY,540,'phone',am,.3,av,prop='phone',**kw)))
L('a',11,'Anne! Acil bir dedikodu lazım!',AY,call('shock','flat',2),gap=.2,sfx='ding')
L(AN,3,'Var bir tane. Ayşe diye bir kız, hâlâ ekmeği almamış.',AN,call('tired','sly',1,old=2,at=1.0),pre=.3,gap=.3)
L('a',12,'Anne, o benim!',AY,call('angry','sly',1),gap=.3)
P(1.6,one('street',off(AY,540,0,old=1,at=.1),1.6),sfx='boom')
L('n',2,'Yarın Ayşe hangi dünyaya gitsin? Yorumlara yaz.','n',S('street',(540,900,1.35),a(AY,540,'shrug','happy',0,5)),pre=.2,gap=.7)
for q in B:
    if q['k']: q['gap']*=.6;q['pre']*=.6
    else: q['dur']*=.85
build()
