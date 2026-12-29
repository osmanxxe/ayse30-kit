# BÖLÜM: sıraya en son giren ilk alınıyor (kafa üstü gösterge yok, kapanış cümlesi yok)
OUT='Ayse_Sira_Dunyasi.mp4'
import json,os
SPANS=json.load(open('spans.json'))
load_voices()
exec(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'..','sahne.py')).read())
def ekmek(c,x,y,s=1.0):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,0,62,30,'d99a44',6)
    for d in(-28,0,28): line(c,[(d-8,-14),(d+8,6)],6,rgb('a86a28'))
    c.restore()
def firin(c,b,bos=False):
    c.set_source_rgb(*rgb('f0dcb4'));c.paint()
    for y in(640,840):
        box(c,-60,y,760,26,'8a5c3c',6,5)
        for k in range(0 if bos else 5): ekmek(c,20+k*150,y-30,1.0)
    box(c,150,290,780,130,'a9504a',24,7);text(c,'SON GELEN İLK ALIR',540,378,56,'f6ecd2')
    # kapı
    box(c,30,470,270,880,'7c5238',10,8);box(c,65,520,200,300,'bfe3ea',14,6);ell(c,270,940,16,16,'e2b84e',5)
    if b.get('door'):
        box(c,110,950,110,95,'e8b93e',14,7)
        c.new_path();c.arc(165,950,36,3.14159,6.28318);c.set_source_rgb(*INK);c.set_line_width(15);c.stroke()
    floor(c,1350,'bd9168','a57a52')
floor=mekan.floor
def tezgah(c,x=540,y=1330):
    box(c,700,1120,520,330,'b07a4f',14,7);box(c,680,1095,560,50,'e9dcc0',12,6)
    ekmek(c,850,1065,1.05)
mekan.table=tezgah
BG['firin']=firin
BG['firin2']=lambda c,b: firin(c,b,True)
COL.update(adam='ffc9a0',amca='9fd8ff',kadin='ffc2b4',teyze='e9c8ff')
AD='adam'
def F(*acts,z=1.04,counter=True,**kw):
    d=S('firin',(540,930,z),*acts,**kw)
    if counter: d['table']=1
    return d
def one(who,pose,mood,x=540,z=1.7,loc='firin',look=0,**kw): return CU(loc,a(who,x,pose,mood,look,**kw),z)
def kit(ay,an): d=S('kitchen',(540,930,1.18),ay,an);d['table']=0;return d
def call(am,nm): return SPLIT(half('kitchen',a(AN,790,'phone',nm,-.3,prop='phone')),half('firin',a(AY,540,'phone',am,.3,prop='phone')))
def baker(p='down',m='flat',**kw): return a(AD,890,p,m,-.8,**kw)
SFX['heart']=np.concatenate([tone(90,45,.16,.9,9),np.zeros(int(.07*SR)),tone(80,40,.2,.7,9),np.zeros(int(.25*SR))])
# kanca
L('a',0,'Kapıyı kilitledim! Artık en son benim!','ayse',F(a(AY,500,'up','happy',.4),baker('cheeks','shock'),counter=True,door=1),gap=.05,sfx='boom')
L('adam',0,'Abla aç kapıyı, ekmekler soğuyor!',AD,one(AD,'cheeks','shock',z=1.9),gap=.15,sfx='clap')
P(1.0,one(AY,'down','flat',loc='kitchen',z=1.5),sfx='whoosh',big='BU SABAH')
L('n',0,'Bu dünyada sıraya en son giren, ilk alınıyor.','n',F(a('genc',190,'phone','sly',.6,prop='phone',s=.9),a('kadin',430,'cross','sly',-.6,s=.9),a('amca',660,'down','tired',.2,s=.9),baker()),pre=.1,gap=.2,sfx='whoosh')
L('n',1,'Ve bugün Ayşe bu dünyada.','n',one(AY,'wave','happy',loc='street',z=1.35),gap=.25)
# ev
L('anne',0,'Kızım, misafir geliyor! Koş bir ekmek al. Ama sakın ilk gitme!',AN,kit(a(AY,300,'down','flat',.8),a(AN,790,'explain','shock',-.8,walkin=1)),pre=.15,gap=.15)
L('a',1,'Ya anne, alt tarafı ekmek.',AY,kit(a(AY,300,'shrug','flat',.8),a(AN,790,'hips','angry',-.8)),gap=.2)
# fırın
L('a',2,'Oh, kimse yok! Abi bir ekmek.',AY,F(a(AY,330,'one','happy',.8,walkin=-1),baker()),pre=.15,gap=.2,sfx='ding')
L('adam',1,'Olmaz abla. İlk sen geldin, en son sen alacaksın.',AD,F(a(AY,330,'down','shock',.8),baker('explain','flat')),gap=.2,sfx='squeak')
L('a',3,'İyi de, bana sıra ne zaman gelecek?',AY,one(AY,'shrug','sad',z=1.9),gap=.15)
L('adam',2,'Senden sonra kimse gelmeyince.',AD,one(AD,'cross','sly',z=1.9),gap=.25)
L('amca',0,'Boşuna bekleme kızım. Ben buraya yazın ilk geldim, hâlâ buradayım.','amca',F(a(AY,250,'down','shock',.8),a('amca',540,'explain','tired',-.6,walkin=1),baker()),pre=.2,gap=.25,sfx='pop')
P(.8,one(AY,'cheeks','shock',z=2.1),sfx='heart')
# herkes son olmaya çalışıyor
L('teyze',0,'Ay ne güzel, en son ben geldim! İki ekmek.','teyze',F(a(AY,200,'down','angry',.8),a('teyze',550,'up','happy',.6,walkin=-1),baker('one','happy')),pre=.15,gap=.15,sfx='ding')
L('kadin',0,'Kusura bakma teyzeciğim, şimdi en son benim.','kadin',F(a(AY,160,'down','shock',.8,s=.92),a('kadin',410,'hips','sly',.7,walkin=-1,s=.92),a('teyze',660,'cheeks','shock',-.7,s=.92),baker()),pre=.1,gap=.15,sfx='whoosh')
L('teyze',1,'Öyle mi? Ben de çıkar bir daha girerim!','teyze',F(a(AY,160,'down','shock',.8,s=.92),a('kadin',410,'cross','flat',.7,s=.92),a('teyze',660,'point','angry',-.7,s=.92),baker()),gap=.15,sfx='slap')
P(.55,F(a('teyze',250,'down','angry',-.5,walkin=-1),a('kadin',650,'down','sly',-.5),baker('cheeks','shock')),sfx='whoosh')
P(.55,F(a('kadin',300,'up','happy',.5,walkin=-1),a('genc',560,'point','angry',-.5,walkin=-1),baker('cheeks','shock')),sfx='whoosh')
L('a',4,'Siz niye çıkıp çıkıp giriyorsunuz ya?!',AY,F(a(AY,200,'up','shock',.6),a('teyze',450,'down','angry',-.6,walkin=-1,s=.92),a('genc',660,'down','sly',-.6,walkin=-1,s=.92),baker()),gap=.2,sfx='slap')
L('adam',3,'Sabahtan beri kapı dönüyor, ekmek bayatladı.',AD,one(AD,'shrug','tired',z=1.8),gap=.2,sfx='squeak')
L('adam2',0,'Dikkat! Son bir ekmek kaldı!',AD,one(AD,'up','shock',z=1.8),pre=.15,gap=.08,sfx='boom')
P(.5,F(a('teyze',420,'point','angry',.8,walkin=-1),baker('cheeks','shock')),sfx='whoosh')
P(.5,F(a('teyze',300,'point','angry',.8),a('kadin',560,'up','angry',.8,walkin=-1),baker('cheeks','shock')),sfx='whoosh')
P(.9,F(a(AY,130,'up','shock',.8,s=.9),a('genc',330,'point','angry',.8,walkin=-1,s=.9),a('teyze',500,'up','angry',.8,s=.9),a('kadin',670,'point','angry',.8,s=.9),baker('up','shock')),sfx='slap',big='SON EKMEK!')
L('anne',1,'Ayşe! Misafir kapıda, ekmek nerede?!',AN,call('shock','angry'),pre=.15,gap=.15,sfx='ding')
L('a',5,'Anne, burada sıra bana hiç gelmiyor!',AY,call('sad','angry'),gap=.3,sfx='heart')
# fikir
L('a',6,'Dur bir dakika ya... Arkamdan kimse giremezse?',AY,one(AY,'one','sly',z=2.0),pre=.3,gap=.25,sfx='ding')
P(.9,F(a(AY,470,'point','sly',-.8),baker(),door=1),sfx='clap',big='KLİK!')
P(.7,one(AY,'cheeks','shock',x=470,z=1.8),sfx='boom',big='GÜM! GÜM!')
L('a',0,'Kapıyı kilitledim! Artık en son benim!',AY,F(a(AY,500,'up','happy',.4),baker('cheeks','shock'),door=1),gap=.15,sfx='boom')
L('adam',4,'Kural kuraldır. Buyur abla, son ekmek senin.',AD,F(a(AY,430,'hold','happy',.8),baker('one','tired'),door=1),pre=.2,gap=.2)
P(1.0,one(AY,'hold','happy',z=2.3,prop='ekmek'),sfx='ding',big='BAŞARDIM!')
# son darbe
L('anne',2,'Ver bakalım o ekmeği.',AN,F(a(AY,260,'hold','shock',.8,prop='ekmek'),a(AN,590,'one','sly',-.8,walkin=1),baker(),door=1),pre=.3,gap=.15,sfx='boom')
L('a',7,'Anne?! Sen nereden girdin?',AY,one(AY,'cheeks','shock',z=2.0),gap=.15)
L('anne',3,'Arka kapıdan. En son ben girdim.',AN,one(AN,'hips','sly',z=1.8),gap=.3,sfx='squeak')
L('a',8,'Beni niye yolladın o zaman?',AY,F(a(AY,300,'shrug','sad',.8),a(AN,610,'hold','happy',-.8,prop='ekmek'),baker(),door=1),gap=.3)
L('anne',4,'Biri benden önce girsin diye, kuzum.',AN,one(AN,'hold','happy',z=1.9,prop='ekmek'),pre=.25,gap=.3)
P(1.3,one(AY,'down','flat',z=2.3),sfx='boom')
for q in B:
    if q['k']: q['gap']*=.6;q['pre']*=.6
    else: q['dur']*=.85
# ek heyecan: son ekmekten sonra boş raflar, geri sayım, kalp atışı
i0=next(i for i,b in enumerate(B) if b['k']=='adam2')
for b in B[i0:]:
    sh=b['shot']
    for q in [sh]+([sh['top'],sh['bot']] if sh['loc']=='split' else []):
        if q['loc']=='firin': q['loc']='firin2'
_frame=frame;_mix=mix
def _marks():
    s=next(b for b in B if b['k']=='anne')['t0'];e=next(b for b in B if b.get('big')=='BAŞARDIM!')
    return s,e['t0'],e['t1']
def frame(n):
    arr=np.array(_frame(n),copy=True);t=n/FPS;s,e,e1=_marks()
    hook=t<B[2]['t0']
    if not(hook or s<=t<e1): return arr
    surf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=arr);c=C.Context(surf)
    if t>=e: lab='YETİŞTİM!';col='3fae66';sec=None
    else:
        sec=4 if hook else max(1,math.ceil(60*(1-(t-s)/(e-s))))
        lab=f'MİSAFİRE 0:{sec:02d}' if sec<60 else 'MİSAFİRE 1:00';col='e0453c' if sec<=20 else '34425a'
    k=1+(.07*max(0,math.sin(t*12)) if sec and sec<=20 else 0)
    c.save();c.translate(540,125);c.scale(k,k);box(c,-270,-58,540,112,col,50,7);text(c,lab,0,22,58,'ffffff',0);c.restore()
    if sec and sec<=12 and not hook:
        c.set_source_rgba(.85,.1,.08,.35+.45*max(0,math.sin(t*9)));c.set_line_width(46);c.rectangle(0,0,W,H);c.stroke()
    surf.flush();return arr
def mix():
    _mix()
    w=wave.open('mix.wav','rb');m=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32767;w.close()
    t=B[i0]['t0'];_,e,_=_marks();t0=t
    while t<e-.3:
        y=SFX['heart'];i=int(t*SR);j=min(len(m),i+len(y));m[i:j]+=y[:j-i]*.38
        t+=.85-.47*(t-t0)/(e-t0)
    w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(m,-.98,.98)*32767).astype(np.int16).tobytes());w.close()
build()
