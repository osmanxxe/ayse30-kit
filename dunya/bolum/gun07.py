# BÖLÜM: altın hariç sarı olan her şey servet (kalabalık: kuyumcu, teyze, amca, kadın, anne)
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
floor=mekan.floor
def kuyumcu(c,b):
    c.set_source_rgb(*rgb('dccbe8'));c.paint()
    for y in (690,880):
        box(c,-60,y,1200,26,'7a5a8c',6,5)
        for k in range(8): bilezik(c,20+k*150+(y%70),y-20-(k%3)*8,30)
    box(c,230,330,620,130,'5a3f6e',24,7);text(c,'KUYUMCU',540,420,80,'f6ecd2')
    box(c,300,490,480,100,'f4eee0',16,6);text(c,'ALTIN KİLOSU 5 TL',540,556,44,'3b3049')
    floor(c,1350,'b9a58f','a08a74')
    r=random.Random(7)
    for k in range(46): bilezik(c,r.uniform(-20,260),r.uniform(1400,1600),28)
    for k in range(5): box(c,830+(k%2)*40,1500-k*55,220,58,'f0c02c',8,6)
def tezgah(c,x=540,y=1330):
    box(c,790,1130,430,320,'8a6aa0',14,7);box(c,770,1090,470,50,'e9dcc0',12,6)
mekan.table=tezgah
BG['kuyumcu']=kuyumcu
COL.update(adam='ffc9a0',amca='9fd8ff',kadin='ffc2b4',teyze='e9c8ff')
AD='adam'
def D(*acts,z=1.0,**kw):
    d=S('kuyumcu',(540,930,z),*acts,**kw);d['table']=1;return d
def p(who,x,pose='down',mood='idle',look=0,s=.9,**kw): return a(who,x,pose,mood,look,s=s,**kw)
def usta(po='down',mo='flat',x=930,**kw): return p(AD,x,po,mo,-.8,**kw)
def q(who,po,mo,z=1.75,**kw): return one(who,po,mo,z=z,loc='kuyumcu',**kw)
def say(k,i,cap,who,shot,**kw): L(k,i,cap,who,shot,**kw)
def crowd(ay='hold',am='shock',**kw):
    return D(p('teyze',90,'point','happy',.8,s=.82),p('amca',260,'up','shock',.6,s=.82),p(AY,450,ay,am,.2,**kw),p('kadin',640,'point','happy',-.6,s=.82),usta('up','shock'))
# kanca
say('adam',1,'Kepengi indirin! Dükkanda limon var!',AD,crowd(**LIM),gap=.1,sfx='boom')
P(.9,q(AY,'hold','shock',z=2.0,**LIM),sfx='whoosh',big='AZ ÖNCE')
say('n',0,'Bu dünyada altın hariç, sarı olan her şey servet.','n',W2(ay('wave','happy'),an('hold','happy',**LIM),z=1.0),gap=.1,sfx='ding')
say('n',1,'Ve bugün Ayşe bu dünyada.','n',one(AY,'wave','happy',z=1.4),gap=.1)
say('a',0,'Anne, alt tarafı salataya limon sıkacaktım.',AY,W2(ay('hold','happy',**LIM),an('cross','shock')),gap=.1)
say('anne',0,'Sakın sıkma! O limon bizim araba parası!',AN,one(AN,'cheeks','shock',z=1.8),gap=.1,sfx='slap')
say('a3',0,'Madem bu kadar pahalı, ben de gider satarım!',AY,W2(ay('up','happy',walkin=-1),an('point','shock')),gap=.15,sfx='whoosh')
# kuyumcu
say('a3',1,'Abi, bu altınlar kaç para eder?',AY,D(p(AY,430,'one','happy',.8,walkin=-1,s=1.0),usta('cross','flat',x=850,s=1.0),z=1.05),pre=.2,gap=.15,sfx='ding')
say('adam',0,'Altın mı? Ablacım, ben onunla kapıyı tutuyorum.',AD,q(AD,'explain','happy'),gap=.2,sfx='squeak')
say('a3',2,'Peki... bu kaç para?',AY,D(p(AY,430,'hold','sly',.8,s=1.0,**LIM),usta('down','flat',x=850,s=1.0),z=1.2),pre=.2,gap=.15)
P(.9,q(AD,'cheeks','shock',z=2.4),sfx='heart')
# açık artırma
say('teyze',0,'Kızım bana sat, bir daire veriyorum!','teyze',D(p(AY,450,'hold','shock',-.8,**LIM),p('teyze',190,'point','happy',.8,walkin=-1),usta('cheeks','shock')),gap=.1,sfx='boom')
say('amca',0,'İki daire! Emekli ikramiyem de senin!','amca',D(p('teyze',110,'down','angry',.8,s=.85),p(AY,420,'hold','shock',.6,**LIM),p('amca',690,'up','shock',-.7,walkin=1,s=.85),usta('cheeks','shock')),gap=.1,sfx='slap')
say('kadin',0,'Ben daha fazlasını veriyorum: kocamı!','kadin',D(p('teyze',80,'cross','shock',.8,s=.8),p('kadin',270,'up','happy',.7,walkin=-1,s=.85),p(AY,480,'hold','shock',-.7,**LIM),p('amca',690,'down','shock',-.7,s=.8),usta('down','shock')),gap=.1,sfx='pop')
say('a3',3,'Kocanı ne yapayım abla?!',AY,q(AY,'shrug','shock'),gap=.2,sfx='squeak')
P(.6,D(p('teyze',300,'point','angry',.8),p(AY,480,'hold','shock',0,**LIM),p('amca',660,'point','angry',-.8),usta('cheeks','shock')),sfx='slap')
P(.6,D(p('amca',260,'up','angry',.8),p(AY,450,'up','shock',0,**LIM),p('kadin',620,'point','angry',-.8),p('teyze',790,'up','angry',-.8)),sfx='slap',big='KAPIŞMA!')
# elektrik
P(1.1,crowd('down','shock'),sfx='boom',big='CIZZZ!')
say('a3',4,'Limonum! Limonum gitti!',AY,q(AY,'cheeks','shock',z=2.0),gap=.2,sfx='heart')
say('teyze',1,'Amca aldı! Baksanıza, cebi şişmiş!','teyze',D(p('teyze',270,'point','angry',.8,s=1.0),p('amca',660,'shrug','shock',-.8,s=1.0),z=1.15),gap=.1,sfx='whoosh')
say('amca',1,'O cebimdeki takma dişim be!','amca',q('amca','cross','angry'),gap=.3,sfx='squeak')
P(1.3,D(p(AY,300,'point','shock',.8),p('kadin',600,'hold','shock',-.6,prop='limon'),usta('point','angry')),sfx='boom',big='HIRSIZ!')
say('adam',2,'Bu limon değil... sarıya boyanmış patates!',AD,q(AD,'hold','shock',z=1.6,prop='patates'),pre=.2,gap=.35,sfx='boom')
say('a3',5,'Gerçek limon kimde o zaman?!',AY,crowd('shrug','shock'),gap=.15,sfx='heart')
# anne
say('anne3',0,'Salata şahane oldu, buyurun bir tadın.',AN,D(p(AY,200,'down','shock',.8),p(AN,500,'hold','happy',-.3,walkin=1,s=1.0,prop='salata'),p('teyze',720,'down','shock',-.8,s=.8),usta('down','shock')),pre=.35,gap=.2,sfx='ding')
say('a3',6,'Anne! Sen ne yaptın?!',AY,q(AY,'cheeks','shock',z=2.2),gap=.1,sfx='boom')
say('anne3',1,'Evden çıkarken çantana boyalı patates koydum, kuzum.',AN,q(AN,'hold','sly',z=1.6,prop='salata'),gap=.25)
say('anne3',2,'Limonsuz salata mı olurmuş?',AN,D(p(AY,250,'down','sad',.8),p(AN,540,'hold','happy',-.3,s=1.0,prop='salata'),p('kadin',740,'cheeks','shock',-.8,s=.8),usta('cheeks','shock')),gap=.25)
say('adam',3,'Üç daireyi salataya sıktı!',AD,q(AD,'up','sad',z=1.7),gap=.08,sfx='squeak')
P(.9,D(p('amca',200,'cheeks','shock',.8),p('teyze',420,'cheeks','shock',.8),usta('up','shock',y=1900)),sfx='boom',big='GÜM!')
P(1.6,D(p('teyze',100,'down','shock',.8,s=.8),p(AY,350,'down','flat',0,s=1.0),p(AN,620,'hold','happy',-.6,s=1.0,prop='salata'),p('amca',860,'down','shock',-.8,s=.8),z=1.0),sfx='clap')
for b in B:
    if b['k']: b['gap']*=.85;b['pre']*=.8
_frame=frame;_mix=mix
def _idx():
    s=next(i for i,b in enumerate(B) if b.get('big')=='CIZZZ!')
    e=next(i for i,b in enumerate(B) if b.get('big')=='HIRSIZ!')
    return s,e
def frame(n):
    arr=np.array(_frame(n),copy=True);t=n/FPS;s,e=_idx()
    if not(B[s]['t0']+.15<=t<B[e]['t0']): return arr
    surf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=arr);c=C.Context(surf)
    c.set_source_rgba(.03,.03,.12,.55);c.rectangle(0,0,W,H);c.fill()
    c.set_source_rgba(.85,.1,.08,.3+.45*max(0,math.sin(t*9)));c.set_line_width(48);c.rectangle(0,0,W,H);c.stroke()
    b=next(b for b in reversed(B) if b['t0']<=t)
    if b.get('big') and t-b['t0']<.9: text(c,b['big'],540,330,150,'ffffff',30)
    if b['k'] and b['a']<=t<=b['b']+b['gap']: caption(c,b,min(t,b['b']))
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
