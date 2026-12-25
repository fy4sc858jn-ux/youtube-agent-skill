// Nur Schrift, transparent ueber den Clips. Gezeichnet mit ../oma-turbo/toon.js
function draw(t){T=t;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,1080,1920);
 title('1000 PS vs.|Oma im SCHNEE ❄️',-.3,3.4,250,98);
 cap('b1','1000 PS! Und ich komm|den Berg NICHT hoch!');cap('o1','Na, Junge?|RUTSCHIG heute?','#f3b8ff');
 cap('b2','Oma! WIE|machst du das?!');cap('o2','Schneeketten.|Am ROLLATOR. 😎','#f3b8ff');
 if(t>15)at(540,250,back((t-15)/.25),-.03,()=>txt('Oma: 3 · Junge: 0',0,0,100,'#ffd23f',INK,28))}
