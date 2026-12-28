# Bild + Schnitt: Aufhaenger (Boss fleht bei 1 HP), Hauptteil, Titelbild. Das Gesicht wird komplett gezeichnet.
from kern import *
import sim
from sim import HUB,RW,LACH,HP,ANF,HALT,WEG,ZUR
Z=np.load('sim.npz'); N,LP,TR,RA=(Z[k] for k in('N','HP','TR','RA')); T1,TB=float(Z['T1']),float(Z['TB']); OFF=np.concatenate([[0],np.cumsum(N)]); PP,AA,XX=Z['P'],Z['A'],Z['X']; FS=len(N)
F=int((TB+4.3)*FPS); HK=96; CV=12; GES=HK+F+CV
PAL=np.array([(40,200,255),(60,235,150),(170,95,255),(255,120,210),(90,130,255),(255,150,50)],float)[:,::-1]; GOLD=np.array((50,205,255),float)
G0=PP[OFF[FS-1]].astype(float); GW=G0/np.linalg.norm(G0)
# smile, offen, Augen, Braue(+ = boese), Pupille, Traenen, Zaehne
ST={'lach':(.20,.42,.30,-.10,.42,0,1),'frech':(.15,.03,.72,.18,.42,0,0),'sorge':(-.05,.07,1.0,-.28,.36,0,0),'wut':(-.10,.20,.85,.48,.34,0,1),'panik':(-.13,.36,1.22,-.45,.24,.25,0),'fleh':(-.17,.05,1.28,-.62,.74,1,0),'puh':(.10,.10,.05,-.25,.5,.5,0)}
ST={k:np.array(v,float) for k,v in ST.items()}
_rg=np.random.default_rng(11); RISSE=[]
for i in range(16):
    a=_rg.uniform(0,6.28); x,y=math.cos(a)*.99,math.sin(a)*.99; q=[(x,y)]
    for _ in range(int(_rg.integers(4,7))): a2=math.atan2(-y,-x)+_rg.uniform(-.95,.95); x+=math.cos(a2)*.10; y+=math.sin(a2)*.10; q.append((x,y))
    RISSE.append(q)
_g={}
def kugelgrund(R):
    if R not in _g:
        S=int(R*1.35); y,x=np.mgrid[-S:S,-S:S].astype(np.float32)/R; d=np.sqrt(x*x+y*y); l=np.clip(1.12-.75*np.sqrt((x+.32)**2+(y+.40)**2),.26,1.1); gl=np.exp(-((x+.42)**2+(y+.62)**2)/.022)*.55; _g[R]=(S,l[...,None],gl[...,None],np.clip((1-d)*R+.5,0,1)[...,None])
        if len(_g)>40: _g.pop(next(iter(_g)))
    return _g[R]
def gesicht(im,cx,cy,R,s,blick=(0,0),farbe=(60,60,255),riss=0,t=0,sx=1,sy=1,al=1):
    """s: Stimmung, blick: wohin die Pupillen schauen (-1..1), sx/sy: Quetschen"""
    R=int(R)//4*4; sm,of,au,br,pu,tr,za=s; S,l,gl,ma=kugelgrund(R); a=np.array(farbe,np.float32)*l+255*gl; a=a.astype(np.float32).copy(order='C'); Q=lambda x,y:(q8(S+x*R),q8(S+y*R)); fk=lambda pts,c:cv2.fillPoly(a,[np.array([Q(*q) for q in pts])],c,cv2.LINE_AA,3); li=lambda pts,c,d:cv2.polylines(a,[np.array([Q(*q) for q in pts])],False,c,max(1,int(d*R)),cv2.LINE_AA,3)
    dk=tuple(float(c)*.16 for c in farbe)
    for q in RISSE[:int(round(riss*len(RISSE)))]: li(q,dk,.028); li([(x+.012,y+.014) for x,y in q],tuple(min(255,c*1.1+18) for c in farbe),.008)
    for w in(-1,1):
        ex,ey=w*.36,-.20; h=.27*au; ell=[(ex+.235*math.cos(u),ey+h*math.sin(u)) for u in np.linspace(0,6.283,48)]
        if au<.42:                                        # zugekniffen: Bogen
            o=-1 if sm>.12 else 1; li([(ex+x*.22,ey+.04*o+o*.13*(1-x*x)) for x in np.linspace(-1,1,20)],(20,10,20),.065)
        else:
            fk(ell,(255,255,255)); r=.235*pu*1.05; bx=ex+blick[0]*(.235-r)*.95; by=ey+blick[1]*max(0,h-r)*.95; m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([Q(*q) for q in ell])],255,cv2.LINE_AA,3); b=a.copy(); cv2.circle(b,Q(bx,by),q8(r*R),(28,12,18),-1,cv2.LINE_AA,3); cv2.circle(b,Q(bx-r*.34,by-r*.38),q8(r*.34*R),(255,255,255),-1,cv2.LINE_AA,3); cv2.circle(b,Q(bx+r*.36,by+r*.36),q8(r*.16*R),(255,255,255),-1,cv2.LINE_AA,3)
            if tr>.4: cv2.ellipse(b,Q(ex,ey+h*1.0),(q8(.20*R),q8(.075*R)),0,0,360,(255,225,150),-1,cv2.LINE_AA,3)
            k=(m/255.)[...,None]; a[:]=a*(1-k)+b*k; li(ell+ell[:1],dk,.018)
        y0=ey-.27*max(au,.6)-.12; li([(ex-w*.20,y0+br*.20),(ex+w*.22,y0-br*.20)],(22,12,26),.085)
    mw=.42 if of>.12 else .32; X=np.linspace(-1,1,30); ob=[(x*mw,.27+sm*(1-x*x)*(.55 if of>.2 else 1)-(.10 if sm>0 else -.10)*(1 if of<=.2 else .4)) for x in X]; un=[(x*mw,y+of*math.sqrt(max(0,1-x*x))) for (_,y),x in zip(ob,X)]
    if of>.045:
        fk(ob+un[::-1],(30,8,46))
        if of>.2: m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([Q(*q) for q in ob+un[::-1]])],255,cv2.LINE_AA,3); b=a.copy(); cv2.ellipse(b,Q(0,un[15][1]+.03),(q8(.24*R),q8(.15*R)),0,0,360,(110,90,240),-1,cv2.LINE_AA,3); k=(m/255.)[...,None]; a[:]=a*(1-k)+b*k
        if za>.5: fk(ob+[(x,min(y+.075,u[1])) for (x,y),u in zip(ob[::-1],un[::-1])],(250,250,250))
        li(ob+un[::-1]+ob[:1],dk,.022)
    else: li(ob,(24,10,28),.055)
    if tr>.1:
        for w in(-1,1):
            for k in range(3): q=(t*1.1+k/3+(.17 if w>0 else 0))%1; x=w*(.43+.06*q); y=.05+q*.72; g=.062*min(1,q*5)*(.6+.4*tr); fk([(x+g*math.sin(u)*(1 if math.cos(u)<0 else .55*(1-math.cos(u)*.6)+.2),y-g*1.55*math.cos(u)) for u in np.linspace(0,6.283,24)],(255,215,120))
    a=np.concatenate([np.clip(a,0,255)[...,::-1],ma*255],2)
    if abs(sx-1)>.004 or abs(sy-1)>.004: a=cv2.resize(a,None,fx=sx,fy=sy)
    lege(im,a,cx,cy,1,al)
def herz(im,x,y,s,c):
    u=np.linspace(0,6.283,60); q=np.stack([16*np.sin(u)**3,-(13*np.cos(u)-5*np.cos(2*u)-2*np.cos(3*u)-np.cos(4*u))],1)*s/16; cv2.fillPoly(im,[np.round((q+(x,y))*8).astype(np.int32)],c,cv2.LINE_AA,3)
def leben(im,hp,seit):
    s=f'{hp:,}'; b=schrift(s,170,(255,255,255)).shape[1]-40; k=1+.10*max(0,1-seit/6); g=b+176; x=540-g/2; herz(im,x+58,205,58*k,(70,60,255)); text(im,s,170,(255,255,255) if hp>1 else (255,80,70),x+176+b/2,205,k)
    cv2.rectangle(im,(150,318),(930,346),(70,45,55),-1); cv2.rectangle(im,(150,318),(150+int(780*max(.004,hp/HP)),346),(70,60,255) if hp<1700 else (60,205,255) if hp<3300 else (110,235,90),-1)
def stimmung(t,hp):
    q=hp/HP; P=[(1.0,'frech'),(.90,'frech'),(.78,'sorge'),(.62,'sorge'),(.55,'wut'),(.36,'wut'),(.28,'panik'),(0,'panik')]
    for (a,x),(b,y) in zip(P,P[1:]):
        if q>=b: s=mixs(ST[x],ST[y],(a-q)/(a-b)); break
    for i,l in enumerate(LACH):                           # lachen, spaeter immer kuerzer
        u=t-l+.10; d=1.0-.045*i
        if 0<=u<d: w=min(1,u/.08,(d-u)/.12); s=mixs(s,ST['lach'],w); s=s.copy(); s[1]*=1-.35*w*(.5+.5*math.cos(u*2*math.pi*5.5))
    return s
def mixs(a,b,p): return a+(b-a)*min(1,max(0,p))
def goldpos(u,r):
    d0=np.linalg.norm(G0); nah=HUB+r+5; weich=lambda x:x*x*(3-2*x)
    if u<.25: d=d0
    elif u<ANF: d=d0+(nah-d0)*(1-(1-(u-.25)/(ANF-.25))**2.2)
    elif u<HALT: d=nah
    elif u<WEG: d=nah+(RW-r-nah)*weich((u-HALT)/(WEG-HALT))
    else: d=(RW-r)+(nah-5-RW+r)*min(1,(u-WEG)/(ZUR-WEG))**1.5
    return GW*d
def hinter(z,t,rot):
    c=mix((58,18,44),(26,10,78),rot); im,gl=leer(c); w=t*.12
    for i in range(12): a=w+i*math.pi/6; cv2.fillPoly(gl,[np.array([(CX//2,CY//2),(int(CX/2+1400*math.cos(a)),int(CY/2+1400*math.sin(a))),(int(CX/2+1400*math.cos(a+.26)),int(CY/2+1400*math.sin(a+.26)))])],tuple(x*.10 for x in c),cv2.LINE_AA)
    im+=cv2.resize(gl,(W,H)); return im,np.zeros_like(gl)
def bild(f,kopf=True,cam=None):
    t=f/FPS; u=t-T1; v=t-TB; fz=min(f,FS-1); n=int(N[fz]); o=OFF[fz]; p=PP[o:o+n].astype(float); r=float(RA[fz]); hp=int(LP[fz]); rn=np.random.default_rng(f); q=hp/HP
    if v>=0: return ende(v,p,r,rn)
    z=1.; nah=0
    if u>0: nah=min(1,u/.9); z=1+.42*nah*nah*(3-2*nah)
    if cam: z=cam
    im,gl=hinter(z,t if u<0 else T1,1-q); tr=TR[max(0,fz-5):fz+1]; seit=next((k for k in range(6) if fz>=k and TR[fz-k]),9) if u<0 else 9
    amp=0 if u>=0 else 1.5+7*(1-q) if n>100 else 0; ox,oy=rn.normal()*amp,rn.normal()*amp; cx,cy=CX+ox,CY+oy
    if u>=0: cx-=GW[0]*60*nah; cy-=GW[1]*60*nah
    cv2.circle(im,(q8(cx),q8(cy)),q8(RW*z),(255,235,240),7,cv2.LINE_AA,3); cv2.circle(gl,(q8(cx/2),q8(cy/2)),q8(RW*z/2),tuple(mix((160,70,110),(50,40,200),1-q)),5,cv2.LINE_AA,3)
    c=PAL[np.arange(n)%6]*(1 if u<0 else 1-.55*nah); po=PP[OFF[fz-2]:OFF[fz-2]+N[fz-2]].astype(float) if fz>2 else p; po=np.concatenate([po,p[len(po):]]) if u<0 else p; al=AA[o:o+n]
    if n>1: kugeln(im,gl,p[1:]*z,po[1:]*z,c[1:],al[1:] if u<0 else np.full(n-1,9.),r*z,cx,cy)
    g=p[0] if u<0 else goldpos(u,r*1.5+(r*1.5)*min(1,u/.5)); gr=r*1.5*(1 if u<0 else 1+min(1,u/.5))
    # Gesicht
    if u<0: s=stimmung(t,hp)
    else: s=mixs(ST['panik'],ST['fleh'],u/.4); s=mixs(s,ST['puh'],(u-HALT-.12)/.2); s=mixs(s,ST['panik'],(u-WEG+.02)/.06)
    la=max([0]+[1-abs(t-l-.35)/.5 for l in LACH if abs(t-l-.35)<.5]) if u<0 else 0; b=g/max(1,np.linalg.norm(g)); hit=sum(TR[max(0,fz-4):fz+1]) if u<0 else 0; sq=.05*min(1,hit)*(1 if n<40 else .5)*math.sin(f*1.9)+la*.05*math.sin(t*2*math.pi*5.5); zt=(rn.normal(size=2)*(3.5 if u<HALT or u>WEG else .5) if u>0 else (0,0))
    gesicht(im,cx+zt[0],cy+zt[1]-la*10*abs(math.sin(t*17)),(HUB)*z,s,b,mix((70,70,255),(150,120,235),max(0,1-q*1.6)) if u<0 else (175,140,235),max(0,(1-q)*1.0),t,1+sq,1-sq)
    if u<0:
        for (tx,x,y) in XX[(XX[:,0]<=t)&(XX[:,0]>t-.16)][-14:]: k=(t-tx)/.16; cv2.circle(im,(q8(cx+x*HUB),q8(cy+y*HUB)),q8(10+46*k),(255,255,255),max(1,int(7*(1-k))),cv2.LINE_AA,3)
    kugeln(im,gl,np.array([g*z]),np.array([(po[0] if u<0 else g)*z]),GOLD[None],np.array([9.]),gr*z,cx,cy); glanz(im,gl)
    if not kopf: return im
    if u>=0: im[:470]*=1-.8*nah*np.clip((470-np.arange(470))/170,0,1)[:,None,None]
    leben(im,hp,seit)
    if u<0:
        i=next((i for i in range(len(LACH)-1,-1,-1) if t>=LACH[i]),-1); d=t-LACH[i] if i>=0 else 9
        if t<1.75: text(im,'HA! 1 BALL?',135,(255,255,255),540,1540,1+.3*max(0,1-t/.12))
        elif d<.95 or t<4.4:
            hs=['HA!','HA HA!','HA HA HA!','HA HA HA!','HA HA HA!','HA HA…','HA… HA…','HA… OUCH!','HA… STOP!','STOP IT!!'][max(0,i)]; text(im,hs,150,(255,205,60) if i<5 else (255,130,60),540,1530,1+.4*max(0,1-d/.12)+.03*math.sin(d*35))
        elif hp<1500: text(im,'NO NO NO!',150,(255,80,70),540,1530,1+.04*math.sin(t*40))
        if t<4.4 and t>1.75: text(im,'HE LAUGHS = ×2',105,(255,255,255),540,1680)
        else: k=max(0,1-d/.15) if i>=0 else 0; text(im,f'×{n:,}' if n>1 else '',120,(150,215,255),540,1690,1+.35*k)
    elif u<HALT: text(im,'PLEASE…',170,(255,255,255),540,1590,1,min(1,max(0,u-.35)*5))
    elif u<WEG: text(im,'PHEW…',170,(150,235,170),540,1590,1,min(1,max(0,u-HALT-.12)*8))
    else: text(im,'WAIT!!',190,(255,80,70),540,1590,1.1)
    return im
_sr=np.random.default_rng(5); SW=_sr.uniform(0,6.283,900); SV=_sr.uniform(250,2300,900)
def ende(v,p,r,rn):
    im,gl=hinter(1,T1+v,max(0,1-v/2)); a=min(1,max(0,(2.3-v)/.6)); amp=45*math.exp(-v*3.4)
    if a>0:
        w=(1-math.exp(-v*2.3))/2.3; d=np.stack([np.cos(SW),np.sin(SW)],1); q=d*(120+SV*w*1.0)[:,None]; q0=d*(120+SV*(1-math.exp(-max(0,v-.03)*2.3))/2.3)[:,None]; kugeln(im,gl,q,q0,np.where(np.arange(900)[:,None]%7==0,GOLD,PAL[np.arange(900)%6]),np.full(900,9.),11,CX,CY,a)
    glanz(im,gl)
    if amp>.5: im=cv2.warpAffine(im,np.float32([[1.03,0,rn.normal()*amp-16],[0,1.03,rn.normal()*amp-27]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    scherben(im,HUB,v,(90,90,255),3,26,1.3,46); welle(im,60,v,(120,200,255),1.3,235); welle(im,40,v-.2,(200,120,255),1.2,200); im+=255*math.exp(-v*5)
    if v<1.75: text(im,'BOOM!',300,(255,205,60),540,CY,1+.6*max(0,1-v/.16),min(1,(1.75-v)/.25))
    for i,w in enumerate((-1,1)):                          # zwei kleine Bosse
        k=v-1.95-i*.22
        if k>0: e=1-math.exp(-k*9)*math.cos(k*20); s=ST['lach'].copy(); s[1]*=.65+.35*math.sin(k*34+i); s=mixs(ST['frech'],s,(k-.25)/.1); gesicht(im,CX+w*255,CY-abs(math.sin(k*8+i))*26*(k>.3),max(8,225*min(1.12,e)),s,(-w*.8,0),(70,70,255) if i==0 else (255,120,80),0,v)
    if v>2.55: text(im,'NOW WE ARE 2!',150,(255,255,255),540,1420,1+.35*max(0,1-(v-2.55)/.14))
    if v>3.05: text(im,'HA HA HA!',150,(255,205,60),540,1590,1+.05*math.sin(v*34))
    return im
def aufhaenger(g):                                         # Nahaufnahme: weinender Boss, goldene Kugel kommt
    x=g/(HK-1); f=int((T1+.42+1.0*x)*FPS); im=bild(f,False,2.02+.22*x*x); 
    herz(im,262,190,74,(70,60,255)); text(im,'1 HP',210,(255,255,255),610,190,1+.4*max(0,1-g/7)); text(im,'NOOO!',330,(255,75,65),540,1640,1+.4*max(0,1-g/7)+.025*math.sin(g*.9)); im+=170*math.exp(-g/2.5)
    if g>HK-8: im=im*(1-(g-HK+8)/8)+255*(g-HK+8)/8
    return im
def cover():
    im,gl=hinter(1,.4,1); r=np.random.default_rng(2); a=r.uniform(0,6.283,150); d=r.uniform(450,900,150); p=np.stack([np.cos(a)*d,np.sin(a)*d],1); kugeln(im,gl,p,p*1.08,PAL[r.integers(0,6,150)],np.full(150,9.),24); glanz(im,gl); gesicht(im,CX,CY+30,425,ST['fleh'],(-.6,-.5),(175,140,235),.75,.3)
    gl[:]=0; g=np.array([(-345.,-345.)]); kugeln(im,gl,g,g*1.45,GOLD[None],np.array([9.]),80); glanz(im,gl); herz(im,205,215,88,(70,60,255)); text(im,'1 HP',270,(255,255,255),640,215); text(im,'HE LAUGHED',185,(255,205,60),540,1590); text(im,'TOO MUCH',185,(255,255,255),540,1765); return im
def film(g): return aufhaenger(g) if g<HK else bild(g-HK) if g<HK+F else cover()
if __name__=='__main__':
    sp=lambda p,im:cv2.imwrite(p,np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95]); m=sys.argv[1]
    if m=='cover': sp('../covers/boss-lacht-vertikal.jpg',cover())
    elif m=='probe': sp('probe.jpg',np.vstack([np.hstack([cv2.resize(np.clip(film(int(g)),0,255).astype(np.uint8),(360,640),interpolation=cv2.INTER_AREA) for g in z]) for z in np.array_split(sys.argv[2:],2)]))
    else:
        os.makedirs('f',exist_ok=True)
        for g in range(int(m),GES,int(sys.argv[2])): sp(f'f/{g:05d}.jpg',film(g))
