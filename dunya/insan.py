"""İnsansı karakter çizimi (v2): gerçek oranlar, IK kollar, yüz hatları, oturma."""
import math,cairocffi as C
from draw import INK,rgb,dk,fs,box,ell,poly,line,limb,text,hand,rr
def path(c,p):
    c.move_to(*p[0])
    for s in p[1:]:
        if len(s)==2 and not isinstance(s[0],tuple): c.line_to(*s)
        else: c.curve_to(s[0][0],s[0][1],s[1][0],s[1][1],s[2][0],s[2][1])
    c.close_path()
def shadow_side(c,col,lw,sx,a=.17):
    """dolgu + sağ tarafta yumuşak gölge + kontur"""
    c.set_source_rgb(*rgb(col));c.fill_preserve();p=c.copy_path()
    c.save();c.clip();c.new_path();c.rectangle(sx,-3000,3000,6000);c.set_source_rgba(.28,.1,.18,a);c.fill();c.restore()
    c.new_path();c.append_path(p);c.set_source_rgb(*INK);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
# el hedefleri (sol, sağ) — ayakta, ayak (0,0)
POSE=dict(down=((-128,-372),(128,-372)),explain=((-170,-500),(178,-515)),one=((-128,-372),(150,-610)),
 shrug=((-205,-540),(205,-540)),cheeks=((-78,-735),(78,-735)),hips=((-100,-430),(100,-430)),
 chest=((-128,-372),(20,-570)),hold=((-30,-455),(30,-455)),phone=((-128,-372),(96,-755)),
 money=((-128,-372),(210,-520)),up=((-185,-800),(185,-800)),point=((-128,-372),(235,-575)),
 cross=((55,-520),(-55,-500)),pray=((-18,-560),(18,-560)),wave=((-128,-372),(205,-700)))
def elbow(sh,hd,d,L1=150,L2=145):
    dx,dy=hd[0]-sh[0],hd[1]-sh[1];D=math.hypot(dx,dy) or 1
    if D>L1+L2-2: k=(L1+L2-2)/D;dx*=k;dy*=k;D=L1+L2-2;hd=(sh[0]+dx,sh[1]+dy)
    D=max(D,abs(L1-L2)+5);a=(L1*L1-L2*L2+D*D)/(2*D);h=math.sqrt(max(0,L1*L1-a*a))
    mx,my=sh[0]+dx*a/D,sh[1]+dy*a/D
    c1=(mx-dy*h/D,my+dx*h/D);c2=(mx+dy*h/D,my-dx*h/D)
    s=lambda e:e[0]*d+e[1]*1.15
    return (c1 if s(c1)>s(c2) else c2),hd
CH=dict(
 ayse=dict(skin='f0c39f',hair='3a2321',style='long',top='dca23e',shirt='f6efe0',pants='4f6690',shoe='f1ece4',bow=1,fem=1),
 anne=dict(skin='e9b794',hair='5a3b30',style='short_f',top='5f8c79',shirt='efe3c9',pants='55495f',shoe='c98a7a',apron='e8d3b0',fem=1,lines=1),
 teyze=dict(skin='e2ae8a',hair='bfb6ad',style='scarf',scarf='e8ddc2',top='7c5884',shirt='d9cbb0',pants='4c4157',shoe='3b2b33',glasses=1,fem=1,lines=1,wide=1.14),
 sofor=dict(skin='cf9a74',hair='2b2226',style='short',top='6f7380',shirt='d8d3c4',pants='3f3b4c',shoe='33262c',mustache=1,wide=1.12,brow=13),
 amca=dict(skin='dba681',hair='9b938c',style='bald',top='8a6a4c',shirt='e9e2d2',pants='4a4a52',shoe='3b2b33',mustache=1,lines=1,vest='5d6b50'),
 genc=dict(skin='c99470',hair='231b22',style='short',top='4d6a86',shirt='e9e4da',pants='3d3a4a',shoe='e8e4de',beard=1),
 kadin=dict(skin='e6b08c',hair='8a5a34',style='bun',top='b95f57',shirt='f1e7d3',pants='3f4762',shoe='3b2b33',fem=1,glasses=1),
 adam=dict(skin='b9835f',hair='1f181d',style='bald',top='55665c',shirt='d9d4c8',pants='403a48',shoe='2c2228'))
def mouth(c,x,y,mood,talk):
    c.set_source_rgb(*INK);c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND)
    if talk:
        w,h=(19,9) if talk==1 else (21,18)
        if mood=='happy' or mood=='sweet': w+=5
        path(c,[(x-w,y-2),((x-w*.5,y-7),(x+w*.5,y-7),(x+w,y-2)),((x+w*.7,y+h*1.5),(x-w*.7,y+h*1.5),(x-w,y-2))])
        c.set_source_rgb(*rgb('6b2430'));c.fill_preserve();p=c.copy_path();c.save();c.clip()
        c.new_path();c.rectangle(x-30,y-9,60,9);c.set_source_rgb(.97,.95,.9);c.fill()
        if talk==2: ell(c,x,y+h,13,8,'d0696f',0)
        c.restore();c.new_path();c.append_path(p);c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
    elif mood in('happy','sweet'):
        path(c,[(x-24,y-4),((x-10,y+2),(x+10,y+2),(x+24,y-4)),((x+14,y+20),(x-14,y+20),(x-24,y-4))]);c.set_source_rgb(*rgb('6b2430'));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
        line(c,[(x-17,y),(x+17,y)],7,'f7f2e8')
    elif mood=='shock': ell(c,x,y+5,11,15,'6b2430',4)
    elif mood=='sly': c.move_to(x-20,y+3);c.curve_to(x-4,y+9,x+12,y+4,x+24,y-9);c.stroke()
    elif mood in('angry','sad'): c.move_to(x-20,y+7);c.curve_to(x-8,y-4,x+8,y-4,x+20,y+7);c.stroke()
    elif mood=='tired': line(c,[(x-17,y+3),(x+16,y+1)],5)
    else: c.move_to(x-20,y);c.curve_to(x-8,y+6,x+8,y+6,x+20,y-2);c.stroke()
    if not talk and mood not in('shock','happy','sweet'): line(c,[(x-7,y+17),(x+9,y+17)],3.5,dk('c98470',.9))
def head(c,P,mood,talk,look,blink):
    """baş merkezi (0,0); genişlik ~150 yükseklik ~190"""
    sk=P['skin'];hc=P['hair'];st=P['style'];lk=look*13;fem=P.get('fem')
    # arka saç
    if st=='long':
        path(c,[(-82,-55),((-108,30),(-86,70),(-112,128)),((-70,150),(-40,128),(-30,112)),(30,112),((45,130),(78,150),(114,124)),((86,70),(106,20),(84,-55)),((60,-135),(-60,-135),(-82,-55))]);fs(c,hc,5)
    if st=='bun': ell(c,-8,-116,40,36,hc,5)
    if st=='short_f':
        path(c,[(-88,-40),((-104,20),(-96,60),(-74,80)),(74,80),((96,60),(104,20),(88,-40)),((60,-130),(-60,-130),(-88,-40))]);fs(c,hc,5)
    if st=='scarf':
        path(c,[(-86,-30),((-110,60),(-90,110),(-60,135)),(60,135),((90,110),(110,60),(86,-30)),((66,-140),(-66,-140),(-86,-30))]);fs(c,P['scarf'],5)
    # kulaklar
    for d in(-1,1):
        if not(st in('long','scarf','short_f')): ell(c,d*75-lk*.4,2,15,23,sk,5);line(c,[(d*77-lk*.4,-8),(d*72-lk*.4,6)],3)
    # yüz
    jw=44 if fem else 56
    path(c,[(-74,-22),((-76,-112),(76,-112),(74,-22)),((74,30),(66,58),(jw,76)),((28,98),(-28,98),(-jw,76)),((-66,58),(-74,30),(-74,-22))])
    shadow_side(c,sk,5,34+lk*.5,.14)
    if P.get('beard'):
        path(c,[(-72,10),((-60,40),(-30,30),(lk,32)),((30,30),(60,40),(72,10)),((76,70),(36,104),(0,103)),((-36,104),(-76,70),(-72,10))]);fs(c,hc,4)
        ell(c,lk,52,27,14,sk,0)
    # yanak
    if mood in('shy','sweet','happy','shock'):
        for d in(-1,1):
            c.save();c.translate(d*47+lk,26);c.scale(19,11);c.arc(0,0,1,0,6.29);c.restore();c.set_source_rgba(.86,.32,.3,.24);c.fill()
    # gözler
    ey=-14
    lid=dict(idle=.24,flat=.52,sly=.5,angry=.3,tired=.6,sad=.3,sweet=.05,shock=0,happy=0,shy=.15).get(mood,.2)
    for d in(-1,1):
        X=d*31+lk
        if blink or mood=='closed': c.move_to(X-18,ey);c.curve_to(X-7,ey+8,X+7,ey+8,X+18,ey);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
        elif mood=='happy': c.move_to(X-18,ey+4);c.curve_to(X-8,ey-12,X+8,ey-12,X+18,ey+4);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
        else:
            h=15 if mood!='shock' else 21
            def eye(): path(c,[(X-19,ey+1),((X-13,ey-h),(X+13,ey-h),(X+19,ey-1)),((X+13,ey+h*.9),(X-13,ey+h*.9),(X-19,ey+1))])
            eye();c.set_source_rgb(.98,.96,.93);c.fill();c.save();eye();c.clip()
            r=8.5 if mood!='shock' else 6.5
            ell(c,X+look*7,ey+1,r,r,'3a2418',0);ell(c,X+look*7,ey+1,r*.55,r*.55,'140e12',0);ell(c,X+look*7+3,ey-3,2.6,2.6,'ffffff',0)
            if lid: c.rectangle(X-25,ey-30,50,30-h*.85+2*h*.85*lid);c.set_source_rgb(*rgb(sk));c.fill()
            c.restore();eye();c.set_source_rgb(*INK);c.set_line_width(3);c.stroke()
            yy=ey-h*.82+1.6*h*lid;w=19 if lid>.3 else 17
            c.move_to(X-w,yy+(5 if lid<=.3 else 0));c.curve_to(X-8,yy-(3 if lid>.3 else 6),X+8,yy-(3 if lid>.3 else 6),X+w,yy+(4 if lid<=.3 else 0))
            c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
            if fem: line(c,[(X+d*17,yy+2),(X+d*26,yy-4)],4)
    # kaşlar (iç, dış)
    bw=P.get('brow',7 if fem else 11)
    a,b=dict(angry=(12,-6),shock=(-14,-12),sad=(-12,7),tired=(0,6),sly=(5,-8),happy=(-6,-6),sweet=(-10,0),flat=(5,4),shy=(-10,2)).get(mood,(0,0))
    for d in(-1,1):
        aa,bb=(a,b) if not(mood=='sly' and d<0) else (4,2)
        X=d*31+lk
        c.move_to(X-d*19,-43+aa);c.curve_to(X-d*4,-51+aa*.5,X+d*8,-51+bb*.5,X+d*22,-41+bb);c.set_source_rgb(*rgb(hc if hc!='bfb6ad' else '8d847c'));c.set_line_width(bw);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    # burun
    c.move_to(lk*1.35+2,-10);c.curve_to(lk*1.35-2,6,lk*1.35-12,20,lk*1.35-9,26);c.curve_to(lk*1.35-4,31,lk*1.35+4,30,lk*1.35+11,26)
    c.set_source_rgb(*INK);c.set_line_width(4.5);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    mouth(c,lk*1.1,52,mood,talk)
    if P.get('lines'):
        for d in(-1,1):
            line(c,[(d*30+lk,30),(d*37+lk,46),(d*36+lk,58)],3,dk(sk,.68));line(c,[(d*52+lk,-10),(d*62+lk,-14)],3,dk(sk,.68))
        line(c,[(lk-24,-70),(lk+22,-72)],3,dk(sk,.72))
    if P.get('mustache'):
        x=lk*1.1;path(c,[(x-34,48),((x-28,28),(x-8,32),(x,37)),((x+8,32),(x+28,28),(x+34,48)),((x+16,40),(x-16,40),(x-34,48))]);fs(c,hc,3)
    if P.get('glasses'):
        for d in(-1,1): rr(c,d*31+lk-25,-33,50,38,15);c.set_source_rgba(.75,.9,1,.16);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
        line(c,[(lk-6,-17),(lk+6,-17)],4)
    # ön saç
    if st=='long':
        path(c,[(-80,4),((-102,-96),(-46,-132),(6,-124)),((76,-134),(104,-70),(82,6)),((72,-38),(64,-56),(44,-66)),((30,-52),(14,-48),(-4,-50)),((14,-62),(22,-76),(24,-86)),((-8,-56),(-50,-48),(-62,-30)),((-72,-18),(-74,-4),(-80,4))]);fs(c,hc,5)
        line(c,[(-55,-92),(-30,-108),(0,-112)],4,'6a4640')
    elif st in('bun','short_f'):
        path(c,[(-78,-6),((-96,-126),(96,-126),(78,-6)),((66,-60),(40,-72),(20,-76)),((-10,-52),(-56,-56),(-78,-6))]);fs(c,hc,5)
    elif st=='short':
        path(c,[(-76,-18),((-94,-100),(-50,-132),(0,-124)),((28,-142),(92,-116),(76,-18)),((68,-56),(58,-68),(44,-72)),((6,-62),(-34,-76),(-56,-64)),((-66,-54),(-72,-40),(-76,-18))]);fs(c,hc,5)
    elif st=='bald':
        for d in(-1,1):
            path(c,[(d*73,6),((d*92,-30),(d*86,-66),(d*58,-76)),((d*66,-50),(d*68,-24),(d*73,6))]);fs(c,hc,4)
        line(c,[(-30,-80),(-12,-84)],4,'f6dcc6')
    elif st=='scarf':
        path(c,[(-78,18),((-98,-130),(98,-130),(78,18)),((72,-44),(46,-72),(lk,-70)),((-46,-72),(-72,-44),(-78,18))]);fs(c,P['scarf'],5)
        for k in range(8): ell(c,-56+k*16,-91+abs(k-3.5)*3.2,3.5,3.5,'7a9a86',0)
        line(c,[(-44,100),(lk,112),(44,100)],4);ell(c,lk,113,10,9,P['scarf'],4)
    if P.get('bow'):
        for d in(-1,1): path(c,[(62,-86),(62+d*30,-108),(62+d*32,-68)]);fs(c,'d8463d',4)
        ell(c,62,-86,9,10,'d8463d',4)
def person(c,P,x,y,s,mood='idle',talk=0,look=0,blink=False,hands=None,seat=False,tilt=0,nod=0,walk=None,prop=None,flip=False):
    c.save();c.translate(x,y);c.scale(s,s)
    W=P.get('wide',1.0);sk=P['skin'];top=P['top'];pants=P['pants']
    drop=150 if seat else 0
    if not seat:
        ell(c,0,6,130*W,17,(.42,.36,.34),0)
    # bacaklar
    if seat:
        for d in(-1,1):
            limb(c,[(d*44,-232),(d*82,-205)],pants,66);limb(c,[(d*82,-205),(d*78,-44)],dk(pants,.94),48)
            ell(c,d*86,-24,44,22,P['shoe'],5)
    else:
        sw=0 if walk is None else math.sin(walk*9)*38
        for d in(-1,1):
            fx=d*52+d*-sw;fy=0 if walk is None else -max(0,math.cos(walk*9)*d)*26
            path(c,[(d*4,-400),(d*76*W,-400),(fx+d*27,-36+fy),(fx-d*19,-36+fy)]);shadow_side(c,pants,5,d*44)
            path(c,[(fx-30,-38+fy),((fx-24,-52+fy),(fx+24,-52+fy),(fx+30,-38+fy)),((fx+48,-2+fy),(fx+28,0+fy),(fx,0+fy)),((fx-28,0+fy),(fx-48,-2+fy),(fx-30,-38+fy))]);fs(c,P['shoe'],5)
    c.translate(0,drop)
    # boyun
    path(c,[(-27,-712),(27,-712),(30,-652),(-30,-652)]);c.set_source_rgb(*rgb(dk(sk,.88)));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    # gövde
    def torso(): path(c,[(-42,-672),((-84,-668),(-112*W,-650),(-112*W,-612)),((-100*W,-540),(-84*W,-500),(-92*W,-382)),(92*W,-382),((84*W,-500),(100*W,-540),(112*W,-612)),((112*W,-650),(84,-668),(42,-672))])
    torso();shadow_side(c,top,5,40*W)
    path(c,[(-40,-670),(40,-670),(26*W,-384),(-26*W,-384)]);fs(c,P['shirt'],4)
    for d in(-1,1):
        path(c,[(d*26,-674),(d*52,-668),(d*40,-618),(d*6,-646)]);fs(c,P['shirt'],4)
        line(c,[(d*40,-618),(d*30*W,-470),(d*28*W,-386)],5)
        line(c,[(d*50*W,-470),(d*82*W,-464)],4)
    if P.get('vest'):
        for d in(-1,1): path(c,[(d*40,-664),(d*92*W,-630),(d*86*W,-400),(d*24,-400),(d*30,-560)]);fs(c,P['vest'],4)
    if not P.get('fem'):
        for k in range(4): ell(c,0,-610+k*54,4.5,4.5,'6a5f66',0)
    if P.get('apron'): box(c,-62,-520,124,175,P['apron'],16,4);box(c,-30,-482,60,40,dk(P['apron'],.9),8,3)
    if not seat: box(c,-92*W,-404,184*W,24,dk(pants,.8),8,4)
    # baş
    c.save();c.translate(0,-690+nod);c.rotate(tilt);c.translate(0,-90);head(c,P,mood,talk,look,blink);c.restore()
    # kollar
    H=hands or POSE['down'];hs=[]
    for i,d in enumerate((-1,1)):
        sh=(d*92*W,-630);el,hd=elbow(sh,H[i],d);hs.append(hd)
        col=top if d<0 else dk(top,.88)
        limb(c,[sh,el],col,50);limb(c,[el,((el[0]+hd[0]*3)/4,(el[1]+hd[1]*3)/4)],col,41)
        wx,wy=el[0]+(hd[0]-el[0])*.77,el[1]+(hd[1]-el[1])*.77
        line(c,[(wx,wy),(el[0]+(hd[0]-el[0])*.86,el[1]+(hd[1]-el[1])*.86)],48,dk(col,.82))
        c.save();c.translate(hd[0],hd[1]);c.scale(.86,.86);c.translate(-hd[0],-hd[1])
        hand(c,hd[0],hd[1],el[0],el[1],d,sk);c.restore()
    hx,hy=hs[1]
    if prop=='phone': c.save();c.translate(hx-6,hy-16);c.rotate(-.2);box(c,-22,-52,44,92,'2e2a37',11,4);ell(c,-4,-36,7,7,'8d8f99',0);c.restore()
    if prop=='ekmek':
        ell(c,hx,hy-12,62,30,'d99a44',6)
        for d in(-28,0,28): line(c,[(hx+d-8,hy-26),(hx+d+8,hy-6)],6,rgb('a86a28'))
    if prop=='limon':
        c.save();c.translate(hx,hy-18);c.rotate(-.3);ell(c,0,0,50,36,'ffd92e',6);ell(c,52,0,11,9,'ffd92e',5);ell(c,-16,-12,12,7,'fff2a0',0);c.restore()
    if prop=='terlik':
        c.save();c.translate(hx,hy-50);c.rotate(.5);ell(c,0,0,44,86,'ffd92e',7);line(c,[(-40,-20),(0,-46),(40,-20)],20,rgb('e0a81a'));c.restore();ell(c,hx,hy,13,12,sk,4)
    if prop=='kulce':
        c.save();c.translate(hx,hy-30);c.rotate(-.12)
        box(c,-92,-42,184,84,'f0c02c',10,7);box(c,-66,-24,132,48,'ffdc5e',8,4);c.restore();ell(c,hx,hy,13,12,sk,4)
    if prop=='salata':
        for dx,col in((-40,'5f9a3f'),(-10,'d8483a'),(22,'7ab84e'),(46,'d8483a')): ell(c,hx+dx-30,hy-40,27,22,col,4)
        path(c,[(hx-112,hy-34),(hx+52,hy-34),(hx+22,hy+26),(hx-82,hy+26)]);fs(c,'f4f0e6',6)
    if prop=='patates':
        c.save();c.translate(hx,hy-18);c.rotate(-.3);ell(c,0,0,52,36,'b98a54',6);ell(c,-14,-6,26,22,'ffd92e',0)
        for dx,dy in((18,8),(28,-10),(4,16)): ell(c,dx,dy,4,4,'6b4a2a',0)
        c.restore()
    if prop in('bilet','biletyag'):
        c.save();c.translate(hx,hy-44);c.rotate(-.12);box(c,-64,-46,128,88,'fff7e0',8,6);box(c,-64,-46,128,26,'d8463d',6,4)
        for k,d in enumerate('7319'): text(c,d,-42+k*28,22,34,'3b3049')
        if prop=='biletyag': ell(c,26,18,26,18,'e3bd5a',0)
        c.restore();ell(c,hx,hy,13,12,sk,4)
    if prop=='tepsi':
        ell(c,hx-55,hy+4,118,26,'b9bdc4',6)
        for dx,dy in((-105,-8),(-55,-14),(-5,-8),(-80,-32),(-30,-32)): box(c,hx+dx-27,hy+dy-16,54,30,'dc9b45',13,4)
    if prop=='defter':
        c.save();c.translate(hx,hy-40);c.rotate(.1);box(c,-60,-70,120,140,'34425a',10,7);box(c,-42,-48,84,34,'f4eee0',6,3);text(c,'VERESİYE',0,-23,19,'3b3049');c.restore();ell(c,hx,hy,13,12,sk,4)
    if prop=='money':
        c.save();c.translate(hx+26,hy-6);c.rotate(-.15);box(c,-40,-24,84,46,'9fc79a',6,4);ell(c,2,-1,13,13,'cfe6c6',3);c.restore();ell(c,hx,hy,13,12,sk,4)
    c.restore()
def bubble(c,x,y,val,s=1.0,delta=None,age=9):
    col='e0453c' if val<100 else ('eda93a' if val<10000 else '3fae66')
    t=f"{val:,}".replace(',','.')+' ₺'
    k=1+(.28*max(0,1-age/.45) if age<.45 else 0)
    c.save();c.translate(x,y);c.scale(s*k,s*k)
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(58);w=max(150,c.text_extents(t)[4]+56)
    poly(c,[(-22,30),(22,30),(0,66)],col,6);box(c,-w/2,-48,w,92,col,28,7);line(c,[(-18,41),(18,41)],9,col)
    box(c,-w/2+9,-39,w-18,74,col,22,3)
    text(c,t,0,19,58,'ffffff',10)
    c.restore()
    if delta and age<1.3:
        d=f"{delta:+,}".replace(',','.')
        text(c,d,x+90*s,y-60*s-age*50,52*s,'7ee08f' if delta>0 else 'ff6b61',11)
