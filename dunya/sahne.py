# Ortak sahne kodu (v2). Bölüm dosyası bunu exec eder; engine.py genel isim alanında çalışır.
import insan,mekan
from insan import POSE
BG.update(street=mekan.street,kitchen=mekan.kitchen,bus=mekan.bus)
COL=dict(n='ffd83d',ayse='ffffff',anne='bfeacb',sofor='9fd8ff',amca='ffc9a0',teyze='e9c8ff')
def a(who,x,pose='down',mood='idle',look=0,val=None,seat=False,y=1500,s=1.0,**kw):
    return dict(who=who,x=x,arm=pose,mood=mood,look=look,val=val,seat=seat,y=y,s=s,**kw)
def S(loc,cam,*actors,**kw): return dict(loc=loc,cam=cam,actors=list(actors),**kw)
def CU(loc,act,z=1.9,cy=None):
    hy=act['y']-785*act['s']+(150*act['s'] if act['seat'] else 0)
    return S(loc,(act['x'],cy or hy+70,z),act)
WIDE=(540,1010,1.0);MID=(540,900,1.3)
def SPLIT(top,bot): return dict(loc='split',top=top,bot=bot)
def half(loc,act): return dict(loc=loc,actor=act)
# ---------- çizim
def actor(c,A,b,bi,t):
    who=A['who'];u=t-b['t0'];sp=b['who']==who and b['k'] and b['a']<=t<=b['b']
    m=mouth(b['y'],t-b['a']) if sp else 0
    prev=A['arm']
    for q in range(bi-1,max(-1,bi-4),-1):
        sh=B[q]['shot'];acts=sh.get('actors') or [sh['top']['actor'],sh['bot']['actor']]
        hit=[z for z in acts if z['who']==who]
        if hit: prev=hit[0]['arm'];break
    k=smooth(u/.28)
    H=[[p+(q-p)*k for p,q in zip(POSE[prev][i],POSE[A['arm']][i])] for i in(0,1)]
    ph=len(who)*.9
    if sp and A['arm'] in('explain','shrug','one','point','up'):
        H[1][1]+=math.sin(t*7)*14;H[1][0]+=math.sin(t*4.3)*9
        if A['arm']!='one' and A['arm']!='point': H[0][1]+=math.sin(t*6+1)*12
    else: H[0][1]+=math.sin(t*2.2+ph)*3;H[1][1]+=math.sin(t*2.2+ph+1)*3
    x=A['x'];walk=None
    if A.get('walkin') and u<1.3: d=A['walkin'];x=A['x']+d*430*(1-smooth(u/1.3));walk=u if u<1.2 else None
    br=math.sin(t*2.3+ph)*2.5
    nod=(math.sin(t*8.5)*3.5 if sp else 0)
    tilt=(math.sin(t*3.1+ph)*.04 if sp else math.sin(t*.9+ph)*.012)+A.get('tilt',0)
    look=A['look']
    if not sp and int((t+ph)/2.7)%3==2: look=look*.4
    blink=((t+ph*.8)%3.4)<.11 and A['mood'] not in('shock','happy')
    y=A['y']
    if A['seat']: mekan.seat(c,x,y)
    insan.person(c,insan.CH[who],x,y+(br if not A['seat'] else 0),A['s'],A['mood'],m,look,blink,H,A['seat'],tilt,nod,walk,A.get('prop'))
def bub(c,A,b,t,cam=None):
    if A.get('val') is None: return
    v=A['val'];old=A.get('old');delta=None;age=9;x=A['x']
    if A.get('walkin') and t-b['t0']<1.3: x+=A['walkin']*430*(1-smooth((t-b['t0'])/1.3))
    if old is not None:
        u=t-b['t0']-A.get('at',.35)
        if u<0: v=old
        else:
            k=smooth(u/.8);v=int(round(old+(A['val']-old)*k));delta=A['val']-old;age=u
    hy=A['y']-(985-(150 if A['seat'] else 0))*A['s']
    if cam: m=(540-185*cam[2]*.95)/cam[2];x=max(cam[0]-m,min(cam[0]+m,x))
    insan.bubble(c,x,hy,v,.95*A['s'],delta,age)
def frame(n):
    t=n/FPS;bi=max(i for i,b in enumerate(B) if b['t0']<=t);b=B[bi];sh=b['shot'];u=t-b['t0']
    surf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(surf);arr=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)
    push=1+min(u,4)*.011
    if sh['loc']=='split':
        for k,(part,y0) in enumerate(((sh['top'],0),(sh['bot'],960))):
            A=part['actor'];cy=A['y']-760*A['s']
            surf.flush();arr[y0:y0+960]=bgimg(part['loc'],(A['x'],cy,1.7),part,960);surf.mark_dirty()
            c.save();c.rectangle(0,y0,W,960);c.clip();c.translate(540,y0+595);c.scale(1.7*push,1.7*push);c.translate(-A['x'],-cy)
            actor(c,A,b,bi,t);bub(c,A,b,t);c.restore()
        line(c,[(0,960),(1080,960)],18)
    else:
        cx,cy,z=sh['cam'];bg=bgimg(sh['loc'],sh['cam'],sh)
        dx=dy=0
        if sh['loc']=='bus': dy=math.sin(t*5.3)*3+math.sin(t*13)*1.4
        if b['sfx']=='boom' and u<.4: dx=math.sin(t*90)*18;dy=math.cos(t*77)*14
        M=np.float32([[push,0,540*(1-push)+dx],[0,push,1000*(1-push)+dy]])
        surf.flush();arr[:]=cv2.warpAffine(bg,M,(W,H),borderMode=cv2.BORDER_REPLICATE);surf.mark_dirty()
        c.save();c.translate(dx,dy);camm(c,cx,cy,z,push)
        for A in sh['actors']: actor(c,A,b,bi,t)
        if sh.get('table'): mekan.table(c)
        for A in sh['actors']: bub(c,A,b,t,sh['cam'])
        c.restore()
    if b.get('big') and u<.9: text(c,b['big'],540,330,150*min(1,.55+u*4),'ffffff',30)
    if b['k'] and b['a']<=t<=b['b']+b['gap']: caption(c,b,min(t,b['b']))
    surf.flush();return arr
R='sofor';AM='amca';AY='ayse';AN='anne';TZ='teyze'
rich=182412
