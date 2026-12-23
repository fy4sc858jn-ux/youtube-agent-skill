import numpy as np, wave, json
SR=44100; T=25; N=SR*T; mix=np.zeros(N); mus=np.zeros(N); voice=np.zeros(N); rng=np.random.default_rng(4)
S=dict(b1=1.1,g1=4.8,o1=6.9,b2=12.3,g2=15.7,o2=18.2,b3=21.45)
def add(b,x,t,g=1):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def sweep(a,b,d):
    t=tt(d); f=a*(b/a)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.01)*(1-t/d)
def noise(d,k=8,p=3): return np.convolve(rng.normal(size=int(d*SR)),np.ones(k)/k,'same')*np.exp(-tt(d)*p)
def bell(f,d=1.2,p=4):
    t=tt(d); return sum(np.sin(2*np.pi*f*r*t)*a for r,a in((1,1),(2.76,.4),(5.4,.2)))*np.exp(-t*p)
env={}
for k,t in S.items():
    w=wave.open(f'l/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; add(voice,x,t)
    f=SR//30; e=[float(np.sqrt(np.mean(x[i:i+f]**2))) for i in range(0,len(x),f)]; m=max(e)
    env[k]=dict(t=t,d=len(x)/SR,e=[round(v/m,2) for v in e])
open('env.js','w').write('const ENV='+json.dumps(env))
def horn(d,f=415):
    t=tt(d); x=sum(np.sign(np.sin(2*np.pi*q*t)) for q in(f,f*1.26)); return np.convolve(x,np.ones(14)/14,'same')*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)
for a,d in((.05,.22),(.38,.42),(3.0,.18),(3.3,.18),(3.6,.5),(23.0,.2),(23.35,.2),(23.9,.75)): add(mix,horn(d),a,.3)
def tuck(a,b,r,g):   # Traktor: tuckern
    p=a
    while p<b: add(mix,noise(.12,45,32),p,2.6*g); add(mix,sweep(95,48,.1),p,.5*g); p+=1/r
tuck(0,4.4,7,.7); tuck(4.4,9.6,7,.35); tuck(17.6,25,6,.6); tuck(9.6,10.3,18,1)
add(mix,bell(900,.2,20),9.0,.6); add(mix,noise(.05,3,60),9.0,1)
add(mix,sweep(80,900,.8),9.6,.45); add(mix,noise(1.8,18,1.5),10.25,2.6); add(mix,sweep(900,90,1.3),10.3,.4)
for a in(10.75,11.0,11.2,11.38,11.55,11.75,11.95): add(mix,noise(.25,30,16),a,2.4); add(mix,bell(180+rng.integers(160),.4,10),a,.5)
add(mix,sweep(700,180,.5),12.0,.25)
add(mix,sweep(120,1300,.55),14.1,.35); add(mix,noise(1,16,2.5),14.6,2.2); add(mix,sweep(1300,140,.8),14.68,.35)
add(mix,noise(.12,2,30),14.68,1.2); add(mix,sweep(3000,6000,.5),14.75,.12); add(mix,noise(.05,3,50),15.0,.7)
def pluck(m,d=.5,k=6):
    t=tt(d); f=440*2**((m-69)/12); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.exp(-t*k)*np.minimum(1,t/.004)
def song(mel,a,b,bpm,g,bass,tr=0):
    q=60/bpm; p=a; i=0
    while p<b-.1:
        m,d=mel[i%len(mel)]; add(mus,pluck(m+tr,max(.35,d*q)),p,g); p+=d*q; i+=1
    p=a; n=0
    while p<b-.1:
        r=bass[(n//4)%len(bass)]+tr; add(mus,pluck(r if n%2==0 else r+7,.4,6),p,g*1.1); add(mus,noise(.05,2,70),p+q/2,g*.4); p+=q; n+=1
# Alle meine Entchen und Rossini, Wilhelm Tell: beide gemeinfrei
ent=[(60,.5),(62,.5),(64,.5),(65,.5),(67,1),(67,1),(69,.5),(69,.5),(69,.5),(69,.5),(67,2),(69,.5),(69,.5),(69,.5),(69,.5),(67,2),(65,.5),(65,.5),(65,.5),(65,.5),(64,1),(64,1),(62,.5),(62,.5),(62,.5),(62,.5),(60,2)]
tell=[(67,.25),(67,.25),(67,.5),(67,.25),(67,.25),(67,.5),(67,.25),(67,.25),(72,.5),(74,.5),(76,.5),(67,.25),(67,.25),(67,.5),(67,.25),(67,.25),(72,.5),(76,.25),(76,.25),(74,.5),(71,.5),(67,.5)]
song(ent,.05,6.7,104,.28,[48,53,48,43]); song(tell,10.3,14.95,164,.36,[48,48,48,43],5); song(ent,17.7,24.9,96,.28,[48,53,48,43])
duck=1-.62*np.minimum(1,np.convolve(np.abs(voice),np.ones(4410)/4410,'same')*12)
out=voice+(mix*.5+mus*.6)*duck; f=int(.03*SR); out[-f:]*=np.linspace(1,0,f); out=np.tanh(out*1.1)*.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
