import numpy as np, wave, json
SR=44100; T=24; N=SR*T; mix=np.zeros(N); mus=np.zeros(N); voice=np.zeros(N); rng=np.random.default_rng(3)
S=dict(b1=.6,g1=4.0,o1=7.3,o1b=7.33,o1c=7.27,o2=9.7,b2=13.3,g2=14.9,o3=19.5)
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
    w=wave.open(f'l/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
    f=SR//30; e=[float(np.sqrt(np.mean(x[i:i+f]**2))) for i in range(0,len(x),f)]; m=max(e)
    env[k]=dict(t=t,d=len(x)/SR,e=[round(v/m,2) for v in e])
    if k=='o2':  # Megafon: nur Mitten, uebersteuert, kurzes Echo
        F=np.fft.rfft(x); h=np.fft.rfftfreq(len(x),1/SR); F[(h<450)|(h>3200)]=0; x=np.tanh(np.fft.irfft(F,len(x))*5)*.5; add(voice,x,t+.13,.3)
    add(voice,x,t,.6 if k in('o1b','o1c') else 1)
open('env.js','w').write('const ENV='+json.dumps(env))
for a in(.2,1.9,2.5): # Vogel
    for i in range(3): add(mix,sweep(2600+i*250,3500,.09),a+i*.12,.1)
add(mix,bell(2093,1.6,3),3.0,.55)
add(mix,sweep(220,70,.7),3.75,.5)
for i in range(12): add(mix,sweep(350+i*30,900+i*40,.1),6.05+i*.085,.4)
t=tt(7.4); sir=np.sin(2*np.pi*np.cumsum(620+240*np.sin(2*np.pi*.75*t))/SR); add(mix,sir*np.minimum(1,t/.1)*np.minimum(1,(7.4-t)/.5),5.75,.16)
add(mix,noise(.5,40,8),7.25,2)
t=tt(8.3); rot=np.convolve(rng.normal(size=len(t)),np.ones(50)/50,'same')*(.5+.5*np.sin(2*np.pi*13*t))**3
add(mix,rot*np.minimum(1,t/.4)*np.where(t<4.1,1,.45)*np.minimum(1,(8.3-t)/.3),8.8,3.2)
add(mix,noise(.12,6,30),13.25,.9); add(mix,bell(240,.4,10),13.25,.4)
add(mix,sweep(300,800,.15),15.0,.2)
for i in range(3): add(mix,sweep(2600+i*250,3500,.09),17.5+i*.12,.1)
add(mix,noise(1.0,40,4),18.7,4); add(mix,sweep(140,40,.6),18.7,1)
t=tt(5.1); dr=np.convolve(rng.normal(size=len(t)),np.ones(9)/9,'same')*np.exp(-((t*27)%1)*5)*2.2+np.sign(np.sin(2*np.pi*54*t))*.25*np.exp(-((t*27)%1)*3)
g=np.where((t>.7)&(t<2.75),.3,1); add(mix,dr*np.convolve(g,np.ones(2000)/2000,'same'),18.9,.75)
def pluck(m,d=.6,k=4):
    t=tt(d); f=440*2**((m-69)/12); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*k)*np.minimum(1,t/.01)
def brass(m,d):
    t=tt(d*.95); f=440*2**((m-69)/12)*(1+.004*np.sin(2*np.pi*5*t)); p=np.cumsum(f)/SR
    x=sum(np.sin(2*np.pi*p*h)/h**1.1 for h in range(1,9)); return x*np.minimum(1,t/.02)*np.minimum(1,(t[-1]-t)/.04+.001)
# Grieg, Morgenstimmung und Wagner, Walkuerenritt: beide gemeinfrei
def morgen(a,b,q=.24):
    p=a
    for m in(71,68,66,64,66,68,71,68,66,64,66,68,71,68,71,73,68,73,71,68,66,64):
        if p>=b: break
        add(mus,pluck(m+5,1.0,3),p,.3); p+=q
    for i,x in enumerate(np.arange(a,b,q*6)): add(mus,pluck(52+5,1.4,2),x,.25)
morgen(.1,2.9); morgen(17.35,18.7)
p=6.1; q=.185
W=[(59,1.5),(54,.5),(59,1),(62,3),(59,3),(62,1.5),(59,.5),(62,1),(66,3),(62,3),(66,1.5),(62,.5),(66,1),(69,3),(57,3),(62,1.5),(57,.5),(62,1),(66,6)]
i=0
while p<16.9:
    m,d=W[i%len(W)]; add(mus,brass(m,d*q)+.6*brass(m-12,d*q),p,.2); p+=d*q; i+=1
duck=1-.65*np.minimum(1,np.convolve(np.abs(voice),np.ones(4410)/4410,'same')*12)
out=voice+(mix*.5+mus*.6)*duck; out[int(3.6*SR):int(3.74*SR)]*=.2; f=int(.03*SR); out[-f:]*=np.linspace(1,0,f); out=np.tanh(out*1.1)*.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
