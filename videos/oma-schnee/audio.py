import numpy as np, wave, json
SR=44100; T=16; N=SR*T; mix=np.zeros(N); mus=np.zeros(N); voice=np.zeros(N); rng=np.random.default_rng(11)
S=dict(b1=.7,o1=7.0,b2=10.5,o2=12.8)
def add(b,x,t,g=1):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def curve(d,pts): return np.interp(tt(d),[p[0] for p in pts],[p[1] for p in pts])
def noise(d,k,p): return lp(rng.normal(size=int(d*SR)),k)*np.exp(-tt(d)*p)
def engine(d,rpm,vol):
    # V8 wie in ../traktor-3d/audio.py
    f=curve(d,rpm)/60; ph=np.cumsum(f)/SR; x=np.zeros(len(ph))
    for h,a in((.5,.25),(1,.35),(1.5,.3),(2,.6),(3,.35),(4,1),(6,.4),(8,.55),(12,.3),(16,.16)): x+=a*np.sin(2*np.pi*ph*h+h*1.7+.5*np.sin(2*np.pi*ph*.5))
    n=lp(rng.normal(size=len(x)),10)*(1+.8*np.sin(2*np.pi*ph*4)); return lp(np.tanh(x*1.5)+n*.7,5)*curve(d,vol)
env={}
for k,t in S.items():
    w=wave.open(f'l/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; add(voice,x,t); env[k]=dict(t=t,d=len(x)/SR)
ks=list(S)
for a,b in zip(ks,ks[1:]+[None]): assert S[a]+env[a]['d']<(S[b] if b else T-.3),a
open('env.js','w').write('const ENV='+json.dumps(env))
# Auto: dreht durch, wird bei Oma leiser, rutscht am Ende weg
add(mix,engine(6,[(0,4000),(.4,7200),(1,5400),(2,7000),(3,5200),(4,7400),(5,5600),(6,7200)],[(0,.6),(.4,.8),(3,.6),(4,.9),(6,.8)]),0,.5)
add(mix,engine(4,[(0,7200),(.6,2500),(2.8,1000),(3.2,5200),(4,3000)],[(0,.6),(.6,.15),(2.8,.1),(3.2,.35),(4,.15)]),6,.5)
add(mix,engine(6,[(0,1000),(6,850)],[(0,.07),(6,.04)]),10,.5)
# Reifen auf Eis und Schnee, am Ende das Rutschen
add(mix,lp(rng.normal(size=6*SR),6)*(.6+.4*np.sin(2*np.pi*7*tt(6)))*curve(6,[(0,.4),(.4,1),(3,.7),(4,1),(6,.6)]),0,.4)
add(mix,lp(rng.normal(size=int(2.6*SR)),14)*curve(2.6,[(0,0),(.8,1),(2.6,.3)]),13.4,.5)
# Wind, Omas Schritte im Schnee und das Klirren der kleinen Ketten
add(mix,lp(rng.normal(size=N),60)*(1+.6*np.sin(2*np.pi*.17*tt(T))),0,.6)
for i,t in enumerate(np.arange(6.2,15.8,.5)):
    add(mix,noise(.16,9,22),t,.8)
    for f in(3100,4270,5630): q=tt(.12); add(mix,np.sin(2*np.pi*f*rng.uniform(.97,1.03)*q)*np.exp(-q*45),t+.2,.12 if t<10 else .22)
# Trommel und Bass, selbst komponiert; Pause vor der Pointe
B=60/112
def kick(): t=tt(.3); return np.sin(2*np.pi*np.cumsum(45+110*np.exp(-t*35))/SR)*np.exp(-t*11)
def bass(m,d): t=tt(d); f=440*2**((m-69)/12); return lp(sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,9)),6)*np.exp(-t*3)*np.minimum(1,(d-t)/.02)
for i in range(int(12.4/B)):
    p=i*B; add(mus,kick(),p,.6); add(mus,bass([33,33,36,31][(i//4)%4],B*.9),p,.28); add(mus,noise(.05,1,70),p+B/2,.1)
for f in(1568,2093,2637): t=tt(.9); add(mix,np.sin(2*np.pi*f*t)*np.exp(-t*4),15.0+(f-1568)/9000,.16)
duck=1-.72*np.minimum(1,lp(np.abs(voice),4410)*12)
out=voice*1.05+(mix*.5+mus*.55)*duck; f=int(.05*SR); out[-f:]*=np.linspace(1,0,f); out=np.tanh(out*1.1)*.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
