from kern import *
from sim import LIM,KLEMM
from bild import N,BI,WI,XX,T1,TB,F,FS,HK,STAND,SPUL,CV
rng=np.random.default_rng(1); o=np.zeros(int(F/FPS*SR)); L=int(TB*SR); x=np.arange(L)/SR; q=np.interp(x,np.arange(FS)/FPS,np.log2(N)/12); dr=np.interp(x,np.arange(FS)/FPS,N/LIM)
def klang(k,d=.4): t=tt(d); f=note(k); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*g) for m,a,g in((1,1,8),(2.76,.45,16),(5.4,.25,30)))*np.minimum(1,t/.0015)     # Metallklang
def schnitt(): t=tt(.09); return (rng.normal(size=len(t))-tief(rng.normal(size=len(t)),5))*np.exp(-t*55)
M=[0,2,4,5,4,2,7,5]; last=-1; k=0                                      # jede Teilung ein Ton, mit der Menge immer hoeher
for f in range(FS):
    t=f/FPS
    if BI[f] and t-last>=max(.034,.09-.06*N[f]/500): last=t; h=int(np.log2(N[f])*.9); g=.6/(1+.11*np.log2(N[f])); add(o,klang(M[k%8]+h),t,g); add(o,klang(M[k%8]+h+3),t+.045,g*.6); add(o,schnitt(),t,.22 if N[f]<64 else .10); k+=1
s=0
for f in range(FS):
    if N[f]>=2**(s+1) and s<12: s=int(np.log2(N[f])); add(o,knall(rng,.7),f/FPS,.10+.025*s)
z=np.floor(np.interp(x,np.arange(FS)/FPS,WI)*10/(2*np.pi)); tick=tt(.03); tick=np.sin(2*np.pi*1900*tick)*np.exp(-tick*220)
for i in np.nonzero(np.diff(z)>0)[0]:
    if i/SR<T1: add(o,tick,i/SR,.10)                                   # Zaehne ticken
an=(x<T1); o[:L]+=an*(np.tanh(2*np.sin(2*np.pi*np.cumsum(44+44*q)/SR))*(.05+.13*q)+tief(rng.normal(size=L),12)*.5*dr)
a=int(T1*SR); u=np.arange(L-a)/SR; w=u/KLEMM                            # Klemmen: Kreischen, Knarren, steigender Druck
kr=np.sin(2*np.pi*np.cumsum(620+260*np.sin(2*np.pi*11*u)+900*w**2)/SR); o[a:L]+=(np.tanh(kr*3)*.10*(1-w*.5)+np.tanh(2.5*np.sin(2*np.pi*np.cumsum(55+90*w**2)/SR))*.24+tief(rng.normal(size=len(u)),6)*(.1+.35*w))*(.5+.5*w)
add(o,knall(rng,.9),T1,.8)
for i in range(13): b=T1+KLEMM*(i/13)**.75; add(o,klirr(rng),b,.35); add(o,schnitt(),b,.5)      # Risse
i=int((TB-.10)*SR); o[i:L]*=np.linspace(1,0,L-i)**2                     # Luft anhalten
add(o,knall(rng,3.4),TB,1.35); add(o,knall(rng,1.8),TB+.2,.5)
for i in range(110): add(o,klang(int(rng.integers(5,16)),.3),TB+.12+rng.exponential(.5),.06)
t=tt(2.2); add(o,np.sin(2*np.pi*(90+60*np.exp(-t))*t)*np.exp(-t*1.2),TB+.1,.12)
for i in range(4): t=tt(.12); add(o,tick,TB+2.3+i*.28,.35)
t=tt(1.05); add(o,np.sin(2*np.pi*np.cumsum(900-420*t)/SR)*np.minimum(1,t/.1),TB+2.38,.10)
b=TB+3.45; add(o,klang(5),b,.6); add(o,klang(8),b+.05,.45); add(o,schnitt(),b,.4); add(o,knall(rng,1.),b,.55)
for i,kk in enumerate((7,5,3,2)): add(o,klang(kk,.5),b+.28+i*.15,.35)
h1=o[int((TB-STAND/FPS-.1)*SR):int((TB-.1)*SR)].copy(); h1*=1.; kn=knall(rng,.6)[:len(h1)]; h1[:len(kn)]+=kn*.8                      # Aufhaenger
t=np.arange(int(SPUL/FPS*SR))/SR; e=t/t[-1]; h2=np.sin(2*np.pi*np.cumsum(260+1900*e+300*np.sin(2*np.pi*16*t))/SR)*.22+tief(rng.normal(size=len(t)),3)*.10*(np.sin(2*np.pi*22*t)>0); h2[-900:]*=np.linspace(1,0,900)
y=np.concatenate([h1,h2]); y=np.concatenate([y,np.zeros(max(0,int(HK/FPS*SR)-len(y)))])[:int(HK/FPS*SR)]
y=np.concatenate([y,o,np.zeros(int(CV/FPS*SR))]); assert np.isfinite(y).all(); schreibe(y)
