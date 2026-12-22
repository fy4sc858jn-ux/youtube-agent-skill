// Обложки: node covers.js. Герои берутся из ../oma-turbo/toon.js и ../oma-silvester/ep2.js.
const{chromium}=require('playwright'),fs=require('fs'),path=require('path');
const page=`<!DOCTYPE html><meta charset=utf-8><canvas id=c></canvas><script src="../oma-turbo/toon.js"></script>`;
const scenes=`
function rays(x,y,a,b){g.fillStyle=a;g.fillRect(0,0,c.width,c.height);g.fillStyle=b;for(let i=0;i<16;i++){const q=i*Math.PI/8;g.beginPath();g.moveTo(x,y);g.lineTo(x+2600*Math.cos(q),y+2600*Math.sin(q));g.lineTo(x+2600*Math.cos(q+.2),y+2600*Math.sin(q+.2));g.fill()}}
function fire(x,y,s){const F=(k,col)=>{g.beginPath();g.moveTo(60*k,-150*k);g.quadraticCurveTo(-140*k,-190*k,-420*k,-120*k);g.lineTo(-290*k,-75*k);g.lineTo(-520*k,-30*k);g.lineTo(-290*k,5*k);g.lineTo(-400*k,60*k);g.quadraticCurveTo(-120*k,70*k,60*k,40*k);g.closePath();P(col,k==1?INK:null,14)};at(x,y,s,0,()=>{F(1,'#ff5a2e');F(.72,'#ffb52e');F(.42,'#fff3b0')})}
function speed(w,y0,y1){for(let i=0;i<14;i++)ln([[(i*397)%w-100,y0+(y1-y0)*i/14],[(i*397)%w+130,y0+(y1-y0)*i/14]],'#fffb',10)}
function one(v){T=1.02;const w=c.width;
 if(v){street(500);speed(w,560,1500);fire(330,1560,1.15);hero(800,1500,1.15,{run:2.2,rot:.12,wide:1,m:.9,sweat:1,lx:-1});oma(400,1690,1.75,{run:1.2,walker:1,lx:.9,angry:1,m:.7,rot:-.07,hat:1});snow(45);
  at(540,345,1,-.05,()=>{txt('OMA-',0,-90,215,'#ffd23f',INK,46);txt('TURBO!',0,105,215,'#ff7d4a',INK,46)})}
 else{g.save();g.translate(0,-1165);g.scale(1.19,1.19);street(500);g.restore();speed(w,60,560);fire(250,700,.8);hero(1000,985,.95,{run:2.2,rot:.12,wide:1,m:.9,sweat:1,lx:-1});oma(300,890,1.15,{run:1.2,walker:1,lx:.9,m:.7,rot:-.07,hat:1});snow(40);
  at(850,130,1,-.04,()=>txt('OMA-TURBO!',0,0,122,'#ffd23f',INK,36))}}
function bub(x,y,r){el(x,y,r,r,'#bfe6ffaa',INK,9);el(x-r*.35,y-r*.35,r*.2,r*.14,'#fff',null)}
function suck(x0,y0,x1,y1){for(let i=0;i<8;i++){const y=y0+(i-3.5)*46;ln([[x0,y],[x0+(x1-x0)*.55,y+(y1-y)*.5]],'#fffd',11)}}
function two(v){T=1.02;
 if(v){rays(600,1080,'#2a2f6e','#3b4390');at(610,1165,3.3,-.08,()=>omaHead(0,0,{closed:1,m:1.25,hat:1}));suck(60,1465,560,1415);at(330,1545,1.5,1.0,()=>gurke(0,110,1,{hat:1,wide:1,up:1,m:1}));
  at(540,290,1,-.05,()=>txt('CHRRRR!',0,0,215,'#ff7d4a',INK,48));at(810,1720,1,.05,()=>{rr(-200,-85,400,170,40,'#e3303f',INK,14);txt('23:59',0,5,112,'#fff',null)})}
 else{rays(900,400,'#2a2f6e','#3b4390');at(930,440,1.95,-.08,()=>omaHead(0,0,{closed:1,m:1.25,hat:1}));suck(330,590,890,590);at(640,585,1.1,1.15,()=>gurke(0,120,1,{hat:1,wide:1,up:1,m:1}));
  at(385,150,1,-.05,()=>txt('CHRRRR!',0,0,150,'#ff7d4a',INK,38));at(215,345,1,.04,()=>{rr(-155,-68,310,136,34,'#e3303f',INK,12);txt('23:59',0,4,88,'#fff',null)})}}
`;
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error(e.message);process.exit(1)});
for(const[n,f,extra]of[['oma-turbo','one',''],['oma-silvester','two','<script src="../oma-silvester/ep2.js"></script>']]){
 const tmp=path.join(__dirname,'tmp.html');fs.writeFileSync(tmp,page+extra+'<script>'+scenes+'</script>');await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.load('900 80px Inter'));
 for(const[k,w,h]of[['vertikal',1080,1920],['quer',1280,720]]){const d=await p.evaluate(([f,w,h])=>{c.width=w;c.height=h;window[f](h>w);return c.toDataURL('image/jpeg',.93)},[f,w,h]);fs.writeFileSync(path.join(__dirname,n+'-'+k+'.jpg'),Buffer.from(d.split(',')[1],'base64'))}
 fs.unlinkSync(tmp)}
await b.close()})();
