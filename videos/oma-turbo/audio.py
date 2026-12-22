import numpy as np, wave, json
SR=44100; T=41; N=SR*T; mix=np.zeros(N); mus=np.zeros(N); rng=np.random.default_rng(1)
S=dict(a1=.5,a2=4.8,g1=7.5,a3=9.2,a4=12.4,o1=14.4,a5=17.0,o2=21.6,a6=25.5,g2=27.6,o3=31.0,g3=35.2)
def add(b,x,t,g=1):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
env={}; voice=np.zeros(N)
for k,t in S.items():
    w=wave.open(f'l/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
    add(voice,x,t); f=SR//30
    e=[float(np.sqrt(np.mean(x[i:i+f]**2))) for i in range(0,len(x),f)]; m=max(e)
    env[k]=dict(t=t,d=len(x)/SR,e=[round(v/m,2) for v in e])
open('env.js','w').write('const ENV='+json.dumps(env))
def tt(d): return np.arange(int(d*SR))/SR
def sweep(a,b,d): 
    t=tt(d); f=a*(b/a)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.01)*(1-t/d)
def noise(d,k=8,p=3): 
    t=tt(d); return np.convolve(rng.normal(size=len(t)),np.ones(k)/k,'same')*np.exp(-t*p)
def bell(f,d=1.2):
    t=tt(d); return sum(np.sin(2*np.pi*f*r*t)*a for r,a in((1,1),(2.76,.4),(5.4,.2)))*np.exp(-t*4)
add(mix,sweep(180,420,.5),4.2,.25)            # fridge creak
add(mix,sweep(300,900,.18),7.3,.4)            # pop
for i in range(4): add(mix,noise(.05,3,60),8.95+i*.25*3/3,.5)
add(mix,sweep(900,120,.5),9.0,.25)
t=12.1
while t<18.4: add(mix,noise(.09,30,35),t,1.0); t+=.17
add(mix,noise(1.6,14,1.2)*np.sin(np.pi*tt(1.6)/1.6),14.9,1.0)   # whoosh
add(mix,sweep(140,420,1.2),14.9,.25)
add(mix,sweep(500,200,.4),19.6,.2)            # door slides
add(mix,noise(.5,40,9),20.2,3); add(mix,sweep(160,45,.4),20.2,.9)
add(mix,sweep(900,250,1.0),20.5,.2)           # slide down glass
add(mix,bell(784),30.0,.3); add(mix,bell(622),30.4,.3)
for i,f in enumerate((784,988,1175,1568)): add(mix,bell(f),36.7+i*.11,.2)
# Jingle Bells (gemeinfrei)
E_,D,C,G,F=76,74,72,79,77
mel=[(E_,1),(E_,1),(E_,2),(E_,1),(E_,1),(E_,2),(E_,1),(G,1),(C,1.5),(D,.5),(E_,4),
 (F,1),(F,1),(F,1.5),(F,.5),(F,1),(E_,1),(E_,1),(E_,.5),(E_,.5),(E_,1),(D,1),(D,1),(E_,1),(D,2),(G,2)]
bass=[48,48,48,48,53,48,50,55]
def pluck(m,d=.5,k=7):
    t=tt(d); f=440*2**((m-69)/12); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.exp(-t*k)*np.minimum(1,t/.004)
def song(a,b,bpm,tr=0,g=1):
    q=60/bpm; p=a; i=0
    while p<b-.1:
        m,d=mel[i%len(mel)]; add(mus,pluck(m+tr),p,.3*g); p+=d*q; i+=1
    p=a;n=0
    while p<b-.1:
        r=bass[(n//4)%8]+tr; add(mus,pluck(r if n%2==0 else r+12,.4,6),p,.35*g); add(mus,noise(.05,2,70),p+q/2,.12*g); p+=q; n+=1
song(0,8.8,150); song(12.0,19.9,290,3,1.1); song(24.8,29.8,95,-5,.7); song(34.4,40.0,170,0,1.1)
fade=np.ones(N); fade[-SR:]=np.linspace(1,0,SR)
duck=1-.6*np.minimum(1,np.convolve(np.abs(voice),np.ones(4410)/4410,'same')*12)
out=(voice*1.0+mix*.55+mus*.55*duck)*fade; out=np.tanh(out*1.1)*.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
