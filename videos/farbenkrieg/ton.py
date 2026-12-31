# Eigene Musik (kein fremdes Material): schneller Kampf-Track in e-Moll, BOOM auf dem Taktanfang. Dazu leise Geraeusche.
from kern import *
from bild import ZT,aus,wut,raus,HK,FM,STOP,GES,BEAT,SCHL,BOOM
TR=np.load('sim.npz')['TR'].sum(1); rng=np.random.default_rng(1); S16=BEAT/4; o=np.zeros(int(GES/FPS*SR)+SR); mus=np.zeros_like(o); bas=np.zeros_like(o); hz=lambda s:440*2**(s/12); h=HK/FPS
def huell(d,a=.004,ab=6.,los=.02): t=tt(d); return np.minimum(1,t/a)*np.exp(-t*ab)*np.minimum(1,(d-t)/los)
def saege(f,d,hell=14): t=tt(d); return sum(np.sin(2*np.pi*f*k*t+k)/k*np.exp(-t*k*.5) for k in range(1,hell) if f*k<14000)
def lead(s,d): t=tt(d); f=hz(s); v=.004*np.minimum(1,t/.15)*np.sin(2*np.pi*5.5*t)/5.5; return sum(sum(np.sin(2*np.pi*f*m*k*(t+v))/k for k in range(1,9) if f*k<12000) for m in(.996,1.004))*.5*np.minimum(1,t/.005)*np.exp(-t*2.6)*np.minimum(1,(d-t)/.03)
def kick(): t=tt(.30); return np.tanh(2*np.sin(2*np.pi*(50*t+(1-np.exp(-t*36))*4.8)))*np.exp(-t*9)+.3*rng.normal(size=len(t))*np.exp(-t*400)
def snare(): t=tt(.22); n=rng.normal(size=len(t)); return (n-tief(n,12))*np.exp(-t*20)*.8+np.sin(2*np.pi*190*t)*np.exp(-t*28)*.7
def hut(d=.05): t=tt(d); n=rng.normal(size=len(t)); return (n-tief(n,4))*np.exp(-t*(75 if d<.1 else 17))
def tom(f): t=tt(.3); return np.sin(2*np.pi*(f*t+(1-np.exp(-t*20))*1.6))*np.exp(-t*11)
AK=[(-5,(-5,-2,2)),(-9,(-5,-2,3)),(-7,(-7,-3,0)),(-10,(-6,-3,2))]      # Em C D H
ME=[[7,None,7,None,10,None,7,None,14,None,None,12,10,None,9,None],[7,None,7,None,10,None,7,None,15,None,None,14,12,None,10,None],[9,None,9,None,12,None,9,None,17,None,None,14,12,None,9,None],[14,None,14,None,12,None,9,None,6,None,None,9,14,None,None,None]]
schlaege=[]
def takt_(b,voll,mel):
    a=b*4*BEAT; gr,ak=AK[b%4]; ks={0,8,10} if voll<.6 else {0,4,8,12}
    for i in range(16):
        t=a+i*S16
        if i in ks: add(mus,kick(),t,.82); schlaege.append(t)
        if i in(4,12) and voll>.25: add(mus,snare(),t,.50)
        if voll>.35 and i%4==2: add(mus,hut(.14),t,.17)
        if voll>.55: add(mus,hut(),t,.09 if i%2 else .05)
        if i in(0,2,3,6,8,10,11,14): add(bas,np.tanh(2.2*saege(hz(gr-24+(12 if i in(3,11) else 0)),S16*1.1,10))*huell(S16*1.1,.004,6),t,.34)
        if voll>.6 and i in(0,3,6,8,11,14): [add(bas,saege(hz(s),.2,9)*huell(.2,.004,9),t,.075) for s in ak+(ak[0]+12,)]
        add(bas,saege(hz(ak[i%3]+12*(1+(i%8>4))),.16,8)*huell(.16,.003,16),t,.045+.05*voll); s=ME[b%4][i]
        if s is not None and mel: d=next((j for j in range(1,16) if i+j>15 or ME[b%4][i+j] is not None),1)*S16*.95; add(bas,lead(s,max(.12,min(d,.5))),t,.17*mel); voll>.9 and add(bas,lead(s-12,max(.12,min(d,.5))),t,.09*mel)
TB_=SCHL//4; tw=(h+aus(min(w for w in wut if w>0)))/(4*BEAT)
for b in range(1,TB_-1): r=b/(TB_-1); takt_(b,(.30+.35*min(1,b/tw)) if b<tw-.5 else 1.,(.55 if b<3 else .8) if b<tw-.5 else 1.)
# Takt 0: Aufhaenger mit Trommeln
for i in(0,3,6,8,10,12,14,15): add(mus,tom(78 if i%4 else 58),i*S16,.8)
add(o,knall(rng,1.2),0,.7); [add(bas,lead(s,.9),0,.10) for s in(-5,2,7)]
for i,s in((8,7),(10,9),(12,10),(14,14)): add(bas,lead(s,.2),i*S16,.18)
t=tt(4*BEAT); e=t/t[-1]; add(o,tief(rng.normal(size=len(t)),4)*.5*e**2.5,0,1)
# letzter Takt vor BOOM: Wirbel, Anstieg, kurze Stille
a=(SCHL-4)*BEAT
for i in range(13): add(mus,snare(),a+i*S16,.16+.03*i); add(mus,tom(60+7*i),a+i*S16,.35); i>7 and add(mus,snare(),a+(i+.5)*S16,.30)
t=tt(3.25*BEAT); e=t/t[-1]; add(o,(tief(rng.normal(size=len(t)),3)*.35+np.sin(2*np.pi*np.cumsum(165+1300*e**2)/SR)*.15)*e**1.4*np.minimum(1,(t[-1]-t)/.02),a,1)
n=int((GES/FPS-BOOM)/(4*BEAT)); [takt_(TB_+j,1.,1.2) for j in range(n)]; e_=BOOM+n*4*BEAT; [add(bas,lead(s,.7),e_,.12) for s in(-5,2,7)]; add(mus,kick(),e_,.8); add(mus,snare(),e_,.4)
pump=np.ones_like(o)
for t0 in schlaege:
    i=int(t0*SR); k=min(len(o)-i,int(.24*SR))
    if k>0: pump[i:i+k]=np.minimum(pump[i:i+k],.32+.68*(np.arange(k)/(.24*SR))**1.1)
last=-1                                                                # Geraeusche: Tick bei Eroberung, Sirene bei RAGE, Schlag bei OUT
for m,i in enumerate(ZT):
    t0=h+m/FPS
    if TR[i] and t0-last>=.045: last=t0; t=tt(.06); f=note(int(rng.integers(8,15))); add(o,np.sin(2*np.pi*f*(1+2*t)*t)*np.exp(-t*60),t0,.10)
for w in wut:
    if w>0: t=tt(.8); t0=h+aus(w); add(o,np.tanh(2*np.sin(2*np.pi*np.cumsum(300+500*t+160*np.sin(2*np.pi*9*t))/SR))*np.exp(-t*2.2),t0,.20); add(o,knall(rng,1.2),t0,.55)
for w in raus:
    if w>0: add(o,knall(rng,1.),h+aus(w),.55); t=tt(.45); add(o,np.sin(2*np.pi*np.cumsum(620*np.exp(-t*3.4))/SR)*np.exp(-t*4),h+aus(w),.28)
i=int((BOOM-.55*BEAT)*SR); j=int(BOOM*SR); o[i:j]*=np.linspace(1,.1,j-i); add(o,knall(rng,2.6),BOOM,1.); add(o,knall(rng,1.2),BOOM+.2,.3)
y=(mus*.60+bas*pump*.95+o*.75)[:int(GES/FPS*SR)]; assert np.isfinite(y).all(); print('Tempo',round(60/BEAT,1),'Takte',TB_,'+',n,'Spitze',round(float(np.abs(y).max()),2)); schreibe(y*.8)
