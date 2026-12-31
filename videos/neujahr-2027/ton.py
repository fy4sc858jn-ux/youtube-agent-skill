# Die Treffer spielen "Auld Lang Syne" (gemeinfrei): jeder naechste Ton wartet auf einen Treffer.
from kern import *
from sim import END,TB,T1,SCHLAG
Z=np.load('sim.npz'); RE=Z['RE']; F=len(RE); L=int(END*SR); o=np.zeros(L); rng=np.random.default_rng(1)
LIED=[(60,1),(65,1.5),(65,.5),(65,1),(69,1),(67,1.5),(65,.5),(67,1),(69,1),(65,1.5),(65,.5),(69,1),(72,1),(74,3),(74,1),(72,1.5),(69,.5),(69,1),(65,1),(67,1.5),(65,.5),(67,1),(69,1),(65,1.5),(62,.5),(62,1),(60,1),(65,3)]
hz=lambda m:440*2**((m-69)/12)
def glocke(m,d=1.4,p=3.2): t=tt(d); f=hz(m); return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*4)+.25*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*9)+.12*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*16))*np.exp(-t*p)*np.minimum(1,t/.002)
def flaeche(m,d): t=tt(d); f=hz(m); return sum(np.sin(2*np.pi*f*c*t)+.4*np.sin(4*np.pi*f*c*t) for c in(.997,1,1.003))/3*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.4)
hit=np.maximum(0,-np.diff(RE,prepend=RE[0])); naechst=0; j=0; BT=.40
for f in range(F):
    t=f/FPS
    if hit[f] and t<T1:
        if t>=naechst: m,d=LIED[j%len(LIED)]; add(o,glocke(m+12),t,.42); add(o,glocke(m),t,.22+.12*t/T1); naechst=t+d*BT*(1.15-.3*t/T1); j+=1
        else: k=tt(.03); add(o,tief(rng.normal(size=len(k)),3)*np.exp(-k*190),t,.10*min(4,hit[f]**.5))
print('Toene',j)
for s in SCHLAG: add(o,knall(rng,.6),s,.30); t=tt(.22); add(o,np.sin(2*np.pi*np.cumsum(300+2600*t)/SR)*np.exp(-t*14),s,.16)
x=np.arange(L)/SR; g=np.clip((x-T1*.45)/(T1*.55),0,1)**2*(x<T1); o+=np.tanh(2*np.sin(2*np.pi*np.cumsum(42+70*g)/SR))*g*.20+tief(rng.normal(size=L),6)*g*.16      # Spannung waechst
def tick(a): t=tt(.05); return np.sin(2*np.pi*a*t)*np.exp(-t*90)
t0=T1%1
while t0<T1: add(o,tick(2300),t0,.20+.35*(t0>T1-6)); t0+=1
t=tt(1.0); add(o,np.sin(2*np.pi*np.cumsum(420*np.exp(-t*3.2)+30)/SR)*np.exp(-t*2.2),T1,.55)                 # Zeit bleibt stehen
b=T1+.35
while b<TB-.12:
    for d,a in((0,.8),(.17,.5)): t=tt(.22); add(o,np.sin(2*np.pi*np.cumsum(48+70*np.exp(-t*30))/SR)*np.exp(-t*16),b+d,a)
    b+=max(.34,.72-.13*(b-T1))
t=tt(TB-T1-.45); add(o,np.sin(2*np.pi*np.cumsum(520+900*(t/t[-1])**3)/SR)*(t/t[-1])**2,T1+.4,.10)
add(o,knall(rng),TB,1.15)
for i in range(70): add(o,klirr(rng),TB+.05+rng.exponential(.35),.06*rng.uniform(.3,1))
u=TB+1.25
for m,d in LIED[1:9]+[(65,2.6)]:                    # Finale
    add(o,glocke(m+12,2,2.2),u,.36); add(o,glocke(m,2,2.2),u,.26); u+=d*.36
for a,k,d in((TB+1.25,(41,53,57,60),1.45),(TB+2.69,(48,55,58,64),1.5),(TB+4.13,(41,53,57,60,65),1.7)):
    for m in k: add(o,flaeche(m,d),a,.085)
for a in(2.3,2.6,3.0,3.4,3.7):
    add(o,knall(rng,1.0),TB+a,.34)
    for i in range(22): add(o,tick(rng.uniform(2500,6000)),TB+a+.15+rng.exponential(.28),.10)
schreibe(o)
