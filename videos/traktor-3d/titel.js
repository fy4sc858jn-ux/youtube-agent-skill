// Nur Schrift, transparent ueber den 3D-Bildern. Gezeichnet mit ../oma-turbo/toon.js
function draw(t){T=t;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,1080,1920);
 title('1000 PS vs.|Oma 🚜',-.3,3.05,250,125);
 cap('b1','1000 PS! Und ich|STECKE FEST!');cap('o1','Brauchst du Hilfe,|Junge?','#f3b8ff');cap('b2','Mit dem alten DING?|NIEMALS!');
 title('5 Sekunden später... 😅',10.95,12.05,250,82);title('ZIEEEH! 💪',12.15,13.6,250,150,'#7dff7a');
 cap('b3','Wie viel PS|hat der denn?!');cap('o2','18. Aber die sind|FLEISSIG! 😎','#f3b8ff');
 if(t>19.0)at(540,250,back((t-19)/.25),-.03,()=>txt('Oma: 2 · Junge: 0',0,0,100,'#ffd23f',INK,28))}
