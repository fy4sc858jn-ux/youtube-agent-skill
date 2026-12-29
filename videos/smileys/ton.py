# Eigene Musik (kein fremdes Material): froehlicher Dance-Track, 32 Schlaege bis zum BOOM, dann der Drop. Dazu leise Geraeusche.
from kern import *
from bild import BI,N,XX,T1,TB,HK,F,CV,FS,BEAT,GES
rng=np.random.default_rng(1); S16=BEAT/4; o=np.zeros(int(GES/FPS*SR)+SR); mus=np.zeros_like(o); bas=np.zeros_like(o); boom=32*BEAT; hz=lambda s:440*2**(s/12)
def huell(d,a=.004,ab=6.,loslassen=.02): t=tt(d); return np.minimum(1,t/a)*np.exp(-t*ab)*np.minimum(1,(d-t)/loslassen)
def saege(f,d,hell=14): t=tt(d); return sum(np.sin(2*np.pi*f*h*t+h)/h*np.exp(-t*h*.55) for h in range(1,hell) if f*h<14000)
def pfeif(s,d): t=tt(d); f=hz(s); q=2*np.pi*f*t+.35*np.minimum(1,t/.12)*np.sin(2*np.pi*5.5*t); return (np.sin(q)+.32*np.sin(3*q)+.18*np.sin(5*q)+.25*np.sin(2*q))*np.minimum(1,t/.006)*np.exp(-t*3.2)*np.minimum(1,(d-t)/.03)      # Melodie
def zupfer(s,d=.22): return saege(hz(s),d,10)*huell(d,.003,13)
def kick(): t=tt(.32); return np.tanh(1.8*np.sin(2*np.pi*(48*t+(1-np.exp(-t*34))*4.6)))*np.exp(-t*8.5)+.25*rng.normal(size=len(t))*np.exp(-t*400)
def klatsch(): t=tt(.22); n=rng.normal(size=len(t)); n=n-tief(n,14); return tief(n,3)*(np.exp(-t*22)+.6*np.exp(-np.maximum(0,t-.012)*60)*(t>.012))
def hut(d=.05): t=tt(d); n=rng.normal(size=len(t)); return (n-tief(n,4))*np.exp(-t*(70 if d<.1 else 16))
AK=[(0,(0,3,7)),(-4,(-4,0,3)),(-9,(-5,-2,3)),(-2,(-2,2,5))]            # Am F C G
ME=[[12,None,None,12,None,None,10,None,7,None,10,None,12,None,None,None],[8,None,None,8,None,None,7,None,5,None,7,None,8,None,None,None],[7,None,None,7,None,None,10,None,12,None,10,None,7,None,3,None],[5,None,None,5,None,7,None,10,None,None,7,None,5,None,2,None]]
schlaege=[]
def takte(b,voll,mel,bass=1,trommel=1):
    """Takt b (0 = Anfang): voll 0..1, mel = Lautstaerke der Melodie"""
    a=b*4*BEAT; gr,ak=AK[b%4]
    for i in range(16):
        t=a+i*S16
        if trommel and i%4==0: add(mus,kick(),t,.80); schlaege.append(t)
        if trommel and i in(4,12) and voll>.3: add(mus,klatsch(),t,.55)
        if voll>.2 and i%4==2: add(mus,hut(.14),t,.17)
        if voll>.6: add(mus,hut(),t,.09 if i%2 else .05)
        if bass and i%4!=0: add(bas,np.tanh(1.6*saege(hz(gr-24+(12 if i%4==3 else 0)),S16*.95,9))*huell(S16*.95,.004,5),t,.36)
        if voll>.5 and i in(0,3,6,10,13): [add(bas,saege(hz(s),.24,9)*huell(.24,.004,8),t,.085) for s in ak+(ak[0]+12,)]
        if voll>.15: add(bas,zupfer(ak[(i*2)%3]+12*(1+(i%4==3))),t,.055+.05*voll)
        s=ME[b%4][i]
        if s is not None and mel:
            d=next((j for j in range(1,16) if i+j>15 or ME[b%4][i+j] is not None),1)*S16*.96
            add(bas,pfeif(s,max(.14,min(d,.55))),t,.27*mel); voll>.8 and add(bas,pfeif(s+12,max(.14,min(d,.4))),t,.09*mel)
# Takt 0: Aufhaenger
for i in range(4): add(mus,kick(),i*BEAT,.8); schlaege.append(i*BEAT)
t=tt(BEAT); add(o,(tief(rng.normal(size=len(t)),5)*1.2+np.sin(2*np.pi*np.cumsum(200+900*(t/BEAT)**2)/SR)*.3)*(t/BEAT)**2,0,.8)
add(o,knall(rng,1.1),BEAT,.75)
for i,s in enumerate((0,3,7,12)): add(bas,pfeif(s,.4),BEAT+i*S16,.26)
for i in(9,10,12,13,14,15): add(bas,pfeif((12,10,7,10,12,15)[(9,10,12,13,14,15).index(i)],.14),i*S16,.24); i>11 and add(mus,klatsch(),i*S16,.35)
takte(1,.25,.75); takte(2,.45,.85); takte(3,.65,.95); takte(4,.7,1.); takte(5,.85,1.); takte(6,1.,1.)
a=28*BEAT                                                              # Takt 7: Trommelwirbel, Riser, eine Zaehlzeit Stille
for i in range(12):
    add(mus,klatsch(),a+i*S16,.18+.035*i); add(bas,zupfer(12+i,.16),a+i*S16,.10+.012*i)
    if i>7: add(mus,klatsch(),a+(i+.5)*S16,.30+.02*i)
for i in range(3): add(mus,kick(),a+i*BEAT,.7)
t=tt(3*BEAT); e=t/t[-1]; add(o,(tief(rng.normal(size=len(t)),3)*.35+np.sin(2*np.pi*np.cumsum(180+1500*e**2)/SR)*.16)*e**1.5*np.minimum(1,(t[-1]-t)/.02),a,1)
for i,s in enumerate((12,12)): add(bas,pfeif(s-5+5*i,.13),a+(13+1.5*i)*S16,.20)
takte(8,1.,1.15); takte(9,1.,1.15)
takte(10,1.,1.15)                                      # Drop: drei Takte
e_=boom+12*BEAT; [add(bas,pfeif(s,.5),e_,.22) for s in(0,7,12)]; add(mus,kick(),e_,.8)
pump=np.ones_like(o)                                                   # Pumpen: Begleitung weicht dem Kick aus
for t0 in schlaege: i=int(t0*SR); k=min(len(o)-i,int(.26*SR)); k>0 and pump.__setitem__(slice(i,i+k),np.minimum(pump[i:i+k],.30+.70*(np.arange(k)/(.26*SR))**1.1))
h=HK/FPS; last=-1                                                      # Geraeusche: Plopp bei jeder Teilung, in der Tonart
for tx,x,y in XX:
    t0=tx+h; n=N[min(FS-1,int(tx*FPS))]
    if t0-last>=max(.035,.10-n/6000): last=t0; k=int(rng.integers(5,14)); t=tt(.10); f=note(k); add(o,np.sin(2*np.pi*np.cumsum(f*(.6+7*t))/SR)*np.exp(-t*32)*np.minimum(1,t/.002),t0,.42/(1+.18*np.log2(n)))
for i in range(13): add(o,klirr(rng),h+T1+(TB-T1)*(i/13)**.75,.28)
i=int((boom-BEAT*.9)*SR); j=int(boom*SR); o[i:j]*=np.linspace(1,.15,j-i); add(o,knall(rng,2.6),boom,.95); add(o,knall(rng,1.2),boom+.2,.3)
t=tt(1.8); add(o,(lambda n:n-tief(n,6))(rng.normal(size=len(t)))*np.exp(-t*2.6),boom,.16)
y=(mus*.62+bas*pump*.95+o*.75)[:int(GES/FPS*SR)]; assert np.isfinite(y).all(); print('Tempo',round(60/BEAT,1),'Spitze',round(float(np.abs(y).max()),2),'BOOM Bild',HK+FS,'Musik',round(boom*FPS,1)); schreibe(y*.8)
