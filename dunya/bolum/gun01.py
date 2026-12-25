# GÜN 1: "yok, almayayım" = iki katını ver. Yeni bölümler için bu dosya şablondur.
OUT='Ayse_Gun1_Borek.mp4'
# konuşmacı dosyaları (n.mp3, a.mp3 ...) içindeki her repliğin (başlangıç, bitiş) saniyesi
SPANS={'n': [(0, 4.08), (5.48, 7.52), (8.6, 12.0)], 'a': [(0, 5.52), (6.56, 8.08), (9.04, 11.28), (12.24, 14.08), (14.86, 17.52), (18.08, 19.36), (19.92, 23.16), (23.67, 25.16), (25.68, 27.64), (28.14, 30.96), (31.52, 33.44)], 't': [(0, 1.68), (2.8, 3.4), (4.48, 6.2), (7.28, 8.6), (9.52, 10.5), (11.44, 13.68)], 'e': [(0, 1.88), (2.8, 6.56)], 'm': [(0, 0.99), (2.68, 4.24)]}
# ================= STORYBOARD
def duo(am='idle',aa='down',tm='idle',ta='down',fat=1.0,trays=0,**kw):
    return dict(loc='salon',cam=(540,1055,1.3),trays=trays,actors=[A('teyze',270,1500,.92,tm,ta,1),A('ayse',800,1500,.92,am,aa,-1,fat=fat)],**kw)
def cu(who,mood,arm='down',look=0,z=2.3,fat=1.0,trays=0,loc='salon',**kw):
    x=270 if who=='teyze' else 800
    return dict(loc=loc,cam=(x,955,z+(0 if z>=2 else .5)),trays=trays,actors=[A(who,x,1500,.92,mood,arm,look,fat=fat)],**kw)
def phone(fat,am,who2,m2,a2,loc2,aa='phone'):
    return split(dict(loc=loc2,actor=A(who2,540,1500,.92,m2,a2,0)),dict(loc='salon',actor=A('ayse',540,1500,.92,am,aa,0,fat=fat)))
load_voices()
street=lambda **kw:dict(loc='street',cam=(540,1070,1.45),actors=[A('ayse',540,1520,.95,'happy','down',0,**kw)])
L('n',0,'Bu dünyada “yok, almayayım” demek, “iki katını ver” demek.','n',dict(loc='street',cam=(540,1055,1.3),actors=[A('teyze',270,1500,.82,'idle','offer',1,tray=1),A('oglan1',800,1500,.82,'shock','no',-1,tray=1)]),gap=.05)
L('n',1,'Ve bugün Ayşe bu dünyada.','n',street(walkin=1),gap=.3)
L('a',0,'Teyzeciğim beş dakika oturup kalkacağım. İkide mezuniyet çekimim var, elbiseye zor giriyorum.','ayse',duo('happy','explain'))
L('t',0,'Bir börek koyayım mı kızım?','teyze',cu('teyze','happy','offer',1))
L('a',1,'Yok teyzeciğim, almayayım.','ayse',cu('ayse','happy','no',-1),gap=.25)
P(1.5,duo('idle','down','happy','offer',trays=2,walk='teyze'),sfx='whoosh')
P(.8,cu('ayse','shock','down',-1,trays=2),sfx='ding')
L('a',2,'Yanlış anladınız. Hiç istemiyorum.','ayse',duo('flat','no',trays=2))
L('t',1,'Hiç mi?','teyze',cu('teyze','shock','cheeks',1,z=2.7),gap=.3)
P(1.4,duo('shock','up','happy','offer',trays=6),sfx='boom',big='ŞAK!')
L('a',3,'Elif, kadın beni duymuyor.','ayse',phone(1.18,'stuffed','elif_','idle','phone','room'),pre=.5,sfx='pop')
L('e',0,'Ne dedin ki kadına?','elif_',phone(1.18,'stuffed','elif_','idle','phone','room'))
L('a',4,'İstemiyorum dedim. Yedi kere!','ayse',phone(1.2,'angry','elif_','idle','phone','room'),gap=.4)
L('e',1,'Yedi mi? Kızım sen o börekten sağ çıkamazsın.','elif_',phone(1.2,'stuffed','elif_','shock','phone','room'),gap=.4)
P(1.0,cu('ayse','stuffed','belly',0,fat=1.3,trays=6))
L('a',5,'Dur bir dakika...','ayse',cu('ayse','flat','one',0,z=2.55,fat=1.3,trays=6),gap=.6,sfx='ding')
L('a',6,'Teyze, bayıldım! Bir tepsi daha istiyorum.','ayse',duo('sly','explain','idle','down',fat=1.3,trays=6))
L('t',2,'Aa, olmaz. Ayıp.','teyze',duo('sly','down','angry','hips',fat=1.3,trays=6))
P(1.0,duo('sly','down','angry','offer',fat=1.3,trays=0),sfx='whoosh')
L('a',7,'Çayı da çok istiyorum.','ayse',cu('ayse','sly','one',-1,fat=1.3,glass=1),gap=.2)
P(1.1,duo('happy','down','angry','offer',fat=1.3),sfx='pop')
L('t',3,'Benim oğlan da bekâr.','teyze',cu('teyze','sly','explain',1,z=2.1))
L('a',8,'Yok teyzeciğim, hiç almayayım.','ayse',cu('ayse','happy','no',-1,fat=1.3))
P(.9,cu('ayse','shock','cheeks',0,z=2.65,fat=1.3),sfx='gasp')
sons=lambda am,aa,tm='happy',ta='explain':dict(loc='salon',cam=(540,1010,1.0),trays=0,door=1,actors=[A('teyze',130,1470,.72,tm,ta,1),A('oglan1',380,1480,.74,'happy','flowers',1,flower=1),A('oglan2',590,1480,.74,'happy','flowers',1,flower=1),A('ayse',890,1540,.88,am,aa,-1,fat=1.3)])
L('t',4,'İkizi de var!','teyze',sons('shock','cheeks'),sfx='boom')
L('a',9,'İstiyorum! İkisini de çok istiyorum!','ayse',sons('strain','up','shock','cheeks'),gap=.35)
L('t',5,'Terbiyesize bak. Vermiyorum.','teyze',cu('teyze','angry','hips',1,door=1),gap=.3)
P(1.2,cu('ayse','happy','up',0,z=1.5,fat=1.3),sfx='ding')
home=lambda am,aa,mm,ma:phone(1.3,am,'anne',mm,ma,'kitchen',aa)
L('m',0,'Aç mısın kızım?','anne',home('tired','phone','happy','phone'),pre=.5,sfx='pop')
L('a',10,'Yok anne, hiç aç değilim.','ayse',home('tired','phone','happy','phone'),gap=.5)
L('m',1,'Tamam, kazanı koydum.','anne',home('tired','phone','happy','phone'),gap=.2)
P(1.6,cu('ayse','shock','phone',0,z=2.6,fat=1.3),sfx='boom')
L('n',2,'Yarın Ayşe hangi dünyaya gitsin? Yorumlara yaz.','n',street(fat_=1),gap=.8)
def table(c,n):
    box(c,250,1420,580,60,'7c5238',14,6);box(c,290,1470,36,190,'6d4630',6,5);box(c,754,1470,36,190,'6d4630',6,5)
    pos=[(360,1400),(540,1402),(720,1400),(450,1346),(630,1346),(540,1290)]
    for k in range(n): borek(c,*pos[k])
def props(c,b,sh,u,z):
    if sh['loc']=='salon' and z<1.5 and not sh.get('door'):
        n_=sh.get('trays',0)
        if b.get('big'): n_=min(n_,int(u/.1)+2)
        table(c,n_)
    if sh.get('glass'): glass(c,sh['actors'][0]['x']-131,1150)
build()
