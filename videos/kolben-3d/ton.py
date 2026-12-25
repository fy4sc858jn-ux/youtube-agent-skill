from kern import *; import kern
from daten import *
L=int(ENDE/FPS*SR); o=np.zeros(L); rng=np.random.default_rng(2); x=np.arange(L)/SR
def huelle(P): return np.interp(x,[a for a,_ in P],[b for _,b in P])
def hydraulik(a,b,f0,f1,g):                       # Kolben faehrt: Brummen und Zischen
    t=tt(b-a); q=t/t[-1]; e=np.minimum(1,t/.12)*np.minimum(1,(t[-1]-t)/.15); f=f0+(f1-f0)*q; ph=2*np.pi*np.cumsum(f)/SR; add(o,(np.tanh(1.8*np.sin(ph)+.8*np.sin(2*ph+.5)+.4*np.sin(5*ph))*.5+tief(rng.normal(size=len(t)),12)*.9)*e,a,g)
def bruchton(a,n,f0,f1,dauer,g,d=26):
    for i in range(n):
        t=tt(.3); f=rng.uniform(f0,f1); add(o,(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.41*t))*np.exp(-t*d)*np.minimum(1,t/.0006)+rng.normal(size=len(t))*np.exp(-t*220)*.8,a+rng.exponential(dauer),g*rng.uniform(.3,1))
def knacks(a,g=1): t=tt(.25); add(o,np.tanh((rng.normal(size=len(t))*np.exp(-t*60)*1.6+np.sin(2*np.pi*np.cumsum(90+260*np.exp(-t*50))/SR)*np.exp(-t*18))*1.5),a,g)
def quietsch(a,d,f0,f1,g):
    t=tt(d); q=t/d; f=f0+(f1-f0)*np.sin(np.pi*q*.9)+rng.normal()*20+26*np.sin(2*np.pi*31*t); ph=2*np.pi*np.cumsum(f)/SR; add(o,(np.sin(ph)+.55*np.sin(2*ph)+.35*np.sin(3*ph)+tief(rng.normal(size=len(t)),3)*.35)*np.sin(np.pi*q)**.5,a,g)
hydraulik(T(2,1),T(2,42),46,64,.30); hydraulik(T(2,76),T(2,112),60,44,.22); hydraulik(T(1,1),T(1,40),46,68,.30); hydraulik(T(1,66),T(1,98),62,44,.22); hydraulik(T(3,1),T(3,54),46,74,.30); hydraulik(T(3,68),T(3,84),70,46,.25); hydraulik(T(4,1),T(4,44),46,78,.32)
for f in(43,46,48,50): bruchton(T(2,f),2,700,1500,.01,.22)
knacks(T(2,52),1.); bruchton(T(2,52),34,500,2100,.10,.30); bruchton(T(2,60),26,600,1900,.25,.16)
for f in(36,39,42): bruchton(T(1,f),2,1800,3600,.01,.20,40); knacks(T(1,f),.25)
knacks(T(1,44),1.); bruchton(T(1,44),46,1600,5200,.12,.22,34); bruchton(T(1,54),36,1800,5000,.3,.11,34)
quietsch(T(3,36),.62,520,1250,.42); quietsch(T(3,56),.22,900,420,.25); t=tt(.5); add(o,np.sin(2*np.pi*np.cumsum(180+520*(t/.5)**.6)/SR+3*np.sin(2*np.pi*17*t))*np.exp(-t*5),T(3,71),.7); quietsch(T(3,74),.30,800,1700,.45); quietsch(T(3,92),.16,900,1500,.28); quietsch(T(3,97),.13,1000,1600,.22)
a,b=T(4,44),KNALL/FPS; t=tt(b-a); q=t/t[-1]; ph=2*np.pi*np.cumsum(52+95*q**1.6)/SR; add(o,np.tanh(2.2*np.sin(ph)+np.sin(2*ph)+.7*np.sin(3.02*ph))*(.12+.36*q**1.5),a); add(o,np.sin(2*np.pi*np.cumsum(160+700*q**2+40*np.sin(2*np.pi*3.1*t))/SR+4*np.sin(2*np.pi*19*t))*q**2*.20,a); add(o,tief(rng.normal(size=len(t)),6)*q**2*.8,a)
for f in(58,70,79,87,94,100,105,109,112,115,117,119): knacks(T(4,f),.30+.4*(f-50)/70); bruchton(T(4,f),3,900,2600,.02,.16)
z=KNALL/FPS; o[int((z-.10)*SR):int(z*SR)]*=np.linspace(1,.05,int(z*SR)-int((z-.10)*SR)); add(o,knall(rng,4.),z,1.3); knacks(z,.8)
for i in range(60): t=tt(.7); f=rng.uniform(380,2300); add(o,sum(g*np.sin(2*np.pi*f*m*t)*np.exp(-t*(7+4*m)) for m,g in((1,1),(2.76,.6),(5.4,.35))),z+.25+rng.exponential(.8)%4,.09*rng.uniform(.3,1))
for i,k in enumerate((10,12,13,15,17,18,20)): add(o,zupf(k),T(4,196)+i*.075,.40)
for a in(T(2,76),T(1,68)):
    for i,k in enumerate((8,10)): add(o,zupf(k),a+i*.09,.35)
for i,k in enumerate((8,10,13,15)): add(o,zupf(k),T(3,78)+i*.08,.36)
for n in(1,3,4): t=tt(.35); add(o,tief(rng.normal(size=len(t)),8)*np.sin(np.pi*t/.35)**2,T(n,1)-.18,.8)
schreibe(o)
