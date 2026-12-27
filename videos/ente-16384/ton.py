# Synthetischer Ton: jede Verdopplung ein Schritt hoeher, kleine Kugeln prasseln, Welle glitzert, die Ente quakt und hupt
import sys; sys.path.insert(0,'../physik-kern')
from kern import *; import daten as D
L=int(D.ENDE/D.FPS*SR); o=np.zeros(L); rng=np.random.default_rng(4)
def klack(a,r,g):                                    # Kugel trifft auf die Platte: je kleiner, desto heller
    t=tt(.22 if r>.05 else .07); f=230*(.30/r)**.62*rng.uniform(.93,1.07); add(o,(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.31*t)+.25*np.sin(2*np.pi*f*4.1*t))*np.exp(-t*(16+14*(.30/r)**.5))+rng.normal(size=len(t))*np.exp(-t*420)*.5,a,g)
STUFE=[0,2,4,7,9,12,14,16,19,21,24,26,28,31]
for k in range(1,D.K+1):
    n=2**k; d=np.hypot(*D.plan(k).T)*.13; m=min(n,260); w=rng.choice(n,m,replace=False)
    for i in w: klack(D.TK[k]+d[i]+rng.random()*.05*(k>3)+D.DAUER*.72,D.radius(k),.55/m**.62); 
    t=tt(.13); add(o,tief(rng.normal(size=len(t)),6)*np.sin(np.pi*t/.13)**2,D.TK[k],.35)
    add(o,zupf(STUFE[k-1]-5),D.TK[k]+D.DAUER*.72,.34)
    if k>=5: t=tt(1.2); add(o,np.sin(2*np.pi*55*2**(STUFE[k-1]%12/12)*t)*np.minimum(1,t/.02)*np.exp(-t*3.5),D.TK[k],.12+.02*k)
a,b=D.WELLE-1.0,D.WELLE; t=tt(b-a+.3); q=t/t[-1]; add(o,tief(rng.normal(size=len(t)),5)*q**2.5,a,.7)                 # Anlauf
for i in range(420): u=rng.random(); klack(D.WELLE+u*D.WDAUER+.1+rng.random()*.3,.016,.035)
for i in range(26): add(o,zupf([0,4,7,12][i%4]+7*(i//9)),D.WELLE+i/26*D.WDAUER,.16)
E1=D.WELLE+D.WDAUER+.30
def quak(a,d,f,g):
    t=tt(d); q=t/d; ph=2*np.pi*np.cumsum(f*(1.12-.30*q)+9*np.sin(2*np.pi*28*t))/SR; s=np.tanh(3*np.sin(ph)+1.5*np.sin(2*ph))*(1+.6*np.sin(2*np.pi*980*t)*np.sin(ph)); add(o,s*np.sin(np.pi*q**.6)**.7,a,g)
def hupe(a,d,g):
    t=tt(d); e=np.minimum(1,t/.012)*np.minimum(1,(d-t)/.05); add(o,sum(np.tanh(1.6*np.sin(2*np.pi*f*t)+.7*np.sin(4*np.pi*f*t)) for f in(415,523))*e,a,g)
hupe(E1,.13,.30); hupe(E1+.20,.36,.30); quak(E1+.80,.20,300,.42); quak(E1+1.06,.20,290,.42); quak(E1+1.34,.32,265,.42)
for r in range(2):
    for i,k in enumerate((0,4,7,12,7,4)): add(o,zupf(k-5),E1+1.9+i*.15+r*.9,.16) if E1+1.9+i*.15+r*.9<D.ZUSAMMEN else None
t=tt(.95); q=t/t[-1]; add(o,tief(rng.normal(size=len(t)),6)*np.sin(np.pi*q**1.6)**2,D.ZUSAMMEN,1.1); add(o,np.sin(2*np.pi*np.cumsum(900*(1-q)**2+90)/SR)*np.sin(np.pi*q),D.ZUSAMMEN,.22); klack(D.ZUSAMMEN+.88,.30,.8)
schreibe(o)
