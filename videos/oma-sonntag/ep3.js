// Folge 3: Ein Nagel am Sonntag. Figuren aus ../oma-turbo/toon.js; hat() ist hier ein Bauhelm.
function hat(x,y,s){at(x,y,s,0,()=>{g.beginPath();g.moveTo(-122,10);g.bezierCurveTo(-120,-130,120,-130,122,10);g.closePath();P('#ffc21f');rr(-26,-108,52,112,20,'#ffd95e');rr(-150,0,300,34,17,'#ffc21f')})}
function hammer(x,y,r,s=1){at(x,y,s,r,()=>{rr(-13,-170,26,215,10,'#d9a066');rr(-62,-215,124,62,14,'#8f9bb0')})}
function portrait(x,y,r,s=1){at(x,y,s,r,()=>{rr(-125,-145,250,290,10,'#d9a066',INK,12);rr(-95,-115,190,230,4,'#9fdcd0',INK,7);at(0,100,.72,0,()=>gurke(0,0,1,{happy:1,closed:1}))})}
function flash(){g.fillStyle=Math.floor(T*5)%2?'#ff2b3f24':'#2b6bff24';g.fillRect(-100,-100,W+200,H+200)}
function room(){g.fillStyle='#ffcf8a';g.fillRect(0,0,W,H);g.fillStyle='#ffc170';for(let i=0;i<9;i+=2)g.fillRect(i*130,0,130,1400);g.fillStyle='#b9704a';g.fillRect(0,1400,W,520);ln([[0,1400],[W,1400]],INK,12);
 rr(90,470,380,420,18,'#8fd0f5',INK,14);g.save();g.beginPath();g.roundRect(97,477,366,406,12);g.clip();el(395,560,42,42,'#ffe27a',null);for(const[a,b]of[[170,590],[330,680]]){el(a+T*6,b,46,24,'#fff',null);el(a+34+T*6,b+8,36,18,'#fff',null)}castle(280,890,.42);g.fillStyle='#8cc274';g.fillRect(90,850,380,50);g.restore();ln([[280,470],[280,890]],INK,12);ln([[90,680],[470,680]],INK,12);rr(70,880,420,34,10,'#fff')}
const ui=()=>g.setTransform(1,0,0,1,0,0);
function facade(yel){g.fillStyle='#e9c79a';g.fillRect(-60,-60,W+120,H+120);for(let y=-40;y<1980;y+=56)for(let i=0;i<7;i++)rr(i*180-90+(y/56&1)*90,y,170,46,8,'#e2bb8a',null);
 for(let i=0;i<12;i++){const cx=190+(i%3)*350,cy=440+Math.floor(i/3)*400,t0=6.05+((i*5)%12)*.085,p=back((T-t0)/.18),on=T>t0;rr(cx-150,cy-170,300,330,14,on?'#ffe27a':'#41507f',INK,14);
  if(on){g.save();g.beginPath();g.rect(cx-143,cy-300,286,452);g.clip();const k=i%3;omaAt(cx,cy+30+(1-p)*250,.98,yel,i);g.restore()}
  rr(cx-170,cy+150,340,34,10,'#fff')}}
function omaAt(x,y,s,m,i){at(x,y,[s*(i%2?-1:1),s],Math.sin(T*18+i)*.04,()=>omaHead(0,0,{m,angry:1,wide:i%4==1}));at(x,y,s,0,()=>{ln([[-82,-62],[-24,-38]],INK,13);ln([[82,-62],[24,-38]],INK,13)})}
function heli(x,y,s){at(x,y,s,Math.sin(T*3)*.05-.04,()=>{limb(190,-20,360,-60,520,-90,'#e3303f',46);at(530,-100,1,T*40,()=>{ln([[-80,0],[80,0]],INK,16)});ln([[-190,215],[230,215]],INK,24);ln([[-110,150],[-130,215]],INK,18);ln([[130,150],[150,215]],INK,18);
 g.beginPath();g.ellipse(0,0,270,175,0,0,7);P('#e3303f',INK,14);g.beginPath();g.ellipse(-60,-15,175,130,0,0,7);P('#bfe6ff',INK,12);g.save();g.clip();omaHeadM(-60,20,.92);g.restore();txt('OMA',165,40,70,'#fff',INK,14);
 rr(-14,-240,28,75,6,'#777');const w=430*Math.abs(Math.cos(T*34))+60;el(0,-245,w,15,'#dfe6f2cc',INK,8);
 at(-200,70,1,.35+Math.sin(T*30)*.03,()=>{ln([[0,-24],[-120,-75],[-120,75],[0,24]],INK,11,'#fff');rr(-6,-32,52,64,10,'#ffb52e')})
 const m=talk('o2');if(m>.15)for(let i=1;i<4;i++){g.beginPath();g.arc(-290,30,50+i*48,.72*PI,1.12*PI);P(null,'#fff',14)}})}
function omaHeadM(x,y,s){at(x,y,s,0,()=>{omaHead(0,0,{m:talk('o2'),lx:-.6,ly:.5});ln([[-82,-62],[-24,-38]],INK,13);ln([[82,-62],[24,-38]],INK,13)})}
function drill(x,y){at(x+Math.sin(T*170)*9,y+Math.cos(T*140)*5,1,.05,()=>{ln([[-430,0],[-300,-26],[-150,-30],[-150,30],[-300,26]],INK,10,'#c3ccd8');for(let i=0;i<5;i++)ln([[-190-i*45,-27+i*3],[-215-i*45,27-i*3]],INK,8);rr(-160,-75,330,150,34,'#ffb52e',INK,12);rr(-120,-45,120,30,10,'#2b1d2e',null);rr(60,50,70,130,18,'#444',INK,12)})}
function bed(o){rr(20,1230,70,560,20,'#a8683b',INK,12);rr(70,1390,300,150,60,'#fff',INK,12);
 at(o.x||235,o.y||1365,.95,o.r==null?-.5:o.r,()=>heroHead(0,0,o));at(430,1500,.8,-.2,()=>gurke(0,60,1,o.gu));
 g.beginPath();g.moveTo(80,1520);g.quadraticCurveTo(400,1430,1000,1510);g.lineTo(1000,1720);g.lineTo(80,1720);g.closePath();P('#4f74c9',INK,12);for(let i=0;i<7;i++)el(170+i*125,1610+(i%2)*45,20,20,'#fff8',null);rr(70,1700,950,70,16,'#a8683b',INK,12)}
function hole(p){at(760,980,p,0,()=>{g.beginPath();for(let i=0;i<22;i++){const a=i*PI/11,r=(i%2?300:375)*(1+.08*Math.sin(i*5));g[i?'lineTo':'moveTo'](Math.cos(a)*r*.86,Math.sin(a)*r*1.12)}g.closePath();P('#ffe2a8',INK,16)})}
function nailroom(o){room();ln([[812,1192],[868,1192]],INK,22);ln([[812,1192],[868,1192]],'#c3ccd8',11);rr(800,1172,16,40,5,'#c3ccd8',INK,6);portrait(700,1590,-.12,.86);
 hero(330,1700,1.1,{arms:'point',m:talk('b1'),lx:.8,ly:.1,...o});hammer(581,1234,o.sw);}
function draw(t){T=t;ui();
 if(t<3.75){const near=ez(pr(2.3,2.95)),z=1+1.0*near;g.translate(700,1180);g.scale(z,z);g.translate(-700,-1180);
  const sw=t<2.3?.25+Math.sin(t*3)*.08:t<2.8?mix(.25,-.5,ez(pr(2.3,2.8))):t<3?mix(-.5,1.28,pr(2.8,3)**2):mix(1.28,1.0,ez(pr(3.1,3.4)));
  nailroom({sw,happy:0,wide:t<.2,closed:t>2.85&&t<3.05});gurke(935,1700,.95,{lx:-.8,ly:-.5,mood:t>2.4?'o':0});
  if(t>3)at(765,1085-pr(3,3.7)*35,1,.08,()=>txt('pling.',0,0,54,'#fff',INK,14));ui();title('Deutschland.|Sonntag, 14 Uhr.',-.3,2.9,230,100);cap('b1','Nur ein kleiner Nagel.')}
 else if(t<6){const k=t>5.75?14:0;g.translate(Math.sin(t*80)*k,Math.cos(t*70)*k);g.fillStyle='#22305e';g.fillRect(-40,-40,W+80,H+80);lines('#33448088');if(t>5.75)flash();
  const z=ez(pr(3.75,5.6));at(540,1500,3.0+.5*z,Math.sin(t*50)*.012,()=>gurke(0,0,1,{wide:1,m:talk('g1'),mood:'o',lx:0,shake:0}));ui();title('…',3.78,4.0,300,200,'#fff');cap('g1','Das hast du jetzt|NICHT gemacht!','#b6f28a')}
 else if(t<9){const m=Math.max(talk('o1'),.1),k=t>7.25&&t<8.4?16:3;g.translate(540,960);const z=1.04+.06*pr(7.2,8.4);g.scale(z,z);g.translate(-540+Math.sin(t*91)*k,-960+Math.cos(t*77)*k);facade(t>7.2&&t<8.4?m:.05);flash();ui();if(t>7.25)at(540,960,back((t-7.25)/.15)*(1+Math.sin(t*50)*.02),-.06,()=>{txt('ES IST',0,-100,190,'#fff',INK,46);txt('SONNTAG!',0,95,172,'#ff5a4a',INK,46)})}
 else if(t<13){const G=g.createLinearGradient(0,0,0,1500);G.addColorStop(0,'#5fb4ee');G.addColorStop(1,'#fbe3c0');g.fillStyle=G;g.fillRect(0,0,W,H);for(let i=0;i<4;i++){const x=((i*330-t*160)%1500+1500)%1500-200,y=430+i*230;for(const[a,b,r]of[[-70,10,50],[0,-14,72],[75,10,54]])el(x+a,y+b,r,r*.7,'#fff',null)}
  castle(230,1500,.8);g.fillStyle='#8cc274';g.fillRect(0,1500,W,420);ln([[0,1500],[W,1500]],INK,10);
  const x=mix(1500,560,ez(pr(9,9.8))),y=760+Math.sin(t*4)*22;g.fillStyle='#fff7b866';g.beginPath();g.moveTo(x-60,y+170);g.lineTo(x+60,y+170);g.lineTo(870,1640);g.lineTo(210,1640);g.fill();
  at(540,1870,1.35,0,()=>{rr(-165,-300,330,300,0,'#f2a07b',INK,10);ln([[-200,-300],[0,-440],[200,-300]],INK,10,'#b5473c');rr(-40,-250,80,90,6,'#ffe27a',INK,8);rr(-40,-110,80,110,6,'#7b4526',INK,8)});
  heli(x,y,1.05);ui();title('Oma-Einsatz!',9.1,13,230,120,'#ff7d4a');cap('o2',t<ENV.o2.t+1.05?'Hier spricht Oma!':'Hammer fallen|lassen!','#f3b8ff')}
 else if(t<17.2){g.translate(540,960);g.scale(1.04,1.04);g.translate(-540+Math.sin(t*60)*4,-960+Math.cos(t*50)*4);room();
  g.save();g.beginPath();g.roundRect(97,477,366,406,12);g.clip();g.fillStyle='#8fcdf2';g.fillRect(90,470,380,420);omaAt(190,760,.72,.1,0);omaAt(365,790,.72,.1,1);g.restore();
  ln([[812,1192],[868,1192]],INK,22);ln([[812,1192],[868,1192]],'#c3ccd8',11);rr(800,1172,16,40,5,'#c3ccd8',INK,6);
  g.fillStyle='#fff7b877';g.beginPath();g.moveTo(300,-40);g.lineTo(560,-40);g.lineTo(760,1760);g.lineTo(60,1760);g.fill();el(410,1740,360,70,'#fff7b8aa',null);
  const f=pr(13,13.25);hammer(mix(600,690,f),mix(1200,1770,f*f),mix(0,1.6,f),.9);
  hero(400,1720,1.12,{arms:'up',wide:1,m:talk('b2'),sweat:1,mood:'sad',lx:t>14.9?.9:0});
  gurke(mix(700,900,ez(pr(14.6,15.1))),1740,1.05,{up:t<14.6,m:talk('g2'),lx:t>14.7?.9:0,ly:t>14.7?-.4:0,closed:t>16.2,happy:0});flash();ui();
  cap('b2','Es war nur|EIN NAGEL!');cap('g2','Ich kenne diesen|Mann nicht.','#b6f28a')}
 else{const on=t>18.7,k=on?(t>19.5&&t<21.6?7:17):0;g.translate(540,960);g.scale(1.05,1.05);g.translate(-540+Math.sin(t*150)*k,-960+Math.cos(t*130)*k);
  g.fillStyle='#8fa6dc';g.fillRect(-60,-60,W+120,H+120);g.fillStyle='#849bd3';for(let i=0;i<9;i+=2)g.fillRect(i*130,-60,130,1500);g.fillStyle='#7a5a78';g.fillRect(-60,1440,W+120,600);ln([[-60,1440],[W+60,1440]],INK,12);
  if(on){hole(back((t-18.7)/.18));g.save();g.beginPath();g.rect(0,300,W+60,1070);g.clip();at(815,1330,1.3,0,()=>{oma(0,130,1,{hat:1,m:talk('o3'),lx:-.7,happy:1,closed:t>21.7})});g.restore();drill(800,1235)
   for(let i=0;i<16;i++){const q=((t-18.7)*1.3+i/16)%1;at(mix(620,620+Math.cos(i*2.4)*620,q),1000+Math.sin(i*2.4)*300*q+900*q*q,1,q*9+i,()=>rr(-20,-15,34+i%3*10,28,5,i%2?'#849bd3':'#e8d9c4',INK,7))}}
  bed(on?{wide:1,m:.55+.4*Math.sin(t*40),r:-.12,y:1335,sweat:1,gu:{wide:1,up:1,m:.6}}:{closed:1,m:.1+.15*Math.max(0,Math.sin(t*5)),gu:{closed:1}});
  ui();if(!on)for(let i=0;i<3;i++){const p=(t*.45+i/3)%1;g.globalAlpha=1-p;txt('Z',380+p*110,1180-p*300,50+p*70,'#fff',INK,16);g.globalAlpha=1}
  title('Montag,|07:00 Uhr.',17.2,99,230,120);if(on&&(t<19.4||t>21.7))at(400,1010,1+Math.sin(t*60)*.05,-.08,()=>txt('BRRRRR!',0,0,170,'#ff7d4a',INK,40));cap('o3','Guten Morgen!|JETZT darf ich!','#f3b8ff');
  if(t>21.9)at(540,1560,back((t-21.9)/.3)*(1+Math.sin(t*6)*.02),0,()=>{rr(-430,-75,860,150,75,'#e3303f',INK,14);txt('Folg mir, sonst kommt Oma!',0,4,56,'#fff',null)})}
}
function cover(){T=7.6;ui();g.translate(540,960);g.scale(1.06,1.06);g.translate(-540,-960);facade(.95);g.fillStyle='#2b1d2e55';g.fillRect(-60,-60,W+120,H+120);ui();
 hero(520,2060,1.75,{arms:'up',wide:1,m:.9,sweat:1});hammer(222,1040,-.25,1.35);at(540,330,1,-.05,()=>{txt('NIE AM',0,-105,170,'#fff',INK,44);txt('SONNTAG!',0,95,176,'#ffd23f',INK,50)})}
