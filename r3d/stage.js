/* Roblox tarzı 3D sahne (three.js). window.setup(timeline) -> window.frame(t) JPEG dataURL. Görseller tamamen kodla. */
const W=1080,H=1920,GW=810,GH=1440,T3=THREE;
const out=document.createElement('canvas');out.width=W;out.height=H;const g=out.getContext('2d');
const R=new T3.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(GW,GH,false);
R.shadowMap.enabled=true;R.shadowMap.type=T3.PCFSoftShadowMap;R.toneMapping=T3.ACESFilmicToneMapping;R.toneMappingExposure=1.05;R.outputColorSpace=T3.SRGBColorSpace;
const MATS={};function mat(c,o){const k=c+JSON.stringify(o||{});return MATS[k]||(MATS[k]=new T3.MeshStandardMaterial(Object.assign({color:c,roughness:.62,metalness:.04},o||{})));}
const GEO={};function rbox(w,h,d,r){const k=[w,h,d,r].join();if(GEO[k])return GEO[k];r=Math.min(r,w/2.01,h/2.01,d/2.01);
 const ge=new T3.BoxGeometry(w,h,d,6,6,6),p=ge.attributes.position,v=new T3.Vector3(),c=new T3.Vector3(),n=ge.attributes.normal;
 const ix=w/2-r,iy=h/2-r,iz=d/2-r;const snap=(x,half,inner)=>{const a=Math.abs(x),s=Math.sign(x);const u=a/half;return s*(u>.99?half:u>.6?inner+r*.5:u>.3?inner:inner*u/.33);};
 for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);v.set(snap(v.x,w/2,ix),snap(v.y,h/2,iy),snap(v.z,d/2,iz));
  c.set(T3.MathUtils.clamp(v.x,-ix,ix),T3.MathUtils.clamp(v.y,-iy,iy),T3.MathUtils.clamp(v.z,-iz,iz));v.sub(c);if(v.lengthSq()>0){v.normalize();n.setXYZ(i,v.x,v.y,v.z);v.multiplyScalar(r).add(c);}else v.add(c);p.setXYZ(i,v.x,v.y,v.z);}
 return GEO[k]=ge;}
function box(par,w,h,d,c,x,y,z,o){o=o||{};const m=new T3.Mesh(rbox(w,h,d,o.r===undefined?Math.min(w,h,d)*.18:o.r),o.m||mat(c,o.mo));m.position.set(x,y,z);m.castShadow=o.cast!==false;m.receiveShadow=true;if(o.ry)m.rotation.y=o.ry;if(o.rz)m.rotation.z=o.rz;if(o.rx)m.rotation.x=o.rx;par.add(m);return m;}
function cyl(par,r1,r2,h,c,x,y,z,seg){const m=new T3.Mesh(new T3.CylinderGeometry(r1,r2,h,seg||20),mat(c));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;par.add(m);return m;}
function ball(par,r,c,x,y,z,o){const m=new T3.Mesh(new T3.SphereGeometry(r,18,14),mat(c,o));m.position.set(x,y,z);m.castShadow=true;par.add(m);return m;}
function canvasTex(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;const t=new T3.CanvasTexture(c);t.colorSpace=T3.SRGBColorSpace;t.anisotropy=8;return {c,x:c.getContext('2d'),t};}
function sign(par,text,w,h,x,y,z,bg,fg){const k=canvasTex(512,Math.round(512*h/w)),c=k.x;c.fillStyle=bg;c.fillRect(0,0,512,k.c.height);c.fillStyle=fg;c.textAlign='center';c.textBaseline='middle';let s=k.c.height*.62;do{c.font='900 '+s+'px Anton,sans-serif';s-=4;}while(c.measureText(text).width>470);c.fillText(text,256,k.c.height/2+4);
 const m=new T3.Mesh(new T3.PlaneGeometry(w,h),new T3.MeshBasicMaterial({map:k.t,toneMapped:false}));m.position.set(x,y,z);par.add(m);return m;}
/* ---------- karakter ---------- */
const CH={kupmavi:{skin:'#f6c9a0',hair:'#3a2418',style:'hood',top:'#2f8cff',pants:'#39415c',shoe:'#ffffff',s:1.0,dot:1},
 kupturuncu:{skin:'#f6c9a0',hair:'#5a3420',style:'hood',top:'#ff8a1f',pants:'#2f4a7a',shoe:'#ffffff',s:.96,dot:1},
 kuppembe:{skin:'#f6c9a0',hair:'#6b3a22',style:'long',top:'#ff5fa2',inner:'#ffffff',pants:'#4a4f8a',shoe:'#ffffff',clip:'#ffd400',s:.97,dot:1},
 kupsevgili:{skin:'#e8b189',hair:'#1f1a18',style:'short',top:'#19b5a5',pants:'#3a3f55',shoe:'#ffffff',s:1.06,dot:1},
 kupmudur:{skin:'#e8b189',hair:'#4a4038',style:'bald',top:'#4a4f63',inner:'#ffffff',pants:'#33384a',shoe:'#111111',s:1.1,tie:'#e0312f',mus:'#4a4038',dot:1},
 kupdede:{skin:'#e9b88f',hair:'#f2f2f2',style:'bald',top:'#4f9b58',pants:'#6a5a44',shoe:'#a9452f',s:.98,mus:'#f2f2f2',dot:1},
 kupnine:{skin:'#eab58c',hair:'#e0407f',style:'scarf',top:'#8f5bd0',pants:'#54395f',shoe:'#a9452f',s:1.0,dot:1},
 kup:{skin:'#f6c9a0',hair:'#3a2418',style:'hood',top:'#22b573',pants:'#2f4a7a',shoe:'#ffffff',s:1.0,dot:1},
 kupark:{skin:'#e3a87c',hair:'#1f1a18',style:'hood',top:'#ff9f1c',pants:'#3a3f55',shoe:'#ffffff',s:.96,dot:1},
 kupanne:{skin:'#f1bd93',hair:'#6a3a2a',style:'hood',top:'#ff6f91',pants:'#54395f',shoe:'#ffffff',s:1.04,dot:1},
 ayse:{skin:'#f3c29a',hair:'#4a2a1c',style:'long',top:'#ffc72c',inner:'#ffffff',pants:'#2f6fb5',shoe:'#ffffff',clip:'#e0312f',s:.96,lash:1},
 anne:{skin:'#eebc95',hair:'#3a2418',style:'bun',top:'#3fa37a',pants:'#36405a',shoe:'#7a4a36',s:1.03,lash:1},
 teyze:{skin:'#eab58c',hair:'#8d5bb5',style:'scarf',top:'#b0527a',pants:'#54395f',shoe:'#3a2a2a',s:.98,lash:1},
 amca:{skin:'#e3a87c',hair:'#b9b4ae',style:'bald',top:'#6b7f95',pants:'#3d3d46',shoe:'#222222',s:1.06,mus:'#8f8a84'},
 adam:{skin:'#dfa373',hair:'#1f1a18',style:'short',top:'#d8533f',pants:'#2b3442',shoe:'#eeeeee',s:1.08},
 kadin:{skin:'#f0bd96',hair:'#c2702f',style:'long',top:'#ff7aa8',pants:'#3a3f55',shoe:'#ffffff',s:.99,lash:1},
 trader:{skin:'#f1bd93',hair:'#231a17',style:'short',top:'#1c2338',inner:'#ffffff',pants:'#2a3250',shoe:'#f4f4f4',s:1.0},
 dede:{skin:'#e0ac84',hair:'#eeeeee',style:'bald',top:'#7a6a4f',pants:'#4a4438',shoe:'#33261f',s:.97,mus:'#eeeeee'},
 cocuk:{skin:'#f3c29a',hair:'#7a4b22',style:'cap',top:'#35b56a',pants:'#30486e',shoe:'#d33',s:.74},
 mudur:{skin:'#e8b189',hair:'#2e2624',style:'short',top:'#4a4f63',inner:'#ffffff',pants:'#33384a',shoe:'#111111',s:1.07,tie:'#c8322e',mus:'#2e2624'}};
function drawFace(k,ch,mood,mouth,blink){const c=k.x;c.clearRect(0,0,256,256);const ink='#1b1210';c.lineCap='round';c.lineJoin='round';
 const big=mood==='shock';if(ch.dot){c.fillStyle=ink;for(const s of[-1,1]){const ex=128+s*48;if(blink&&!big){c.strokeStyle=ink;c.lineWidth=10;c.beginPath();c.moveTo(ex-14,108);c.lineTo(ex+14,108);c.stroke();}else{c.beginPath();c.arc(ex,108,big?21:15,0,7);c.fill();}
  const bi={angry:[20,-10],sad:[-14,8],shock:[-16,-16],sly:[s>0?-16:8,s>0?-12:4]}[mood];if(bi){c.strokeStyle=ch.style==='bald'?ch.hair:ink;c.lineWidth=11;c.beginPath();c.moveTo(ex-s*22,70+bi[0]);c.lineTo(ex+s*22,68+bi[1]);c.stroke();}}}
 else for(const s of[-1,1]){const ex=128+s*50,ey=108;
  if(blink&&!big){c.strokeStyle=ink;c.lineWidth=9;c.beginPath();c.moveTo(ex-22,ey);c.quadraticCurveTo(ex,ey+10,ex+22,ey);c.stroke();}
  else if(mood==='happy'){c.strokeStyle=ink;c.lineWidth=11;c.beginPath();c.moveTo(ex-22,ey+8);c.quadraticCurveTo(ex,ey-22,ex+22,ey+8);c.stroke();}
  else{c.fillStyle='#fff';c.beginPath();c.ellipse(ex,ey,big?31:25,big?37:(mood==='sly'||mood==='flat'?16:29),0,0,7);c.fill();c.lineWidth=5;c.strokeStyle=ink;c.stroke();
   c.fillStyle='#3a2116';c.beginPath();c.arc(ex+(mood==='sly'?9:0),ey+2,big?11:15,0,7);c.fill();c.fillStyle=ink;c.beginPath();c.arc(ex+(mood==='sly'?9:0),ey+2,big?6:8,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(ex+6,ey-6,5,0,7);c.fill();
   if(ch.lash){c.strokeStyle=ink;c.lineWidth=6;c.beginPath();c.moveTo(ex+s*22,ey-14);c.lineTo(ex+s*36,ey-26);c.stroke();}}
  const bi={angry:[20,-8],sad:[-14,6],shock:[-14,-14],sly:[s>0?-14:8,s>0?-10:4],flat:[6,6]}[mood]||[0,0];
  c.strokeStyle=ch.style==='bald'?ch.hair:'#2a1a12';c.lineWidth=11;c.beginPath();c.moveTo(ex-s*24,ey-46+bi[0]);c.lineTo(ex+s*24,ey-48+bi[1]);c.stroke();}
 c.fillStyle='rgba(235,110,100,.28)';for(const s of[-1,1]){c.beginPath();c.ellipse(128+s*78,160,20,13,0,0,7);c.fill();}
 const my=190;c.strokeStyle=ink;c.fillStyle='#6b1f22';c.lineWidth=8;
 if(mouth>0||mood==='shock'){const h=mood==='shock'&&!mouth?26:mouth*15+6,w=mood==='happy'?40:28;c.beginPath();c.ellipse(128,my,w,h,0,0,7);c.fill();c.stroke();c.fillStyle='#fff';c.fillRect(128-w*.6,my-h+4,w*1.2,8);c.fillStyle='#e8737b';c.beginPath();c.ellipse(128,my+h*.5,w*.55,h*.3,0,0,7);c.fill();}
 else if(mood==='happy'){c.beginPath();c.moveTo(86,my-14);c.quadraticCurveTo(128,my+50,170,my-14);c.closePath();c.fill();c.stroke();}
 else{c.beginPath();const d=mood==='sad'||mood==='angry'?-20:mood==='flat'?0:18;c.moveTo(100,my);c.quadraticCurveTo(mood==='sly'?140:128,my+d,156,my-(mood==='sly'?16:0));c.stroke();}
 if(ch.mus){c.strokeStyle=ch.mus;c.lineWidth=17;c.beginPath();c.moveTo(82,182);c.quadraticCurveTo(108,154,128,170);c.quadraticCurveTo(148,154,174,182);c.stroke();}
 k.t.needsUpdate=true;}
function person(name){const ch=CH[name]||CH.adam,root=new T3.Group(),body=new T3.Group();root.add(body);
 const legs=[],arms=[];for(const s of[-1,1]){const hip=new T3.Group();hip.position.set(s*.23,.9,0);body.add(hip);box(hip,.42,.9,.46,ch.pants,0,-.45,0,{r:.08});box(hip,.45,.2,.56,ch.shoe,0,-.82,.05,{r:.08});legs.push(hip);}
 const torso=new T3.Group();torso.position.y=.9;body.add(torso);box(torso,.98,.98,.52,ch.top,0,.49,0,{r:.1});
 if(ch.inner){box(torso,.34,.8,.04,ch.inner,0,.52,.262,{r:.02});}if(ch.tie)box(torso,.1,.62,.05,ch.tie,0,.55,.285,{r:.02});box(torso,1.0,.12,.54,'#2b2b33',0,.04,0,{r:.04});
 for(const s of[-1,1]){const sh=new T3.Group();sh.position.set(s*.72,.86,0);torso.add(sh);box(sh,.4,.62,.44,ch.top,0,-.2,0,{r:.1});box(sh,.36,.24,.4,ch.skin,0,-.62,0,{r:.09});box(sh,.34,.18,.38,ch.skin,0,-.8,0,{r:.09});arms.push(sh);}
 const head=new T3.Group();head.position.y=1.0;torso.add(head);cyl(head,.17,.17,.12,ch.skin,0,.03,0);box(head,.86,.82,.76,ch.skin,0,.48,0,{r:ch.dot?.07:.26});
 const face=canvasTex(256,256);const fm=new T3.Mesh(new T3.PlaneGeometry(.74,.74),new T3.MeshStandardMaterial({map:face.t,transparent:true,roughness:.7,depthWrite:false}));fm.position.set(0,.46,.384);head.add(fm);
 const hc=ch.hair,st=ch.style,top=()=>{box(head,.96,.3,.86,hc,0,.9,-.02,{r:.14});box(head,.94,.6,.22,hc,0,.62,-.36,{r:.1});for(const s of[-1,1])box(head,.12,.46,.56,hc,s*.45,.68,-.1,{r:.05});};
 if(st==='hood'){box(head,.98,.2,.88,ch.top,0,.95,-.03,{r:.06});box(head,.98,.98,.22,ch.top,0,.48,-.47,{r:.06});for(const s of[-1,1])box(head,.12,.9,.8,ch.top,s*.49,.48,-.06,{r:.05});box(head,.7,.12,.2,ch.hair,0,.84,.33,{r:.04});box(torso,.56,.3,.05,ch.top,0,.28,.285,{r:.03});for(const s of[-1,1])box(torso,.05,.34,.04,'#ffffff',s*.1,.76,.28,{r:.02});}
 else if(st==='long'){top();box(head,.98,1.1,.3,hc,0,.3,-.38,{r:.14});for(const s of[-1,1])box(head,.2,.95,.34,hc,s*.47,.36,-.12,{r:.09});box(head,.6,.16,.2,hc,-.14,.86,.34,{r:.07,rz:.18});if(ch.clip)box(head,.26,.12,.12,ch.clip,.3,.88,.42,{r:.05,rz:-.3});}
 else if(st==='bun'){top();ball(head,.27,hc,0,1.14,-.2);box(head,.5,.14,.18,hc,.16,.86,.33,{r:.06,rz:-.16});}
 else if(st==='scarf'){box(head,.98,.36,.9,hc,0,.9,-.02,{r:.17});box(head,.96,.9,.26,hc,0,.46,-.36,{r:.12});for(const s of[-1,1])box(head,.14,.86,.62,hc,s*.46,.46,-.06,{r:.06});box(head,.5,.2,.2,hc,0,.02,.26,{r:.09});}
 else if(st==='bald'){for(const s of[-1,1])box(head,.14,.34,.6,hc,s*.44,.52,-.08,{r:.06});box(head,.86,.4,.14,hc,0,.42,-.37,{r:.06});}
 else if(st==='cap'){box(head,.96,.3,.86,'#e24b3b',0,.92,0,{r:.14});box(head,.6,.07,.34,'#e24b3b',0,.8,.52,{r:.03});box(head,.92,.3,.2,hc,0,.62,-.36,{r:.08});}
 else{top();box(head,.72,.16,.2,hc,.06,.9,.32,{r:.07,rz:.1});}
 root.scale.setScalar(ch.s);root.userData={ch,body,torso,head,arms,legs,face,key:''};return root;}
/* kol açıları: [x(öne/yukarı), z(yana)] sol, sağ */
const POSE={down:[[0,-.06],[0,.06]],up:[[-2.9,-.35],[-2.9,.35]],point:[[0,-.08],[-1.55,.05]],shrug:[[-.5,-.75],[-.5,.75]],cheeks:[[-2.05,.42],[-2.05,-.42]],
 hold:[[-1.1,.2],[-1.1,-.2]],one:[[0,-.08],[-2.6,.3]],wave:[[0,-.1],[-2.85,.5]],think:[[-.4,.1],[-2.0,-.5]],arms:[[-2.7,-.7],[-2.7,.7]],phone:[[0,-.06],[-1.75,-.35]],tel:[[0,-.06],[-1.28,-.22]],run:[[-.9,-.1],[.9,.1]],type:[[-1.35,.12],[-1.35,-.12]],hips:[[.25,-.55],[.25,.55]]};
const ease=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);},back=u=>{u=Math.max(0,Math.min(1,u))-1;return 1+2.7*u*u*u+1.7*u*u;};
function animate(p,a,t,u){const d=p.userData,ph=(a.id||a.who).length*1.3;let mood=a.mood||'idle';const talking=(a.talk||[]).some(s=>t>=s[0]&&t<=s[1]);
 const mouth=talking?[1,2,0,2,1,0,2][Math.floor(t*11)%7]:0;const blink=((t+ph*.7)%3.1)<.12;
 const key=mood+mouth+blink;if(key!==d.key){drawFace(d.face,d.ch,mood,mouth,blink);d.key=key;}
 let x=a.x||0,z=a.z||0,ry=a.ry||0,walking=false;
 if(a.from){const k=ease(u/(a.dur||1.2));x=a.from[0]+(x-a.from[0])*k;z=a.from[1]+(z-a.from[1])*k;walking=k<1;if(walking&&!a.back)ry=Math.atan2((a.x||0)-a.from[0],(a.z||0)-a.from[1]);}
 const pose=walking?'run':(a.pose||'down'),P=POSE[pose]||POSE.down,k=ease(u/.22),P0=POSE[a.prev||'down']||POSE.down;
 for(let i=0;i<2;i++){let ax=P0[i][0]+(P[i][0]-P0[i][0])*k,az=P0[i][1]+(P[i][1]-P0[i][1])*k;const sg=i?1:-1;
  if(walking)ax=Math.sin(t*11)*.9*sg;else{ax+=Math.sin(t*2.3+ph+i)*.05;if(talking&&(pose!=='down'||i===1))ax-=(pose==='down'?.35:0)+Math.sin(t*8+i*2)*.14;}
  if(pose==='wave'&&i===1)az+=Math.sin(t*10)*.35;if(pose==='type')ax+=Math.sin(t*17+i*3)*.08;d.arms[i].rotation.set(ax,0,az);d.legs[i].rotation.x=walking?-Math.sin(t*11)*.75*sg:(a.sit?-1.5:0);}
 let y=(a.y||0)+(walking?Math.abs(Math.sin(t*11))*.1:0);if(mood==='shock'&&u<.45)y+=Math.sin(u/.45*Math.PI)*.34;if(mood==='happy'&&pose==='arms')y+=Math.abs(Math.sin(t*7))*.22;
 if(a.sit)y-=.36;p.position.set(x,y,z);p.rotation.y=ry;
 d.torso.rotation.x=a.sit?0:(mood==='shock'?-.09:mood==='sad'?.12:mood==='sly'?.06:0);d.torso.position.y=.9+Math.sin(t*2.6+ph)*.012;
 d.head.rotation.set((mood==='sad'?.18:0)+(talking?Math.sin(t*7)*.06:0),(a.look||0)*.5+Math.sin(t*1.3+ph)*.05,(mood==='sly'?.1:0)+(talking?Math.sin(t*3.7)*.04:0));
 d.body.position.x=mood==='angry'?Math.sin(t*34)*.012:0;}
/* ---------- setler ---------- */
function sky(sc,top,bot){const k=canvasTex(8,512),c=k.x,gr=c.createLinearGradient(0,0,0,512);gr.addColorStop(0,top);gr.addColorStop(1,bot);c.fillStyle=gr;c.fillRect(0,0,8,512);sc.background=k.t;}
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
function lights(sc,o){sc.add(new T3.HemisphereLight(o.sky||'#ffffff',o.ground||'#8a7a66',o.hemi||1.35));const d=new T3.DirectionalLight(o.sun||'#fff1d8',o.si||2.5);d.position.set(4,8,6);d.castShadow=true;d.shadow.mapSize.set(1536,1536);
 const c=d.shadow.camera;c.left=c.bottom=-9;c.right=c.top=9;c.near=1;c.far=30;d.shadow.bias=-.0006;d.shadow.normalBias=.02;sc.add(d);const r=new T3.DirectionalLight(o.rim||'#9fc4ff',o.ri||1.1);r.position.set(-6,4,-3);sc.add(r);}
function floor(sc,c,c2,n){box(sc,40,.3,40,c,0,-.15,0,{r:.01,cast:false});if(c2)for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++)if((i+j)&1)box(sc,1,.02,1,c2,i,.005,j,{r:.001,cast:false});}
function plant(sc,x,z,s){cyl(sc,.25*s,.18*s,.45*s,'#b8653f',x,.22*s,z);for(const [a,b,c,r] of[[0,.75,0,.34],[-.2,.6,.05,.25],[.2,.62,-.05,.26],[0,1.0,0,.22]])ball(sc,r*s,'#3f9a52',x+a*s,b*s,z+c*s);}
function tree(sc,x,z,s){cyl(sc,.16*s,.22*s,1.5*s,'#7a4e30',x,.75*s,z);for(const [a,b,r] of[[0,2.1,.85],[-.55,1.75,.55],[.55,1.8,.6],[0,2.7,.5]])ball(sc,r*s,'#49a552',x+a*s,b*s,z);}
function building(sc,x,z,w,h,c,lit){box(sc,w,h,1.2,c,x,h/2,z,{r:.06});for(let i=0;i<Math.floor(w/.75);i++)for(let j=0;j<Math.floor(h/.95)-1;j++){const on=lit&&rnd()<.45;box(sc,.42,.5,.06,'#9fd4ee',x-w/2+.52+i*.75,1.5+j*.95,z+.62,{r:.02,cast:false,mo:on?{emissive:'#ffd36b',emissiveIntensity:.9}:{roughness:.15,metalness:.4}});}box(sc,w+.14,.18,1.34,'#54433c',x,h+.05,z,{r:.03});}
function awning(sc,x,y,z,w,c){for(let i=0;i<8;i++)box(sc,w/8,.1,.7,i%2?'#f6f0e0':c,x-w/2+w/16+i*w/8,y,z,{r:.03,rx:.38});}
function shelf(sc,x,y,z,w,cols){box(sc,w,.1,.45,'#8a5a3a',x,y,z);let px=x-w/2+.2;while(px<x+w/2-.15){const h=.24+rnd()*.3;box(sc,.2,h,.22,cols[Math.floor(rnd()*cols.length)],px,y+h/2+.05,z,{r:.05});px+=.3;}}
const COLS=['#d9483f','#e5b23c','#3f8a6a','#465a9a','#c46ab0','#eeeeee'];
const SETS={
 desk(sc,S){sky(sc,'#070b1c','#1a2350');lights(sc,{sky:'#6d86d6',ground:'#1b1830',hemi:1.9,sun:'#ffe2bd',si:2.3,rim:'#36f0b0',ri:2.2});floor(sc,'#2a2440','#332c4e',7);
  box(sc,14,8,.3,'#161c36',0,4,-3.2,{r:.02,cast:false});for(let i=0;i<5;i++){building(sc,-3.6+i*.5,-3.0,.45,1.4+rnd()*1.6,'#0e1428',true);}
  box(sc,3.2,.07,.07,'#30e6a0',1.2,4.55,-3.0,{mo:{emissive:'#30e6a0',emissiveIntensity:2.2}});box(sc,.07,3,.07,'#7b5cff',3.1,3,-3.0,{mo:{emissive:'#7b5cff',emissiveIntensity:2.2}});
  const k=canvasTex(1024,640);S.screen=k;box(sc,3.05,2.0,.14,'#0a0a12',.75,2.72,-1.55,{r:.05});const m=new T3.Mesh(new T3.PlaneGeometry(2.9,1.84),new T3.MeshBasicMaterial({map:k.t,toneMapped:false}));m.position.set(.75,2.72,-1.47);sc.add(m);
  box(sc,.2,.6,.14,'#22222c',.75,1.5,-1.6);box(sc,4.2,.14,1.15,'#6a4630',.6,1.2,-1.25);for(const s of[-1,1])box(sc,.16,1.2,.9,'#3c2a22',.6+s*1.9,.6,-1.25);
  box(sc,1.15,.06,.36,'#1c1c26',.7,1.31,-.92,{mo:{emissive:'#3a2a90',emissiveIntensity:.5}});cyl(sc,.13,.11,.27,'#e9e4da',2.15,1.41,-1.0);plant(sc,3.0,-2.2,1.5);plant(sc,-2.7,-2.0,1.2);},
 city(sc){sky(sc,'#2b1a5e','#ff8a5c');lights(sc,{sky:'#b7a4ff',ground:'#4a3040',sun:'#ffb36b',si:2.6,rim:'#58c8ff',ri:1.6});floor(sc,'#54545f');for(let i=-4;i<=4;i++)box(sc,.5,.02,.12,'#f2d75a',i*1.2,.01,1.6,{r:.005});
  box(sc,20,.14,2.2,'#a59a93',0,.07,-3.2,{r:.02});let x=-8;while(x<8){const w=1.6+rnd()*1.4;building(sc,x+w/2,-5.4,w,3+rnd()*5,['#6c4a8a','#8a4f63','#405a8c','#74604f'][Math.floor(rnd()*4)],true);x+=w+.25;}for(const s of[-1,1]){cyl(sc,.07,.09,3.2,'#23232c',s*3.1,1.6,-2.4);ball(sc,.22,'#ffe9a8',s*3.1,3.3,-2.4,{emissive:'#ffd36b',emissiveIntensity:2});}},
 street(sc){sky(sc,'#5db7f0','#d9f1ff');lights(sc,{});floor(sc,'#b9ab99','#c6b9a7',7);let x=-7.5;for(const [w,h,c,n,aw] of[[3.4,4.6,'#d9a878','FIRIN','#c4443a'],[3.6,5.6,'#a9c49a','MANAV','#3f7a8a'],[3.2,4.2,'#d8c08a','BAKKAL','#5a8a3a'],[3.4,5.2,'#c79ab4','TERZİ','#7a4a9a'],[3,4.6,'#9ab2d0','KAHVE','#a4603a']]){building(sc,x+w/2,-4.4,w,h,c);box(sc,w*.6,1.7,.1,'#6a4434',x+w/2,.86,-3.74);awning(sc,x+w/2,1.95,-3.45,w*.86,aw);sign(sc,n,w*.7,.55,x+w/2,2.5,-3.72,'#2f3a55','#fff3d0');x+=w+.08;}tree(sc,-3.4,-2.2,1);tree(sc,3.5,-2.4,1.1);},
 school(sc){sky(sc,'#63bdf2','#e3f6ff');lights(sc,{});floor(sc,'#8fbf6a');box(sc,3.4,.03,14,'#cdbda4',0,.02,2,{r:.01,cast:false});box(sc,11,4.6,1.2,'#e0a868',0,2.3,-5,{r:.08});for(let i=-4;i<=4;i++)if(Math.abs(i)>1)for(const y of[1.5,3.2])box(sc,.75,1.0,.08,'#bfe6ff',i*1.15,y,-4.36,{mo:{roughness:.15,metalness:.3}});
  box(sc,11.3,.4,1.5,'#b8453a',0,4.75,-5,{r:.06});box(sc,1.7,2.3,.14,'#6a4232',0,1.15,-4.36);sign(sc,'İLKOKUL',3.2,.8,0,3.3,-4.34,'#b8332c','#fff1d6');for(const s of[-1,1]){tree(sc,s*4.3,-2.6,1.15);ball(sc,.55,'#3f9a52',s*2.5,.35,-3.4);ball(sc,.42,'#47a85a',s*3.1,.28,-3.2);for(let i=0;i<5;i++)box(sc,.09,1.1,.09,'#54545c',s*(1.6+i*.42),.55,-2.9);}},
 kitchen(sc){sky(sc,'#f3dfb6','#e8c98f');lights(sc,{sun:'#fff0d0'});floor(sc,'#c99b6a','#d9ad7c',6);box(sc,12,7,.3,'#f0dcae',0,3.5,-3,{r:.02,cast:false});for(let i=-4;i<=4;i+=1){box(sc,.94,1.0,.8,'#a8714a',i,.5,-2.45);box(sc,.94,.8,.5,'#b98258',i,3.25,-2.65);box(sc,.28,.06,.06,'#f2e2c0',i,.75,-2.0);}box(sc,9.2,.1,.95,'#e6ddd0',0,1.05,-2.42);
  box(sc,1.4,1.2,.06,'#bfe6ff',0,2.15,-2.83,{mo:{emissive:'#bfe6ff',emissiveIntensity:.45}});box(sc,.9,2.4,.8,'#dfe4ea',-3.1,1.2,-2.2);cyl(sc,.3,.26,.34,'#c4443a',1.6,1.27,-2.4);shelf(sc,2.6,2.05,-2.7,1.7,COLS);plant(sc,3.3,-1.8,1);},
 salon(sc){sky(sc,'#dcc7a6','#c9ac86');lights(sc,{sun:'#ffe8c4'});floor(sc,'#9c7555','#a98260',6);box(sc,12,7,.3,'#d9c2a0',0,3.5,-3,{r:.02,cast:false});box(sc,3.4,.75,1.1,'#5f7f74',0,.45,-2.2,{r:.25});box(sc,3.4,1.1,.4,'#557267',0,1.0,-2.65,{r:.2});for(const s of[-1,1]){box(sc,.45,1.0,1.15,'#4e6a60',s*1.85,.55,-2.2,{r:.2});box(sc,.7,.55,.22,s<0?'#d9a15a':'#c2685c',s*1.1,1.15,-2.35,{r:.12});box(sc,.35,3,.1,'#a94f4a',s*3.5,2.4,-2.8);}
  box(sc,1.5,1.2,.08,'#8a5f42',-1.4,2.9,-2.83);sign(sc,'EVİM',1.2,.9,-1.4,2.9,-2.77,'#e9dcc0','#6a4a3a');box(sc,1.6,1.5,.06,'#bfe6ff',1.6,2.9,-2.83,{mo:{emissive:'#bfe6ff',emissiveIntensity:.4}});box(sc,4,.03,2.4,'#a8443f',0,.02,-.4,{r:.01,cast:false});plant(sc,3,-1.9,1.3);},
 market(sc){sky(sc,'#79c6f5','#eef9ff');lights(sc,{});floor(sc,'#b8ab9a','#c4b8a8',7);for(let x=-5;x<=5;x+=2.5){box(sc,2.1,.95,1,'#8a5a3a',x,.48,-2.6);for(let i=0;i<14;i++)ball(sc,.17,COLS[(Math.floor((x+5)/2.5)+ (i>9?1:0))%4],x-.75+(i%5)*.37,1.08+(i>9?.2:0),-2.7+(i%2)*.25);for(const s of[-1,1])cyl(sc,.05,.05,2.6,'#5a4a3a',x+s*1,1.3,-3);awning(sc,x,2.7,-2.75,2.2,COLS[Math.floor((x+5)/2.5)%4]);}for(let x=-8;x<=8;x+=2.6)building(sc,x,-6,2.4,3+rnd()*3,['#d9a878','#a9c49a','#c79ab4'][Math.floor(rnd()*3)]);},
 shop(sc){sky(sc,'#e8d6f0','#cdb4da');lights(sc,{});floor(sc,'#b79ac4','#c3a8cf',6);box(sc,12,7,.3,'#e6d4ee',0,3.5,-3.2,{r:.02,cast:false});for(const y of[1.5,2.5,3.5])shelf(sc,0,y,-2.9,6.5,COLS);box(sc,2.8,1.05,.7,'#7a4f8a',1.9,.52,-1.9);box(sc,2.9,.1,.8,'#f1e6f5',1.9,1.1,-1.9);sign(sc,'DÜKKÂN',2.6,.6,0,4.6,-3.0,'#34425a','#fff3d0');},
 park(sc){sky(sc,'#6cc2f5','#e8f8ff');lights(sc,{});floor(sc,'#82bd5e');box(sc,3,.03,20,'#d6c4a4',0,.02,0,{r:.01,cast:false});for(let i=0;i<14;i++)tree(sc,(i%2?1:-1)*(2.6+rnd()*4),-2.5-rnd()*5,.8+rnd()*.5);box(sc,1.9,.12,.6,'#a4693f',-1.9,.55,-2);box(sc,1.9,.6,.1,'#a4693f',-1.9,.98,-2.3);for(const s of[-1,1])box(sc,.12,.55,.55,'#3a3a44',-1.9+s*.8,.27,-2);},
 office(sc){sky(sc,'#cfd9e6','#aebbd0');lights(sc,{});floor(sc,'#8d95a8','#99a1b4',6);box(sc,12,7,.3,'#c7d1e0',0,3.5,-3.2,{r:.02,cast:false});box(sc,5.5,1.15,.8,'#465a7d',0,.58,-2);box(sc,5.7,.1,.95,'#e6ddd0',0,1.2,-2);if(S.sign!=='-')sign(sc,S.sign||'BANKA',2.6,.65,0,3.6,-3.0,'#23345a','#ffd83d');for(const s of[-1,1]){box(sc,.8,.6,.08,'#15151f',s*1.5,1.6,-2.1);plant(sc,s*3.3,-2.4,1.4);}}};
/* ---------- eşyalar ---------- */
function prop(sc,p){const x=p.x||0,y=p.y||0,z=p.z||0,gr=new T3.Group();gr.position.set(x,y,z);sc.add(gr);const k=p.kind,s=p.s||1;gr.scale.setScalar(s);
 if(k==='table'){box(gr,1.5,.12,.7,'#8a5a3a',0,1.0,0);for(const a of[-1,1])box(gr,.12,1.0,.55,'#5a3a28',a*.62,.5,0);cyl(gr,.36,.3,.05,'#f4f1ea',0,1.09,0);}
 else if(k==='baklava'){box(gr,.34,.16,.26,'#e0a030',0,0,0,{r:.04,ry:.6,mo:{emissive:'#7a4a00',emissiveIntensity:.5}});box(gr,.2,.05,.14,'#6fae3f',0,.1,0,{r:.02,ry:.6});}
 else if(k==='plates'){for(let i=0;i<22;i++)cyl(gr,.34,.28,.06,i%3?'#f4f1ea':'#bfe0ef',Math.sin(i*1.7)*.07,.04+i*.085,0);}
 else if(k==='sign'){box(gr,.09,1.4,.09,'#7a4e30',0,.7,0);box(gr,1.5,.62,.08,'#5a3a28',0,1.55,0);sign(gr,p.text,1.4,.54,0,1.55,.05,'#fff3d0','#b8332c');}
 else if(k==='tv'){const q=canvasTex(1024,640);S.screen=q;box(gr,3.1,2.04,.14,'#15151f',0,0,0,{r:.05});const m=new T3.Mesh(new T3.PlaneGeometry(2.9,1.84),new T3.MeshBasicMaterial({map:q.t,toneMapped:false}));m.position.set(0,0,.08);gr.add(m);}
 else if(k==='glow'){const l=new T3.PointLight(p.color||'#58c8ff',p.i||14,7);l.position.set(0,0,0);gr.add(l);}
 else if(k==='zzz'){}
 else if(k==='bush'){for(const [a,b,r] of[[0,.5,.62],[-.6,.35,.46],[.62,.36,.48],[.2,.8,.36]])ball(gr,r,'#3f9a52',a,b,0);}
 else if(k==='crate'){box(gr,.9,.6,.7,'#a4693f',0,.3,0);for(let i=0;i<9;i++)ball(gr,.14,p.color||'#f2d13c',-.28+(i%3)*.28,.68+(i>5?.14:0),-.12+(i%2)*.24);}
 else if(k==='ball'){ball(gr,.22,p.color||'#f2d13c',0,0,0);}
 else if(k==='box'){box(gr,.6,.45,.5,p.color||'#c99b6a',0,.22,0);if(p.text)sign(gr,p.text,.5,.25,0,.24,.26,'#fff3d0','#333');}
 else if(k==='gold'){for(let i=0;i<5;i++)box(gr,.42,.16,.2,'#ffcc33',(i%3-1)*.34+(i>2?.17:0),.09+(i>2?.17:0),0,{mo:{metalness:.85,roughness:.25,emissive:'#6a4a00',emissiveIntensity:.35}});}}
/* ---------- kurulum ---------- */
let TL,SC=null,cur=-1,S={};const cam=new T3.PerspectiveCamera(38,W/H,.1,80);
function build(sh){if(SC){SC.traverse(o=>{if(o.isMesh&&o.material.map){o.material.map.dispose();o.material.dispose();}if(o.isLight&&o.shadow&&o.shadow.map)o.shadow.map.dispose();});}
 SC=new T3.Scene();S={people:[],sign:sh.sign};seed=7+sh.set.length*13;(SETS[sh.set]||SETS.street)(SC,S);if(sh.night){SC.background=new T3.Color('#070b1c');SC.traverse(o=>{if(o.isLight){o.intensity*=.2;o.color.lerp(new T3.Color('#5f86ff'),.6);}});}for(const p of sh.props||[])prop(SC,p);for(const a of sh.actors||[]){const p=person(a.who);if(a.item){const h=p.userData.arms[1];
   if(a.item==='phone'){box(h,.36,.06,.66,'#15151f',0,-1.0,.22,{r:.03});box(h,.3,.02,.56,'#8fe0ff',0,-.96,.22,{r:.005,mo:{emissive:'#58c8ff',emissiveIntensity:1.6}});box(h,.12,.03,.12,'#ffd400',0,-1.04,.4,{r:.01});}
   if(a.item==='slipper'){box(h,.36,.95,.1,'#e0312f',0,-1.25,0,{r:.05});box(h,.42,.3,.24,'#ffd400',0,-1.4,.06,{r:.06});}}SC.add(p);S.people.push([p,a]);}}
window.setup=async tl=>{TL=tl;try{await document.fonts.load('100px Anton');}catch(e){}return tl.dur;};
/* ---------- grafik ekranı (yalnız doğrulanmış iki fiyat; ara hareket çizilmez) ---------- */
const tr=v=>v.toFixed(2).replace('.',',');
function screen(k,c,u,t){const x=k.x;x.fillStyle='#0a1020';x.fillRect(0,0,1024,640);x.strokeStyle='#1e2a48';x.lineWidth=3;for(let i=1;i<6;i++){x.beginPath();x.moveTo(0,i*107);x.lineTo(1024,i*107);x.stroke();x.beginPath();x.moveTo(i*170,0);x.lineTo(i*170,640);x.stroke();}
 x.font='900 92px Anton,sans-serif';x.fillStyle='#fff';x.textAlign='left';x.textBaseline='top';x.fillText(c.hidden?'? ? ? ?':c.ticker,34,22);x.textAlign='right';x.fillStyle='#8aa0c8';x.font='900 44px Anton,sans-serif';x.fillText('ABD BORSASI',990,40);
 const p=c.draw?ease(u/c.draw):1,a=[70,540],b=[940,190],e=[a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p];const gr=x.createLinearGradient(0,190,0,600);gr.addColorStop(0,'rgba(48,230,150,.6)');gr.addColorStop(1,'rgba(48,230,150,0)');
 x.fillStyle=gr;x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(e[0],e[1]);x.lineTo(e[0],610);x.lineTo(a[0],610);x.fill();x.strokeStyle='#30e696';x.lineWidth=16;x.lineCap='round';x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(e[0],e[1]);x.stroke();x.fillStyle='#fff';x.beginPath();x.arc(e[0],e[1],16+Math.sin(t*8)*4,0,7);x.fill();
 x.font='900 58px Anton,sans-serif';x.textAlign='left';x.fillStyle='#ffd400';x.fillText(tr(c.from)+' $',60,555);if(p>.98){x.textAlign='right';x.fillStyle='#30e696';x.fillText(tr(c.to)+' $',985,110);}k.t.needsUpdate=true;}
/* ---------- 2B yazılar ---------- */
function rr(x,y,w,h,r,fill,stroke,lw){g.beginPath();g.roundRect(x,y,w,h,r);if(fill){g.fillStyle=fill;g.fill();}if(stroke){g.strokeStyle=stroke;g.lineWidth=lw||6;g.stroke();}}
function text(s,x,y,size,fill,o){o=o||{};g.textAlign=o.align||'center';g.textBaseline='middle';g.lineJoin='round';const font=o.font||"900 %px Anton,Poppins,sans-serif";g.font=font.replace('%',size);while(o.max&&g.measureText(s).width>o.max&&size>20){size-=3;g.font=font.replace('%',size);}
 if(o.stroke!==0){g.strokeStyle='#0a0a14';g.lineWidth=o.stroke||size*.2;g.strokeText(s,x,y);}g.fillStyle=fill;g.fillText(s,x,y);}
function pop(u,cx,cy,fn){const k=back(u/.28);g.save();g.translate(cx,cy);g.scale(.4+.6*k,.4+.6*k);g.translate(-cx,-cy);fn();g.restore();}
const OV={
 hook(o,u,t){const k=back((u+.16)/.3);g.save();g.translate(540,420);g.scale(k,k);g.translate(-540,-420);rr(60,200,960,470,48,'rgba(10,14,30,.9)','#ffd400',12);text(o.top,540,275,76,'#fff');text(o.big,540,440,180+Math.sin(t*9)*6,'#30e696',{max:900});text(o.bottom,540,608,70,'#ffd400',{max:900});g.restore();},
 ticker(o,u){pop(u,540,480,()=>{rr(80,240,920,500,50,'rgba(10,14,30,.94)','#30e696',12);text(o.ticker,540,350,170,'#fff');text(o.from,290,490,88,'#ffd400');text('➜',540,490,90,'#fff',{font:'900 %px sans-serif'});text(o.to,790,490,88,'#ffd400');text(o.pct,540,620,130,'#30e696');text(o.note,540,705,38,'#aab9dd',{max:860,stroke:0});});},
 warn(o,u){pop(u,540,420,()=>{rr(80,270,920,310,44,'#ffd400','#0a0a14',10);text(o.a,540,365,100,'#0a0a14',{stroke:0,max:860});text(o.b,540,490,96,'#c4121c',{stroke:0,max:860});});},
 card(o,u){pop(u,540,330,()=>{rr(70,215,940,230,42,'#fff','#0a0a14',10);rr(110,240,240,70,18,'#d61f2c');text(o.label||'HABER',230,277,46,'#fff',{stroke:0});text(o.text,540,378,74,'#0a0a14',{stroke:0,max:860});});},
 title(o,u){pop(u,540,340,()=>text(o.text,540,o.y||340,o.size||118,o.color||'#ffd400',{max:980}));},
 cta(o,u,t){const k=1+.045*Math.sin(t*9);pop(u,540,1300,()=>{rr(540-440*k,1185,880*k,140,66,'#1e96e6','#fff',10);text('KANAL LİNKİ BİYODA',540,1257,82*k,'#fff',{max:800});});},
 comment(o,u){pop(u,540,420,()=>{rr(90,300,900,250,46,'#fff','#0a0a14',10);text('YORUMLARA YAZ 👇',540,380,80,'#0a0a14',{stroke:0});text(o.text||'YARIN HANGİ HİSSE?',540,485,70,'#1e96e6',{stroke:0,max:840});});},
 disc(){rr(90,1660,900,120,26,'rgba(0,0,0,.72)');text('Yatırımlar risk içerir.',540,1698,34,'#fff',{stroke:0});text('Geçmiş performans gelecekteki getirileri garanti etmez.',540,1746,32,'#fff',{stroke:0,max:860});},
 badge(o){rr(36,60,200,78,24,'#ffd400','#0a0a14',7);text(o.text,136,101,46,'#0a0a14',{stroke:0});}};
function caption(t){for(const c of TL.captions||[]){if(t<c.t0||t>=c.t1)continue;const y=c.y||1500,size=c.size||84;g.font='900 '+size+'px Anton,Poppins,sans-serif';const sp=size*.26;let lines=[[]],w=0;
 for(const wd of c.words){const m=g.measureText(wd[0]).width;if(w+m>920&&lines[lines.length-1].length){lines.push([]);w=0;}lines[lines.length-1].push([wd,m]);w+=m+sp;}
 const age=t-c.t0,k=.8+.2*back(age/.18);g.save();g.translate(540,y);g.scale(k,k);g.translate(-540,-y);lines.forEach((ln,i)=>{const tw=ln.reduce((a,b)=>a+b[1]+sp,-sp);let x=540-tw/2,yy=y+(i-(lines.length-1)/2)*size*1.22;for(const [wd,m] of ln){const on=t>=wd[1]&&t<wd[2]+.08;text(wd[0],x+m/2,yy,size,on?'#ffd400':(c.color||'#fff'),{stroke:size*.24});x+=m+sp;}});g.restore();}}
window.frame=t=>{let i=TL.shots.findIndex(s=>t<s.t1);if(i<0)i=TL.shots.length-1;const sh=TL.shots[i],u=t-sh.t0,len=sh.t1-sh.t0;if(i!==cur){cur=i;build(sh);}
 for(const [p,a] of S.people)animate(p,a,t,u);if(S.screen&&sh.chart)screen(S.screen,sh.chart,u,t);
 const c=sh.cam,k=ease(u/Math.max(.4,c.time||len)),L=(a,b)=>a.map((v,j)=>v+((b||a)[j]-v)*k);const p=L(c.p,c.p2),l=L(c.l,c.l2);
 let sx=0,sy=0;if(sh.shake&&u<.45){const a=(1-u/.45)*.09;sx=Math.sin(t*91)*a;sy=Math.cos(t*77)*a;}
 cam.fov=c.fov||38;cam.updateProjectionMatrix();cam.position.set(p[0]+sx+Math.sin(t*.9)*.025,p[1]+sy+Math.sin(t*1.3)*.015,p[2]);cam.lookAt(l[0]+sx,l[1]+sy,l[2]);R.render(SC,cam);
 g.imageSmoothingQuality='high';g.drawImage(R.domElement,0,0,W,H);const v=g.createRadialGradient(540,900,500,540,960,1250);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,10,.42)');g.fillStyle=v;g.fillRect(0,0,W,H);
 for(const o of sh.ov||[]){const a=u-(o.at||0);if(a>=0&&OV[o.type])OV[o.type](o,a,t);}
 caption(t);if(sh.flash&&u<.22){g.fillStyle='rgba(255,255,255,'+(.8*(1-u/.22))+')';g.fillRect(0,0,W,H);}
 g.fillStyle='#ffd400';g.fillRect(0,0,W*t/TL.dur,9);return out.toDataURL('image/jpeg',.9);};
