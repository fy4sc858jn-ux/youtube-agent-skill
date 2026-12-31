// 2D-Ebene ueber den gerenderten Bildern: Leuchten, Cockpit-Figuren, Anzeigen, Sprechtexte, Oma an der Zapfsaeule, Titelbild. Figuren aus ../oma-turbo/toon.js.
const ui=()=>g.setTransform(1,0,0,1,0,0),OMA='#f3b8ff',GRK='#b6f28a',BILD={},Z=(i,k=0)=>{const v=Math.sin(i*12.9898+k*78.233+1.7)*43758.5453;return v-Math.floor(v)};
const lade=(k,u)=>new Promise((o,x)=>{const i=new Image;i.onload=()=>{BILD[k]=i;o(1)};i.onerror=()=>x(Error('fehlt '+u));i.src=u});
const mach=(w,h)=>{const e=document.createElement('canvas');e.width=w;e.height=h;return e},gl=mach(270,480),fwc=mach(1080,1920);
const nr=t=>Math.round(t*D.FPS),welche=t=>D.EINST.filter(e=>t>=e[0]-1e-6).pop()[1];
async function bereit(t){const a=welche(t);if(a=='zapf'){for(const k of['vor','nach'])BILD[k]||await lade(k,`platte/${k}.jpg`);BILD.maske||await lade('maske','platte/maske.png')}else{delete BILD.b;await lade('b',`f/${String(nr(t)).padStart(5,'0')}.jpg`)}}
// Kamera der Tankstelle wie in szene.py (Sensorhoehe 36 mm)
function punkt(p,A,B,f){const s=(a,b)=>a.map((v,i)=>v-b[i]),x=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],d=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],n=a=>{const l=Math.hypot(...a);return a.map(v=>v/l)};const v=n(s(B,A)),r=n(x(v,[0,0,1])),u=x(r,v),q=s(p,A),z=d(q,v),k=f/36*1920/z;return[540+d(q,r)*k,960-d(q,u)*k,k]}
const zapfP=p=>punkt(p,[1.3,-10.4,1.35],[.25,0,3.45],30.5);
function leuchten(a=.55){const q=gl.getContext('2d');q.filter='brightness(.72) contrast(2.6) blur(5px)';q.drawImage(c,0,0,270,480);q.filter='none';g.save();ui();g.globalCompositeOperation='screen';g.globalAlpha=a;g.imageSmoothingQuality='high';g.drawImage(gl,0,0,1080,1920);g.restore()}
function rand(){const G=g.createRadialGradient(540,960,620,540,960,1200);G.addColorStop(0,'#0000');G.addColorStop(1,'#00000070');g.fillStyle=G;g.fillRect(0,0,W,H)}
function chip(s,x,y,z=64,f='#fff',b='#141026e8'){g.font=`900 ${z}px Inter`;const w=g.measureText(s).width+z*1.1;rr(x-w/2,y-z*.8,w,z*1.6,z*.4,b,'#fff',6);txt(s,x,y+z*.06,z,f,null)}
const fmt=t=>t<16?'23:57 Uhr':t<27.5?'23:58 Uhr':t<D.FAHRT?'23:59 Uhr':t<D.NULL?'23:59:'+String(Math.min(59,52+Math.floor(t-D.FAHRT))).padStart(2,'0'):'0:00 Uhr';
function tacho(v,t){const h=v>=298,p=h?1+.05*Math.sin(t*26):1;at(540,250,p,0,()=>{g.lineCap='butt';for(let i=0;i<40;i++){const a=i/39,on=a<=(v-100)/205;g.fillStyle=on?(a>.8?'#ff4a3a':a>.5?'#ffb52e':'#7dff8a'):'#ffffff38';const X=-390+i*20;g.beginPath();g.roundRect(X-7,104-a*34,14,20+a*34,4);g.fill()}txt(String(Math.round(v)),-80,0,190,h?'#ff5a3a':'#fff',INK,28);txt('km/h',215,38,84,'#ffd23f',INK,20)})}
function schwall(t,a){g.save();g.globalAlpha=a;for(let i=0;i<22;i++){const r=Z(Math.floor(t*24)+i*7),an=i/22*2*PI+r*.2,R=820+r*260;g.strokeStyle='#fff';g.lineWidth=2+r*4;g.beginPath();g.moveTo(540+Math.cos(an)*R*.8,960+Math.sin(an)*R);g.lineTo(540+Math.cos(an)*1500,960+Math.sin(an)*1500);g.stroke()}g.restore()}
function cockpit(t){const w=Math.sin(t*41)*3+Math.sin(t*67)*2,GR=t<5.1;
 g.save();g.beginPath();g.rect(0,690,W,905);g.clip();const L=g.createRadialGradient(540,1000,80,540,1100,760);L.addColorStop(0,'#ffb86a40');L.addColorStop(1,'#ffb86a00');g.fillStyle=L;g.fillRect(0,600,W,1000);
 g.shadowColor='#000a';g.shadowBlur=26;g.shadowOffsetY=14;gurke(255,1500+w,2.35,{m:talk('g1','g2'),wide:1,shake:GR,lx:GR?.2:.6,ly:-.1,mood:'o'});ln([[90,1290],[400,1450]],INK,44);ln([[90,1290],[400,1450]],'#8a8fa8',28);
 at(800,1500,1.5,0,()=>{g.beginPath();g.moveTo(-75,-300);g.quadraticCurveTo(-170,-180,-160,120);g.lineTo(160,120);g.quadraticCurveTo(170,-180,75,-300);g.closePath();P('#b05cc9');for(let i=0;i<8;i++)el(-90+(i%4)*60,-170+Math.floor(i/4)*90,10,10,'#ffd766',null)});
 at(800,960+w*.6,1.5,Math.sin(t*2.6)*.035,()=>{omaHead(0,0,{m:talk('o1','o2'),lx:GR?-.5:0,ly:.1});if(!GR){ln([[-88,-52],[-22,-30]],INK,14);ln([[22,-30],[88,-52]],INK,14)}});
 at(800,1500,1,Math.sin(t*2.2)*.16,()=>{for(const s of[-1,1])limb(s*190,-120,s*230,-20,s*165,20,'#b05cc9',60);g.beginPath();g.ellipse(0,60,200,165,0,0,7);P(null,INK,62);g.beginPath();g.ellipse(0,60,200,165,0,0,7);P(null,'#2f2c3d',38);for(const s of[-1,1])el(s*185,25,40,40,'#ffdcc2')});
 g.shadowColor='#0000';const S=g.createLinearGradient(0,690,0,1000);S.addColorStop(0,'#0b1030b0');S.addColorStop(1,'#0b103000');g.fillStyle=S;g.fillRect(0,690,W,320);
 g.globalCompositeOperation='screen';for(let i=0;i<2;i++){const p=(t*1.55+i*.5)%1,y=690+p*905;const R=g.createLinearGradient(0,y-90,0,y+90);R.addColorStop(0,'#0000');R.addColorStop(.5,`rgba(255,190,120,${.30*(1-p)})`);R.addColorStop(1,'#0000');g.fillStyle=R;g.fillRect(0,y-90,W,180)}
 g.globalAlpha=.10;g.fillStyle='#cfe0ff';ln([[250,690],[420,690],[-60,1595],[-230,1595]],null,0,'#cfe0ff');g.restore();
 leuchten(.35);rand();
 if(GR)at(540,330,back((t-3.3)/.25),0,()=>{rr(-330,-190,660,350,60,'#12101f','#fff',10);g.lineCap='butt';g.beginPath();g.arc(0,95,190,PI*1.12,PI*1.88);g.strokeStyle='#5a5672';g.lineWidth=26;g.stroke();g.beginPath();g.arc(0,95,190,PI*1.12,PI*1.27);g.strokeStyle='#ff3b30';g.stroke();const a=PI*(1.15+.012*Math.sin(t*30));ln([[0,95],[Math.cos(a)*165,95+Math.sin(a)*165]],'#ff5a3a',16);el(0,95,24,24,'#fff',null);txt('E',-245,60,70,'#ff5a3a',null);txt('F',245,60,70,'#fff',null);if(Math.floor(t*6)%2)txt('TANK LEER!',0,215,100,'#ff5a3a',INK,24)});
 else at(540,330,back((t-5.5)/.25),-.02,()=>{rr(-440,-185,880,360,50,'#12101f','#fff',10);txt('AB 0 UHR:',0,-110,84,'#ffd23f',null);txt('1,79',-225,45,170,'#7dff8a',null);txt('→',5,40,120,'#fff',null);txt('2,99',235,45,170,'#ff4a4a',null)});
 g.translate(0,215);cap('g1','Oma! Der Tank|ist LEER!',GRK);cap('o1','Um Mitternacht wird|der Sprit TEURER!',OMA);ui()}
function schein5(x,y,s,r){at(x,y,s,r,()=>{rr(-85,-46,170,92,8,'#cfd8cf',INK,8);rr(-72,-34,50,68,6,'#9fb0a6',null);txt('5 €',30,2,56,'#3c5a4c',null)})}
function schatten(x,y,a){g.save();g.filter='blur(12px)';el(x,y,a,a*.17,'#000b',null);g.restore()}
// Feuerwerk am Himmel hinter Dach und Schild (Maske aus dem Rendering)
function feuerwerk(t){const q=fwc.getContext('2d');q.globalCompositeOperation='source-over';q.clearRect(0,0,W,H);q.globalCompositeOperation='lighter';let hell=[0,0,0],F=['255,190,80','255,80,110','110,190,255','130,255,110','255,120,230','255,240,200'];
 for(let i=0;i<34;i++){const t0=D.NULL+.05+i*.33+Z(i)*.2,a=t-t0;if(a<0||a>2.1)continue;const x=(i%3?430+Z(i,1)*620:60+Z(i,1)*960),y=60+Z(i,2)*470,r=(170+Z(i,3)*190)*(1-Math.exp(-3.6*a)),f=F[Math.floor(Z(i,4)*6)%6],k=Math.max(0,1-a/2.1);if(a<.25){const v=f.split(',').map(Number);hell=hell.map((h,j)=>h+v[j]/255*(1-a/.25))}
  const G=q.createRadialGradient(x,y,0,x,y,r+60);G.addColorStop(0,`rgba(${f},${.35*k*k})`);G.addColorStop(1,`rgba(${f},0)`);q.fillStyle=G;q.fillRect(0,0,W,H);q.lineCap='round';
  for(let j=0;j<90;j++){const w=j*2.39996,h=Math.sqrt(1-((j+.5)/90*2-1)**2)*.92+.08*Z(j,i),X=x+Math.cos(w)*r*h,Y=y+Math.sin(w)*r*h+70*a*a,l=.80-.1*a;q.strokeStyle=`rgba(${f},${k})`;q.lineWidth=4.2*k+.8;q.beginPath();q.moveTo(x+(X-x)*l,y+(Y-y)*l-6*a);q.lineTo(X,Y);q.stroke();if(a<.8){q.fillStyle=`rgba(255,255,255,${.9*k})`;q.fillRect(X-2,Y-2,4,4)}}}
 q.globalCompositeOperation='destination-out';q.drawImage(BILD.maske,0,0,W,H);g.save();g.globalCompositeOperation='lighter';g.drawImage(fwc,0,0);g.globalCompositeOperation='overlay';g.globalAlpha=.13;g.fillStyle=`rgb(${hell.map(h=>Math.min(255,h*255|0))})`;if(hell[0]+hell[1]+hell[2]>.02)g.fillRect(0,0,W,H);g.restore()}
function rauch(t){const T1=D.FAHRT-.3,T2=D.HALT-.45,xa=s=>{const u=cl((s-T1)/(T2-T1));return-46*(1-u)**2},x=xa(t),A=[3.9,-10.6,1.05],B=[-.5+Math.min(0,x)*.05,0,2.9];g.save();for(let i=0;i<44;i++){const s=D.FAHRT+.35+i*.042,a=t-s;if(a<0||a>1.5)continue;for(const[dx,dy]of[[-1.5,-1.2],[-1.5,.4]]){const p=punkt([xa(s)+dx-.4*a+Z(i,1)*.4,dy-.9*a*Z(i,2),.18+a*.75],A,B,29),r=(.22+a*.95)*p[2],o=.17*(1-a/1.5);const G=g.createRadialGradient(p[0],p[1],0,p[0],p[1],r);G.addColorStop(0,`rgba(226,226,234,${o})`);G.addColorStop(1,'rgba(226,226,234,0)');g.fillStyle=G;g.fillRect(p[0]-r,p[1]-r,2*r,2*r)}}g.restore()}
draw=function(t){T=t;ui();g.globalAlpha=1;g.filter='none';g.imageSmoothingQuality='high';const a=welche(t),v=D.TEMPO[Math.min(D.N-1,nr(t))];
 if(a!='zapf')g.drawImage(BILD.b,0,0,W,H);
 if(a=='cockpit')return cockpit(t);
 if(a=='tanke'){rauch(t);leuchten(.35);rand();chip(fmt(t),540,1480,84,'#ff8a7a');if(t>41.5)title('QUIIIETSCH!',41.5,43.3,1660,120,'#fff');return}
 if(a!='zapf'){leuchten();rand();if(a!='junge'&&a!='polizei')schwall(t,Math.min(.45,(v-170)/300));
  if(a=='vorbei'){title('31.12. – 23:57 Uhr',-1,3.2,150,82,'#fff');title('OMA HAT ES|EILIG!',-.4,3.2,300,150)}
  else{if(a!='junge'&&a!='polizei')tacho(v,t);chip(fmt(t),540,a=='junge'||a=='polizei'?200:455,58,t>=27.5?'#ff8a7a':'#fff')}
  cap('o2','FESTHALTEN, Gurke!',OMA);cap('g6','KARTOFFELSALAT!',GRK);cap('b1','War das MEINE Oma?!');cap('p1','Zentrale? Das war|eine OMA!');if(a=='front'&&t>=33.4)title('300!!!',33.4,35.5,1440,250,'#ff5a3a');cap('g4','Oma! Die AUSFAHRT!',GRK);cap('o5','ICH WEISS!',OMA);return}
 // Zapfsaeule
 const n=t>=D.NULL,e=t-D.NULL,hu=n&&t>52,sad=n&&t<51.9,p=back((t-D.HALT-.35)/.3),hop=k=>hu&&t<54?-Math.abs(Math.sin((t-52)*7+k))*38:0;g.drawImage(BILD[n?'nach':'vor'],0,0,W,H);if(n)feuerwerk(t);leuchten(.4);rand();
 const o=zapfP([1.95,-2.35,0]),k=zapfP([-.35,-2.5,0]),so=1.95*o[2]/625,sg=1.12*k[2]/265;
 if(p>0){schatten(k[0],k[1],95*p);gurke(k[0],k[1]+hop(1),sg*p,{m:talk('g3','g5'),wide:sad||t>54,lx:.6,ly:-.1,mood:sad||t>54?'sad':0,up:hu&&t<54,closed:hu&&t<54,happy:1});schatten(o[0],o[1],130*p);oma(o[0],o[1]+hop(0),so*p,{flip:1,m:talk('o3','o4','o6'),lx:.5,closed:hu&&t<54,happy:1,wave:hu&&t<54});if(!hu)schein5(o[0]-205*so,o[1]-300*so+Math.sin(t*4)*6,so*1.05*p,-.12)}
 if(!n)chip(fmt(t),785,110,78,'#ff8a7a');else{if(e<.14){g.fillStyle=`rgba(255,255,255,${.8*(1-e/.14)})`;g.fillRect(0,0,W,H)}if(t<52)at(785,120,back(e/.2),0,()=>chip('0:00 Uhr',0,0,92,'#ffd23f'));else title('FROHES NEUES|JAHR 2027!',52,99,740,116)}
 g.translate(0,190);if(t<48.2)cap('o3','Geschafft! Einmal|für 5 EURO, bitte.',OMA);cap('g3','5 Euro?!|Dafür DREIHUNDERT?!',GRK);cap('o4','Frohes neues Jahr!',OMA);cap('g5','Und wie kommen|wir nach Hause?',GRK);cap('o6','Mit DREIHUNDERT!',OMA);ui()}

// Titelbild: Front des RS6 (platte/titel.jpg = Shot "front", t=35), Oma lehnt aus dem Dach.
async function cover(){await lade('ti','platte/titel.jpg');ui();T=1;g.imageSmoothingQuality='high';g.fillStyle='#05081c';g.fillRect(0,0,W,H);g.drawImage(BILD.ti,0,0,W,H);
 g.save();g.beginPath();g.rect(0,0,W,DACH);g.clip();at(560,DACH+30,1.3,-.04,()=>{limb(-70,-20,-190,-90,-215,-230,'#b05cc9',50);el(-218,-250,32,32,'#ffdcc2');rr(-100,-60,200,160,60,'#b05cc9');omaHead(0,-160,{m:.75});ln([[-88,-212],[-22,-190]],INK,14);ln([[22,-190],[88,-212]],INK,14)});g.restore();
 const G=g.createLinearGradient(0,0,0,620);G.addColorStop(0,'#05081cee');G.addColorStop(1,'#05081c00');g.fillStyle=G;g.fillRect(0,0,W,620);schwall(1,.5);
 txt('OMA: 300 km/h!',540,190,114,'#ffd23f',INK,32);txt('NOCH 3 MINUTEN',540,325,100,'#fff',INK,28);at(540,1600,1,-.03,()=>{rr(-470,-115,940,230,50,'#e3303f','#fff',12);txt('TANK LEER! ⛽',0,8,122,'#fff',null)})}
const DACH=860;
