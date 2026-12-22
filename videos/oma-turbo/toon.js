const c=document.getElementById('c'),g=c.getContext('2d'),W=1080,H=1920,PI=Math.PI;
const INK='#2b1d2e';let T=0;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),pr=(a,b)=>cl((T-a)/(b-a)),ez=x=>x*x*(3-2*x),mix=(a,b,p)=>a+(b-a)*p;
const back=x=>{x=cl(x);const k=1.9;return 1+(k+1)*(x-1)**3+k*(x-1)**2};
const talk=(...ks)=>{for(const k of ks){const v=ENV[k];if(T>=v.t&&T<v.t+v.d)return v.e[Math.floor((T-v.t)*30)]||0}return 0};
function P(f,s=INK,w=9){if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=w;g.lineJoin=g.lineCap='round';g.stroke()}}
function el(x,y,a,b,f,s,w){g.beginPath();g.ellipse(x,y,Math.max(0,a),Math.max(0,b),0,0,2*PI);P(f,s,w)}
function rr(x,y,w,h,r,f,s,l){g.beginPath();g.roundRect(x,y,w,h,r);P(f,s,l)}
function ln(pts,s=INK,w=9,f=null){g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));if(f)g.closePath();P(f,s,w)}
function limb(x1,y1,x2,y2,x3,y3,col,w=44){for(const[s,l]of[[INK,w+16],[col,w]]){g.beginPath();g.moveTo(x1,y1);g.quadraticCurveTo(x2,y2,x3,y3);P(null,s,l)}}
function at(x,y,s,r,f){g.save();g.translate(x,y);g.rotate(r||0);Array.isArray(s)?g.scale(...s):g.scale(s,s);f();g.restore()}
function txt(s,x,y,z,f='#fff',st=INK,w=18,al='center'){g.font=`900 ${z}px Inter`;g.textAlign=al;g.textBaseline='middle';g.lineJoin='round';if(st){g.strokeStyle=st;g.lineWidth=w;g.strokeText(s,x,y)}g.fillStyle=f;g.fillText(s,x,y)}
function eyes(x,y,gap,r,o){const bl=(T%3.1)<.12&&!o.wide;for(const d of[-1,1]){const ex=x+d*gap;if(bl||o.closed){g.beginPath();g.arc(ex,y,r*.8,o.happy?PI:0,o.happy?2*PI:PI);P(null)}else{const R=r*(o.wide?1.3:1);el(ex,y,R,R*1.1,'#fff');el(ex+(o.lx||0)*r*.4,y+(o.ly||0)*r*.4,r*(o.wide?.25:.45),r*(o.wide?.25:.45),INK,null)}}}
function mouth(x,y,w,m,mood){if(m>.12){el(x,y,w*(.6+m*.2),10+w*.75*m,'#7a1f2b');g.save();g.beginPath();g.ellipse(x,y,w*(.6+m*.2)-4,6+w*.75*m,0,0,7);g.clip();el(x,y+w*.6*m,w*.45,w*.35*m,'#ff7d86',null);g.restore()}
 else{g.beginPath();if(mood=='sad')g.arc(x,y+w*.5,w*.6,1.2*PI,1.8*PI);else if(mood=='o'){g.ellipse(x,y,w*.3,w*.4,0,0,7);P('#7a1f2b');return}else g.arc(x,y-w*.4,w*.65,.18*PI,.82*PI);P(null)}}
function heroHead(x,y,o){at(x,y,1,o.tilt||0,()=>{
 el(-118,8,26,34,'#ffc9a3');el(118,8,26,34,'#ffc9a3');
 el(0,0,122,130,'#ffd6b3');
 g.beginPath();g.moveTo(-126,-10);g.bezierCurveTo(-150,-150,-60,-185,-20,-160);g.bezierCurveTo(10,-215,70,-190,60,-160);g.bezierCurveTo(140,-160,140,-60,124,-10);g.bezierCurveTo(100,-70,60,-90,10,-78);g.bezierCurveTo(-40,-70,-100,-70,-126,-10);P('#7b4526');
 const b=o.wide?-22:0;ln([[-78,-52+b],[-26,-58+b+(o.angry||0)]],INK,12);ln([[26,-58+b+(o.angry||0)],[78,-52+b]],INK,12);
 eyes(0,-6,48,32,o);el(o.lx?o.lx*10:0,34,20,16,'#ffab86',INK,7);
 el(-82,42,20,12,'#ff9d9066',null);el(82,42,20,12,'#ff9d9066',null);
 mouth(0,76,46,o.m||0,o.mood);
 if(o.sweat)for(let i=0;i<3;i++){const p=(T*1.6+i/3)%1;el(-130-p*70,-60-60*p+90*p*p,10,15,'#7fd3ff',INK,5)}
 if(o.hat)hat(0,-120,1);
})}
function hat(x,y,s){at(x,y,s,0,()=>{g.beginPath();g.moveTo(-108,0);g.quadraticCurveTo(-60,-150,90,-130);g.quadraticCurveTo(70,-60,108,0);g.closePath();P('#e3303f');rr(-125,-22,250,50,25,'#fff');el(98,-126,28,28,'#fff')})}
function sweater(){g.beginPath();g.moveTo(-85,-440);g.quadraticCurveTo(-125,-300,-105,-190);g.lineTo(105,-190);g.quadraticCurveTo(125,-300,85,-440);g.closePath();P('#2f9e6e');g.save();g.clip();g.fillStyle='#fff';for(let i=-3;i<4;i++){g.beginPath();g.moveTo(i*36-18,-300);g.lineTo(i*36,-335);g.lineTo(i*36+18,-300);g.fill()}g.fillStyle='#e3303f';g.fillRect(-140,-285,280,18);g.restore()}
function hero(x,y,s,o={}){at(x,y,[s*(o.flip?-1:1),s],o.rot||0,()=>{
 const r=o.run!=null,ph=(o.run||0),sw=r?Math.sin(ph):0,bob=r?-Math.abs(Math.cos(ph))*34:Math.sin(T*3)*3;g.translate(0,bob);
 const J='#3e5fa8',leg=(d,q)=>{const fx=r?q*130:d*45,fy=r?-Math.max(0,Math.cos(ph)*d)*90:-20-bob;limb(d*40,-200,fx*.5+(r?50:0),-110+fy*.4,fx,fy-18,J,54);el(fx+18,fy-8,48,24,'#fff')};leg(-1,-sw);
 if(r)limb(-80,-400,-130,-330,-80-sw*-110,-290,'#26855c');
 leg(1,sw);sweater();
 if(r)limb(75,-400,130,-320,75-sw*130,-300,'#2f9e6e');
 else if(o.arms=='bang'){limb(-85,-400,-150,-330,-60,-290,'#2f9e6e');const k=o.bang||0;at(0,-300,1,0,()=>{rr(-95,-60,190,130,24,'#9aa7b8');rr(-108,-76,216,30,14,'#c3ccd8')});el(-100,-290,28,28,'#ffd6b3');limb(85,-400,190,-400+k*60,175,-500+k*130,'#2f9e6e');ln([[175,-505+k*130],[70+k*10,-590+k*215]],INK,30);ln([[175,-505+k*130],[70+k*10,-590+k*215]],'#d9a066',15);el(175,-505+k*130,28,28,'#ffd6b3')}
 else if(o.arms=='up'){limb(-85,-400,-190,-420,-170,-560,'#2f9e6e');limb(85,-400,190,-420,170,-560,'#2f9e6e');el(-170,-575,30,30,'#ffd6b3');el(170,-575,30,30,'#ffd6b3')}
 else{limb(-85,-400,-150,-320,-115,-225,'#2f9e6e');el(-113,-212,28,28,'#ffd6b3');if(o.arms=='point'){limb(85,-400,150,-380,215,-420,'#2f9e6e');el(228,-424,28,28,'#ffd6b3')}else{limb(85,-400,150,-320,115,-225,'#2f9e6e');el(113,-212,28,28,'#ffd6b3')}}
 heroHead(0,-540,o)})}
function omaHead(x,y,o){at(x,y,1,o.tilt||0,()=>{el(0,-128,62,52,'#dcdce8');el(0,0,118,122,'#ffdcc2');
 g.beginPath();g.moveTo(-124,10);g.bezierCurveTo(-150,-130,-60,-150,0,-140);g.bezierCurveTo(60,-150,150,-130,124,10);g.bezierCurveTo(105,-60,50,-85,0,-85);g.bezierCurveTo(-50,-85,-105,-60,-124,10);P('#ececf5');
 eyes(0,0,48,26,o);g.beginPath();g.arc(-48,0,42,0,7);P('#bfe6ff55','#c2387a',9);g.beginPath();g.arc(48,0,42,0,7);P('#bfe6ff55','#c2387a',9);ln([[-8,0],[8,0]],'#c2387a',9);
 el(0,38,18,14,'#ffb193',INK,7);el(-78,52,22,13,'#ff8f9a88',null);el(78,52,22,13,'#ff8f9a88',null);mouth(0,74,44,o.m||0);if(o.hat)hat(0,-110,1)})}
function oma(x,y,s,o={}){at(x,y,[s*(o.flip?-1:1),s],o.rot||0,()=>{
 const r=o.run!=null,ph=o.run||0;for(const d of[-1,1]){const fx=r?Math.sin(ph+(d>0?PI:0))*90:d*40;limb(d*35,-130,fx*.6,-70,fx,-22,'#e8b48f',36);el(fx+14,-14,44,22,'#8a4bb0')}
 g.beginPath();g.moveTo(-75,-370);g.quadraticCurveTo(-140,-220,-130,-95);g.lineTo(130,-95);g.quadraticCurveTo(140,-220,75,-370);g.closePath();P('#b05cc9');g.save();g.clip();for(let i=0;i<18;i++)el(-120+(i%6)*48,-330+Math.floor(i/6)*85,10,10,'#ffd766',null);g.restore();
 if(o.bowl){limb(-75,-330,-120,-220,-40,-215,'#b05cc9');bowl(35,-215,.9);limb(75,-330,170,-230,112,-205,'#b05cc9')}
 else if(o.wave){limb(-75,-330,-140,-260,-110,-180,'#b05cc9');const a=Math.sin(T*12)*30;limb(75,-330,170,-340,165+a,-480,'#b05cc9');el(168+a,-495,28,28,'#ffdcc2')}
 else limb(60,-330,120,-250,190,-275,'#b05cc9');
 omaHead(0,-465,o);
 if(o.walker){ln([[190,-285],[170,-40]],'#d9dee8',16);ln([[190,-285],[300,-285],[330,-40]],'#d9dee8',16);ln([[180,-150],[315,-150]],'#d9dee8',14);rr(185,-215,125,80,14,'#e3303f');for(const X of[172,330]){at(X,-30,1,T*30,()=>{el(0,0,34,34,'#444');ln([[-20,0],[20,0]],'#ddd',7);ln([[0,-20],[0,20]],'#ddd',7)})}}
})}
function bowl(x,y,s){at(x,y,s,0,()=>{for(const[a,b,r]of[[-55,-8,32],[0,-26,38],[55,-8,32],[-26,-30,26],[30,-32,26]])el(a,b,r,r*.8,'#ffe08a');el(-15,-40,7,7,'#4caf50',null);el(25,-28,7,7,'#4caf50',null);el(-50,-15,7,7,'#4caf50',null);g.beginPath();g.moveTo(-105,0);g.quadraticCurveTo(-85,95,0,95);g.quadraticCurveTo(85,95,105,0);g.closePath();P('#4aa3df');ln([[-80,35],[80,35]],'#fff',10)})}
function gurke(x,y,s,o={}){at(x,y,s,o.rot||0,()=>{const w=Math.sin(T*(o.shake?50:5))*(o.shake?5:3);g.translate(w,0);
 limb(-60,-90,-110,-80,-120,o.up?-170:-40,'#5aa845',18);limb(60,-90,110,-80,120,o.wave?-160+Math.sin(T*16)*20:o.up?-170:-40,'#5aa845',18);
 g.beginPath();g.roundRect(-68,-260,136,260,68);P('#6cc04f');for(const[a,b]of[[-40,-60],[38,-40],[-15,-30],[44,-110],[-48,-120],[10,-235]])el(a,b,7,7,'#4a9437',null);
 eyes(0,-165,30,24,o);mouth(0,-105,34,o.m||0,o.mood);if(o.tear)for(let i=0;i<2;i++){const p=(T*1.3+i/2)%1;el((i?1:-1)*44,-140+p*110,8,13,'#7fd3ff',INK,5)}
 if(o.hat)hat(0,-245,.62)})}
function snow(n=70,sp=0){for(let i=0;i<n;i++){const R=k=>{const v=Math.sin(i*12.9898+k*78.233)*43758.5453;return v-Math.floor(v)},z=.4+R(1);let X=((R(2)*1140+Math.sin(T+i)*30-T*sp*z)%1140+1140)%1140-30,Y=(R(3)*1960+T*190*z)%1960-20;el(X,Y,7*z+2,7*z+2,'#fff',null)}}
function tree(x,y,s){at(x,y,s,0,()=>{rr(-28,-60,56,70,6,'#7b4526');for(const[a,b,w]of[[-40,-250,190],[-190,-390,150],[-330,-510,110]])ln([[-w,a],[0,b],[w,a]],INK,9,'#23855a');const cs=['#ffd23f','#e3303f','#4aa3df','#ff8ad0'];[[-120,-70],[-40,-95],[50,-70],[120,-65],[-80,-215],[10,-230],[80,-210],[-45,-345],[45,-350]].forEach(([a,b],i)=>el(a,b,17,17,(Math.floor(T*3)+i)%2?cs[i%4]:'#fff3b0',INK,6));at(0,-520,1,Math.sin(T*2)*.1,()=>{g.beginPath();for(let i=0;i<10;i++){const r=i%2?20:46,a=-PI/2+i*PI/5;g[i?'lineTo':'moveTo'](r*Math.cos(a),r*Math.sin(a))}g.closePath();P('#ffd23f')})})}
function room(){g.fillStyle='#ffcf8a';g.fillRect(0,0,W,H);g.fillStyle='#ffc170';for(let i=0;i<9;i+=2)g.fillRect(i*130,0,130,1400);g.fillStyle='#b9704a';g.fillRect(0,1400,W,520);ln([[0,1400],[W,1400]],INK,12);
 rr(90,470,380,420,18,'#23335f',INK,14);g.save();g.beginPath();g.roundRect(97,477,366,406,12);g.clip();castle(280,890,.42);for(let i=0;i<22;i++)el(97+(i*83)%366,477+((i*131+T*90)%406),6,6,'#fff',null);g.restore();ln([[280,470],[280,890]],INK,12);ln([[90,680],[470,680]],INK,12);rr(70,880,420,34,10,'#fff')
 for(let i=0;i<14;i++){const x=i*83,y=330+Math.sin(i*1.1)*28;el(x,y+20,14,20,(Math.floor(T*4)+i)%3?['#e3303f','#4aa3df','#ffd23f'][i%3]:'#fff',INK,5)}}
function castle(x,y,s){at(x,y,s,0,()=>{g.fillStyle='#6d5f86';g.beginPath();g.moveTo(-560,0);g.quadraticCurveTo(-250,-190,0,-180);g.quadraticCurveTo(300,-190,560,0);g.fill();const t=(X,w,h,rf)=>{g.fillStyle='#a08fb5';g.fillRect(X,-160-h,w,h+20);if(rf){g.fillStyle='#c2553f';g.beginPath();g.moveTo(X-16,-160-h);g.lineTo(X+w/2,-160-h-120);g.lineTo(X+w+16,-160-h);g.fill()}else{g.fillStyle='#a08fb5';for(let i=0;i<4;i++)g.fillRect(X+i*w/3.5,-185-h,w/7,28)}g.fillStyle='#ffe27a';g.fillRect(X+w/2-10,-120-h,20,36)};t(-300,600,90);t(-320,110,190,1);t(-60,150,250);t(210,110,210,1)})}
function house(x,col,h){rr(x,1330-h,330,h,0,col,INK,10);ln([[x-30,1330-h],[x+165,1130-h],[x+360,1330-h]],INK,10,'#b5473c');ln([[x+15,1290-h],[x+165,1142-h],[x+315,1290-h]],'#fff',22);for(const a of[45,195])for(let b=60;b<h-150;b+=150)rr(x+a,1330-h+b,90,95,6,'#ffe27a',INK,8);rr(x+125,1210,80,120,6,'#7b4526',INK,8)}
function street(off){const G=g.createLinearGradient(0,0,0,1300);G.addColorStop(0,'#3b4f94');G.addColorStop(1,'#f3a9a0');g.fillStyle=G;g.fillRect(0,0,W,H);castle(640-off*.04,1040,1);
 const cs=['#f7d774','#8fd0c5','#f2a07b','#b9c7ef'];for(let i=0;i<40;i++){const x=i*400-off*.5;if(x>-450&&x<1200)house(x,cs[i%4],420+(i*97%3)*90)}
 g.fillStyle='#fff';g.fillRect(0,1330,W,600);g.fillStyle='#8d93ab';g.fillRect(0,1440,W,300);ln([[0,1330],[W,1330]],INK,10);ln([[0,1440],[W,1440]],INK,10);ln([[0,1740],[W,1740]],INK,10);g.fillStyle='#fff';for(let i=0;i<120;i++){const x=i*260-off;if(x>-200&&x<1200)g.fillRect(x,1580,130,20)}}
function cap(k,s,col='#fff'){const v=ENV[k];if(T<v.t-.05||T>v.t+v.d+.45)return;const p=back((T-v.t+.05)/.2);const L=s.split('|');at(540,1510-(L.length-1)*45,p,0,()=>L.forEach((q,i)=>txt(q,0,i*96,82,col,INK,24)))}
function title(s,a,b,y=230,z=92,col='#ffd23f'){if(T<a||T>b)return;at(540,y,back((T-a)/.25),-.03,()=>s.split('|').forEach((q,i)=>txt(q,0,i*z*1.12,z,col,INK,26)))}
function lines(col){g.save();g.translate(540,850);for(let i=0;i<28;i++){const a=i*PI/14+Math.floor(T*12)*.05;g.fillStyle=col;g.beginPath();g.moveTo(Math.cos(a)*460,Math.sin(a)*460);g.lineTo(Math.cos(a-.05)*1500,Math.sin(a-.05)*1500);g.lineTo(Math.cos(a+.05)*1500,Math.sin(a+.05)*1500);g.fill()}g.restore()}
function table(){rr(60,1290,960,60,20,'#c98652');g.fillStyle='#e3303f';g.fillRect(180,1286,720,30);rr(120,1350,60,400,8,'#a8683b');rr(900,1350,60,400,8,'#a8683b');for(const x of[125]){rr(x-22,1150,44,140,8,'#fff');at(x,1132,1,0,()=>{el(0,-8,16,28+Math.sin(T*20)*4,'#ffb52e',INK,6)})}}
function draw(t){T=t;g.setTransform(1,0,0,1,0,0);
 if(t<3.6){const z=1+t*.02;g.translate(540,1000);g.scale(z,z);g.translate(-540,-1000);room();tree(850,1450,1.25);
  hero(430,1610,1.1,{m:talk('a1'),closed:t>.9&&t<2.7,happy:1,arms:t<.5?'up':0,tilt:Math.sin(t*2)*.06});
  rr(110,1370,650,230,60,'#4f74c9');rr(60,1290,120,330,50,'#5d84dd');rr(690,1290,120,330,50,'#5d84dd');
  g.setTransform(1,0,0,1,0,0);title('24. Dezember|13:55 Uhr',0-.3,3.6);cap('a1','Ahh! Heiligabend.|Endlich Ruhe.')}
 else if(t<8.9){g.fillStyle='#9fdcd0';g.fillRect(0,0,W,H);g.strokeStyle='#8bcabd';g.lineWidth=6;for(let i=0;i<9;i++){g.beginPath();g.moveTo(i*140,0);g.lineTo(i*140,1500);g.moveTo(0,i*180);g.lineTo(W,i*180);g.stroke()}g.fillStyle='#d9a878';g.fillRect(0,1500,W,420);ln([[0,1500],[W,1500]],INK,12);
  const z=1+.55*ez(pr(7.0,7.5));g.translate(720,1000);g.scale(z,z);g.translate(-720,-1000);
  const o=ez(pr(4.2,4.7));rr(500,560,440,1040,40,'#eef3f8',INK,14);if(o>.02){rr(535,600,370,960,20,'#fff7cf');for(const y of[840,1090,1330])ln([[540,y],[900,y]],'#8fb3c9',12);
   g.globalAlpha=.5;ln([[540,610],[600,700]],'#fff',5);g.globalAlpha=1;for(let i=0;i<1;i++){g.strokeStyle='#777';g.lineWidth=4;for(let k=1;k<5;k++){g.beginPath();g.arc(540,605,k*28,0,PI/2);g.stroke()}for(let k=0;k<4;k++)ln([[540,605],[540+125*Math.cos(k*PI/6),605+125*Math.sin(k*PI/6)]],'#777',4)}
   gurke(720,1085,.82,{m:talk('g1'),wave:t>7.3,lx:-.7,closed:t<7.2})}
  const dw=440*(1-o);if(dw>4)rr(500+0,560,dw,1040,Math.min(40,dw/2),'#dfe8f1',INK,14);if(o>.05)g.beginPath(),g.moveTo(940,560),g.lineTo(940+130*o,610),g.lineTo(940+130*o,1650),g.lineTo(940,1600),g.closePath(),P('#dfe8f1',INK,14);
  hero(260,1700,1.12,{m:talk('a2'),wide:t>4.6,lx:.9,ly:0,arms:t>4.7&&t<7?'point':0,mood:t>6.6?'o':0,tilt:t>4.7?.1:0});
  g.setTransform(1,0,0,1,0,0);title('Kühlschrank: LEER',5.0,7.2,250,84);cap('a2','Moment mal.|Wo ist das Essen?');cap('g1','Hallo!','#b6f28a')}
 else if(t<12){g.fillStyle=Math.floor(t*6)%2?'#ffd23f':'#ffb52e';g.fillRect(0,0,W,H);lines('#fff6');const sh=t>9.2&&t<11.5?8:2;g.translate(Math.sin(t*71)*sh,Math.cos(t*83)*sh);
  at(540,440,back((t-8.9)/.3),Math.sin(t*30)*.05,()=>{el(-120,-175,60,50,'#e3303f');el(120,-175,60,50,'#e3303f');el(0,0,200,200,'#fff',INK,18);for(let i=0;i<12;i++){const a=i*PI/6;ln([[165*Math.cos(a),165*Math.sin(a)],[180*Math.cos(a),180*Math.sin(a)]],INK,10)}const a5=-PI/2+(55/60)*2*PI,ah=-PI/2+(13.92/12)*2*PI;ln([[0,0],[140*Math.cos(a5),140*Math.sin(a5)]],'#e3303f',16);ln([[0,0],[90*Math.cos(ah),90*Math.sin(ah)]],INK,22);el(0,0,16,16,INK)});
  heroHeadBig(540,1080,2.2+.25*ez(pr(9,11.5)));
  cap('a3','WAS?! Der Supermarkt|schließt in 5 Minuten!');}
 else if(t<18.6){const off=(t-12)*1150;const s=t>14.9&&t<16.2?10:3;g.translate(Math.sin(t*60)*s,Math.cos(t*77)*s);street(off);
  for(let i=0;i<9;i++){const x=((i*311-t*2600)%1500+1500)%1500-200;ln([[x,700+i*110],[x+170,700+i*110]],'#fff9',8)}
  hero(mix(-150,430,ez(pr(12,12.7))),1640,1.0,{run:t*18.5,rot:.1,m:talk('a4','a5'),sweat:1,wide:t>15,lx:t>14.2&&t<15.3?-1:.8,mood:t>15.5?'o':0,angry:t<14?14:0});
  if(t>14.2){const x=t<14.9?mix(-420,-60,ez(pr(14.2,14.8))):mix(-60,1500,pr(15.0,16.5)**1.5);
   for(let i=0;i<7;i++){const p=(t*4+i/7)%1;el(x-150-p*230,1650-(i%3)*26,46*(1-p)+8,30*(1-p)+6,['#ff5a2e','#ffb52e','#ffe27a'][i%3],INK,5)}
   oma(x,1720,1.05,{run:t*32,walker:1,m:talk('o1'),lx:.8,rot:-.04})}
  snow(60,900);g.setTransform(1,0,0,1,0,0);title('Noch 2 Minuten!',12.3,14.2);if(t>15&&t<16.6)title('OMA-TURBO!',15,16.6,260,120,'#ff7d4a');cap('a4','Ich schaffe das!');cap('o1','Aus dem Weg, Junge!','#f3b8ff');cap('a5','War das … eine Oma?!')}
 else if(t<24.8){const hit=t-20.2,s=hit>0&&hit<.5?30*(1-hit*2):0;g.translate(Math.sin(t*90)*s,Math.cos(t*70)*s);
  g.fillStyle='#7f8fc4';g.fillRect(0,0,W,H);rr(-30,420,1140,1230,0,'#f0e3d2',INK,12);rr(90,470,900,170,30,'#e3303f',INK,14);txt('SUPERMARKT',540,558,112,'#fff',INK,16);g.fillStyle='#fff';g.fillRect(0,1650,W,270);ln([[0,1650],[W,1650]],INK,12);
  rr(190,720,700,930,0,'#fff3c4',INK,14);for(const y of[900,1060])for(let i=0;i<7;i++)rr(225+i*92,y-75,64,75,8,['#e3303f','#4aa3df','#6cc04f','#ffb52e'][(i+y/20)%4|0],INK,6);for(const y of[900,1060])ln([[200,y],[880,y]],'#a8683b',14);
  if(t>20.9)oma(mix(820,690,ez(pr(20.9,21.5))),1640,.98,{wave:1,m:talk('o2'),lx:-.6,happy:1,closed:t>23.2});
  const d=ez(pr(19.5,20.05));for(const q of[0,1]){const x=q?mix(890,540,d):mix(-160,190,d);g.save();g.beginPath();g.rect(190,720,700,930);g.clip();rr(x,727,350,923,0,'#bfe6ff66',INK,12);ln([[x+60,900],[x+170,780]],'#fffb',12);g.restore()}
  if(t>20.05)at(540,790,1,Math.sin(t*4)*.04,()=>{rr(-205,-55,410,110,16,'#fff',INK,10);txt('GESCHLOSSEN',0,4,54,'#e3303f',null)});
  if(hit<0){const p=pr(18.8,20.2);if(t>18.8)hero(mix(-200,430,p),1760,1.05-.05*p,{run:t*20,rot:.12,sweat:1,lx:1,m:.6})}
  else{const y=mix(1640,1790,ez(pr(20.6,21.6)));at(400,y,[1.18,.92],0,()=>hero(0,0,1,{arms:'up',wide:t<21.5,mood:'sad',m:hit<.25?.8:0,lx:t>21.5?.9:0,ly:t>21.5?-.5:0}))
   if(hit<.55)at(400,1080,back(hit/.12),-.12,()=>{g.beginPath();for(let i=0;i<24;i++){const r=i%2?200:310,a=i*PI/12;g[i?'lineTo':'moveTo'](r*Math.cos(a)*1.3,r*Math.sin(a))}g.closePath();P('#ffd23f',INK,14);txt('KLATSCH!',0,0,130,'#e3303f','#fff',20)})}
  snow(60);g.setTransform(1,0,0,1,0,0);title('14:00 Uhr',19.5,24.8);const v=ENV.o2;if(t>v.t-.05)cap('o2','Zu langsam!|Frohe Weihnachten!','#f3b8ff')}
 else{const f=t>=34.4;if(!f&&t<30.6){const z=1+.12*ez(pr(27.3,28));g.translate(640,1150);g.scale(z,z);g.translate(-640,-1150)}
  room();if(!f&&t<30){g.fillStyle='#1b245555';g.fillRect(-200,-200,1500,2300)}
  if(f){tree(850,1330,1.15);oma(790,1545+Math.abs(Math.sin(t*6))*-22,1.12,{closed:1,happy:1,hat:1,m:0});hero(290,1590+Math.abs(Math.cos(t*6))*-22,1.05,{closed:1,happy:1,hat:1,arms:'up'})}
  else{const a=t>30.2;hero(330,1690,1.1,{m:talk('a6'),lx:a?1:.9,ly:a?-.2:.6,mood:a?(t>32?0:'o'):'sad',wide:a&&t<31.5,tilt:a?0:.08});
   }
  table();el(f?540:620,1282,120,24,'#fff');if(f){bowl(330,1226,.68);bowl(770,1226,.68)}
  if(f)gurke(540,1275-Math.abs(Math.sin(t*8))*50,.95,{hat:1,up:1,m:talk('g3'),closed:t>36.4,happy:1});
  else{gurke(620,1275,.95,{m:talk('g2'),wide:t>26.2&&t<30.6,shake:t>26.3&&t<30,tear:t>27.4&&t<30.4,lx:t>30.6?.6:-.6,ly:t>30.6?-.3:-.6,mood:t<30.6?'sad':0})
   if(t>25.2&&t<30.3){const a=Math.sin(t*3)*.05;at(500,1120,1,-.5+a,()=>{limb(0,150,0,60,0,20,'#d9dee8',12);for(const d of[-24,0,24])ln([[d,20],[d,-50]],INK,17),ln([[d,20],[d,-50]],'#d9dee8',9);ln([[-24,20],[24,20]],'#d9dee8',12)})}}
  if(!f)if(t>30.3){const p=ez(pr(30.5,31));oma(mix(1300,850,p),1690,1.12,{bowl:1,m:talk('o3'),lx:-.8,flip:0,run:p<1?t*16:null})}
  g.setTransform(1,0,0,1,0,0);if(f)snow(60);title('DING DONG!',30,31,250,120);cap('a6','Na gut …|Dann eben du.');cap('g2','Bitte nicht! Ich bin|doch dein Freund!','#b6f28a');cap('o3','Komm, Junge! Ich habe|Kartoffelsalat für alle!','#f3b8ff');cap('g3','Puh! Glück gehabt.','#b6f28a');
  title('Frohe|Weihnachten!',36.7,99,240,136);if(t>37.5)at(540,1530,back((t-37.5)/.3)*(1+Math.sin(t*6)*.02),0,()=>{rr(-400,-75,800,150,75,'#e3303f',INK,14);txt('Folg mir für mehr!',0,4,76,'#fff',null)})}
}
function heroHeadBig(x,y,s){at(x,y,s,0,()=>heroHead(0,0,{wide:1,m:Math.max(talk('a3'),.35),sweat:1}))}
