# Ton: Stimmen, V8-Motor nach echter Drehzahl, Vorbeifahrten, Feuerwerk, Musik (Rossini "Wilhelm Tell", gemeinfrei, selbst gespielt).
import numpy as np, wave, json
SR=44100; T=31.6; N=int(SR*T); mix=np.zeros(N); mus=np.zeros(N); voice=np.zeros(N); rng=np.random.default_rng(4); FAHRT,HALT,NULL=21.2,23.1,27.0
S=dict(g1=3.2,o1=5.05,o2=7.6,b1=17.15,g2=19.5,o3=23.75,g3=27.55,o4=29.5)
def add(b,x,t,g=1):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def glatt(x,k): return np.convolve(x,np.ones(k)/k,'same')
def noise(d,k=8,p=3): return glatt(rng.normal(size=int(d*SR)),k)*np.exp(-tt(d)*p)
def bell(f,d=1.2,p=4): t=tt(d); return sum(np.sin(2*np.pi*f*r*t)*a for r,a in((1,1),(2.0,.5),(2.76,.4),(5.4,.2)))*np.exp(-t*p)
env={}
for k,t in S.items():
    w=wave.open(f'l/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; add(voice,x,t); f=SR//30; e=[float(np.sqrt(np.mean(x[i:i+f]**2))) for i in range(0,len(x),f)]; m=max(e); env[k]=dict(t=t,d=len(x)/SR,e=[round(v/m,2) for v in e]); print(k,t,round(t+len(x)/SR,2))
open('env.js','w').write('const ENV='+json.dumps(env))
# Motor: Tempo wie in film.js, Gaenge mit Schaltpausen
t=np.arange(N)/SR; ss=lambda u:u*u*(3-2*u); K=[(0,212),(3,205),(7.6,192),(8.2,196),(13,250),(16,278),(19.5,300),(FAHRT,304)]; v=np.interp(t,*zip(*K))
for(a,b),(c,d) in zip(K,K[1:]): m=(t>=a)&(t<c); v[m]=b+(d-b)*ss((t[m]-a)/(c-a))
u=np.clip((t-FAHRT)/(HALT-FAHRT),0,1); v=np.where(t>FAHRT,120*(1-u),v); gang=np.select([v<70,v<150,v<228,v<272],[95,165,250,300],345); gang=np.where((t>7.7)&(t<9.05),222,gang); rpm=np.maximum(850,v/gang*6700); rpm=glatt(rpm,2600); rpm[:1500]=rpm[1500]; f0=rpm/60*4; ph=2*np.pi*np.cumsum(f0)/SR
zug=np.interp(t,[0,3,3.05,7.5,7.6,9.7,19.5,FAHRT,FAHRT+.2,HALT,HALT+.4,HALT+.6],[.9,.9,.35,.35,1,.85,1,1,.4,.25,.10,0]); mot=sum(np.sin(ph*k/2+k*1.3)*a for k,a in((1,.8),(2,1),(3,.5),(4,.55),(6,.3),(8,.2),(10,.12))); mot=np.tanh(mot*1.5*(1+.25*glatt(rng.normal(size=N),30)*3))*zug; mix+=glatt(mot,7)*.30
wind=glatt(rng.normal(size=N),14); mix+=wind*np.clip((v-60)/250,0,1)*np.where((t>3)&(t<7.55),.25,.6)*.55
for a in(7.75,9.05,12.25,15.35,19.05): add(mix,noise(.16,10,22),a,1.5); add(mix,noise(.09,24,30),a+.09,2.2)     # Fehlzuendung beim Schalten
def vorbei(d=.9,k=20):
    x=tt(d); h=np.exp(-((x-d*.42)/.13)**2); q=glatt(rng.normal(size=len(x)),k)*h; f=np.where(x<d*.42,190,135); return q*2.6+np.sin(2*np.pi*np.cumsum(f)/SR)*h*.28
for a in(.75,2.25,2.6,10.3,11.8,12.0,13.6,15.1,16.95,18.45,20.4): add(mix,vorbei(),a-.38,.62)
for a in(2.15,12.1,15.2): x=tt(.7); add(mix,sum(np.sign(np.sin(2*np.pi*q*x)) for q in(233,277))*np.minimum(1,x/.03)*np.exp(-x*2.4),a,.07)
for i in range(4): x=tt(.42); add(mix,np.sin(2*np.pi*(440 if i%2 else 587)*x)*np.minimum(1,x/.02)*np.minimum(1,(.42-x)/.03)*np.exp(-abs(18.5+i*.0-18.5-i*.42)*0),17.9+i*.42,.06)   # Martinshorn
for i in range(3): add(mix,bell(1050,.16,22),3.05+i*.5,.22)
x=tt(1.45); q=np.sin(2*np.pi*np.cumsum(1150-260*x+60*np.sin(2*np.pi*27*x))/SR); add(mix,(np.tanh(q*2)*.5+noise(1.45,2,.1)*.25)*np.minimum(1,x/.12)*np.minimum(1,(1.45-x)/.1),FAHRT+.42,.26)
add(mix,noise(.3,40,14),HALT-.1,2.5); add(mix,bell(1568,.5,8),23.55,.25); add(mix,bell(2093,.5,8),23.67,.22)
for i in range(3): add(mix,bell(880,.14,16),24.0+i,.10)
for i in range(4): add(mix,bell(294,3.2,1.2),NULL+i*1.15,.30)
def bumm(g,a): add(mix,noise(.8,60,6),a,6*g); x=tt(.3); add(mix,np.sin(2*np.pi*(55*x+(1-np.exp(-x*20))*2.2))*np.exp(-x*11),a,.8*g); add(mix,noise(.7,3,5)*(rng.random(int(.7*SR))>.985)*3,a+.18,.8*g)
bumm(1,NULL); a=NULL+.2
while a<T-.4: bumm(.28+.3*rng.random(),a); a+=.16+.26*rng.random()
for a in np.arange(.4,21,1.7): add(mix,noise(.6,80,7),a,1.0)
# Musik
def note(m,d=.3,k=6): x=tt(d); f=440*2**((m-69)/12); return(np.sin(2*np.pi*f*x)+.55*np.sin(4*np.pi*f*x)+.35*np.sin(6*np.pi*f*x)+.18*np.sin(8*np.pi*f*x))*np.exp(-x*k)*np.minimum(1,x/.004)
kick=lambda:np.sin(2*np.pi*(48*tt(.2)+(1-np.exp(-tt(.2)*40))*3.5))*np.exp(-tt(.2)*13); sn=lambda:noise(.14,2,26)
tell=[(67,.25),(67,.25),(67,.5),(67,.25),(67,.25),(67,.5),(67,.25),(67,.25),(72,.5),(74,.5),(76,.5),(67,.25),(67,.25),(67,.5),(67,.25),(67,.25),(72,.5),(76,.25),(76,.25),(74,.5),(71,.5),(67,.5)]
def lied(a,b,bpm,g,tr=0,dr=1):
    q=60/bpm; p=a; i=0
    while p<b-.05: m,d=tell[i%len(tell)]; add(mus,note(m+tr,max(.16,d*q*1.2),7),p,g); add(mus,note(m+tr+12,max(.14,d*q),10),p,g*.35); p+=d*q; i+=1
    p=a; n=0
    while p<b-.05:
        r=[48,48,48,43][(n//4)%4]+tr; add(mus,note(r-12,.3,7),p,g*1.5); add(mus,note(r+4,.12,16),p+q/2,g*.6); add(mus,note(r+7,.12,16),p+q/2,g*.6)
        if dr: add(mus,kick(),p,g*2.6); add(mus,sn(),p+q/2,g*1.5); add(mus,noise(.03,2,90),p+q/4,g*.6); add(mus,noise(.03,2,90),p+q*.75,g*.6)
        p+=q; n+=1
lied(0,2.95,160,.22); 
for i in range(9): add(mus,note([45,45,48,45,45,51,45,45,44][i],.3,6),3.05+i*.5,.40); add(mus,noise(.04,2,60),3.3+i*.5,.25)
lied(7.55,15.7,164,.22); lied(15.7,FAHRT,172,.23,2)
for i in range(8): add(mus,note(60,.09,30),23.5+i*.45,.22)                       # Ticken
lied(NULL+.05,T-.05,150,.17,5)
duck=1-.62*np.minimum(1,glatt(np.abs(voice),4410)*12); out=voice*1.05+(mix*.50+mus*.75)*duck; f=int(.05*SR); out[-f:]*=np.linspace(1,0,f); assert np.isfinite(out).all(); out=np.tanh(out*1.05)*.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
