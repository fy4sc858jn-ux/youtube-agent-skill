// Folge 2. Figuren und Helfer kommen aus ../oma-turbo/toon.js; hat() und draw() werden hier ersetzt.
function hat(x,y,s){at(x,y,s,.1,()=>{ln([[-78,8],[0,-170],[78,8]],INK,9,'#4aa3df');for(const[a,b]of[[-30,-20],[22,-30],[-5,-80],[8,-125]])el(a,b,11,11,'#ffd23f',null);for(let i=0;i<6;i++)ln([[0,-170],[Math.cos(i)*34,-190+Math.sin(i*1.7)*24]],['#e3303f','#ffd23f'][i%2],9)})}
function sn(){for(const[t,i,o]of SN){if(T>=t&&T<t+i)return{i:Math.sin(Math.min(1,(T-t)/i*.55+.02)*PI),o:0};if(T>=t+i&&T<t+i+o)return{i:0,o:Math.sin((T-t-i)/o*PI)}}return{i:0,o:0}}
const NOTE=['#ffd23f','#ff6b6b','#6cc04f','#4aa3df','#ff8ad0'];
function hang(){if(T<8.25)at(560,0,1,Math.sin(T*(T>7.2?30:1.5))*(T>7.2?.05:.01),()=>lamp(560));else if(T<21){const p=pr(8.25,8.65);if(p<1)at(560,p*p*1130,1,p*.6,()=>lamp(560));else at(560,1755,1,1.35,()=>lamp(40))}ln([[560,0],[560,T<8.25?0:70]],INK,8)}
function lamp(L){ln([[0,L==560?0:-10],[0,L]],INK,8);el(0,L+92,28,28,T<8.25?'#fff3b0':'#999');g.beginPath();g.moveTo(-40,L);g.lineTo(40,L);g.lineTo(95,L+90);g.lineTo(-95,L+90);g.closePath();P('#e3683f')}
function live(dark){room();for(let i=0;i<9;i++){const x=60+i*125;g.beginPath();g.moveTo(x,0);for(let k=1;k<9;k++)g.lineTo(x+Math.sin(k*1.6+i+T)*18,k*(16+i*37%11));P(null,NOTE[i%5],12)}
 at(840,600,1,T>7.7?.28:0,()=>{rr(-115,-95,230,190,8,'#fff',INK,14);rr(-88,-68,176,136,4,'#9fdcd0',INK,6);at(0,66,.42,0,()=>gurke(0,0,1,{happy:1,closed:1}))});
 if(!dark||1)hang()}
function chair(o={}){const s=sn(),x=770;rr(x-205,1040,410,560,90,'#8c4a6b',INK,12);rr(x-170,1075,340,480,70,'#a55a80',null);
 if(!o.empty){oma(x,1745-s.i*14+s.o*8,1.05*(1+s.i*.03),o.awake?{wide:1,hat:1,mood:'o'}:{closed:1,m:s.i*.9||s.o*.35,tilt:.12-s.i*.12,hat:1});if(s.o>.1){el(x-22,1300,46*s.o,46*s.o,'#bfe6ff88',INK,5)}}
 rr(x-190,1530,380,190,40,'#a55a80',INK,12);rr(x-255,1380,120,350,55,'#8c4a6b',INK,12);rr(x+135,1380,120,350,55,'#8c4a6b',INK,12)}
function zzz(){for(let i=0;i<3;i++){const p=(T*.45+i/3)%1;g.globalAlpha=1-p;txt('Z',870+p*110+Math.sin(p*9)*16,1080-p*330,50+p*70,'#fff',INK,16);g.globalAlpha=1}}
function chrr(){const s=sn();const a=Math.max(s.i,s.o*.8);if(a>.1)at(640+Math.sin(T*60)*9,930,.6+a*.5,-.08+Math.sin(T*45)*.03,()=>txt(s.i?'CHRRRR':'PÜÜÜÜH',0,0,s.i?132:96,'#ff7d4a',INK,28))}
function shake(k){const s=sn();g.translate(540,960);g.scale(1.05,1.05);g.translate(-540,-960);g.translate(Math.sin(T*97)*k*s.i,Math.cos(T*83)*k*s.i)}
function clock(s,a,b){title(s,a,b,230,100)}
function star(x,y,p,s){at(x,y,back(p),-.12,()=>{g.beginPath();for(let i=0;i<24;i++){const r=i%2?200:310,a=i*PI/12;g[i?'lineTo':'moveTo'](r*Math.cos(a)*1.3,r*Math.sin(a))}g.closePath();P('#ffd23f',INK,14);txt(s,0,0,130,'#e3303f','#fff',20)})}
function fw(t0,x,y,col,R=300,pts=null,D=1.7){const q=T-t0;if(q<-.45||q>D)return;if(q<0){const p=1+q/.45;for(let i=0;i<5;i++)el(x,mix(1400,y,p)+i*26,9-i*1.4,14-i*2,col,null);return}
 const e=1-(1-cl(q/.55))**3;g.globalAlpha=cl((D-q)/.6);if(q<.1){g.globalAlpha=.45;g.fillStyle='#fff';g.fillRect(-50,-50,W+100,H+100);g.globalAlpha=1}
 if(pts)for(const[a,b,c]of pts)el(x+a*e,y+b*e+q*q*10,13+Math.sin(T*30+a)*3,13+Math.sin(T*30+a)*3,c,null);
 else for(let k=1;k<4;k++)for(let i=0;i<24;i++){const a=i*PI/12+k*.13,r=R*e*k/3;el(x+Math.cos(a)*r,y+Math.sin(a)*r+q*q*45,14-q*4,14-q*4,k==2?'#fff':col,null)}g.globalAlpha=1}
const SALAD=[],GF=[];for(let i=0;i<=16;i++){const a=i*PI/16;SALAD.push([Math.cos(a)*290,Math.sin(a)*230,'#5ec1ff'])}for(let i=0;i<=14;i++)SALAD.push([-290+i*41.4,0,'#fff']);for(const[c,h,r]of[[-160,-20,95],[0,-50,120],[160,-20,95]])for(let i=0;i<=8;i++){const a=PI+i*PI/8;SALAD.push([c+Math.cos(a)*r,h+Math.sin(a)*r,'#ffd94a'])}
for(let i=0;i<34;i++){const a=i*PI/17;GF.push([Math.sign(Math.cos(a))*Math.abs(Math.cos(a))**.8*150,Math.sin(a)*265,'#7dff5a'])}for(const d of[-60,60])for(let i=0;i<7;i++)GF.push([d+Math.cos(i*.9)*28,-140+Math.sin(i*.9)*28,'#fff']);for(let i=0;i<=8;i++){const a=.15*PI+i*.0875*PI;GF.push([Math.cos(a)*85,-65+Math.sin(a)*65,'#fff'])}
function outside(){const G=g.createLinearGradient(0,0,0,1400);G.addColorStop(0,'#0d1438');G.addColorStop(1,'#4b3f86');g.fillStyle=G;g.fillRect(-60,-60,W+120,H+120);for(let i=0;i<50;i++)el((i*197.3)%W,(i*i*31.7)%1000,3+i%3,3+i%3,'#fff',null)}
function ground(){castle(560,1330,1.15);g.fillStyle='#e9efff';g.beginPath();g.moveTo(-60,1340);g.quadraticCurveTo(300,1270,620,1330);g.quadraticCurveTo(900,1370,1140,1300);g.lineTo(1140,2000);g.lineTo(-60,2000);g.closePath();P('#e9efff',INK,10)}
function flames(x,y,dir){for(let i=0;i<8;i++){const p=(T*4+i/8)%1;el(x+dir*(120+p*260),y-(i%3)*26,50*(1-p)+8,32*(1-p)+6,['#ff5a2e','#ffb52e','#ffe27a'][i%3],INK,5)}}
function troete(x,y,r,b){at(x,y,1,r,()=>{ln([[0,-9],[70,-14],[125,-42],[125,42],[70,14],[0,9]],INK,8,'#ffd23f');if(b)for(const a of[-.4,0,.4])ln([[150*Math.cos(a),150*Math.sin(a)],[205*Math.cos(a),205*Math.sin(a)]],'#fff',12)})}
function draw(t){T=t;g.setTransform(1,0,0,1,0,0);const s=sn(),ui=()=>g.setTransform(1,0,0,1,0,0);
 if(t<12.8){shake(16);live();chair();zzz();
  const b=t>5.7,h=t>6.9&&t<8.6?Math.max(0,1-Math.min(...[7.2,7.7,8.2].map(q=>Math.abs(t-q)))/.16):0;
  hero(270,1700,1.02,{m:talk('b1','b2','b3'),lx:.9,ly:.2,arms:b?'bang':(t>2&&t<3.7?'point':0),bang:h,wide:t>8.6&&t<9.4,mood:t>9?'sad':0,angry:t>6&&t<8.5?12:0,tilt:t>11?-.05:0});
  gurke(565,1392,.72,{hat:1,m:talk('g1'),lx:t<3.8?.8:-.5,wide:t>7.1&&t<9,shake:h>.1,up:t>7.1&&t<8.7});chrr();
  if(h>.2)at(270,1010,h,-.1,()=>txt('BONG!',0,0,150,'#ffd23f',INK,28));ui();
  clock('31. Dezember|23:55 Uhr',-.3,5.7);title('Versuch 1: Krach',5.7,12.8,230,96);
  cap('b1','Oma! Gleich ist|Mitternacht!');cap('g1','Sie schläft wie ein Stein.','#b6f28a');cap('b2','AUFWACHEN!');cap('b3','Nichts. Gar nichts.')}
 else if(t<21){const hit=t-18.2,k=hit>0&&hit<.4?30*(1-hit*2.5):0;g.translate(Math.sin(t*90)*k,Math.cos(t*70)*k);shake(18);
  const z=1+.18*ez(pr(13,13.6))*(1-ez(pr(17.7,18)));g.translate(700,1350);g.scale(z,z);g.translate(-700,-1350);live();chair();
  hero(270,1700,1.02,{lx:hit>0?.5:.9,ly:hit>0?-.8:.1,wide:t>16.8&&t<19.6,mood:t>16.8?'o':0,arms:hit>0&&hit<1?'up':0});
  if(t<16.8){gurke(565,1392,.72,{hat:1,m:talk('g2'),lx:t>15.3?.8:-.5,happy:1,closed:t>15.5&&t<16.4});if(t>14.4)troete(585,1312,-.15,t>15.6&&t<16.3);if(t>15.6&&t<16.3)at(620,1010,1,Math.sin(t*50)*.05,()=>txt('TRÖÖÖT!',0,0,150,'#ffd23f',INK,28))}
  else if(t<17.8){const p=ez(pr(16.8,17.25)),w=Math.sin(t*60)*6;at(mix(565,722,p),mix(1392,1335,p)+w,[.72-.15*p,.72+.1*p],mix(0,1.0,p),()=>gurke(0,0,1,{hat:1,wide:1,up:1,mood:'o'}));for(let i=0;i<7;i++){const q=(t*3+i/7)%1;ln([[mix(330,700,q),1200+i*40],[mix(420,730,q),1215+i*32]],'#fffc',8)}}
  else if(hit<0){const p=pr(17.8,18.2);at(mix(722,560,p),mix(1335,860,p),.72,-p*13,()=>gurke(0,120,1,{hat:1,wide:1,up:1,m:1}))}
  else{const y=t<18.7?0:ez(pr(18.7,20))*330;at(560,900+y,[.98,.62],Math.sin(t*3)*.03,()=>gurke(0,0,1,{hat:1,up:1,m:talk('g3'),closed:hit>.6&&t<19.5,mood:'sad'}));if(hit<.5)star(560,800,hit/.12,'KLATSCH!')}
  if(t<18.2)chrr();ui();title('Versuch 2: Gurke',12.8,21,230,96);cap('g2','Lass mich mal.|Ich bin Profi.','#b6f28a');cap('g3','Aua.','#b6f28a')}
 else if(t<25.75){const z=1+.25*ez(pr(21.4,25));g.translate(690,1330);g.scale(z,z);g.translate(-690,-1330);live();const w=t>25.5;chair({awake:w});
  hero(270,1700,1.02,{lx:.9,closed:0,mood:t>25?'o':0});gurke(580,1392,.72,{hat:1,rot:t<24.8?.2:0,m:talk('g4')*.7,lx:.8,wave:0});
  if(!w){g.fillStyle='#10183f77';g.fillRect(-300,-300,1800,2600);zzz()}ui();title('Versuch 3 · 23:59 Uhr',21,25.5,230,84);cap('g4','Oma, der Kartoffelsalat|ist gleich alle …','#b6f28a')}
 else if(t<28.5){g.fillStyle=Math.floor(t*8)%2?'#b05cc9':'#e3303f';g.fillRect(0,0,W,H);lines('#fff5');g.translate(Math.sin(t*71)*9,Math.cos(t*83)*9);
  at(540,960,back((t-25.75)/.2)*(2.5+.3*pr(26,28.3)),0,()=>omaHead(0,0,{wide:1,m:Math.max(talk('o1'),t<26?.5:.05),hat:1}));ui();cap('o1','WAS?! Finger weg|von meinem Salat!','#f3b8ff')}
 else if(t<30.6){g.translate(Math.sin(t*60)*9,Math.cos(t*77)*9);live();chair({empty:1});hero(270,1700,1.02,{wide:1,mood:'o',lx:t<29.6?.9:.6,arms:'up'});gurke(565,1392,.72,{hat:1,wide:1,up:1,mood:'o',lx:.6});
  if(t<29.4){const x=mix(770,1700,pr(28.5,29.2)**1.6);flames(x,1720,-1);oma(x,1790,1.08,{run:t*32,walker:1,lx:.8,hat:1,angry:1})}
  else{const x=mix(1650,720,ez(pr(29.6,30.4)));flames(x,1720,1);oma(x,1790,1.08,{run:t*32,walker:1,bowl:1,flip:1,lx:.8,hat:1,m:.3})}
  ui();title('OMA-TURBO!',28.5,30.6,250,130,'#ff7d4a')}
 else{const f=t>=38.6,z=f?1.12:1;if(t>34.1&&t<34.4)g.translate(Math.sin(t*90)*12,0);shake(f?14:0);g.translate(540,1500);g.scale(z,z);g.translate(-540,-1500);outside();
  if(t<42){fw(34.1,540,620,'#ff6b6b',380);fw(34.7,240,820,'#4aa3df',260);fw(35.2,850,760,'#ffd23f',280);fw(36.0,540,640,'#ffd94a',0,SALAD,2.6);fw(37.0,160,1000,'#ff8ad0',180);fw(37.6,930,1010,'#6cc04f',190)}
  if(f&&t<44)for(let i=0;i<5;i++)fw(38.9+i,[200,860,480,180,900][i],560+(i%3)*120,NOTE[i],200);
  fw(44.6,540,750,'#7dff5a',0,GF,3.6);fw(45.4,150,900,'#ffd23f',200);fw(46.1,930,880,'#ff8ad0',220);fw(46.8,180,620,'#4aa3df',200);
  ground();const up=t>30.9&&!f;
  hero(270,1720,1.02,{m:talk('b4','b5','b6','b7'),lx:f?(t>44?.2:.9):.2,ly:f?(t>44?-.9:0):-.9,arms:t>34&&t<38.6?'up':0,wide:f&&t>43.9&&t<45.3,mood:f?(t>45.4?0:'o'):0});
  if(t>45.0){const p=pr(45.0,45.35);at(270,mix(500,1720-1.02*540-118,p*p),1,(1-p)*5,()=>hat(0,0,.9))}
  oma(820,1740,1.05,{bowl:1,hat:1,closed:f,m:f?s.i*.9||s.o*.35:0,happy:0,tilt:f?.14-s.i*.14:-.05,rot:f?Math.sin(t*1.5)*.03:0,ly:-.8});if(f&&s.o>.1)el(800,1310,44*s.o,44*s.o,'#bfe6ff88',INK,5);
  if(t<42.8)gurke(550,1740,.85,{hat:1,m:talk('g5','g6'),up:t>34&&!f,ly:f?-.3:-.9,lx:f?.9:0,wide:f&&t>40.7,mood:f?'sad':0});
  else if(t<43.8){const p=ez(pr(42.8,43.3));at(mix(550,765,p),mix(1740,1370,p)+Math.sin(t*60)*6,[mix(.85,.6,p),mix(.85,.8,p)],p,()=>gurke(0,0,1,{hat:1,wide:1,up:1,mood:'o'}));for(let i=0;i<7;i++){const q=(t*3+i/7)%1;ln([[mix(380,740,q),1210+i*40],[mix(470,770,q),1225+i*32]],'#fffc',8)}}
  else if(t<44.6){const p=pr(43.8,44.6);const x=mix(765,540,p),y=mix(1370,700,1-(1-p)**2);for(let i=1;i<9;i++)el(x+i*9,y+i*36,24-i*2.4,24-i*2.4,['#ffb52e','#fff3b0','#7dff5a'][i%3],null);at(x,y,.8*(1-p*.45),Math.sin(t*20)*.15,()=>gurke(0,130,1,{hat:1,wide:1,up:1,m:1}))}
  snow(50);if(f&&t<45)at(60,10,.95,0,chrr);ui();
  for(const[k,n]of[['b4','3'],['b5','2'],['b6','1']]){const q=t-ENV[k].t;if(q>-.05&&q<.95)at(540,560,back((q+.05)/.2)*(1+q*.2),0,()=>txt(n,0,0,460,'#ffd23f',INK,46))}
  title('00:00 Uhr',34.1,36,230,110);title('Kartoffelsalat!',36.2,38.6,230,110,'#ffd94a');cap('b7','Frohes neues Jahr!');cap('g6','Oh nein. Nicht|schon wieder!','#b6f28a');
  title('Frohes|neues Jahr!',45.1,99,190,124);if(t>45.7)at(540,1530,back((t-45.7)/.3)*(1+Math.sin(t*6)*.02),0,()=>{rr(-400,-75,800,150,75,'#e3303f',INK,14);txt('Folg mir für mehr!',0,4,76,'#fff',null)})}
}
