// 2D-Ebene: Cockpit, Anzeigen, Sprechtexte, Oma an der Zapfsaeule, Titelbild. Figuren aus ../oma-turbo/toon.js.
const ui=()=>g.setTransform(1,0,0,1,0,0);
const OMA='#f3b8ff',GRK='#b6f28a';
function chip(s,x,y,z=64,f='#fff',b='#141026e8'){g.font=`900 ${z}px Inter`;const w=g.measureText(s).width+z*1.1;rr(x-w/2,y-z*.8,w,z*1.6,z*.4,b,'#fff',6);txt(s,x,y+z*.06,z,f,null)}
const fmt=t=>t<9.7?'23:57 Uhr':t<15.7?'23:58 Uhr':t<F.FAHRT?'23:59 Uhr':t<F.NULL_UHR?'23:59:'+String(Math.min(59,55+Math.floor((t-F.FAHRT)/1.15))).padStart(2,'0'):'0:00 Uhr';
function tacho(v,t){const y=250,h=v>=298,p=h?1+.05*Math.sin(t*26):1;at(540,y,p,0,()=>{g.lineCap='butt';for(let i=0;i<40;i++){const a=i/39,on=a<=(v-100)/205;g.fillStyle=on?(a>.8?'#ff4a3a':a>.5?'#ffb52e':'#7dff8a'):'#ffffff38';const X=-390+i*20;g.beginPath();g.roundRect(X-7,104-a*34,14,20+a*34,4);g.fill()}txt(String(Math.round(v)),-80,0,190,h?'#ff5a3a':'#fff',INK,28);txt('km/h',215,38,84,'#ffd23f',INK,20)})}
function cockpit(t){const w=Math.sin(t*41)*3+Math.sin(t*67)*2,GR=t<5.02,k=GR?ez(pr(3,3.35)):ez(pr(5.02,5.4));g.fillStyle='#15132a';g.fillRect(0,0,W,H);
 const z=GR?mix(1.0,1.18,k):mix(1.0,1.2,k)+.05*pr(5.4,7.5),cx=GR?390:700,cy=1000;g.translate(540,960);g.scale(z,z);g.translate(-mix(540,cx,k)+Math.sin(t*2.2)*14,-cy+w);
 // Heckscheibe mit Autobahn
 g.save();g.beginPath();g.roundRect(170,560,740,330,60);g.clip();const G=g.createLinearGradient(0,560,0,890);G.addColorStop(0,'#1a1d55');G.addColorStop(.55,'#8a5aa6');G.addColorStop(.6,'#45425a');G.addColorStop(1,'#33313f');g.fillStyle=G;g.fillRect(100,500,900,420);g.fillStyle='#fff';for(let i=0;i<7;i++){const p=1-((t*3.2+i/7)%1),q=p*p;for(const s of[-1,1])g.fillRect(540+s*(12+190*q)-3-9*q,762+130*q,6+18*q,6+34*q)}
 for(let i=0;i<5;i++){const p=1-((t*.5+i/5)%1),q=p*p;for(const s of[-1,1])el(540-140*q-30+s*(5+22*q),760+70*q,4+13*q,4+13*q,'#fff3c4',null)}for(let i=0;i<3;i++){const p=(t*.7+i/3)%1;for(let j=0;j<14;j++){const a=j*PI/7,r=70*Math.sqrt(p);el(260+i*250+Math.cos(a)*r,640+Math.sin(a)*r*.8,5*(1-p)+1,5*(1-p)+1,['#ffd23f','#ff9df0','#6fe0ff'][i],null)}}g.restore();rr(170,560,740,330,60,null,INK,16);
 for(const x of[275,790]){rr(x-150,930,300,700,70,'#3a3550',INK,12);rr(x-95,800,190,160,46,'#4a4466',INK,12);for(let i=-1;i<2;i++)ln([[x+i*70,1010],[x+i*70,1500]],'#2a263c',8)}
 // Vorbeiziehende Lichter
 // Gurke
 gurke(290,1370+w,1.75,{m:talk('g1','g2'),wide:1,shake:GR,lx:GR?.2:.6,ly:-.1,mood:'o'});ln([[182,1215],[392,1345]],INK,44);ln([[182,1215],[392,1345]],'#8a8fa8',28);
 // Oma
 at(780,1430,1.45,0,()=>{g.beginPath();g.moveTo(-75,-300);g.quadraticCurveTo(-170,-180,-160,120);g.lineTo(160,120);g.quadraticCurveTo(170,-180,75,-300);g.closePath();P('#b05cc9');for(let i=0;i<8;i++)el(-90+(i%4)*60,-170+Math.floor(i/4)*90,10,10,'#ffd766',null)});
 const n=t>7.0;at(780,840+w*.6,1.45,Math.sin(t*2.6)*.035,()=>{omaHead(0,0,{m:talk('o1','o2'),lx:GR?-.5:0,ly:.1});if(!GR){ln([[-88,-52],[-22,-30]],INK,14);ln([[22,-30],[88,-52]],INK,14)}});
 const lr=Math.sin(t*2.2)*.16;at(780,1470,1,lr,()=>{for(const s of[-1,1])limb(s*190,-120,s*230,-20,s*165,20,'#b05cc9',60);g.beginPath();g.ellipse(0,60,200,165,0,0,7);P(null,INK,62);g.beginPath();g.ellipse(0,60,200,165,0,0,7);P(null,'#2f2c3d',38);rr(-70,10,140,100,34,'#2f2c3d',INK,10);for(let i=0;i<4;i++){g.beginPath();g.arc(-36+i*24,60,17,0,7);P(null,'#d9dee8',6)}for(const s of[-1,1])el(s*185,25,40,40,'#ffdcc2')});
 rr(-300,1600,1700,500,60,'#211e30',INK,14);
 ui();
 if(GR){at(540,330,back((t-3.05)/.25),0,()=>{const b=Math.floor(t*6)%2;rr(-330,-190,660,350,60,'#12101f','#fff',10);g.beginPath();g.arc(0,95,190,PI*1.12,PI*1.88);g.strokeStyle='#5a5672';g.lineWidth=26;g.lineCap='butt';g.stroke();g.beginPath();g.arc(0,95,190,PI*1.12,PI*1.27);g.strokeStyle='#ff3b30';g.stroke();const a=PI*(1.15+.012*Math.sin(t*30));ln([[0,95],[Math.cos(a)*165,95+Math.sin(a)*165]],'#ff5a3a',16);el(0,95,24,24,'#fff',null);txt('E',-245,60,70,'#ff5a3a',null);txt('F',245,60,70,'#fff',null);txt('⛽',0,-10,84,'#fff',null);if(b)txt('TANK LEER!',0,215,100,'#ff5a3a',INK,24)})}
 else if(t<7.05)at(540,330,back((t-5.5)/.25),-.02,()=>{rr(-440,-185,880,360,50,'#12101f','#fff',10);txt('AB 0 UHR:',0,-110,84,'#ffd23f',null);txt('1,79',-225,45,170,'#7dff8a',null);txt('→',5,40,120,'#fff',null);txt('2,99',235,45,170,'#ff4a4a',null)});
 cap('g1','Oma! Der Tank|ist LEER!',GRK);cap('o1','Um Mitternacht wird|der Sprit TEURER!',OMA)}
function schwall(t,a=.5){g.save();g.globalAlpha=a;for(let i=0;i<26;i++){const n=Math.floor(t*30)+i*7,q=Math.sin(n*12.9898)*43758.5453,r=q-Math.floor(q),an=i/26*2*PI+r*.2,R1=760+r*260;g.strokeStyle='#fff';g.lineWidth=3+r*6;g.beginPath();g.moveTo(540+Math.cos(an)*R1*.8,960+Math.sin(an)*R1);g.lineTo(540+Math.cos(an)*1500,960+Math.sin(an)*1500);g.stroke()}g.restore()}
function schein5(x,y,s,r){at(x,y,s,r,()=>{rr(-85,-46,170,92,8,'#cfd8cf',INK,8);rr(-72,-34,50,68,6,'#9fb0a6',null);txt('5 €',30,2,56,'#3c5a4c',null)})}
draw=function(t){T=t;ui();const a=F.welche(t);
 if(a=='cockpit')return cockpit(t);
 g.drawImage(F.welt(t),0,0);const v=F.tempo(t);
 if(a=='vorbei'){schwall(t,.35);title('31.12. – 23:57 Uhr',-1,3,150,82,'#fff');title('OMA HAT ES|EILIG!',.0,3,300,150);}
 else if(a!='tanke'&&a!='zapf'){if(a!='junge')schwall(t,Math.min(.7,(v-170)/200));tacho(v,t);chip(fmt(t),540,455,58,a=='front'?'#ff8a7a':'#fff');
  cap('o2','FESTHALTEN, Gurke!',OMA);cap('b1','War das MEINE Oma?!');if(a=='front'&&v>=299)title('300!!!',19.35,21.2,1420,250,'#ff5a3a');
  const f=[13.1,15.7,18.2].map(x=>t-x).find(x=>x>=0&&x<.10);if(f!=null){g.fillStyle=`rgba(255,255,255,${.55*(1-f/.1)})`;g.fillRect(0,0,W,H)}}
 else if(a=='tanke'){chip(fmt(t),540,700,84,'#ff8a7a');if(t>22.1&&t<23.4)title('QUIIIETSCH!',22.1,23.4,1560,120,'#fff')}
 else{const n=t>=F.NULL_UHR,s0=F.punkt(1.75,0,1.75),s1=F.punkt(1.75,1.62,1.75),sk=(s0[1]-s1[1])/625,hu=n&&t>29.4,ho=hu?-Math.abs(Math.sin((t-29.4)*7))*38:0,p=back((t-F.HALT-.35)/.3);
  const gr=F.punkt(-.75,1.44,.2);gurke(gr[0],gr[1]+(hu?-Math.abs(Math.cos((t-29.4)*7))*40:0)+8,sk*.72*p,{m:talk('g3'),wide:n&&t<29.4,lx:.6,ly:.3,mood:n&&t<29.4?'sad':0,up:hu,closed:hu,happy:1});
  if(p>0)oma(s0[0],s0[1]+ho,sk*p,{flip:1,m:talk('o3','o4'),lx:.5,closed:hu,happy:1,wave:hu});if(p>0&&!hu)schein5(s0[0]-200*sk*1.0,s0[1]-300*sk+Math.sin(t*4)*6,sk*1.15*p,-.12);
  if(!n)chip(fmt(t),540,700,84,'#ff8a7a');else{const e=t-F.NULL_UHR;if(e<.14){g.fillStyle=`rgba(255,255,255,${.8*(1-e/.14)})`;g.fillRect(0,0,W,H)}if(t<29.35)at(540,700,back(e/.2),0,()=>chip('0:00 Uhr',0,0,100,'#ffd23f'));if(hu)title('FROHES NEUES|JAHR 2027!',29.45,99,730,122)}
  g.translate(0,130);cap('o3','Geschafft! Einmal|für 5 EURO, bitte.',OMA);if(t<ENV.o4.t-.06)cap('g3','5 Euro?!|Dafür DREIHUNDERT?!',GRK);cap('o4','Frohes neues Jahr!',OMA);ui()}
}
function cover(){ui();T=1;g.drawImage(F.welt(18.75),-162,-95,1242,2208);g.save();g.beginPath();g.rect(0,0,W,859);g.clip();at(500,925,1.22,-.04,()=>{limb(-70,-20,-190,-90,-215,-230,'#b05cc9',50);el(-218,-250,32,32,'#ffdcc2');rr(-100,-60,200,160,60,'#b05cc9');omaHead(0,-160,{m:.75});ln([[-88,-212],[-22,-190]],INK,14);ln([[22,-190],[88,-212]],INK,14)});g.restore();const G=g.createLinearGradient(0,0,0,760);G.addColorStop(0,'#0b0a22ee');G.addColorStop(1,'#0b0a2200');g.fillStyle=G;g.fillRect(0,0,W,760);schwall(1,.6);txt('OMA: 300 km/h!',540,190,114,'#ffd23f',INK,32);txt('NOCH 3 MINUTEN',540,325,100,'#fff',INK,28);at(540,1600,1,-.03,()=>{rr(-470,-115,940,230,50,'#e3303f','#fff',12);txt('TANK LEER! ⛽',0,8,122,'#fff',null)})}
