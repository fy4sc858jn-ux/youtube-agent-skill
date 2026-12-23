import numpy as np, wave, json
SR=44100; T=26; N=SR*T; mix=np.zeros(N); mus=np.zeros(N); voice=np.zeros(N); rng=np.random.default_rng(5)
S=dict(b1=2.5,g1=4.9,o1=8.4,g2=15.2,b2=17.3,o2=19.4,g3=22.3)
def add(b,x,t,g=1):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def sweep(a,b,d):
    t=tt(d); f=a*(b/a)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.01)*(1-t/d)
def noise(d,k=8,p=3): return np.convolve(rng.normal(size=int(d*SR)),np.ones(k)/k,'same')*np.exp(-tt(d)*p)
def bell(f,d=1.2,p=4):
    t=tt(d); return sum(np.sin(2*np.pi*f*r*t)*a for r,a in((1,1),(2.76,.4),(5.4,.2)))*np.exp(-t*p)
def beep(f,d): 
    t=tt(d); return np.sin(2*np.pi*f*t)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.01)
def horn(d,f=415):
    t=tt(d); x=sum(np.sign(np.sin(2*np.pi*q*t)) for q in(f,f*1.26)); return np.convolve(x,np.ones(14)/14,'same')*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)
env={}
for k,t in S.items():
    w=wave.open(f'l/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; add(voice,x,t)
    f=SR//30; e=[float(np.sqrt(np.mean(x[i:i+f]**2))) for i in range(0,len(x),f)]; m=max(e)
    env[k]=dict(t=t,d=len(x)/SR,e=[round(v/m,2) for v in e])
open('env.js','w').write('const ENV='+json.dumps(env))
# Parkpiepser wird schneller, dann BONK
for a,b in((.05,.9),(1.15,2.0),(3.55,4.3)):
    p=a
    while p<b: add(mix,beep(1250,.06),p,.4); p+=max(.075,(b-p)*.3)
    add(mix,noise(.35,28,12),b,2.6); add(mix,bell(210,.5,9),b,.5)
for a,d in((7.5,.2),(7.8,.45)): add(mix,horn(d,620),a,.28)
add(mix,noise(.9,20,1.5),9.75,.9)
for i in range(3): add(mix,sweep(70,260+i*90,.28),10.25+i*.27,.6); add(mix,noise(.25,40,6),10.25+i*.27,1.6)
add(mix,noise(.7,12,2.5),11.05,2.2); add(mix,sweep(200,1200,.55),11.05,.35); t=tt(.5); add(mix,np.sin(2*np.pi*(1500+260*np.sin(2*np.pi*31*t))*t)*np.exp(-t*3),11.0,.15)
for i in range(4): add(mix,noise(.4,16,3)*np.sin(np.pi*tt(.4)/.4),11.7+i*.5,.9)
add(mix,sweep(420,110,.12),13.8,.9); add(mix,noise(.3,45,12),13.8,3); add(mix,bell(1568,1.5,3),14.0,.45)
for i in range(3): add(mix,sweep(350+i*90,900+i*120,.12),14.65+i*.12,.35)
add(mix,noise(1.7,3,.7)*(.6+.4*np.sin(2*np.pi*9*tt(1.7))),14.9,.35)
for i in range(5): add(mix,beep(4300,.03),21.45+i*.055,.1); add(mix,beep(4300,.03),21.95+i*.055,.1)
add(mix,sweep(1500,2300,.12),23.95,.3); add(mix,noise(.08,4,40),24.05,1)
for i,f in enumerate((392,370,349,330)): add(mix,horn(.22 if i<3 else .7,f/2),24.25+i*.25,.22)
def pluck(m,d=.5,k=6):
    t=tt(d); f=440*2**((m-69)/12); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.exp(-t*k)*np.minimum(1,t/.004)
def string(m,d):
    t=tt(d); f=440*2**((m-69)/12)*(1+.004*np.sin(2*np.pi*5.5*t)); p=np.cumsum(f)/SR
    return sum(np.sin(2*np.pi*p*h)/h**1.6 for h in range(1,7))*np.minimum(1,t/.05)*np.minimum(1,(t[-1]-t)/.08+.001)
# Beethoven, Fuer Elise; Strauss, Donauwalzer: beide gemeinfrei
el=[76,75,76,75,76,71,74,72,69,0,60,64,69,71,0,64,68,71,72,0]
def elise(a,b,q=.2,g=.26):
    p=a;i=0
    while p<b-.1:
        m=el[i%len(el)]
        if m: add(mus,pluck(m,.7,4.5),p,g)
        if i%6==2: add(mus,pluck(45 if i%12<6 else 40,.8,4),p,g)
        p+=q;i+=1
elise(.1,7.3); elise(17.1,21.2,.23,.2)
q=.3; p=11.55
for m,d in((62,1),(66,1),(69,1),(69,2),(81,1),(81,2)): add(mus,string(m,d*q+.12),p,.3); add(mus,pluck(m+12,.5),p,.12); p+=d*q
for i in range(8): add(mus,pluck((38,57,62)[i%3],.5,6),11.55+i*q,.3)
for m in(62,66,69,74): add(mus,string(m,.9),13.98,.16)
duck=1-.62*np.minimum(1,np.convolve(np.abs(voice),np.ones(4410)/4410,'same')*12)
out=voice+(mix*.5+mus*.6)*duck; f=int(.03*SR); out[-f:]*=np.linspace(1,0,f); out=np.tanh(out*1.1)*.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
