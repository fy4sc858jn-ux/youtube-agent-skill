from kern import *
import sim
from bild import E,FR,RR,T1,TB,F,HK,CV,H0
rng=np.random.default_rng(1); L=int(F/FPS*SR); o=np.zeros(L); x=np.arange(L)/SR; q=np.interp(x,np.arange(F)/FPS,np.clip((RR-26)/330,0,1)); q[x>=T1+.95]=0
o+=np.tanh(2.2*np.sin(2*np.pi*np.cumsum(38+16*np.sin(2*np.pi*.7*x)*q+20*q)/SR))*(.04+.30*q**1.5)*(x<T1+.95)       # das Loch brummt
o+=tief(rng.normal(size=L),22)*q**1.6*.9*(.7+.3*np.sin(2*np.pi*(2+6*q)*x))                                       # Sog
def schluck(k): t=tt(.16); f=note(k)*2; return np.sin(2*np.pi*np.cumsum(f*(1.6*np.exp(-t*30)+.75))/SR)*np.exp(-t*20)
def spuck(k): t=tt(.12); return np.sin(2*np.pi*np.cumsum(note(k)*2*(1+3*t))/SR)*np.exp(-t*26)
last=-1
for f in range(F):
    t=f/FPS
    if FR[f] and t<T1 and t-last>=.034: last=t; e=E[f]; k=int(np.log2(max(1,e))*1.15+rng.integers(0,3)); g=.55/(1+.13*np.log2(max(1,e))); add(o,zupf(k),t,g); add(o,schluck(k),t,g*.7); add(o,spuck(k+5),t+.05,g*.35)
s=0
for f in range(1,F):                                # tiefer Schlag bei jeder Verdopplung
    if f/FPS<T1 and E[f]>=2**(s+1)>1: s=int(np.log2(E[f])); add(o,knall(rng,.8),f/FPS,.16+.03*s)
t=tt(.95); add(o,(np.sin(2*np.pi*np.cumsum(180*np.exp(t*2.9))/SR)*.22+tief(rng.normal(size=len(t)),4)*.35)*(t/.95)**2,T1,1)     # Kollaps
t=tt(TB-T1-.97); add(o,np.sin(2*np.pi*2700*t)*.035*np.minimum(1,t/.2),T1+.96,1)                               # Stille, nur ein Pfeifen
add(o,knall(rng,3.6),TB,1.25); add(o,knall(rng,2),TB+.22,.5)
for i in range(120): add(o,zupf(int(rng.integers(6,17))),TB+.12+rng.exponential(.55),.07)
for i,k in enumerate((10,8,5,3)): add(o,zupf(k),TB+2.5+i*.16,.4)
t=tt(1.5); add(o,np.sin(2*np.pi*(46+6*np.sin(2*np.pi*5*t))*t)*np.minimum(1,t/.3)*np.minimum(1,(1.5-t)/.3),TB+2.9,.4)
a=int(H0/FPS*SR); h=o[a:a+int(HK/FPS*SR)].copy(); th=np.arange(len(h))/SR; kn=knall(rng,.9); h[:len(kn)]+=kn[:len(h)]*.9; m=th>.75; h[m]+=np.sin(2*np.pi*np.cumsum(900*np.exp(-(th[m]-.75)*3.2)+40)/SR)*.3; h[-1500:]*=np.linspace(1,0,1500)
o=np.concatenate([h,o,np.zeros(int(CV/FPS*SR))]); schreibe(o)
