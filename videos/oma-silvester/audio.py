import numpy as np, wave, json
SR=44100; T=48; N=SR*T; mix=np.zeros(N); mus=np.zeros(N); voice=np.zeros(N); rng=np.random.default_rng(2)
S=dict(b1=2.0,g1=4.0,b2=6.3,b3=11.1,g2=13.3,g3=19.6,g4=21.8,o1=26.0,b4=31.2,b5=32.2,b6=33.2,b7=34.4,g5=34.5,g6=40.8)
# Schnarchen: Start, Einatmen, Ausatmen
SN=[(0,.9,.9),(9.2,.9,.9),(16.7,1.1,.9),(38.8,.9,.9),(42.7,1.1,.9),(46.0,.95,.95)]
def add(b,x,t,g=1):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
env={}
for k,t in S.items():
    w=wave.open(f'l/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
    add(voice,x,t); f=SR//30
    e=[float(np.sqrt(np.mean(x[i:i+f]**2))) for i in range(0,len(x),f)]; m=max(e)
    env[k]=dict(t=t,d=len(x)/SR,e=[round(v/m,2) for v in e])
open('env.js','w').write('const ENV='+json.dumps(env)+',SN='+json.dumps(SN)+',DUR='+str(T))
def tt(d): return np.arange(int(d*SR))/SR
def sweep(a,b,d):
    t=tt(d); f=a*(b/a)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.01)*(1-t/d)
def noise(d,k=8,p=3):
    t=tt(d); return np.convolve(rng.normal(size=len(t)),np.ones(k)/k,'same')*np.exp(-t*p)
def bell(f,d=1.2,p=4):
    t=tt(d); return sum(np.sin(2*np.pi*f*r*t)*a for r,a in((1,1),(2.76,.4),(5.4,.2)))*np.exp(-t*p)
def snore(i,o):
    t=tt(i); f=62+22*t/i; ph=np.cumsum(f)/SR
    saw=2*(ph%1)-1; r=.5+.5*np.sin(2*np.pi*np.cumsum(24+6*t/i)/SR)
    a=(np.convolve(saw,np.ones(12)/12,'same')*.8+np.convolve(rng.normal(size=len(t)),np.ones(14)/14,'same')*1.3)*r**1.5*np.sin(np.pi*np.minimum(1,t/i*.55+.02))
    t=tt(o); e=np.sin(np.pi*t/o)**.7
    f=780-330*t/o+18*np.sin(2*np.pi*7*t); b=(np.sin(2*np.pi*np.cumsum(f)/SR)*.28+np.convolve(rng.normal(size=len(t)),np.ones(6)/6,'same')*.35)*e
    return np.concatenate([a*.9,b])
for t,i,o in SN: add(mix,snore(i,o),t,1.1)
for t in(7.2,7.7,8.2): add(mix,bell(310,.9,5),t,.75); add(mix,noise(.06,2,50),t,.8)
add(mix,sweep(900,250,.4),8.25,.3); add(mix,noise(.6,3,8),8.65,.9)
for i in range(6): add(mix,bell(1500+rng.integers(1500),.3,14),8.67+i*.05,.15)
t=tt(.7); h=np.sign(np.sin(2*np.pi*(330+25*np.sin(2*np.pi*22*t))*t))*.5+np.sin(2*np.pi*660*t)*.3
add(mix,np.convolve(h,np.ones(10)/10,'same')*np.minimum(1,t/.02)*np.minimum(1,(.7-t)/.08),15.6,.6)
add(mix,sweep(250,1100,1.0),16.8,.25); add(mix,sweep(1300,300,.4),17.85,.45)
add(mix,noise(.5,40,9),18.2,3); add(mix,sweep(160,45,.4),18.2,.9); add(mix,sweep(800,220,1.1),18.7,.2)
add(mix,bell(1760,.8,5),25.5,.45); add(mix,bell(2637,.8,5),25.58,.35); add(mix,sweep(90,400,.35),25.75,.5)
for a in(28.5,29.6): add(mix,noise(1.0,14,1.2)*np.sin(np.pi*tt(1.0)),a,1.3); add(mix,sweep(140,480,.9),a,.3)
for a,f in((31.2,523),(32.2,523),(33.2,523)): add(mix,bell(f,.6,7),a-.05,.3)
def boom(t,g=1):
    add(mix,sweep(500,1500,.45),t-.45,.12*g); add(mix,noise(.9,30,5),t,2.4*g); add(mix,sweep(120,40,.5),t,.7*g)
    for i in range(14): add(mix,noise(.03,2,90),t+.25+rng.random()*.7,.4*g)
for t,g in((34.1,1),(34.7,.6),(35.2,.7),(36.0,1),(36.9,.5),(37.6,.6),(44.6,1.2),(45.4,.5)): boom(t,g)
add(mix,sweep(300,2200,.75),43.85,.5); add(mix,sweep(500,300,.12),45.3,.5)
def pluck(m,d=.6,k=5):
    t=tt(d); f=440*2**((m-69)/12); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.exp(-t*k)*np.minimum(1,t/.004)
def play(mel,a,b,bpm,g=.3,bass=None,tr=0):
    q=60/bpm;p=a;i=0
    while p<b-.1:
        m,d=mel[i%len(mel)]
        if m: add(mus,pluck(m+tr,max(.5,d*q*1.3),3.5),p,g)
        p+=d*q;i+=1
    if bass:
        p=a;n=0
        while p<b-.1: add(mus,pluck(bass[n%len(bass)]+tr,.5,5),p,g*1.1); p+=q;n+=1
# Brahms, Wiegenlied und Auld Lang Syne: beide gemeinfrei
wieg=[(69,.5),(69,.5),(72,1.5),(69,.5),(69,1),(72,1),(0,1),(69,.5),(72,.5),(77,1),(76,1.5),(74,.5),(74,1),(72,1),(67,.5),(69,.5),(70,1),(67,1),(67,.5),(69,.5),(70,1),(0,1),(67,.5),(70,.5),(76,.5),(74,.5),(72,1),(76,1),(77,2)]
b3=[53,60,60]
play(wieg,.2,7.1,120,.26,b3); play(wieg,9.4,15.4,120,.26,b3); play(wieg,19.4,25.2,84,.2,b3)
gal=[(72,.5),(72,.25),(72,.25),(77,.5),(79,.5),(81,.5),(77,.5),(74,.5),(76,.5)]
play(gal,28.4,30.6,190,.34,[53,60])
auld=[(60,1),(65,1.5),(65,.5),(65,1),(69,1),(67,1.5),(65,.5),(67,1),(69,1),(65,1.5),(65,.5),(69,1),(72,1),(74,3),(74,1),(72,1.5),(69,.5),(69,1),(65,1),(67,1.5),(65,.5),(67,1),(69,1),(65,1.5),(62,.5),(62,1),(60,1),(65,3)]
play(auld,34.2,40.6,150,.34,[53,60,57,60],0); play(auld,44.7,47.4,170,.34,[53,60,57,60])
duck=1-.6*np.minimum(1,np.convolve(np.abs(voice),np.ones(4410)/4410,'same')*12)
out=voice+(mix*.5+mus*.6)*duck; f=int(.05*SR); out[-f:]*=np.linspace(1,0,f); out=np.tanh(out*1.1)*.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
