// Nur Schrift, transparent ueber den 3D-Bildern. Gezeichnet mit ../oma-turbo/toon.js
function draw(t){T=t;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,1080,1920);
 title('1000 PS gegen|Spielzeugauto 🏁',-.3,2.85,250,112);
 cap('b1','Gegen das DING|soll ich fahren?!');cap('o1','Unterschätz ihn nicht,|Junge.','#f3b8ff');
 if(t>5.65&&t<6.35)title('3',5.65,6.35,980,330,'#ff5a4a');if(t>6.35&&t<7.15)title('2',6.35,7.15,980,330,'#ffd23f');if(t>7.15&&t<8.2)title('LOS!',7.15,8.2,980,290,'#7dff7a');
 title('Wer gewinnt?',10.4,12.8,250,130);title('NEIN! 😱',13.55,14.55,560,170,'#ff7d4a');
 cap('b2','Was hat der für|einen MOTOR?!');cap('o2','Nur neue|BATTERIEN. 🔋','#f3b8ff');
 if(t>17.0)at(540,300,back((t-17)/.25),-.03,()=>txt('Oma: 1 | Junge: 0'.replace('|','·'),0,0,100,'#ffd23f',INK,28))}
