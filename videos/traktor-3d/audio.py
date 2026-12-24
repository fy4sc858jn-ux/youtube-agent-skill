import numpy as np, wave, json
SR=44100; T=20; N=SR*T; mix=np.zeros(N); mus=np.zeros(N); voice=np.zeros(N); rng=np.random.default_rng(7)
S=dict(b1=.6,o1=6.4,b2=8.7,b3=14.2,o2=16.75)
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
    assert t+len(x)/SR<20,k
open('env.js','w').write('const ENV='+json.dumps(env))
# Sportwagen: heult im Schlamm, dann Leerlauf, beim Ziehen Vollgas
add(mix,engine(5.4,[(0,4200),(.35,7200),(.8,5600),(1.6,7000),(2.4,5200),(3.1,6800),(3.7,7600),(4.6,6000),(5.4,7400)],[(0,.6),(.4,.8),(1,.55),(2.6,.6),(3.1,.9),(5.4,.85)]),0,.5)
add(mix,engine(5.5,[(0,3000),(.5,1000),(5.5,950)],[(0,.4),(.6,.12),(5.5,.10)]),5.4,.5)
add(mix,engine(2.8,[(0,1000),(.7,1200),(1.0,6200),(1.9,7200),(2.8,5600)],[(0,.1),(.7,.15),(1.0,.55),(2.8,.45)]),10.9,.5)
add(mix,engine(6.3,[(0,1000),(6.3,900)],[(0,.06),(6.3,.03)]),13.7,.5)
# Schlamm: nasses Prasseln und Klatschen
def matsch(d,v):
    x=lp(rng.normal(size=int(d*SR)),9)*(.5+.5*np.abs(lp(rng.normal(size=int(d*SR)),700))*26)*curve(d,v)
    for _ in range(int(d*16)):
        i=int(rng.uniform(0,d-.13)*SR); y=noise(.12,int(rng.integers(12,40)),35)*rng.uniform(1,3.5)*curve(d,v)[i]; x[i:i+len(y)]+=y
    return x
add(mix,matsch(5.4,[(0,.5),(.4,1),(3.1,.9),(3.15,1.5),(5.4,1.4)]),0,.55); add(mix,matsch(1.95,[(0,.2),(.4,1.2),(1.95,.8)]),11.75,.6)
# Traktor: Einzylinder, tuckert; tiefer Schlag je Zuendung
def tucker(d,hz,vol):
    x=np.zeros(int(d*SR)+SR); t=0
    while t<d:
        h=np.interp(t,[p[0] for p in hz],[p[1] for p in hz]); v=np.interp(t,[p[0] for p in vol],[p[1] for p in vol])*rng.uniform(.85,1.1); q=tt(.16)
        y=np.sin(2*np.pi*np.cumsum(62+95*np.exp(-q*45))/SR)*np.exp(-q*22)*1.2+lp(rng.normal(size=len(q)),14)*np.exp(-q*38)*2.2+lp(rng.normal(size=len(q)),4)*np.exp(-q*90)*.5
        i=int(t*SR); x[i:i+len(y)]+=y*v; t+=1/h*rng.uniform(.97,1.03)
    return np.tanh(x[:int(d*SR)])
add(mix,tucker(2.9,[(0,8.5),(2.4,8.5),(2.9,6.5)],[(0,.25),(2.4,.9),(2.9,.8)]),5.4,.75)
add(mix,tucker(2.6,[(0,6.5),(2.6,6.5)],[(0,.6),(2.6,.6)]),8.3,.6)
add(mix,tucker(2.8,[(0,6.5),(.4,5),(1.0,8),(2.8,13)],[(0,.7),(.4,1.3),(2.8,1.5)]),10.9,.9)
add(mix,tucker(2.7,[(0,10),(2.7,10)],[(0,.8),(2.7,.8)]),13.7,.7); add(mix,tucker(3.6,[(0,6.5),(3.6,6)],[(0,.55),(3.6,.4)]),16.4,.6)
# Hupe, Kette strafft sich, Schlussakkord
for f in(311,392): t=tt(.5); add(mix,np.sign(np.sin(2*np.pi*f*t))*.25*np.minimum(1,t/.02)*np.minimum(1,(.5-t)/.05)*(np.floor(t/.22)%2==0),5.75,.45)
for k,f in enumerate((1130,1740,2590,3410)): t=tt(.6); add(mix,np.sin(2*np.pi*f*t)*np.exp(-t*(9+k*3)),11.42,.30)
for i in range(9): add(mix,noise(.05,3,90),11.05+i*.045,.5)
for f in(1568,2093,2637): t=tt(1.2); add(mix,np.sin(2*np.pi*f*t)*np.exp(-t*4),19.0+(f-1568)/9000,.16)
# Voegel auf dem Feld in den ruhigen Szenen
for t0 in(6.0,8.5,9.6,10.5,16.6,18.2,19.4):
    q=tt(.32); add(mix,np.sin(2*np.pi*np.cumsum(3400+700*np.sin(2*np.pi*11*q)+500*q)/SR)*np.exp(-q*5)*np.minimum(1,q/.02),t0,.05)
# Trommel und Bass, selbst komponiert; Pause zum Schluss fuer die Pointe
B=60/126
def kick(): t=tt(.3); return np.sin(2*np.pi*np.cumsum(45+110*np.exp(-t*35))/SR)*np.exp(-t*11)
def bass(m,d): t=tt(d); f=440*2**((m-69)/12); return lp(sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,9)),6)*np.exp(-t*3)*np.minimum(1,(d-t)/.02)
p=0;i=0
while p<18.9:
    full=10.9<=p<16.3; 
    if i%2==0 and (full or p<3.1 or i%4==0): add(mus,kick(),p,.75 if full else .5)
    if full and i%4==2: add(mus,noise(.18,3,20),p,.45)
    if full: add(mus,noise(.05,1,70),p+B/4,.12)
    if full or i%4==0: add(mus,bass([33,33,36,31][(i//8)%4],B/2 if full else B*1.5),p,.32 if full else .2)
    p+=B/2;i+=1
duck=1-.72*np.minimum(1,lp(np.abs(voice),4410)*12)
out=voice*1.05+(mix*.5+mus*.55)*duck; f=int(.05*SR); out[-f:]*=np.linspace(1,0,f); out=np.tanh(out*1.1)*.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
