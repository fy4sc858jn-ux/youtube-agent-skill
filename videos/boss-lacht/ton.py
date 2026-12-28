from kern import *
from sim import LACH,ANF,HALT,WEG,ZUR
from bild import TR,LP,XX,T1,TB,F,HK,CV,N
rng=np.random.default_rng(1); o=np.zeros(int(F/FPS*SR))
def stimme(f,d,fo=((760,1.),(1250,.6),(2700,.25)),hauch=.25):
    """Stimme aus Obertoenen: f = Tonhoehe (Zahl oder Verlauf), fo = Vokal"""
    t=tt(d); f=np.broadcast_to(f,t.shape).astype(float)*(1+.012*np.sin(2*np.pi*6*t)); ph=2*np.pi*np.cumsum(f)/SR; x=np.zeros(len(t))
    for h in range(1,26): fh=f*h; x+=sum(a*np.exp(-((fh-c)/(110+c*.07))**2) for c,a in fo)*np.sin(ph*h)+.25*np.sin(ph*h)/h**1.6
    x+=tief(rng.normal(size=len(t)),6)*hauch*np.exp(-t*25)*3
    return x*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.05)
def haha(t0,n,f,g,tempo=.155,fall=.96):
    for i in range(n): t=tt(.125); add(o,stimme(f*fall**i*(1.12-.9*t),.125),t0+i*tempo,g)
haha(.12,3,125,.42)                                                 # erstes, freches Lachen
for i,l in enumerate(LACH): haha(l-.06,max(3,6-i//3),130*1.055**i,.42)  # wird immer hoeher
M=[0,2,4,2,5,4,2,7]; last=-1; k=0                                      # Treffer = Tonleiter, je weniger HP desto hoeher
for f in range(int(T1*FPS)):
    t=f/FPS
    if TR[f] and t-last>=max(.03,.075-.00006*(5000-LP[f])): last=t; q=1-LP[f]/5000; add(o,zupf(M[k%8]+3+int(q*7)),t,.50 if N[f]<8 else .30); k+=1; add(o,klirr(rng),t,.05*q)
for i,l in enumerate(LACH): t=tt(.18); add(o,np.sin(2*np.pi*(300+2600*t+40*i)*t)*np.exp(-t*14),l+.02,.30); add(o,knall(rng,.6),l,.10+.02*i)
L=int(T1*SR); x=np.arange(L)/SR; q=1-np.interp(x,np.arange(len(LP))/FPS,LP)/5000; o[:L]+=(np.tanh(2*np.sin(2*np.pi*np.cumsum(46+50*q)/SR))*.13+tief(rng.normal(size=L),14)*.55*q)*q**.7       # Druck steigt
add(o,knall(rng,.7),T1,.5); t=tt(.5); add(o,np.sin(2*np.pi*np.cumsum(700*np.exp(-t*5)+40)/SR)*.3*np.exp(-t*4),T1,1)      # alles haelt an
for h in np.arange(T1+.35,T1+HALT,.42):
    for d,g in((0,.55),(.13,.38)): t=tt(.16); add(o,np.sin(2*np.pi*(58-60*t)*t)*np.exp(-t*20),h+d,g)
for i in range(3): t=tt(.42); add(o,stimme(310-120*t+18*np.sin(2*np.pi*9*t),.42,((380,1.),(900,.5),(2400,.1)),.1),T1+.55+i*.52,.24)   # wimmern
t=tt(.6); add(o,tief(rng.normal(size=len(t)),7)*np.sin(np.pi*t/.6)**.7,T1+HALT+.12,.55); add(o,stimme(230-150*t,.6,((420,1.),(800,.4)),.1),T1+HALT+.12,.20)     # puh
add(o,zupf(12),T1+WEG,.6); t=tt(ZUR-WEG); add(o,np.sin(2*np.pi*np.cumsum(500+2600*t)/SR)*t/(ZUR-WEG),T1+WEG,.22); t=tt(.36); add(o,stimme(420+300*t,.36,((800,1.),(1300,.7)),.1),T1+WEG+.05,.30)
add(o,knall(rng,3),TB,1.3); add(o,knall(rng,1.6),TB+.2,.5)
for i in range(90): add(o,zupf(int(rng.integers(6,17))),TB+.1+rng.exponential(.45),.07)
for i in(0,1): t=tt(.22); add(o,np.sin(2*np.pi*(260+900*t+120*i)*t)*np.exp(-t*12),TB+1.95+.22*i,.6)
for i in range(9): add(o,stimme(300*(.97**(i%5)),.105),TB+2.5+i*.17,.26); add(o,stimme(375*(.97**(i%5)),.105),TB+2.57+i*.17,.24)
h=np.zeros(int(HK/FPS*SR)); kn=knall(rng,1.); h[:len(kn)]+=kn*.8                # Aufhaenger: Schrei + Herzschlag + steigender Ton
t=tt(1.05); sch=stimme(330+120*np.minimum(1,t/.12)-90*t+14*np.sin(2*np.pi*7*t),1.05,((480,1.),(850,.8),(2500,.2)),.1); h[1500:1500+len(sch)]+=sch*.34
for b in(.45,.85,1.2):
    t=tt(.16); i=int(b*SR); h[i:i+len(t)]+=np.sin(2*np.pi*(58-60*t)*t)*np.exp(-t*20)*.6
t=np.arange(len(h))/SR; h+=np.sin(2*np.pi*np.cumsum(300+500*t**2)/SR)*.10*(t/t[-1])**2; h[-1200:]*=np.linspace(1,0,1200)
y=np.concatenate([h,o,np.zeros(int(CV/FPS*SR))]); assert np.isfinite(y).all(); schreibe(y)
