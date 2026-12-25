# Zeitplan und Bewegung aller Kugeln; reine Rechnung, von szene.py, fertig.py und ton.py benutzt
import numpy as np, os
FPS=30; K=14; HIER=os.path.dirname(os.path.abspath(__file__))
TK=[0]+[.95+.80*i for i in range(K)]                 # Beginn jeder Verdopplung (Sekunden)
DAUER=.52; WELLE=12.30; WDAUER=1.35; SPRUNG=.42; ZUSAMMEN=17.35; ENDE=int(18.4*FPS)
gitter=lambda k:(2**((k+1)//2),2**(k//2))            # Spalten, Zeilen
def radius(k): return {0:.30,1:.27,2:.235,3:.19}.get(k,(.34 if k<K else .455)*2/2**(k/2))
def plan(k):
    a,b=gitter(k); x=-1+(np.arange(a)+.5)*2/a; y=-1+(np.arange(b)+.5)*2/b; X,Y=np.meshgrid(x,y); return np.column_stack([X.ravel(),Y.ravel()])
def eltern(k):                                       # Index der Mutterkugel in Stufe k-1
    a,b=gitter(k); c,d=gitter(k-1); X,Y=np.meshgrid(np.arange(a)*c//a,np.arange(b)*d//b); return (Y*c+X).ravel()
_f={}
def farben(k):
    import cv2
    if k not in _f:
        a,b=gitter(k); im=cv2.imread(HIER+'/bild.png')[::-1,:,::-1].astype(np.float32)/255; im=np.where(im<=.04045,im/12.92,((im+.055)/1.055)**2.4); l=im.mean(2,keepdims=True); im=np.clip(l+(im-l)*1.25,0,1)*.9; _f[k]=cv2.resize(im,(a,b),interpolation=cv2.INTER_AREA).reshape(-1,3)
    return _f[k]
weich=lambda q:q*q*(3-2*q)
def dunkel(k):                                       # graue Kugeln, ab 256 mit einer Ahnung vom Bild
    l=farben(k).mean(1,keepdims=True); h=np.clip((k-6)/6,0,1)*.075; return np.repeat(.022+h*l**.8,3,1)
def huepf(q,h):                                      # Wurf und kleiner Nachhuepfer
    return np.where(q<.72,4*h*(q/.72)*(1-q/.72),4*h*.13*np.clip((q-.72)/.28,0,1)*(1-np.clip((q-.72)/.28,0,1)))
def zustand(t):
    """Ort (n,3), Radius (n), Farbe (n,3), Leuchten (n) zur Zeit t"""
    t=t%(ENDE/FPS); k=max(i for i in range(K+1) if TK[i]<=t+1e-9); p=plan(k); n=len(p); r=np.full(n,radius(k)); z=np.zeros(n); f=dunkel(k); g=np.zeros(n)
    if k:
        rng=np.random.default_rng(k); e=eltern(k); po=plan(k-1)[e]; d=np.hypot(*p.T)*.13+rng.random(n)*.05*(k>3); q=np.clip((t-TK[k]-d)/DAUER,0,1); s=weich(np.clip(q/.72,0,1)); wirr=rng.normal(0,1,(n,2))*min(.03,.5*radius(k))*(k>3)*np.sin(np.pi*np.clip(q/.72,0,1))[:,None]
        p=po+(p-po)*s[:,None]+wirr; r=radius(k-1)+(radius(k)-radius(k-1))*weich(np.clip(q/.45,0,1)); z=huepf(q,(.10+1.15*radius(k-1))*(1+rng.random(n)*.35*(k>3))); f=dunkel(k-1)[e]+(f-dunkel(k-1)[e])*s[:,None]
    if k==K and t>WELLE:                               # Farbwelle von links vorn nach rechts hinten
        P=plan(K); w=(P[:,0]+P[:,1]+2)/4; q=np.clip((t-WELLE-w*WDAUER)/SPRUNG,0,1); z=z+huepf(q,.17); m=weich(np.clip((q-.12)/.4,0,1)); f=f+(farben(K)-f)*m[:,None]; g=m
    if t>ZUSAMMEN:                                     # alles stuerzt zurueck in eine Kugel
        P=plan(K); R=np.hypot(*P.T); q=np.clip((t-ZUSAMMEN-R/1.42*.28)/.55,0,1); s=q**2.2; a=s*2.6; c,si=np.cos(a),np.sin(a); p=np.column_stack([P[:,0]*c-P[:,1]*si,P[:,0]*si+P[:,1]*c])*(1-s)[:,None]; z=np.sin(np.pi*q)*.35*(1-R/2)+s*.28; g=g*(1-s); f=f+(.022-f)*(s**2)[:,None]
        a=weich(np.clip((t-ZUSAMMEN-.30)/.55,0,1)); p=np.vstack([p,[0,0]]); r=np.append(r*(1-.5*s),max(1e-4,radius(0)*a)); z=np.append(z,0); f=np.vstack([f,[.022]*3]); g=np.append(g,0)
        if a>=1: return np.array([[0,0,radius(0)]]),np.array([radius(0)]),np.full((1,3),.022),np.zeros(1)
    return np.column_stack([p,z+r]),r,f,g
KAM=[(0,(0,-3.9,3.25),(0,-.02,.18)),(11.3,(0,-3.75,3.55),(0,.0,.12)),(13.4,(0,-2.75,4.75),(0,.02,.05)),(17.3,(0,-2.45,4.55),(0,.02,.05)),(18.4,(0,-3.9,3.25),(0,-.02,.18))]
def kamera(t):
    for (a,o,z),(b,o2,z2) in zip(KAM,KAM[1:]):
        if a<=t<=b:
            q=weich((t-a)/(b-a)); f=lambda u,v:np.array(u)+(np.array(v)-u)*q; w=.15*np.sin(2*np.pi*t/11.3)*(1-min(1,max(0,t-11.3)/1)); o=f(o,o2); return (o[0]*np.cos(w)-o[1]*np.sin(w),o[0]*np.sin(w)+o[1]*np.cos(w),o[2]),tuple(f(z,z2))
