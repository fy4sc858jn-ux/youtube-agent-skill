import numpy as np, wave, json
SR=44100; T=18; N=SR*T; mix=np.zeros(N); mus=np.zeros(N); voice=np.zeros(N); rng=np.random.default_rng(7)
S=dict(b1=.55,o1=3.4,b2=14.75,o2=16.35)
def add(b,x,t,g=1):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def curve(d,pts): t=tt(d); return np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
def engine(d,rpm,vol):
    # V8: Zuendfrequenz = rpm/60*4, mit unrunden Obertoenen und Ansauggeraeusch
    r=curve(d,rpm); f=r/60; ph=np.cumsum(f)/SR; x=np.zeros(len(ph))
    for h,a in((.5,.25),(1,.35),(1.5,.3),(2,.6),(3,.35),(4,1),(6,.4),(8,.55),(12,.3),(16,.16)): x+=a*np.sin(2*np.pi*ph*h+h*1.7+.5*np.sin(2*np.pi*ph*.5))
    n=lp(rng.normal(size=len(x)),10)*(1+.8*np.sin(2*np.pi*ph*4)); x=np.tanh(x*1.5)+n*.7
    return lp(x,5)*curve(d,vol)
def noise(d,k,p): return lp(rng.normal(size=int(d*SR)),k)*np.exp(-tt(d)*p)
def beep(f,d): t=tt(d); return np.sin(2*np.pi*f*t)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
env={}
for k,t in S.items():
    w=wave.open(f'l/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; add(voice,x,t); env[k]=dict(t=t,d=len(x)/SR)
    assert t+len(x)/SR<18,k
open('env.js','w').write('const ENV='+json.dumps(env))
# Sportwagen: Leerlauf, zwei Gasstoesse, Start, Vorbeifahrt, fernes Ankommen, Leerlauf
add(mix,engine(8.2,[(0,1500),(.15,5200),(.5,1400),(2.2,1000),(5.7,1000),(5.95,5600),(6.35,2000),(6.6,6200),(7.05,2200),(7.3,5200),(8.2,6400)],[(0,.5),(.2,.8),(.55,.35),(2.9,.16),(5.6,.18),(5.9,.75),(6.35,.3),(6.6,.8),(7.1,.4),(8.2,.85)]),0,.6)
add(mix,engine(2.0,[(0,6400),(.3,7600),(1,6800),(2,7600)],[(0,.9),(2,.8)]),8.2,.65)
add(mix,engine(2.7,[(0,6200),(1.3,7600),(1.35,5400),(2.7,7200)],[(0,.7),(2.7,.75)]),10.2,.6)
add(mix,engine(1.7,[(0,5200),(1.7,4000)],[(0,.10),(1.7,.24)]),12.9,.6)
add(mix,engine(3.4,[(0,1500),(.4,950),(3.4,900)],[(0,.25),(.5,.15),(3.4,.12)]),14.6,.6)
# Reifen quietschen
def squeal(d,f): t=tt(d); q=f*(1+.02*np.sin(2*np.pi*23*t)+.012*lp(rng.normal(size=len(t)),900)*30); p=np.cumsum(q)/SR; return (np.sin(2*np.pi*p)+.5*np.sin(4.02*np.pi*p)+.3*np.sin(5.3*np.pi*p))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.15)*(.7+.3*lp(rng.normal(size=len(t)),200)*14)
add(mix,squeal(1.6,820),8.3,.13); add(mix,squeal(.75,1350),13.2,.17)
# Spielzeug: Elektromotor (hoch) und Raketenflamme
def toy(d,f,v): t=tt(d); p=np.cumsum(curve(d,f))/SR; return (np.sign(np.sin(2*np.pi*p))*.3+np.sin(4*np.pi*p)*.4)*curve(d,v)
for a in(3.0,5.15,5.3): add(mix,lp(toy(.13,[(0,700),(.13,1100)],[(0,.6),(.13,.2)]),4),a,.5)
add(mix,lp(toy(2,[(0,500),(1,2100),(2,2600)],[(0,.8),(2,.25)]),4),8.3,.3)
add(mix,lp(toy(2.7,[(0,1500),(1.5,2400),(2.7,2000)],[(0,.1),(1.6,.7),(2.7,.5)]),4),10.2,.3)
add(mix,lp(toy(1.2,[(0,2200),(.5,2000),(1.2,300)],[(0,.3),(.5,.8),(1.2,0)]),4),12.9,.35)
def roar(d,v): return (lp(rng.normal(size=int(d*SR)),22)*2.2+lp(rng.normal(size=int(d*SR)),5)*.35)*curve(d,v)
add(mix,roar(2,[(0,0),(.08,1.3),(.5,.9),(2,.35)]),8.3,.8); add(mix,noise(.5,60,7),8.3,5); add(mix,roar(2.7,[(0,.3),(1.6,1.1),(2.7,.8)]),10.2,.6); add(mix,roar(.6,[(0,.4),(.4,1),(.6,0)]),12.9,.6)
# Ampel
add(mix,beep(520,.16),5.65,.35); add(mix,beep(520,.16),6.35,.35); add(mix,beep(1040,.45),7.15,.4)
for f in(1568,2093,2637): t=tt(1.2); add(mix,np.sin(2*np.pi*f*t)*np.exp(-t*4),14.0+(f-1568)/9000,.12)
# Trommel und Bass, selbst komponiert; Pause zum Schluss fuer die Pointe
B=60/140
def kick(): t=tt(.3); return np.sin(2*np.pi*np.cumsum(45+110*np.exp(-t*35))/SR)*np.exp(-t*11)
def bass(m,d): t=tt(d); f=440*2**((m-69)/12); return lp(sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,9)),6)*np.exp(-t*3)*np.minimum(1,(d-t)/.02)
p=0;i=0
while p<14.5:
    full=p>=8.2; 
    if i%2==0 and (full or p<2.9 or i%4==0): add(mus,kick(),p,.75 if full else .5)
    if full and i%4==2: add(mus,noise(.18,3,20),p,.45)
    if full: add(mus,noise(.05,1,70),p+B/4,.12)
    if full or i%4==0: add(mus,bass([33,33,36,31][(i//8)%4],B/2 if full else B*1.5),p,.32 if full else .2)
    p+=B/2;i+=1
duck=1-.72*np.minimum(1,lp(np.abs(voice),4410)*12)
out=voice*1.05+(mix*.5+mus*.55)*duck; f=int(.05*SR); out[-f:]*=np.linspace(1,0,f); out=np.tanh(out*1.1)*.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
