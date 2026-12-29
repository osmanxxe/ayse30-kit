# BÖLÜM: altın hariç sarı olan her şey servet (yalnız Ayşe + anne)
OUT='Ayse_Sari_Dunyasi.mp4'
import json,os,random
SPANS=json.load(open('spans.json'))
load_voices()
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'..','sahne.py')).read())
def bilezik(c,x,y,r=34):
    for col,w in(('2a2230',17),('f0c02c',9)):
        c.new_path();c.arc(x,y,r,0,6.2832);c.set_source_rgb(*rgb(col));c.set_line_width(w);c.stroke()
def mutfak(c,b):
    mekan.kitchen(c,b)
    line(c,[(-200,330),(540,375),(1280,330)],6)
    for k,x in enumerate((140,330,520,710,900)):
        y=352+22*(1-abs(x-540)/600)
        box(c,x-48,y+40,96,120,('e8948a','9fc4d6','f2efe6','a9cba0','c9a9e0')[k],14,5);bilezik(c,x,y+28,30)
def kasa(c,b):
    c.set_source_rgb(*rgb('6d747e'));c.paint()
    box(c,90,330,900,1260,'3b4049',40,14);box(c,150,400,780,1120,'252932',20,8)
    for x in(130,950):
        for y in range(380,1560,170): ell(c,x,y,18,18,'aab0ba',5)
    for y in(720,1000):
        box(c,150,y,780,22,'555b66',4,4)
        for x in(230,330,780,860): ell(c,x,y-34,44,32,'ffd92e',6)
    text(c,'KASA',540,372,60,'f6ecd2')
    mekan.floor(c,1500,'3b4049','2a2e36')
BG['mutfak']=mutfak;BG['kasa']=kasa
AY='ayse';AN='anne'
def ay(p='down',m='idle',x=320,l=.7,**kw): return a(AY,x,p,m,l,**kw)
def an(p='down',m='idle',x=770,l=-.7,**kw): return a(AN,x,p,m,l,**kw)
def W2(*acts,loc='mutfak',z=1.06,**kw): return S(loc,(540,900,z),*acts,**kw)
def one(who,p,m,z=1.75,loc='mutfak',l=0,x=540,**kw): return CU(loc,a(who,x,p,m,l,**kw),z)
SFX['heart']=np.concatenate([tone(90,45,.16,.9,9),np.zeros(int(.07*SR)),tone(80,40,.2,.7,9),np.zeros(int(.25*SR))])
LIM=dict(prop='limon')
def Y(i,cap,shot,**kw): L('anne',i,cap,AN,shot,**kw)
def Y2(i,cap,shot,**kw): L('anne2',i,cap,AN,shot,**kw)
def Z(i,cap,shot,**kw): L('a',i,cap,AY,shot,**kw)
def Z2(i,cap,shot,**kw): L('a2',i,cap,AY,shot,**kw)
# kanca
Y(0,'Sakın sıkma! O limon bizim araba parası!',W2(ay('hold','shock',**LIM),an('point','shock')),gap=.1,sfx='boom')
P(1.0,one(AY,'hold','flat',z=2.0,**LIM),sfx='whoosh',big='AZ ÖNCE')
L('n',0,'Bu dünyada altın hariç, sarı olan her şey servet.','n',W2(ay('wave','happy'),an('hold','happy',**LIM),z=1.0),gap=.15,sfx='ding')
L('n',1,'Ve bugün Ayşe bu dünyada.','n',one(AY,'wave','happy',z=1.4),gap=.15)
Z(0,'Anne, alt tarafı salataya limon sıkacaktım.',W2(ay('hold','happy',**LIM),an('cross','shock')),gap=.1)
Y(1,'Salataya mı? Sen çıldırdın mı kızım?',one(AN,'cheeks','shock',z=1.8),gap=.15,sfx='clap')
Z(1,'Limon çok pahalıysa al sana altın bilezik.',W2(ay('one','happy'),an('cross','flat')),gap=.15)
Y(2,'O bileziği ben mandal niyetine kullanıyorum.',S('mutfak',(540,640,1.25),ay('down','shock'),an('point','flat')),gap=.25,sfx='squeak')
# yumurta
Z2(0,'O zaman biz zenginiz! Dolapta on tane yumurta sarısı var!',one(AY,'up','happy',z=1.6),pre=.15,gap=.15,sfx='ding')
Y2(0,'Vardı. Baban sabah menemen yaptı. Bir yıllık maaşı ekmek banıp yedi.',W2(ay('cheeks','shock'),an('explain','sad')),gap=.2,sfx='squeak')
# dişler
Z2(1,'Anne... benim dişlerim de biraz sarı.',one(AY,'one','happy',z=2.3),pre=.2,gap=.25,sfx='pop')
Y2(1,'Aç bakayım ağzını!',W2(ay('down','shock',x=400),an('point','shock',x=680),z=1.3),gap=.15,sfx='whoosh')
Y2(2,'Maşallah! Bugünden sonra diş fırçalamak yasak!',one(AN,'up','happy',z=1.8),gap=.15,sfx='ding')
Z2(2,'Iyy! Anne ya!',one(AY,'cross','angry',z=2.0),gap=.25)
# ceket
Y(3,'Ayşe... senin ceketin sarı.',one(AN,'down','shock',z=2.4,l=-.5),pre=.5,gap=.3,sfx='boom')
Z(2,'Anne, niye ceketime öyle bakıyorsun?',one(AY,'shrug','shock',z=1.8,l=.6),gap=.15,sfx='heart')
Y(4,'Canım yavrum, güzel kızım, çıkar onu.',W2(ay('cross','shock',x=300),an('explain','happy',x=690,walkin=1),z=1.15),gap=.15)
Z(3,'Çıkarmam! Üşürüm ben!',one(AY,'cross','angry',z=1.9),gap=.15,sfx='slap')
Y(5,'Çıkarmıyorsan sen de kasaya gireceksin.',W2(ay('cross','shock'),an('point','angry')),gap=.2)
P(.8,one(AY,'down','shock',loc='kasa',z=1.1),sfx='boom',big='ÇAT!')
Z(4,'Anne, ben senin evladınım!',one(AY,'up','sad',loc='kasa',z=1.35),gap=.15)
Y(6,'Artık evladım değilsin, yatırımımsın.',S('kasa',(540,930,1.08),ay('down','sad',x=420),an('hips','happy',x=800)),gap=.3,sfx='ding')
# limon kayıyor
Z(5,'Anne, limon elimden kayıyor!',one(AY,'hold','shock',loc='kasa',z=1.6,**LIM),pre=.3,gap=.08,sfx='boom')
Y(7,'Tut! Sakın düşürme! Nefes bile alma!',S('kasa',(540,930,1.08),ay('hold','shock',x=420,**LIM),an('cheeks','shock',x=800)),gap=.1)
P(.8,one(AY,'hold','shock',loc='kasa',z=2.2,**LIM),sfx='heart')
P(.7,one(AN,'cheeks','shock',loc='kasa',z=2.4),sfx='heart')
P(1.2,one(AY,'hold','shock',loc='kasa',z=1.7,**LIM),sfx='slap',big='FIŞŞŞ!')
P(1.0,one(AY,'hold','flat',loc='kasa',z=1.7,**LIM))
Y(8,'Sıktın... arabayı salataya sıktın.',one(AN,'cheeks','sad',z=1.9),pre=.2,gap=.2,sfx='squeak')
Y(9,'Gel buraya!',W2(ay('cheeks','shock',x=300),an('up','angry',x=730,prop='terlik'),z=1.05),gap=.08,sfx='boom')
Z(6,'Dur! Terlik sarı! Atarsan bir ev gider!',W2(ay('up','shock',x=300),an('up','angry',x=730,prop='terlik')),gap=.35,sfx='whoosh')
Y(10,'Doğru, terliğe yazık. Neyse ki altın beş para etmiyor.',W2(ay('down','happy',x=300),an('up','happy',x=730,prop='kulce')),pre=.3,gap=.15,sfx='ding')
Z(7,'Anne, külçe atılır mı?!',one(AY,'cheeks','shock',z=2.0),gap=.1,sfx='boom')
Y(11,'Ne var? Beş kuruşluk şey.',one(AN,'up','sly',z=1.55,prop='kulce'),pre=.15,gap=.15)
P(1.0,one(AY,'cheeks','shock',z=1.3),sfx='clap',big='GÜM!')
P(1.6,W2(ay('down','flat',x=260),an('hips','sly',x=780),z=1.0),sfx='boom')
for q in B:
    if q['k']: q['gap']*=.8;q['pre']*=.8
_frame=frame;_mix=mix
def _idx():
    s=next(i for i,b in enumerate(B) if b['k']=='a' and b['i']==5)
    e=next(i for i,b in enumerate(B) if b.get('big')=='FIŞŞŞ!')
    return s,e
def frame(n):
    arr=np.array(_frame(n),copy=True);t=n/FPS;s,e=_idx()
    tense=B[s]['t0']<=t<B[e]['t0'];squirt=B[e]['t0']<=t<B[e]['t1']
    if not(tense or squirt): return arr
    surf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=arr);c=C.Context(surf)
    if tense:
        c.set_source_rgba(.85,.1,.08,.3+.45*max(0,math.sin(t*9)));c.set_line_width(48);c.rectangle(0,0,W,H);c.stroke()
    else:
        u=t-B[e]['t0'];r=random.Random(4)
        for k in range(70):
            ang=r.uniform(0,6.283);v=r.uniform(250,900);d=min(u,.9)*v
            ell(c,540+math.cos(ang)*d,880+math.sin(ang)*d+380*u*u,r.uniform(9,30),r.uniform(9,30),'ffe44a',4)
        text(c,'FIŞŞŞ!',540,330,150,'ffffff',30)
    surf.flush();return arr
def mix():
    _mix()
    w=wave.open('mix.wav','rb');m=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32767;w.close()
    s,e=_idx();t=t0=B[s]['t0'];end=B[e]['t0']
    while t<end-.2:
        y=SFX['heart'];i=int(t*SR);j=min(len(m),i+len(y));m[i:j]+=y[:j-i]*.4
        t+=.8-.45*(t-t0)/(end-t0)
    w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(m,-.98,.98)*32767).astype(np.int16).tobytes());w.close()
build()
