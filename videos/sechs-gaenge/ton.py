from kern import *
from sim import END
Z=np.load('sim.npz'); TW,BR,HP=Z['TW'],Z['BR'],Z['HP']; L=int(END*SR); o=np.zeros(L); rng=np.random.default_rng(1); last=-1
h=0; g0=0
for t,g,a in TW:
    if g!=g0: h=0; g0=g
    h+=1
    if t-last<.045: continue                      # Dichte begrenzen
    last=t; q=h/HP[int(g)]; add(o,zupf(int(g*1.4+q*7)),t+rng.uniform(0,.008),.42 if g<2 else .30)
x=np.arange(L)/SR; b=[0]+list(BR); rpm=np.full(L,900.); la=np.zeros(L)
for k in range(6):                                 # Drehzahl steigt im Gang und faellt beim Schalten
    m=(x>=b[k])&(x<b[k+1]); u=(x[m]-b[k])/(b[k+1]-b[k]); lo=900 if k==0 else 2500+k*150; rpm[m]=lo+(6200+k*250-lo)*u**.9; la[m]=.07+.05*k*.8+.10*u
m=x>=BR[5]; rpm[m]=7400*np.exp(-(x[m]-BR[5])*.7)+500; la[m]=.12*np.exp(-(x[m]-BR[5])*2)
o+=motor(tief(np.pad(rpm,1500,'edge'),1501)[1500:-1500],tief(la,801),rng)
for k,t in enumerate(BR):
    add(o,knall(rng,1.0 if k<5 else 3.2),t,.35+.05*k if k<5 else 1.)
    for i in range(10+10*k): add(o,klirr(rng),t+.02+rng.exponential(.18 if k<5 else .5),.05*rng.uniform(.4,1))
    if k<5:
        for i in range(3): add(o,zupf(5+k+i*2),t+.05+i*.06,.32)
schreibe(o)
