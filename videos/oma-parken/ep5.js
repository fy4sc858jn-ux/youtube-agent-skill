// Folge 5: Oma parkt ein. Figuren aus ../oma-turbo/toon.js, Spezialteile (car, fire, wheel) aus ../oma-traktor/ep4.js.
const UP=370,GAP=540,PY=1575,LY=1815;
function city(){g.translate(0,-UP);const G=g.createLinearGradient(0,300,0,1300);G.addColorStop(0,'#62bdf2');G.addColorStop(1,'#e2f5ff');g.fillStyle=G;g.fillRect(-100,-100,W+200,2600);el(150,560,75,75,'#ffe27a',null);
 for(const[x,y]of[[330+T*8,620],[860+T*6,560]])for(const[a,b,r]of[[-70,10,46],[0,-14,66],[75,10,50]])el(x+a,y+b,r,r*.7,'#fff',null);castle(560,1130,.7);
 house(-60,'#f7d774',470);house(720,'#8fd0c5',520);house(330,'#f2a07b',360);house(1060,'#b9c7ef',430);
 g.fillStyle='#cfd3dc';g.fillRect(-100,1330,W+200,130);ln([[-100,1330],[1180,1330]],INK,10);for(let i=0;i<9;i++)ln([[i*150-60,1335],[i*150-90,1455]],'#a9afbd',6);
 g.fillStyle='#fff';g.fillRect(-100,1455,W+200,16);ln([[-100,1455],[1180,1455]],INK,7);g.fillStyle='#7f8597';g.fillRect(-100,1471,W+200,1000);
 for(const x of[330,750])ln([[x-10,1480],[x-40,1620]],'#fff',12);g.fillStyle='#fff';for(let i=0;i<6;i++)g.fillRect(i*230-60,1905,130,18);
 pv(690,1205,.62)}
function pv(x,y,s){at(x,y,s,0,()=>{rr(-9,80,18,190,4,'#aaa',INK,7);el(0,0,95,95,'#2b62c9','#e3303f',24);ln([[-58,-58],[58,58]],'#e3303f',24);ln([[58,-58],[-58,58]],'#e3303f',24);g.beginPath();g.arc(0,0,109,0,7);P(null,INK,7)})}
function parked(x,col,b=0,van){at(x,PY-b,.8,0,()=>{g.beginPath();if(van){g.moveTo(-260,-60);g.lineTo(-260,-330);g.quadraticCurveTo(-255,-350,-230,-350);g.lineTo(150,-350);g.lineTo(240,-200);g.lineTo(265,-180);g.lineTo(265,-60)}else{g.moveTo(-270,-60);g.lineTo(-270,-160);g.lineTo(-190,-180);g.lineTo(-120,-285);g.lineTo(90,-285);g.lineTo(170,-180);g.lineTo(265,-160);g.lineTo(265,-60)}g.closePath();P(col,INK,12);
  if(van)ln([[70,-310],[140,-310],[200,-200],[70,-200]],INK,9,'#cdeefc');else{ln([[-105,-262],[-20,-262],[-20,-182],[-158,-182]],INK,9,'#cdeefc');ln([[5,-262],[80,-262],[138,-182],[5,-182]],INK,9,'#cdeefc')}el(250,-125,16,16,'#fff3b0',INK,7)});wheel(x-130,PY-44-b*.5,46,.3,'#ddd');wheel(x+130,PY-44-b*.5,46,.3,'#ddd')}
function mini(x,y,s,o={}){at(x,y,s,o.rot||0,()=>{const cy=-(o.spin?150:0);at(0,-150,1,o.spin||0,()=>{g.translate(0,150);if(o.fire)fire(-170,-95,.62);const b=o.spin?0:Math.sin(T*(o.rev?80:26))*(o.rev?6:2);at(0,b,1,0,()=>{
  g.beginPath();g.moveTo(-165,-190);g.quadraticCurveTo(-140,-400,0,-400);g.quadraticCurveTo(140,-400,160,-190);g.closePath();P('#cdeefc',INK,12);g.save();g.beginPath();g.rect(-240,-700,480,510);g.clip();at(5,-275,.88,0,()=>omaHead(0,0,o.oma||{}));g.restore();
  g.beginPath();g.moveTo(-168,-330);g.quadraticCurveTo(-120,-418,0,-418);g.quadraticCurveTo(120,-418,160,-330);P(null,INK,34);g.beginPath();g.moveTo(-168,-330);g.quadraticCurveTo(-120,-418,0,-418);g.quadraticCurveTo(120,-418,160,-330);P(null,'#ffcf33',16);
  g.beginPath();g.moveTo(-205,-60);g.quadraticCurveTo(-225,-215,-150,-215);g.lineTo(150,-215);g.quadraticCurveTo(225,-200,222,-60);g.closePath();P('#ffcf33',INK,12);el(200,-140,20,22,'#fff',INK,8);ln([[0,-210],[0,-70]],INK,7);ln([[-60,-170],[-25,-170]],INK,9);for(let i=0;i<5;i++)el(80+Math.cos(i*1.257)*17,-125+Math.sin(i*1.257)*17,11,11,'#fff',null);el(80,-125,9,9,'#ff7d4a',null)});
  wheel(-120,-52,52,T*(o.sp||0),'#fff');wheel(125,-52,52,T*(o.sp||0),'#fff')})})}
function plaster(x,y,s){at(x,y,s,0,()=>{for(const[a,b,r]of[[-215,-120,.5],[150,-130,-.4]])at(a,b,1,r,()=>{rr(-42,-14,84,28,14,'#ffd9b0',INK,6);rr(-14,-14,28,28,2,'#f3bd8b',INK,4)})})}
function red(x,y,s,h,sp,rot){car(x,y,s,{h,sp,rot});at(x,y,s,rot||0,()=>plaster(0,0,1))}
function bonk(x,y,p,s='BONK!'){if(p>0&&p<.5)at(x,y,back(p/.1),-.1,()=>txt(s,0,0,130,'#ffd23f',INK,32))}
const BK=[.9,2.0,4.3];
function draw(t){T=t;ui();
 if(t<4.6||(t>=7.4&&t<14.6)){let k=0;for(const b of BK)if(t>b&&t<b+.25)k=16;if(t>11&&t<11.5)k=8;if(t>13.8&&t<14.1)k=22;
  const slow=t>11.6&&t<13.8,z=slow?1+.1*Math.sin(pr(11.6,13.8)*PI):1;g.translate(540+Math.sin(t*90)*k,960+Math.cos(t*77)*k);g.scale(z,z);g.translate(-540,-960);city();
  const j=(a,d)=>t>a&&t<a+.3?Math.sin((t-a)/.3*PI)*d:0,land=j(13.8,60);
  const jl=j(.9,26)+land,jr=j(2.0,26)+j(4.3,26)+land;parked(110,'#7fa6d9',jl,1);parked(970,'#8d79c9',jr);
  gurke(t<4.6?455:330,1445,.62,{lx:t<4.6?.2:t<10?.6:0,ly:t<4.6?.8:slow?-1:.3,wide:k>10||slow,mood:slow?'o':0,up:slow||t>13.8,wave:t<4.6});
  if(t<4.6){const y=t<.9?mix(LY,1650,ez(pr(0,.9))):t<1.15?1650:t<2?mix(LY,1650,ez(pr(1.25,2))):t<3.3?mix(1650,LY,ez(pr(2.2,3.2))):mix(LY,1650,ez(pr(3.4,4.3)));
   const x=t<1.1?mix(560,430,pr(0,.9)):t<3.3?mix(430,650,ez(pr(1.1,2))):mix(650,600,pr(3.3,4.3)),r=t<1.15?-.13:t<3.3?.12:-.06;
   red(x,y+25,.86,{m:talk('b1'),lx:t<1.1?-.8:.8,ly:-.4,sweat:1,mood:'sad',angry:t>2.4?14:0,wide:k>10},4,r);bonk(200,1270+140,t-.9);bonk(860,1410,t-2);bonk(860,1410,t-4.3);
   ui();title('Einparken|Versuch Nr. 27',-.3,4.6,220,104);cap('b1','Das passt NIEMALS!')}
  else{const out=ez(pr(9.7,10.2));if(out<1)red(mix(765,1750,out),LY+20,.86,{lx:-.8,ly:.1,mood:t<8.3?'o':0},4);
   if(t<11.0){const x=t<10.2?mix(-350,235,ez(pr(7.5,8.1))):235-ez(pr(10.2,10.9))*60;mini(x,LY+15,.95,{sp:t<8.1?12:0,rev:t>10.2,fire:t>10.55,oma:{m:talk('o1'),lx:.8,happy:1,closed:t>9.7&&t<10.1}});if(t>10.2)for(let i=0;i<7;i++){const p=(t*2.4+i/7)%1;el(x-190-p*180,LY-50-p*90,50*p+12,40*p+10,'#e6e6eecc',null)}}
   else if(t<11.6){const p=pr(11,11.6);mini(mix(175,760,p*p),mix(LY+15,LY-90,p*p),.95,{sp:30,fire:1,rot:-.35*p,oma:{m:.7,happy:1,closed:1}});for(let i=0;i<8;i++)ln([[((i*260-t*3500)%1400+1400)%1400-200,1500+i*45],[((i*260-t*3500)%1400+1400)%1400+60,1500+i*45]],'#fffb',9)}
   else if(t<13.8){const p=pr(11.6,13.8),q=1-(2*p-1)**2,x=mix(760,GAP,ez(p)),y=mix(LY-90,PY,p)-q*640;for(let i=1;i<5;i++){g.globalAlpha=.16;mini(x+i*18*(1-p),y+i*22*(p<.5?1:-1),.9,{spin:(ez(p)*3-i*.05)*2*PI});g.globalAlpha=1}
    mini(x,y,mix(.95,.72,ez(p)),{spin:ez(p)*3*2*PI,oma:{closed:1,happy:1}})}
   else{const q=pr(13.8,14.05);at(GAP,PY,[1+.25*Math.sin(q*PI),1-.3*Math.sin(q*PI)],0,()=>mini(0,0,.72,{oma:{happy:1,lx:0,closed:t>14.2}}));for(let i=0;i<10;i++){const p=pr(13.8,14.5);if(p<1)el(GAP+(i-4.5)*70*(1+p),PY-20-Math.sin(i)*30*p,46*(1-p),34*(1-p),'#e6e6ee',null)}}
   ui();if(t>7.5&&t<8.3)at(260,900,1+Math.sin(t*50)*.05,-.12,()=>txt('TUUT!',0,0,130,'#fff',INK,32));bonk(540,560,t-13.8,'PLOPP!');title('Oma kommt!',7.6,10.2,220,130,'#f3b8ff');title('Oma-Drift!',10.8,13.6,220,140,'#ff7d4a');cap('o1','Junge, geh mal|zur Seite.','#f3b8ff')}}
 else if(t<7.4){g.fillStyle='#ffb52e';g.fillRect(0,0,W,H);lines('#ffd23f');const m=talk('g1'),L=t<5.5||t>6.1;at(540,1400,1,Math.sin(t*14)*.06,()=>{gurke(0,0,2.7,{m,wide:1,up:1,shake:1,lx:L?-.8:.8})});
  at(L?190:890,560,1+Math.sin(t*20)*.08,L?0:PI,()=>{g.beginPath();[[-130,0],[0,-120],[0,-55],[130,-55],[130,55],[0,55],[0,120]].forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();P('#e3303f',INK,16)});
  ui();cap('g1',t<5.55?'LINKS!':'Nein, das|ANDERE Links!','#b6f28a')}
 else if(t<17){g.fillStyle='#2f4a9e';g.fillRect(0,0,W,H);lines('#4562c4');for(let i=0;i<40;i++){const y=((i*211+t*520)%2100)-100;at((i*293)%W,y,1,t*5+i,()=>rr(-14,-9,28,18,3,['#ffd23f','#ff6b6b','#6cc04f','#4aa3df','#ff8ad0'][i%5],null))}
  for(let i=0;i<3;i++){const p=back((t-14.65-i*.12)/.25),x=210+i*330,b=Math.abs(Math.sin(t*9+i))*26;gurke(x,1400-b,1.25,{up:1,m:i==1?talk('g2'):.1,happy:1,closed:i!=1,wide:i==1});at(x,900-b,p,(i-1)*.07,()=>{rr(-125,-125,250,240,24,'#fff',INK,14);txt('10',0,0,170,'#e3303f',null)})}
  rr(-40,1390,1160,140,0,'#8c4a6b',INK,14);ui();title('Die Jury',14.7,17,230,130);cap('g2','ZEHN PUNKTE!','#b6f28a')}
 else{const z=1+.75*ez(pr(22.0,22.5))*(1-ez(pr(23.7,24.0)));g.translate(600,760);g.scale(z,z);g.translate(-600,-760);city();parked(110,'#7fa6d9',0,1);parked(970,'#8d79c9');
  const sil=t>21.1&&t<22;mini(GAP,PY,.72,{oma:{m:talk('o2'),lx:t<19.2?0:sil?0:.7,happy:!sil,closed:t>23.6}});
  if(t<22.0||t>23.7)hero(285,1880,.95,{m:talk('b2'),lx:.8,ly:-.4,wide:sil,mood:sil?'o':t>24?'sad':0,arms:t<19?'up':0,tilt:sil?.12:0});
  if(t>21.9){const x=mix(1200,815,ez(pr(21.9,22.3)));gurke(x,1470,.8,{m:talk('g3'),lx:-.8,wave:t<23.8});at(x,1470-208,.8,0,()=>{rr(-78,-40,156,34,14,'#1c2c5a',INK,8);g.beginPath();g.moveTo(-70,-38);g.quadraticCurveTo(-95,-100,0,-105);g.quadraticCurveTo(95,-100,70,-38);g.closePath();P('#2b4a9e',INK,8);el(0,-68,14,14,'#ffd23f',INK,5)});
   if(t>24.0)at(GAP+125,PY-385,back((t-24)/.15),.12,()=>{rr(-62,-80,124,160,8,'#fff',INK,9);txt('55 €',0,-30,50,'#e3303f',null);for(let i=0;i<3;i++)ln([[-40,14+i*20],[40,14+i*20]],'#aaa',6)})}
  ui();if(sil)title('…',21.2,22,500,240,'#fff');title('Moment mal …',22.3,23.7,220,110);cap('b2','Oma! Wie hast du|das gemacht?!');cap('o2','Was? Ich wollte|gar nicht PARKEN!','#f3b8ff');cap('g3','Hier ist übrigens|PARKVERBOT.','#b6f28a');
  if(t>24.2){title('Wer parkt auch so?',24.2,99,220,104);at(540,1560,back((t-24.2)/.3)*(1+Math.sin(t*6)*.02),0,()=>{rr(-420,-75,840,150,75,'#e3303f',INK,14);txt('Folg mir für mehr Oma!',0,4,64,'#fff',null)})}}
}
function cover(){T=.4;ui();city();parked(60,'#7fa6d9',0,1);parked(1030,'#8d79c9');gurke(250,1900,1.15,{wide:1,up:1,m:.8,ly:-.6,lx:.5});ui();for(let i=0;i<9;i++){g.beginPath();g.arc(560,980,430+i%3*45,i*.7,i*.7+.45);P(null,'#fffc',16)}mini(560,1190,1.5,{rot:-.42,fire:1,sp:1,oma:{closed:1,happy:1,m:.5}});at(540,320,1,-.05,()=>{txt('OMA PARKT',0,-90,165,'#ffd23f',INK,46);txt('EIN!',0,105,220,'#ff7d4a',INK,50)})}
