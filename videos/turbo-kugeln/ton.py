# Ton aus denselben Ereignissen wie das Bild: Toene bei Teilungen, Motor dreht hoch, Knall
import numpy as np, wave
from sim import FPS,END,NMAX,STUFEN
SR=44100; Z=np.load('sim.npz'); N,S,Wd,TB=Z['N'],Z['S'],Z['W'],float(Z['tb']); L=int(END*SR); out=np.zeros(L+SR*2); mot=np.zeros(L+SR*2); rng=np.random.default_rng(1)
tt=lambda d:np.arange(int(d*SR))/SR
lp=lambda x,k:np.convolve(x,np.ones(k)/k,'same')
def add(b,x,t,g=1): i=int(t*SR); b[i:i+len(x)]+=x*g
SK=[0,3,5,7,10]; note=lambda k:220*2**((SK[k%5]+12*(k//5))/12)
_z={}
def zupf(k):
    if k not in _z:
        f=note(k); t=tt(.55); _z[k]=(np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.22*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*18))*np.exp(-t*8)*np.minimum(1,t/.002)
    return _z[k]
for f in range(len(N)):
    c=int(S[f].sum()); p=np.log(N[f])/np.log(NMAX)
    if f/FPS>=TB: break
    if c:
        m=min(c,3); base=int(p*15)
        for j in range(m): add(out,zupf(base+int(rng.integers(0,5))),f/FPS+j*.005,(.34 if N[f]<100 else .20)/m**.5)
    if Wd[f] and N[f]<400: t=tt(.05); add(out,np.sin(2*np.pi*(150+rng.uniform(0,60))*t)*np.exp(-t*80),f/FPS,.16)
# Motor
n=int(TB*SR); nn=np.interp(np.arange(n)/SR,np.arange(len(N))/FPS,np.log(N)/np.log(NMAX)); nn=lp(nn,8001); rpm=850+6900*nn**1.6; ph=np.cumsum(rpm/60)/SR; x=np.zeros(n)
for h,a in((.5,.25),(1,.35),(1.5,.3),(2,.6),(3,.35),(4,1),(6,.4),(8,.55),(12,.3)): x+=a*np.sin(2*np.pi*ph*h+h*1.7+.5*np.sin(np.pi*ph))
x=lp(np.tanh(x*1.5)+lp(rng.normal(size=n),10)*.5,5)*(.05+.36*nn**1.7); wh=np.sin(2*np.pi*np.cumsum(500+3600*nn**2)/SR)*nn**3*.07; mot[:n]+=(x+wh)*np.minimum(1,np.arange(n)/SR/.3)
for a,m in STUFEN[1:]: # Turbo-Stufe
    t=tt(.7); add(mot,lp(rng.normal(size=len(t)),6)*np.interp(t,[0,.25,.7],[0,1,0])*.5,a-.15); add(out,sum(np.sin(2*np.pi*f0*t) for f0 in(440,554,659,880))*np.exp(-t*5)*.12,a)
t=tt(TB-int(TB-.45)+.0) if False else tt(.45); add(out,np.sign(np.sin(2*np.pi*1180*t))*(np.floor(t/.075)%2==0)*.12,TB-.45)
# Knall
t=tt(3.2); b=np.sin(2*np.pi*np.cumsum(32+120*np.exp(-t*9))/SR)*np.exp(-t*2.1)*1.3+lp(rng.normal(size=len(t)),30)*np.exp(-t*2.6)*5+lp(rng.normal(size=len(t)),4)*np.exp(-t*7)*1.0; add(out,np.tanh(b),TB,1.0)
for i in range(70): add(out,(lambda q,f:np.sin(2*np.pi*f*q)*np.exp(-q*30))(tt(.2),rng.uniform(1200,5200)),TB+.35+rng.exponential(.55)%2.6,.05*rng.uniform(.3,1))
add(out,zupf(10),END-.72,.3)
y=out[:L]+mot[:L]; y=np.tanh(y*1.15)*.9; e=int(.02*SR); y[-e:]*=np.linspace(1,0,e); w=wave.open('ton.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes())
