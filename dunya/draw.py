import cairocffi as C,math
INK=(.17,.13,.17)
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in (0,2,4)) if isinstance(h,str) else h
def dk(h,f=.82): return tuple(v*f for v in rgb(h))
def fs(c,col,lw=5,shade=None,sx=28):
    """dolgu + sağ yarıda gölge + kontur"""
    c.set_source_rgb(*rgb(col));c.fill_preserve()
    if shade is not None:
        p=c.copy_path();c.save();c.clip();c.new_path();c.rectangle(shade+sx,-3000,3000,6000);c.set_source_rgba(.25,.1,.2,.16);c.fill();c.restore();c.new_path();c.append_path(p)
    c.set_source_rgb(*INK);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
def rr(c,x,y,w,h,r):
    r=min(r,w/2,h/2);c.new_sub_path()
    c.arc(x+w-r,y+r,r,-1.5708,0);c.arc(x+w-r,y+h-r,r,0,1.5708);c.arc(x+r,y+h-r,r,1.5708,3.1416);c.arc(x+r,y+r,r,3.1416,4.7124);c.close_path()
def box(c,x,y,w,h,col,r=8,lw=5,shade=None,sx=0): rr(c,x,y,w,h,r);fs(c,col,lw,shade,sx)
def ell(c,x,y,rx,ry,col,lw=5,shade=None):
    c.save();c.translate(x,y);c.scale(rx,ry);c.new_sub_path();c.arc(0,0,1,0,6.2832);c.restore()
    if lw: fs(c,col,lw,shade,rx*.35)
    else: c.set_source_rgb(*rgb(col));c.fill()
def poly(c,pts,col,lw=5,shade=None,sx=28):
    c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    c.close_path();fs(c,col,lw,shade,sx)
def line(c,pts,lw=5,col=INK):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    c.set_source_rgb(*rgb(col));c.set_line_width(lw);c.stroke()
def limb(c,pts,col,w): line(c,pts,w+10,INK);line(c,pts,w,col)
def text(c,s,x,y,size,col,outline=0,ocol=INK):
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size)
    w=c.text_extents(s)[4];c.move_to(x-w/2,y);c.text_path(s)
    if outline:c.set_source_rgb(*ocol);c.set_line_width(outline);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve()
    c.set_source_rgb(*rgb(col));c.fill()

# arm poses: (elbowL,handL,elbowR,handR)
ARM={'down':((-132,-455),(-142,-345),(132,-455),(142,-345)),
'explain':((-150,-445),(-190,-470),(150,-445),(190,-470)),
'one':((-132,-455),(-142,-345),(160,-450),(130,-540)),
'no':((-150,-460),(-75,-500),(150,-460),(75,-500)),
'cheeks':((-165,-470),(-92,-610),(165,-470),(92,-610)),
'hips':((-180,-450),(-108,-385),(180,-450),(108,-385)),
'offer':((-90,-420),(-45,-390),(90,-420),(45,-390)),
'eat':((-132,-455),(-142,-345),(130,-470),(35,-595)),
'phone':((-132,-455),(-142,-345),(175,-500),(128,-660)),
'up':((-180,-560),(-190,-690),(180,-560),(190,-690)),
'belly':((-165,-430),(-55,-390),(165,-430),(55,-390)),
'flowers':((-105,-420),(-20,-445),(105,-420),(20,-445)),
'point':((-132,-455),(-142,-345),(175,-505),(262,-540))}

def hand(c,hx,hy,ex,ey,d,skin,one=False):
    """beş parmaklı çizgi film eli: avuç + 4 parmak + başparmak, ön kol yönünde"""
    dx,dy=hx-ex,hy-ey;n=math.hypot(dx,dy) or 1;dx/=n;dy/=n
    if hy<ey: dx*=.5;dy=dy*.5-.5;n=math.hypot(dx,dy) or 1;dx/=n;dy/=n
    px,py=-dy,dx
    if px*(-d)+py*(-.2)<0: px,py=-px,-py          # +p = başparmak tarafı (gövdeye doğru)
    def P(a,b): return (hx+dx*a+px*b,hy+dy*a+py*b)
    F=[[P(10,o),P(10+l,o*1.18)] for o,l in((15,28),(4.5,33),(-6,31),(-16,23))]
    if one: F=[F[0]]+[[f[0],P(18,o*1.18)] for f,o in zip(F[1:],(4.5,-6,-16))];F[0][1]=P(48,17)
    T=[P(-4,17),P(8,29),P(19,34)] if not one else [P(-4,17),P(10,27),P(16,14)]
    palm=[P(-14,-12),P(-14,12),P(11,13),P(11,-13)]
    for col,add in((INK,9),(skin,0)):
        for f in F: line(c,f,11.5+add,col)
        line(c,T,13+add,col)
        line(c,palm+[palm[0]],16+add,col)
        c.move_to(*palm[0])
        for q in palm[1:]:c.line_to(*q)
        c.close_path();c.set_source_rgb(*rgb(col));c.fill()
    for i in range(3):
        a=((F[i][0][0]+F[i+1][0][0])/2,(F[i][0][1]+F[i+1][0][1])/2)
        short=min((F[i],F[i+1]),key=lambda f:math.hypot(f[1][0]-f[0][0],f[1][1]-f[0][1]))
        b=((a[0]+short[1][0]-short[0][0]),(a[1]+short[1][1]-short[0][1]))
        line(c,[a,b],3.2)
    line(c,[P(-2,15),P(9,18)],3.2)

def person(c,P,x,y,s,mood='idle',talk=0,look=0,blink=False,arms=None,fat=1.0,tilt=0,walk=None,t=0):
    c.save();c.translate(x,y);c.scale(s,s)
    ell(c,0,6,135*fat,18,(.45,.4,.38),0)
    skin=P.get('skin','e9bb98');top=P['top'];hc=P.get('hair','2b2028');style=P['style'];pants=P.get('pants','4b4757')
    if walk is None:
        lx=(-42,42);ly=(0,0)
    else:
        a=math.sin(walk*9);lx=(-42+a*42,42-a*42);ly=(-max(0,math.cos(walk*9))*28,-max(0,-math.cos(walk*9))*28)
    for i,d in enumerate((-1,1)):
        px=d*40;fx=lx[i];fy=ly[i]
        poly(c,[(px-34,-340),(px+34,-340),(fx+26,-30+fy),(fx-26,-30+fy)],pants,5,px,0)
        box(c,fx-34+d*12,-40+fy,72,38,'3b2b33',18)
    hy=-690
    def head_tf():
        c.translate(0,-575);c.rotate(tilt);c.translate(0,575)
    c.save();head_tf()
    if style=='long': box(c,-132,hy-128,264,300,hc,115,5,0,30)
    if style=='bun': ell(c,0,hy-148,60,52,hc,5,True)
    if style=='scarf': box(c,-138,hy-140,276,290,P['scarf'],125,5,0,40)
    c.restore()
    # gövde
    w=fat
    c.move_to(-82,-572);c.curve_to(-118,-560,-112*w,-480,-108*w,-330);c.line_to(108*w,-330);c.curve_to(112*w,-480,118,-560,82,-572);c.close_path();fs(c,top,5,0,34*w)
    poly(c,[(-38,-570),(38,-570),(30*w,-334),(-30*w,-334)],P.get('shirt','f2ecdc'),4)
    if P.get('apron'): box(c,-70,-445,140,170,P['apron'],18,4,0,20)
    if P.get('tie'): poly(c,[(-12,-565),(12,-565),(18,-430),(0,-405),(-18,-430)],P['tie'],4)
    if P.get('beads'):
        for k in range(9): a=.25+k*.33;ell(c,math.cos(a)*48,-575+math.sin(a)*48,8,8,'e8c15a',3)
    box(c,-24,-600,48,42,dk(skin,.9),8,5)
    # kafa
    c.save();head_tf()
    lk=look*9
    for d in(-1,1): ell(c,d*104,hy+14,19,25,skin,5)
    box(c,-104,hy-118,208,218,skin,94,5,0,40)
    if mood in('shock','strain','shy','stuffed'):
        for d in(-1,1):
            c.save();c.set_source_rgba(.86,.3,.3,.28);c.translate(d*62+lk,hy+36);c.scale(28,16);c.arc(0,0,1,0,6.29);c.fill();c.restore()
    ex=42;ey=hy-6
    for d in(-1,1):
        X=d*ex+lk
        if blink or mood in('closed','happy'):
            c.new_path()
            if mood=='happy': c.arc(X,ey+9,20,3.6,5.8)
            else: line(c,[(X-19,ey),(X+19,ey)],6);continue
            c.set_source_rgb(*INK);c.set_line_width(7);c.stroke();continue
        r=(24,19) if mood not in('shock','strain') else (27,27)
        ell(c,X,ey,r[0],r[1],'ffffff',4)
        ell(c,X+look*9,ey+3,8 if mood!='shock' else 6,9 if mood!='shock' else 6,INK,0)
        lid={'idle':.22,'flat':.5,'sly':.48,'angry':.3,'tired':.55,'stuffed':.45}.get(mood,0)
        if lid:
            c.save();c.translate(X,ey);c.scale(r[0],r[1]);c.arc(0,0,1,0,6.29);c.restore();c.save();c.clip()
            c.rectangle(X-40,ey-40,80,40-r[1]+2*r[1]*lid);c.set_source_rgb(*rgb(skin));c.fill();c.restore()
            yy=ey-r[1]+2*r[1]*lid;hw=r[0]*math.sqrt(max(0,1-((yy-ey)/r[1])**2));line(c,[(X-hw,yy),(X+hw,yy)],5)
    for d in(-1,1):
        X=d*ex+lk;by=ey-38
        a,b={'angry':(14,-4),'shock':(-16,-16),'strain':(-16,0),'tired':(-4,8),'shy':(-14,-2),'sly':(8,-10) if d>0 else (6,0),'happy':(-9,-9),'stuffed':(-12,2)}.get(mood,(0,0))
        # a = iç uç, b = dış uç
        line(c,[(X-d*22,by+a),(X+d*24,by+b)],10,hc)
    line(c,[(lk-1,hy+8),(lk-11,hy+38),(lk+6,hy+41)],5)
    mx=lk;my=hy+68
    if talk:
        rx,ry=(23,10) if talk==1 else (21,21)
        ell(c,mx,my,rx,ry,'692430',4)
        c.save();c.translate(mx,my);c.scale(rx,ry);c.arc(0,0,1,0,6.29);c.restore();c.save();c.clip();c.rectangle(mx-30,my-ry,60,ry*.45);c.set_source_rgb(.97,.95,.9);c.fill()
        if talk==2: ell(c,mx,my+18,17,11,'d8707a',0)
        c.restore()
    elif mood in('idle','happy','shy'):
        c.new_path();c.arc(mx,my-22,30,.8,2.34);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    elif mood=='sly': c.move_to(mx-26,my+2);c.curve_to(mx-6,my+14,mx+18,my+6,mx+30,my-12);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    elif mood=='shock': ell(c,mx,my+4,14,19,'692430',4)
    elif mood=='angry': c.new_path();c.arc(mx,my+24,28,3.95,5.47);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    elif mood=='strain': line(c,[(mx-26,my),(mx-13,my-6),(mx,my),(mx+13,my-6),(mx+26,my)],6)
    elif mood=='stuffed':
        for d in(-1,1): c.new_path();c.arc(mx+d*48,my-10,26,1.57-d*1.57-1,1.57-d*1.57+1);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
        ell(c,mx+int(math.sin(t*11)*5),my,13,9+int(abs(math.sin(t*11))*4),'b5626a',4)
    else: line(c,[(mx-20,my),(mx+20,my)],6)
    if P.get('wrinkle'):
        for d in(-1,1): line(c,[(d*(ex+30)+lk,ey+4),(d*(ex+40)+lk,ey-2)],3);line(c,[(d*40+lk,hy+52),(d*50+lk,hy+76)],3)
    if P.get('glasses'):
        for d in(-1,1):
            c.new_path();c.arc(d*ex+lk,ey+2,32,0,6.29);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
        line(c,[(lk-11,ey),(lk+11,ey)],5)
    if P.get('mustache'): c.move_to(mx-40,my-10);c.curve_to(mx-25,my-36,mx-5,my-26,mx,my-20);c.curve_to(mx+5,my-26,mx+25,my-36,mx+40,my-10);c.curve_to(mx+15,my-14,mx-15,my-14,mx-40,my-10);fs(c,hc,3)
    if style in('long','bun'):
        c.move_to(-110,hy-6);c.curve_to(-128,hy-165,128,hy-165,110,hy-6);c.curve_to(92,hy-70,60,hy-78,28,hy-82);c.curve_to(8,hy-55,-62,hy-52,-110,hy-6);c.close_path();fs(c,hc,5,0,45)
    elif style=='short':
        c.move_to(-107,hy-14);c.curve_to(-126,hy-172,126,hy-172,107,hy-14);c.curve_to(92,hy-80,40,hy-92,20,hy-84);c.curve_to(-20,hy-104,-92,hy-90,-107,hy-14);fs(c,hc,5,0,45)
    elif style=='scarf':
        c.move_to(-112,hy+4);c.curve_to(-132,hy-165,132,hy-165,112,hy+4);c.curve_to(92,hy-100,-92,hy-100,-112,hy+4);fs(c,P['scarf'],5,0,45)
        for k in range(7): ell(c,-66+k*22,hy-104-math.sin(k/6*3.14)*10,4,4,'6c9a7a',0)
    if P.get('clip'):
        for d in(-1,1): poly(c,[(80,hy-92),(80+d*36,hy-112),(80+d*36,hy-72)],'d9483f',4)
        ell(c,80,hy-92,9,9,'d9483f',4)
    c.restore()
    # kollar en üstte
    A=arms if arms else ARM['down']
    for i,d in enumerate((-1,1)):
        sh=(d*88,-540);el=(A[i*2][0]*(1+(fat-1)*.6),A[i*2][1]);hd=(A[i*2+1][0]*(1+(fat-1)*.4),A[i*2+1][1])
        col=top if d<0 else dk(top,.86)
        limb(c,[sh,el,hd],col,44)
        one=d>0 and (math.hypot(A[3][0]-130,A[3][1]+540)<8 or math.hypot(A[3][0]-262,A[3][1]+540)<8)
        hand(c,hd[0],hd[1],el[0],el[1],d,skin,one)
    c.restore()

CH=dict(
 ayse=dict(style='long',hair='3b2320',top='d9a441',pants='54698a',clip=1,skin='efc19c'),
 teyze=dict(style='scarf',scarf='ece4cc',top='7a5782',pants='4a3f55',skin='e3b08b',wrinkle=1,glasses=1,apron='c9d2b8'),
 elif_=dict(style='bun',hair='221a20',top='c4645a',skin='d9a27e'),
 anne=dict(style='short',hair='6b4a3c',top='5d8a78',skin='e8b693',apron='e8d5b5'),
 oglan1=dict(style='short',hair='241c22',top='465a7d',tie='a63d40',skin='d8a47e',mustache=1),
 oglan2=dict(style='short',hair='241c22',top='465a7d',tie='3f7a5a',skin='d8a47e',mustache=1))
