# "Bu dünyada... Ayşe bu dünyada" motoru.  Kullanım: cd <ses klasörü>; python3 engine.py bolum.py sheet|spans|render
import sys,math,subprocess,numpy as np,cairocffi as C,wave,cv2
from multiprocessing import Pool
from draw import *
from sfx import SR,SFX,tone,load
W,H,FPS=1080,1920,30
def split_spans(k,count):
    """En uzun count-1 sessizlikten böler."""
    x=load(k+'.mp3');w=441;r=np.array([np.sqrt(np.mean(x[i:i+w]**2)) for i in range(0,len(x)-w,w)]);on=r>.008
    idx=np.where(on)[0];gaps=[(idx[i+1]-idx[i],idx[i],idx[i+1]) for i in range(len(idx)-1) if idx[i+1]-idx[i]>1]
    cuts=sorted(sorted(gaps,reverse=True)[:count-1],key=lambda g:g[1])
    st=[idx[0]]+[g[2] for g in cuts];en=[g[1]+1 for g in cuts]+[idx[-1]+1]
    return [(round(a*w/SR,2),round(b*w/SR,2)) for a,b in zip(st,en)]
V={}
def load_voices():
    for k in SPANS:
        x=load(k+'.mp3');V[k]=[];L=SPANS[k]
        for i,(s,e) in enumerate(L):
            lo=max(0,s-.1,(L[i-1][1]+.05) if i else 0);hi=min(e+.3,(L[i+1][0]-.05) if i+1<len(L) else 1e9)
            y=x[int(lo*SR):int(hi*SR)]
            w=441;r=np.array([np.sqrt(np.mean(y[j:j+w]**2)) for j in range(0,len(y)-w,w)]);on=np.where(r>.008)[0]
            y=y[max(0,on[0]-3)*w:(on[-1]+6)*w].copy();y[:300]*=np.linspace(0,1,300);y[-600:]*=np.linspace(1,0,600)
            y*=min(.12/(np.sqrt(np.mean(y**2))+1e-9),.95/np.abs(y).max());V[k].append(y)
B=[]
def build():
    global TOT
    t=0
    for b in B:
        b['t0']=t
        if b['k']:
            y=V[b['k']][b['i']];b['y']=y;b['a']=t+b['pre'];b['b']=b['a']+len(y)/SR;t=b['b']+b['gap']
        else: t+=b['dur']
        b['t1']=t
    TOT=t
def L(k,i,cap,who,shot,pre=0,gap=.12,sfx=None): B.append(dict(k=k,i=i,cap=cap,who=who,shot=shot,pre=pre,gap=gap,sfx=sfx))
def P(d,shot,sfx=None,big=None): B.append(dict(k=None,dur=d,shot=shot,who=None,sfx=sfx,big=big))
def A(who,x,y,s,mood='idle',arm='down',look=0,**kw): return dict(who=who,x=x,y=y,s=s,mood=mood,arm=arm,look=look,**kw)
def split(top,bot): return dict(loc='split',top=top,bot=bot)
def props(c,b,sh,u,z): pass
# ================= BACKGROUNDS (dünya koordinatı; ekran -200..1300)
def salon(c,b):
    c.set_source_rgb(*rgb('d6c3a5'));c.paint()
    for x in range(-600,1700,90):
        c.set_source_rgb(*rgb('cdb795'));c.rectangle(x,-500,34,1800);c.fill()
        for y in range(150,1200,140): ell(c,x+62,y,9,9,'bfa482',0)
    box(c,620,330,420,460,'b9d3da',10,6);ell(c,900,450,48,48,'f4e3a1',0);box(c,640,640,380,140,'8fb093',60,0)
    line(c,[(830,330),(830,790)],10);line(c,[(620,560),(1040,560)],10)
    for d,x in((1,560),(-1,1100)):
        poly(c,[(x,300),(x+d*120,300),(x+d*60,640),(x+d*110,860),(x,880)],'a94f4a',5)
    line(c,[(520,296),(1140,296)],14,rgb('6e4a36'))
    box(c,110,400,230,290,'8a5f42',10,6);box(c,135,425,180,240,'e9dcc0',4,4);ell(c,225,520,48,55,'c99a78',4);box(c,160,575,130,90,'4f5d76',30,4);line(c,[(195,538),(255,538)],14,rgb('2b2028'))
    ell(c,460,420,70,70,'f4ecd8',7);line(c,[(460,420),(460,375)],7);line(c,[(460,420),(492,436)],7)
    if b.get('door'): box(c,190,620,420,640,'7c5238',6,7);box(c,230,660,340,230,'6d4630',6,4);box(c,230,940,340,270,'6d4630',6,4);ell(c,560,930,16,16,'e2b84e',4)
    # koltuk
    box(c,-60,900,1200,300,'5f7f74',90,6,540,300);box(c,-110,1010,190,270,'557267',70,6);box(c,1000,1010,190,270,'557267',70,6)
    box(c,30,1110,1020,140,'6b8c80',40,6)
    for x in(200,850): box(c,x-80,935,160,150,'d9a15a' if x<500 else 'c2685c',36,5)
    c.set_source_rgb(*rgb('9c7555'));c.rectangle(-600,1260,2400,900);c.fill();line(c,[(-600,1260),(1700,1260)],6)
    for y in(1330,1430,1560,1720): line(c,[(-600,y),(1700,y)],3,rgb('86623f'))
    ell(c,540,1520,640,170,'a8443f',6);ell(c,540,1520,540,135,'c9785a',0);ell(c,540,1520,420,100,'a8443f',0)
def street_bg(c,b):
    c.set_source_rgb(*rgb('c9d8d4'));c.paint()
    for x,h in[(-250,700),(40,930),(330,640),(640,1010),(900,720),(1180,900)]:
        c.set_source_rgb(*rgb('b1c3c1'));c.rectangle(x,1260-h,210,h);c.fill()
    for x,y,w,col,sign,aw in[(-200,560,480,'c6a488','FIRIN','a94f4a'),(300,470,500,'b4bfa2','ÇEYİZCİ','3f6f7a'),(820,620,520,'c9b08e','BAKKAL','6a8a4a')]:
        box(c,x,y,w,1260-y,col,6,5)
        for k in range(3): box(c,x+40+k*(w-80)/3,y+50,(w-140)/3,140,'6f8b96',6,5);box(c,x+32+k*(w-80)/3,y+190,(w-124)/3,18,dk(col,.85),4,4)
        box(c,x+30,y+250,w-60,90,'34425a',10,5);text(c,sign,x+w/2,y+315,54,'f4ead0')
        for k in range(8):
            xx=x+25+k*(w-50)/8;box(c,xx,y+340,(w-50)/8,75,aw if k%2==0 else 'f2ecdc',18,4)
        box(c,x+50,y+440,w*.5,1260-y-460,'8aa5ad',6,5);box(c,x+w*.64,y+440,w*.26,1260-y-440,'7c5238',6,5)
    c.set_source_rgb(*rgb('cbbfae'));c.rectangle(-600,1260,2400,900);c.fill();line(c,[(-600,1260),(1700,1260)],6)
    for x in range(-600,1800,150): line(c,[(x,1270),(x-(540-x)*.45,1980)],3,rgb('b3a693'))
def room(c,b):
    c.set_source_rgb(*rgb('b9a7c4'));c.paint()
    box(c,110,560,300,380,'e8ddc8',8,6);box(c,140,590,240,200,'d98a7a',8,4);text(c,'DİYET',260,870,52,'5a3d4f')
    box(c,720,820,300,30,'7c5238',6,5)
    for k,col in enumerate(['c4645a','5f8a78','d9a441','465a7d']): box(c,735+k*65,700,48,120,col,6,4)
    box(c,-100,1180,1300,600,'8f6f9a',60,6)
def kitchen(c,b):
    c.set_source_rgb(*rgb('e0cda2'));c.paint()
    for x in range(-200,1300,120): line(c,[(x,500),(x,1100)],3,rgb('cdb785'))
    for y in range(500,1100,120): line(c,[(-200,y),(1300,y)],3,rgb('cdb785'))
    box(c,80,560,330,200,'a87550',10,6);line(c,[(245,560),(245,760)],6)
    box(c,-100,1180,1300,500,'9a6a48',10,6);box(c,-100,1150,1300,50,'c9b9a0',8,5)
    box(c,700,930,330,240,'8d9099',40,7,865,60);box(c,675,900,380,50,'a5a8b0',22,6);ell(c,865,890,36,22,'3b2b33',5)
    for k in range(3): line(c,[(780+k*85,870),(760+k*85,820),(790+k*85,770)],10,rgb('f4f0e6'))
BG=dict(salon=salon,street=street_bg,room=room,kitchen=kitchen)
def camm(c,cx,cy,z,sc=1.0): c.translate(540,1000);c.scale(z*sc,z*sc);c.translate(-cx,-cy)
CACHE={}
def surface_np(s): s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_width(),4)
def bgimg(loc,cam,b,h=H):
    key=(loc,cam,bool(b.get('door')),h)
    if key not in CACHE:
        s=C.ImageSurface(C.FORMAT_RGB24,W,h);c=C.Context(s)
        cx,cy,z=cam;c.translate(540,1000 if h==H else h*.62);c.scale(z,z);c.translate(-cx,-cy);BG[loc](c,b)
        a=surface_np(s).copy()
        if z>1.6: a=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//4,h//4),interpolation=cv2.INTER_AREA),(0,0),(z-1)*3.2),(W,h))
        CACHE[key]=a
    return CACHE[key]
# ================= props
def borek(c,x,y,s=1.0):
    ell(c,x,y+14*s,82*s,18*s,'f4efe2',4)
    for dx,dy in((-34,0),(30,2),(-2,-24)):
        box(c,x+(dx-30)*s,y+(dy-18)*s,62*s,34*s,'dc9b45',14*s,4);line(c,[(x+(dx-18)*s,y+(dy-4)*s),(x+(dx+18)*s,y+(dy+2)*s)],4,rgb('a96c2a'))
def glass(c,x,y):
    ell(c,x,y+62,52,12,'d94a43',4);c.move_to(x-32,y-40);c.curve_to(x-8,y,x-40,y+20,x-24,y+58);c.line_to(x+24,y+58);c.curve_to(x+40,y+20,x+8,y,x+32,y-40);c.close_path();fs(c,'a83a24',4)
def flower(c,x,y):
    poly(c,[(x-34,y-20),(x+34,y-20),(x,y+80)],'e9dcc0',4)
    for dx,dy,col in((-30,-36,'d9483f'),(0,-56,'e58aa0'),(30,-36,'d9483f'),(-5,-28,'e5b23c')): ell(c,x+dx,y+dy,23,23,col,4);ell(c,x+dx,y+dy,7,7,'f4ead0',0)
def mouth(y,tt):
    i=int(tt*SR);a=y[max(0,i-600):i+600]
    if tt<0 or not len(a):return 0
    r=np.sqrt(np.mean(a*a));return 0 if r<.025 else (1 if r<.1 else 2)
def smooth(u): u=max(0,min(1,u));return u*u*(3-2*u)
def armpose(name,prev,u): return [tuple(p+(q-p)*u for p,q in zip(a,b)) for a,b in zip(ARM[prev],ARM[name])]
LAST={}
def draw_actor(c,a,b,bi,t,prevshot):
    who=a['who'];u=t-b['t0'];key='elif_' if who=='elif_' else who
    speaking=b['who']==who and b['k'] and b['a']<=t<=b['b']
    m=mouth(b['y'],t-b['a']) if speaking else 0
    # önceki karedeki kol pozundan yumuşak geçiş
    prev=a['arm']
    for q in range(bi-1,max(-1,bi-4),-1):
        sh=B[q]['shot'];acts=sh.get('actors') or [sh['top']['actor'],sh['bot']['actor']]
        hit=[z for z in acts if z['who']==who]
        if hit: prev=hit[0]['arm'];break
    arms=armpose(a['arm'],prev,smooth(u/.22))
    if a['arm'] in('explain','no') and speaking:
        k=math.sin(t*8)*16;arms=[(x,y+(k if i in(1,3) else 0)) for i,(x,y) in enumerate(arms)]
    if a['arm']=='eat': k=abs(math.sin(t*7))*30;arms[3]=(arms[3][0],arms[3][1]+k)
    x=a['x'];walk=None
    if a.get('walkin') and u<1.4: x=a['x']-520*(1-smooth(u/1.4));walk=u if u<1.3 else None
    if b['shot'].get('walk')==who and u<.9: x=a['x']-420*(1-smooth(u/.9));walk=u
    br=math.sin(t*2.4+len(who))*3
    y=a['y']+br-(abs(math.sin(t*7))*7 if speaking else 0)
    tilt=(math.sin(t*3.3)*.035 if speaking else 0)+(.06*a['look'] if a['mood'] in('sly','flat') else 0)
    blink=((t+len(who)*.7)%3.3)<.11 and a['mood'] not in('shock','stuffed')
    person(c,CH[who],x,y,a['s'],a['mood'],m,a['look'],blink,arms,a.get('fat',1.0),tilt,walk,t)
    s=a['s']
    if a.get('tray'): borek(c,x,y-405*s,s*1.25)
    if a.get('flower'): flower(c,x,y-465*s)
    if a['arm']=='phone' and u>.1:
        hx,hy=arms[3];c.save();c.translate(x+hx*s,y+hy*s-18*s);c.rotate(-.15);box(c,-24*s,-55*s,48*s,100*s,'2f2b38',12*s,4);ell(c,0,-38*s,7*s,7*s,'8d8f99',0);c.restore()
def wrap(c,s,size,maxw):
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size)
    out=['']
    for w in s.split():
        n=(out[-1]+' '+w).strip()
        if c.text_extents(n)[4]>maxw and out[-1]:out.append(w)
        else:out[-1]=n
    return out
COL=dict(n='ffd83d',ayse='ffffff',teyze='e9c8ff',elif_='ffc2b4',anne='bfeacb')
def chunks(s):
    o=[];cur=[]
    for x in s.split():
        cur.append(x)
        if len(' '.join(cur))>=20 or (x[-1] in '.!?,' and len(' '.join(cur))>=9):o.append(' '.join(cur));cur=[]
    if cur:o.append(' '.join(cur))
    return o
def caption(c,b,t):
    ch=chunks(b['cap']);tot=sum(map(len,ch));u=(t-b['a'])/(b['b']-b['a'])*tot;acc=0
    for s in ch:
        acc+=len(s)
        if u<=acc:break
    age=t-b['a'];size=62
    for n,l in enumerate(wrap(c,s,size,900)): text(c,l,540,(985 if b['shot']['loc']=='split' else 1500)+n*74,size,COL[b['who']],15)
def frame(n):
    t=n/FPS;bi=max(i for i,b in enumerate(B) if b['t0']<=t);b=B[bi];sh=b['shot'];u=t-b['t0']
    surf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(surf);arr=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)
    push=1+min(u,4)*.012
    if sh['loc']=='split':
        for k,(part,y0) in enumerate(((sh['top'],0),(sh['bot'],960))):
            a=part['actor'];cam=(540,960,1.7)
            surf.flush();arr[y0:y0+960]=bgimg(part['loc'],cam,part,960);surf.mark_dirty()
            c.save();c.rectangle(0,y0,W,960);c.clip();c.translate(540,y0+960*.6);c.scale(1.75*push,1.75*push);c.translate(-540,-990)
            draw_actor(c,a,b,bi,t,None);c.restore()
        line(c,[(0,960),(1080,960)],18)
    else:
        cx,cy,z=sh['cam'];bg=bgimg(sh['loc'],sh['cam'],sh)
        M=np.float32([[push,0,540*(1-push)],[0,push,1000*(1-push)]])
        shake=(b.get('big') or b['sfx']=='boom') and u<.35
        if shake: M[0,2]+=math.sin(t*90)*18;M[1,2]+=math.cos(t*77)*14
        surf.flush();arr[:]=cv2.warpAffine(bg,M,(W,H),borderMode=cv2.BORDER_REPLICATE);surf.mark_dirty()
        c.save()
        if shake:c.translate(math.sin(t*90)*18,math.cos(t*77)*14)
        camm(c,cx,cy,z,push)
        for a in sh['actors']: draw_actor(c,a,b,bi,t,None)
        props(c,b,sh,u,z)
        c.restore()
    if b.get('big') and u<.8: text(c,b['big'],540,560,190*min(1,.5+u*4),'ffffff',34)
    if b['k'] and b['a']<=t<=b['b']+b['gap']: caption(c,b,min(t,b['b']))
    surf.flush();return arr
def mix():
    N=int(TOT*SR);m=np.zeros(N+SR)
    def put(y,t,g=1):
        i=max(0,int(t*SR));j=min(len(m),i+len(y));m[i:j]+=y[:j-i]*g
    for b in B:
        if b['k']: put(b['y'],b['a'])
        if b['sfx']: put(SFX[b['sfx']],b['t0'],.45)
        if b.get('big'):
            for k in range(5): put(SFX['pop'],b['t0']+k*.1,.4)
    beat=.34;t=0;k=0;notes=[262,330,392,330,220,262,330,262,175,220,262,220,196,247,294,247]
    while t<TOT-.3:
        f=notes[k%16];put(tone(f,f,.3,.022,10),t)
        if k%4==0: put(tone(f/2,f/2,.6,.032,5),t)
        t+=beat;k+=1
    w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(m[:N],-.98,.98)*32767).astype(np.int16).tobytes());w.close()
def seg(a):
    k,n0,n1=a
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',f'seg{k:02d}.mp4'],stdin=subprocess.PIPE)
    for n in range(n0,n1):p.stdin.write(frame(n).tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__':
    exec(compile(open(sys.argv[1]).read(),sys.argv[1],'exec'),globals())
    nf=int(TOT*FPS)
    if sys.argv[2]=='sheet':
        ts=[b['t0']+(b['t1']-b['t0'])*.65 for b in B]
        for i,x in enumerate(ts): cv2.imwrite(f'k{i:02d}.png',cv2.resize(frame(int(x*FPS))[:,:,:3],(270,480),interpolation=cv2.INTER_AREA))
        subprocess.run(f'ffmpeg -v error -y -framerate 1 -i k%02d.png -vf tile=8x{math.ceil(len(ts)/8)} -frames:v 1 sheet.jpg',shell=True)
        print(TOT,len(ts))
    else:
        mix();n=12
        with Pool(2) as Pl:Pl.map(seg,[(k,nf*k//n,nf*(k+1)//n) for k in range(n)],chunksize=1)
        open('list.txt','w').write(''.join(f"file seg{k:02d}.mp4\n" for k in range(n)))
        subprocess.run('ffmpeg -v error -y -f concat -i list.txt -i mix.wav -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -ar 44100 -shortest -movflags +faststart '+OUT,shell=True,check=True)
        print('done',TOT)
