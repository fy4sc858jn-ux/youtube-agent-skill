// Folge 4: Oma auf dem Traktor. Figuren aus ../oma-turbo/toon.js.
const ui=()=>g.setTransform(1,0,0,1,0,0);
function beet(x,y,r,rot=0){at(x,y,r/50,rot,()=>{for(const a of[-.5,0,.5])at(0,-38,1,a,()=>{g.beginPath();g.ellipse(0,-34,13,36,0,0,7);P('#4fae4a',INK,7)});g.beginPath();g.moveTo(-46,-14);g.bezierCurveTo(-50,-60,50,-60,46,-14);g.bezierCurveTo(44,24,14,34,2,68);g.bezierCurveTo(-12,34,-44,24,-46,-14);P('#f1e2c0',INK,8);ln([[-20,4],[6,8]],'#c9b489',5);ln([[-6,24],[14,22]],'#c9b489',5)})}
function wheel(x,y,r,sp,rim){at(x,y,1,sp,()=>{el(0,0,r,r,'#3a3540',INK,12);for(let i=0;i<10;i++){const a=i*PI/5;ln([[Math.cos(a)*r*.78,Math.sin(a)*r*.78],[Math.cos(a+.12)*r*.98,Math.sin(a+.12)*r*.98]],INK,9)}el(0,0,r*.55,r*.55,rim,INK,9);for(let i=0;i<5;i++){const a=i*PI*.4;el(Math.cos(a)*r*.32,Math.sin(a)*r*.32,r*.07,r*.07,INK,null)}})}
function fire(x,y,s){const w=1+Math.sin(T*50)*.12,F=(k,col)=>{g.beginPath();g.moveTo(40*k,-90*k);g.quadraticCurveTo(-140*k,-130*k,-420*k*w,-80*k);g.lineTo(-290*k,-45*k);g.lineTo(-540*k*w,-10*k);g.lineTo(-290*k,25*k);g.lineTo(-400*k*w,70*k);g.quadraticCurveTo(-120*k,90*k,40*k,60*k);g.closePath();P(col,k==1?INK:null,12)};at(x,y,s,0,()=>{F(1,'#ff5a2e');F(.7,'#ffb52e');F(.4,'#fff3b0')})}
// Ursprung: Boden unter dem Hinterrad
function tractor(x,y,s,o={}){at(x,y,s,o.rot||0,()=>{const b=Math.sin(T*(o.fast?70:24))*4;if(o.fire){fire(-120,-190,1)}
 at(0,b,1,0,()=>{limb(250,-330,250,-420,262,-450,'#777',20);if(!o.fast)for(let i=0;i<4;i++){const p=(T*1.4+i/4)%1;g.globalAlpha=1-p;el(262-p*90,-480-p*170,16+p*34,14+p*28,'#8a8791',null);g.globalAlpha=1}
  g.beginPath();g.moveTo(-120,-560);g.lineTo(130,-560);g.lineTo(160,-250);g.lineTo(-120,-250);g.closePath();P('#cdeefc',INK,12);
  g.save();g.beginPath();g.rect(-200,-900,420,640);g.clip();at(15,-410,.95,0,()=>omaHead(0,0,o.oma||{}));g.restore();
  rr(-150,-600,310,46,16,'#2e8b45',INK,12);ln([[-120,-555],[-120,-250]],INK,18);ln([[132,-555],[160,-250]],INK,14);
  g.beginPath();g.moveTo(-140,-270);g.lineTo(170,-290);g.lineTo(400,-265);g.quadraticCurveTo(432,-255,430,-130);g.lineTo(-140,-120);g.closePath();P('#3da455',INK,12);rr(200,-240,190,16,8,'#2b1d2e',null);rr(200,-206,190,16,8,'#2b1d2e',null);el(418,-215,16,24,'#fff3b0',INK,8)});
 wheel(0,-135,135,T*(o.sp||2),'#ffd23f');wheel(340,-85,85,T*(o.sp||2)*1.6,'#ffd23f')})}
function trailer(x,y,s,o={}){at(x,y,s,0,()=>{const b=Math.sin(T*22+1)*4;ln([[210,-130],[330,-140]],INK,18);at(0,b,1,0,()=>{if(o.load!==0){const n=o.load||1;[[-170,-330,56],[-85,-350,60],[5,-345,58],[95,-352,60],[175,-330,54],[-125,-425,56],[-35,-440,58],[55,-440,56],[130,-420,52],[-80,-505,50],[10,-520,52]].slice(0,Math.ceil(11*n)).forEach(([a,c,r],i)=>beet(a,c,r,(i*1.7%1.4)-.7))}
  if(o.gu)gurke(o.gx||40,(o.load||1)<.6?-385:-520,.72,o.gu);
  g.beginPath();g.moveTo(-240,-330);g.lineTo(240,-330);g.lineTo(215,-120);g.lineTo(-215,-120);g.closePath();P('#c9483a',INK,12);for(const a of[-110,0,110])ln([[a,-322],[a*.94,-128]],INK,8)});wheel(-105,-70,70,T*(o.sp||2)*1.9,'#eee');wheel(105,-70,70,T*(o.sp||2)*1.9,'#eee')})}
function car(x,y,s,o={}){const q=o.sq||0;at(x,y,[s*(1+q*.12),s*(1-q*.25)],o.rot||0,()=>{const b=Math.sin(T*30)*2;at(0,b,1,0,()=>{
  at(-40,-292+q*20,.95,0,()=>heroHead(0,0,o.h||{}));g.beginPath();g.moveTo(150,-165);g.lineTo(100,-285);P(null,INK,20);g.beginPath();g.moveTo(150,-165);g.lineTo(100,-285);P(null,'#bfe6ff',9);
  g.beginPath();g.moveTo(-290,-190);g.lineTo(-210,-180);g.lineTo(80,-180);g.quadraticCurveTo(270,-165,300,-105);g.lineTo(300,-50);g.lineTo(-290,-50);g.quadraticCurveTo(-315,-120,-290,-190);g.closePath();P('#e8283c',INK,12);
  g.beginPath();g.moveTo(-320,-235);g.lineTo(-225,-225);P(null,INK,28);g.beginPath();g.moveTo(-320,-235);g.lineTo(-225,-225);P(null,'#e8283c',12);ln([[-270,-225],[-270,-188]],INK,12);
  ln([[-120,-165],[-120,-62]],INK,7);ln([[-150,-135],[-190,-135]],INK,9);el(272,-115,20,14,q?'#888':'#fff3b0',INK,8);if(q){for(const[a,c]of[[-180,-120],[170,-110],[20,-90]])ln([[a-28,c-14],[a,c+12],[a+24,c-16],[a+40,c+8]],INK,8)}});
  wheel(-190,-55,58,T*(o.sp||3),'#ddd');wheel(185,-55+(q?8:0),58,q?.4:T*(o.sp||3),'#ddd');if(o.beets){beet(-215,-225,46,1.2);beet(215,-205,46,-1);beet(-30,-452,50,.25)}})}
function land(off,up=0){g.translate(0,-up);const G=g.createLinearGradient(0,0,0,1200);G.addColorStop(0,'#58b7f0');G.addColorStop(1,'#dff4ff');g.fillStyle=G;g.fillRect(-80,-80,W+160,H+660);el(880,330+up,85,85,'#ffe27a',null);
 for(let i=0;i<5;i++){const x=((i*330-off*.05)%1600+1600)%1600-250,y=470+up*.8+(i%3)*110;for(const[a,b,r]of[[-70,10,46],[0,-14,66],[75,10,50]])el(x+a,y+b,r,r*.7,'#fff',null)}
 castle(760-off*.02%400,1140,.6);g.fillStyle='#9ed67f';g.beginPath();g.moveTo(-80,1150);for(let x=-80;x<=1160;x+=40)g.lineTo(x,1110+Math.sin((x+off*.12)*.006)*45);g.lineTo(1160,1500);g.lineTo(-80,1500);g.fill();
 g.fillStyle='#7a5a3c';g.fillRect(-80,1230,W+160,220);for(let r=0;r<3;r++)for(let i=0;i<13;i++){const x=((i*105+r*50-off*(.45+r*.12))%1365+1365)%1365-140,y=1262+r*62;for(const a of[-.6,0,.6])at(x,y,.62+r*.14,a,()=>{g.beginPath();g.ellipse(0,-22,11,30,0,0,7);P('#4fae4a',INK,5)})}
 g.fillStyle='#8cc765';g.fillRect(-80,1450,W+160,60);g.fillStyle='#7f8597';g.fillRect(-80,1500,W+160,270);ln([[-80,1500],[1160,1500]],INK,10);ln([[-80,1770],[1160,1770]],INK,10);g.fillStyle='#fff';for(let i=0;i<8;i++){const x=((i*230-off)%1840+1840)%1840-300;g.fillRect(x,1728,120,16)}g.fillStyle='#8cc765';g.fillRect(-80,1775,W+160,760)}
function sign(x,y,s,t){at(x,y,s,0,()=>{rr(-9,0,18,230,4,'#aaa',INK,7);el(0,0,92,92,'#fff','#e3303f',26);txt(t,0,6,86,INK,null)})}
function hup(x,y){at(x,y,1+Math.sin(T*50)*.05,-.12,()=>txt('HUP! HUP!',0,0,108,'#fff',INK,32))}
const honk=t=>t<.82||(t>2.98&&t<4.15)||t>22.98&&t<24.7;
const CP=(t,ta)=>pr(ta,ta+.45);
function convoy(t,o={}){const s=.64;car(195+(o.dx||0),1745,s,o.car);trailer(560,1715,s,o.tr);tractor(845,1715,s,o.tk)}
function draw(t){T=t;ui();
 if(t<4.4){const h=honk(t);land(t*130,320);sign(1180-((t*130)%1500),1290,.8,'100');g.translate(h?Math.sin(t*80)*4:0,0);
  convoy(t,{dx:Math.sin(t*3)*14-20,car:{h:{m:Math.max(talk('b1'),h?.5:0),angry:14,lx:.8,mood:'sad'}},tr:{gu:{lx:h?-.9:.6,closed:!h&&t>1&&t<2.4,happy:1}},tk:{oma:{closed:t<3.2,happy:1,m:0,lx:-.5}}});
  if(h)hup(345,1255);ui();title('Oma auf der Landstraße|25 km/h',-.3,4.4,220,76);cap('b1','Oma! Fahr doch|mal SCHNELLER!')}
 else if(t<6.6){land(t*130);const z=ez(pr(4.4,5.6));g.translate(540,1250);g.scale(1+.12*z,1+.12*z);g.translate(-540,-1250);for(let i=0;i<11;i++)beet(20+i*105,1500+(i%2)*40,95,(i*1.7%1.2)-.6);
  gurke(540,1450,2.6,{m:talk('g1'),lx:t<4.9?-.8:0,rot:Math.sin(pr(5.3,6.4)*PI*3)*.07,mood:'sad'});for(let i=0;i<11;i++)beet(-30+i*118,1660+(i%2)*50,110,(i*2.3%1.2)-.6);ui();cap('g1','Das war ein Fehler.','#b6f28a')}
 else if(t<9.6){if(t<8.75){land(t*130);g.fillStyle='#2e8b45';g.fillRect(-60,-60,1200,330);ln([[-60,270],[1140,270]],INK,16);rr(60,270,40,1700,0,'#2e8b45',INK,12);rr(980,270,40,1700,0,'#2e8b45',INK,12);const e=t>8.3;
   at(540,1010+Math.sin(t*24)*4,2.5,e?-.05:.03,()=>{omaHead(0,0,{m:talk('o1'),lx:t<7.6?-.9:0,happy:1});if(e){ln([[-82,-62],[-24,-40]],INK,13);ln([[82,-62],[24,-40]],INK,13)}});g.beginPath();g.moveTo(140,1960);g.quadraticCurveTo(200,1400,540,1400);g.quadraticCurveTo(880,1400,940,1960);g.closePath();P('#b05cc9',INK,14);for(let i=0;i<9;i++)el(300+(i%5)*120,1560+(i/5|0)*150,20,20,'#ffd766',null)}
  else{const d=t>9.0?26:0,k=t>9?12:0;g.translate(Math.sin(t*90)*k,0);g.fillStyle='#4a4458';g.fillRect(-60,-60,W+120,H+120);for(let i=0;i<4;i++)rr(110+i*230,360,170,90,18,'#2b2433',INK,10);rr(230,760,620,620,60,'#ffd23f',INK,16);for(let i=0;i<8;i++){g.save();g.beginPath();g.roundRect(238,768,604,604,54);g.clip();ln([[200+i*110,1400],[340+i*110,1240]],INK,34);g.restore()}el(540,1040,220,200,'#8e1626',INK,14);el(540,1000+d,205,185,t>9?'#ff6a5a':'#e3303f',INK,14);txt('TURBO',520,1040+d,108,'#fff',INK,20);
   const y=mix(560,960,ez(pr(8.75,9.0)))+d;limb(1140,y-380,1010,y-330,800,y-110,'#b05cc9',120);el(765,y-70,80,72,'#ffdcc2',INK,14);ln([[735,y-40],[700,y-5]],INK,62);ln([[735,y-40],[700,y-5]],'#ffdcc2',42)}
  ui();cap('o1','Schneller?|Kein Problem!','#f3b8ff')}
 else if(t<14){const go=pr(10.3,10.9),k=t<10.6?14:t<12.1?9:0;g.translate(Math.sin(t*90)*k,Math.cos(t*77)*k);land(1250+(t<10.3?(t-9.6)*130:90),320);
  const x=go*go*1900,rise=ez(pr(9.7,10.2))*(1-go);
  const hit=pr(10.75,12.0);car(195+110*ez(pr(10.6,11.4)),1745,mix(.64,1.0,ez(pr(10.6,11.4))),{sp:t<10.4?3:.01,sq:hit,h:{wide:1,m:t>12.2?talk('b2'):.6,sweat:1,mood:'sad',lx:.5},beets:t>12});
  if(go<1){trailer(560+x,1715,.64,{load:1-go*.8,sp:20,gu:{wide:1,up:1,m:.9}});tractor(845+x,1715,.64,{fire:1,fast:1,sp:20,rot:-.22*rise,oma:{m:.7,happy:1,closed:1}});if(t>10.25)for(let i=0;i<9;i++){const p=((t-10.3)*1.6+i/9)%1;el(850-i*90+x*.3,1700-p*80,60*p+12,46*p+10,'#d9d2c6cc',null)}}
  [10.75,11.0,11.2,11.38,11.55,11.75,11.95].forEach((a,i)=>{const p=(t-a+.4)/.4,X=[330,210,430,300,170,480,300][i];if(p>0&&p<1)beet(X,mix(-100,1420,p*p),82,p*7+i);else if(p>=1&&p<2.1){const q=p-1;beet(X+(i%2?-1:1)*q*430,1420-q*640+q*q*900,82,q*9+i);if(q<.4)at(X,1240,back(q/.12),-.1+i*.05,()=>txt('BONK!',0,0,120,'#ffd23f',INK,30))}});
  ui();title('OMA-TURBO!',10.0,11.6,250,140,'#ff7d4a');cap('b2','NEIN! Mein|schönes Auto!')}
 else if(t<17.6){if(t<15){land(3000,320);sign(200,1240,.95,'100');at(800,1500,1.25,0,()=>{rr(-14,-260,28,270,4,'#888',INK,9);rr(-85,-440,170,190,20,'#5d6b80',INK,12);el(0,-345,56,56,'#222b38',INK,10);el(0,-345,28,28,'#ff5a4a',null)});
   const p=pr(14.35,14.85),X=mix(-900,1900,p);fire(X-260,1590,1.1);trailer(X-290,1715,.8,{sp:30,load:.4,gu:{wide:1,up:1,m:.8}});tractor(X+70,1715,.8,{fast:1,sp:30,rot:-.06,oma:{m:.8,closed:1,happy:1}});for(let i=0;i<10;i++)ln([[((i*260-t*4000)%1500+1500)%1500-200,1180+i*50],[((i*260-t*4000)%1500+1500)%1500+80,1180+i*50]],'#fffb',9);
   if(t>14.66){g.globalAlpha=1-pr(14.8,15)*.4;g.fillStyle='#fff';g.fillRect(0,0,W,H);g.globalAlpha=1}}
  else{g.fillStyle='#2b3142';g.fillRect(0,0,W,H);at(540,930,back((t-15)/.25),-.04,()=>{rr(-440,-560,880,1010,14,'#fff',INK,14);g.save();g.beginPath();g.rect(-400,-520,800,800);g.clip();g.fillStyle='#9aa0ab';g.fillRect(-400,-520,800,800);for(let i=0;i<9;i++)ln([[-400,-480+i*95],[-150-(i%3)*60,-480+i*95]],'#c9cdd6',14);at(120,-60,2.05,.05,()=>omaHead(0,0,{m:0,happy:1,closed:1,lx:0}));at(-235,330,1.7,-.06,()=>gurke(0,0,1,{up:1,m:t>15.6?talk('g2'):0,happy:1,lx:.2,closed:t>16.8}));g.restore();g.save();g.globalCompositeOperation='saturation';g.fillStyle='#808080';g.fillRect(-400,-520,800,800);g.restore();rr(-400,-520,800,800,0,null,INK,10);txt('312 km/h',0,368,128,'#e3303f',null)});if(t<15.25){g.globalAlpha=1-pr(15,15.25);g.fillStyle='#fff';g.fillRect(0,0,W,H);g.globalAlpha=1}}
  ui();title('BLITZER!',14,14.66,230,130);title('Beweisfoto',15.2,17.6,210,110);cap('g2','Bin ich gut|getroffen?','#b6f28a')}
 else{const h=honk(t);land(t*110,320);sign(1250-(((t-17.6)*110)%1500),1290,.8,'100');ln([[330,1660],[430,1640]],INK,16);ln([[330,1660],[430,1640]],'#d9a066',8);
  convoy(t,{dx:-10,car:{sq:1,beets:1,h:{m:talk('b3'),mood:'sad',lx:t>20.8?0:.8,closed:t>22.3&&t<22.9}},tr:{load:.45,gx:0,gu:{lx:-.8,wave:1,happy:1}},tk:{oma:{m:talk('o2'),lx:-.7,happy:1,closed:t>20.8}}});
  if(h)hup(345,1215);ui();title('Wieder 25 km/h',17.7,22.2,220,104);cap('o2','So. Jetzt fahren wir|schön LANGSAM!','#f3b8ff');cap('b3','Oh nein.');
  if(t>22.2){title('Nie hinter|Oma hupen!',22.2,99,220,124);at(540,1560,back((t-22.2)/.3)*(1+Math.sin(t*6)*.02),0,()=>{rr(-420,-75,840,150,75,'#e3303f',INK,14);txt('Folg mir für mehr Oma!',0,4,64,'#fff',null)})}}
}
function cover(){T=.4;ui();land(300,130);g.save();g.translate(0,20);car(330,1800,1.0,{sq:1,beets:0,h:{wide:1,m:.9,sweat:1,lx:.6}});g.restore();tractor(590,1400,1.25,{fire:1,fast:1,sp:1,rot:-.2,oma:{m:.8,lx:.4}});beet(120,1080,85,.8);beet(560,1690,60,-1);beet(980,1700,75,2);ui();at(540,330,1,-.05,()=>{txt('OMA-',0,-95,215,'#ffd23f',INK,48);txt('TRAKTOR!',0,105,176,'#ff7d4a',INK,46)})}
