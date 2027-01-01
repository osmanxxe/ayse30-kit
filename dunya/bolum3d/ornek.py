# 3D örnek (9. bölümün açılışı). Yeni bölümler için söz dizimi şablonu; senaryo kalıbı olarak KULLANMA.
OUT='Ayse_3D_ornek.mp4'
cali=[prop('bush',-1.9,.9,s=1.5),prop('bush',.2,1.2,s=1.3),prop('bush',2.1,.9,s=1.5)]
say('amca',0,'Çalıya saklanın, beni görmesinler!','amca',S('school',a('amca',-1.3,0,'cheeks','shock'),a('teyze',0,-.5,'down','shock'),a('kadin',1.3,0,'cheeks','shock'),a('ayse',.5,.5,'hold','shock'),props=cali),sfx='boom')
say('teyze',0,'Müdür bey, siz de mi saklanıyorsunuz?','teyze',S('school',a('teyze',0,0,'point','shock'),a('mudur',1.4,-.8,'cheeks','shock'),cam=('cu','teyze')),sfx='slap')
say('a',0,'Kimse girmesin, ilk giren kaybeder!','ayse',S('school',a('ayse',0,0,'up','shock'),cam=('low','ayse')))
say('n',0,'Bu dünyada okula en geç gelen alkışlanıyor, erken gelen kapıda ceza bekliyor.','n',S('school',a('adam',-1.4,0,'hold','sad'),a('amca',0,-.4,'point','angry'),a('teyze',1.4,0,'cheeks','shock'),cam='wide'),sfx='ding')
say('n',1,'Ve bugün Ayşe bu dünyada.','n',S('school',a('ayse',0,.3,'wave','happy',from_=(-3.5,.3),dur=1.4),cam=dict(p=[.6,3.0,8.2],l=[0,1.9,.3],p2=[0,2.6,6.0],l2=[0,2.1,.3],fov=38)),sfx='whoosh')
P(1.0,S('school',a('ayse',0,.5,'cheeks','shock'),cam=('cu','ayse')),sfx='boom',big='ZİL!')
build()
