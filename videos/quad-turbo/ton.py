from kern import *
from sim import END,NMAX,STUFE
Z=np.load('sim.npz'); N,S,ZL,VO,TB=Z['N'],Z['S'],Z['ZL'],float(Z['voll']),float(Z['tb']); L=int(END*SR); o=np.zeros(L); rng=np.random.default_rng(1); F=len(N)
for f in range(F):
    if f/FPS>=VO: break
    if S[f] and (N[f]<150 or f%3==0):
        q=np.log(N[f])/np.log(NMAX)
        for j in range(min(int(S[f]),3)): add(o,zupf(int(q*14)+int(rng.integers(0,5))),f/FPS+j*.012,.36 if N[f]<100 else .17)
x=np.arange(L)/SR; q=np.interp(x,np.arange(F)/FPS,np.log(N)/np.log(NMAX)); s=np.sum([(x>=a)*1. for a,_ in STUFE[1:]],0)
rpm=850+6600*q**1.6; 
for a,_ in STUFE[1:]: rpm-=1500*np.where(x>=a,np.exp(-(x-a)*1.3),0)          # Schaltmoment
hold=np.interp(x,[VO,VO+.35,TB],[1,.25,.18]); rpm=np.maximum(rpm,700)*(.35+.65*hold); la=(.06+.32*q**1.7)*np.interp(x,[0,.3,VO,VO+.3,TB,TB+.01],[0,1,1,.35,.35,0])
o+=motor(rpm,la,rng); o+=np.sin(2*np.pi*np.cumsum(500+3400*q**2+500*s)/SR)*q**3*.07*np.interp(x,[VO,VO+.3],[1,0])
for k,(a,_) in enumerate(STUFE[1:]):
    t=tt(1.); add(o,tief(rng.normal(size=len(t)),6)*np.interp(t,[0,.45,1],[0,1,0])*.7,a-.42); add(o,knall(rng,1.2),a,.4+.1*k)
    for i in range(4+2*k): add(o,zupf(5+i*2+k),a+.04+i*.06,.34)
for a in(.12,.50,.80): t=tt(.3); add(o,np.sin(2*np.pi*np.cumsum(45+70*np.exp(-t*30))/SR)*np.exp(-t*12),VO+a,.9)      # Herzschlag
t=tt(.45); add(o,np.sin(2*np.pi*np.cumsum(300+2600*(t/.45)**2)/SR)*(t/.45)*.16,TB-.45)
add(o,knall(rng),TB,1.1)
for i in range(90): add(o,klirr(rng),TB+.3+rng.exponential(.55)%2.6,.05*rng.uniform(.3,1))
schreibe(o)
