from kern import *
from sim import END,OT,TB,ANF,PER,winkel,krone
Z=np.load('sim.npz'); N,S,WA=Z['N'],Z['S'],Z['W']; L=int(END*SR); o=np.zeros(L); rng=np.random.default_rng(1); F=len(N); x=np.arange(L)/SR
y=np.array([krone(winkel(f/FPS)) for f in range(F)]); vel=np.interp(x,np.arange(F)/FPS,np.abs(np.gradient(y))*FPS); hoehe=np.interp(x,np.arange(F)/FPS,1-(y-678)/440); q=np.interp(x,np.arange(F)/FPS,np.log2(N)/11); an=(x<TB)*np.minimum(1,x/.2)
o+=tief(rng.normal(size=L),14)*vel/900*.30*an                                     # Kolben gleitet
ph=2*np.pi*np.cumsum(45+45*hoehe+50*q)/SR; o+=np.tanh(2*np.sin(ph)+np.sin(2*ph+.4))*(.05+.17*q*hoehe)*an      # Druck steigt
o+=np.sin(2*np.pi*np.cumsum(170+330*hoehe**3+260*q)/SR+2*np.sin(2*np.pi*23*x))*hoehe**6*q**2*.16*an            # Stahl aechzt
def glas(f0): t=tt(.35); return sum(a*np.sin(2*np.pi*f0*m*t)*np.exp(-t*d) for m,a,d in((1,1,16),(2.32,.6,24),(4.1,.4,38)))*np.minimum(1,t/.0008)
t=tt(.03); KN=rng.normal(size=len(t))*np.exp(-t*170)
for k,a in enumerate(OT[:-1]):
    for i in range(min(3+2*k,22)): b=a-.10+rng.uniform(0,.15); add(o,glas(rng.uniform(1500,4200)),b,.30/(1+.10*k)); add(o,KN,b,.35/(1+.06*k))
    add(o,knall(rng,.9),a+.03,.38+.035*k); add(o,zupf([0,2,3,5,7,8,10,12,13,15][k]),a+.03,.42)
for f in range(F):
    if WA[f] and f/FPS<TB and f%2==0 and N[f]<300: add(o,glas(rng.uniform(2200,3400)),f/FPS,.05*min(3,WA[f])**.5)
for a in(1.5,1.0,.6,.3): t=tt(.25); add(o,np.sin(2*np.pi*np.cumsum(60+160*np.exp(-t*25))/SR)*np.exp(-t*14)+.4*np.sin(2*np.pi*930*t)*np.exp(-t*20),TB-a,.5)
add(o,knall(rng),TB,1.15); 
for i in range(110): add(o,glas(rng.uniform(1300,4800)),TB+.1+rng.exponential(.6)%2.8,.07*rng.uniform(.3,1))
schreibe(o)
