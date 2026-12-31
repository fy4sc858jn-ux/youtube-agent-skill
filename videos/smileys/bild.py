# Bild + Schnitt: Aufhaenger (zwei Riesen-Smileys krachen zusammen), Hauptteil mit Punktestand, Sieger, Titelbild
from kern import *
from sim import RW,LIM,KLEMM,NACH,ART
Z=np.load('sim.npz'); N,RR,BI,QQ=(Z[k] for k in('N','R','B','Q')); T1,TB=float(Z['T1']),float(Z['TB']); OFF=np.concatenate([[0],np.cumsum(N)]); PP,AA,CC,XX=Z['P'],Z['A'],Z['C'],Z['X']; FS=len(N); F=FS+int(NACH*FPS)
HK=113; CV=12; GES=HK+F+CV; BEAT=(HK/FPS+TB)/32                       # BOOM faellt genau auf Takt 9
SIEG=int(QQ[-1].argmax()); NAME=('LOL','ANGRY','COOL','LOVE','DEVIL')
FARBE=[(40,205,255),(60,65,245),(255,175,50),(190,120,255),(245,85,150)]      # BGR
KW=list(np.random.default_rng(7).uniform(0,6.283,13)); D=560; M=D//2; Rk=195
def malen(art,treff):
    """Ein Smiley, 560 Pixel gross, Radius 195"""
    c=np.array(FARBE[art],np.float32); y,x=np.mgrid[-M:M,-M:M].astype(np.float32)/Rk; l=np.clip(1.20-.42*np.sqrt((x+.30)**2+(y+.42)**2),.5,1.12); a=(c*l[...,None]+np.exp(-((x+.40)**2+(y+.62)**2)/.03)[...,None]*110).clip(0,255).astype(np.float32).copy(order='C'); m=np.zeros((D,D),np.uint8)
    P=lambda u,v:(q8(M+u*Rk),q8(M+v*Rk)); poly=lambda pts,f,b=a:cv2.fillPoly(b,[np.array([P(*q) for q in pts])],f,cv2.LINE_AA,3); lin=lambda pts,f,d,z=False:cv2.polylines(a,[np.array([P(*q) for q in pts])],z,f,max(1,int(d*Rk)),cv2.LINE_AA,3); ell=lambda u,v,rx,ry,f:cv2.ellipse(a,P(u,v),(q8(rx*Rk),q8(ry*Rk)),0,0,360,f,-1,cv2.LINE_AA,3)
    dk=tuple(float(k)*.18 for k in c); sw=(34,16,30); ws=(255,255,255); cv2.circle(m,(M*8,M*8),Rk*8,255,-1,cv2.LINE_AA,3)
    if art==4:                                           # Hoerner
        for w in(-1,1): h=[(w*.38,-.86),(w*.62,-1.02),(w*.80,-1.34),(w*.92,-1.02),(w*.80,-.55)]; poly(h,(150,40,85)); lin(h,dk,.05); cv2.fillPoly(m,[np.array([P(*q) for q in h])],255,cv2.LINE_AA,3)
    cv2.circle(a,(M*8,M*8),int((Rk-6)*8),dk,11,cv2.LINE_AA,3)
    X=np.linspace(-1,1,28); bogen_=lambda u,v,b,h:[(u+k*b,v+h*(1-k*k)) for k in X]
    def mund(b,y0,h,z=True):
        pts=[(k*b,y0) for k in X]+[(k*b,y0+h*math.sqrt(1-k*k)) for k in X[::-1]]; poly(pts,(38,14,70)); ell(0,y0+h*.80,b*.5,h*.26,(110,95,240))
        if z: poly([(k*b*.97,y0) for k in X]+[(k*b*.93,y0+min(h*.26,h*math.sqrt(1-k*k))) for k in X[::-1]],ws)
        lin(pts,dk,.035,True)
    if treff:                                            # Zusammenstoss: > < und offener Mund
        for w in(-1,1): lin([(w*.60,-.42),(w*.24,-.20),(w*.60,.02)],sw,.105)
        ell(0,.42,.24,.29,(38,14,70)); ell(0,.56,.14,.11,(110,95,240)); lin([(.24*math.cos(u),.42+.29*math.sin(u)) for u in np.linspace(0,6.28,30)],dk,.035,True)
    elif art==0:
        for w in(-1,1): lin(bogen_(w*.40,-.10,.22,-.24),sw,.10); q=[(w*.62,-.10),(w*.86,.12),(w*.80,.32),(w*.62,.30),(w*.56,.10)]; poly(q,(255,205,95))
        mund(.60,.10,.62)
    elif art==1:
        for w in(-1,1): ell(w*.37,-.10,.19,.22,ws); ell(w*.33,-.06,.095,.12,sw); lin([(w*.66,-.50),(w*.14,-.25)],sw,.125)
        lin(bogen_(0,.58,.42,-.24),sw,.10)
    elif art==2:
        for w in(-1,1): g=[(w*.06,-.34),(w*.80,-.38),(w*.76,-.02),(w*.58,.12),(w*.26,.12),(w*.10,-.02)]; poly(g,sw); poly([(w*.36-.14,-.28),(w*.36+.02,-.28),(w*.36-.10,.04),(w*.36-.20,.04)],(150,120,110))
        lin([(-.97,-.32),(.97,-.32)],sw,.08); lin([(-.38+.86*k,.40+.13*math.sin(math.pi*min(1,k*1.05))-.12*k*k) for k in np.linspace(0,1,24)],sw,.095)
    elif art==3:
        for w in(-1,1): u=np.linspace(0,6.283,50); poly([(w*.38+.27*math.sin(k)**3,-.16-(13*math.cos(k)-5*math.cos(2*k)-2*math.cos(3*k)-math.cos(4*k))*.0168) for k in u],(60,35,235))
        mund(.48,.24,.42)
    else:
        for w in(-1,1): ell(w*.37,-.08,.19,.20,(90,240,255)); ell(w*.35,-.05,.075,.13,sw); lin([(w*.66,-.46),(w*.14,-.20)],sw,.11)
        pts=bogen_(0,.24,.58,.36)+bogen_(0,.24,.58,.12)[::-1]; poly(pts,ws); lin(pts,sw,.05,True)
        for k in(-.36,-.18,0,.18,.36): yy=.24; f=1-(k/.58)**2; lin([(k,yy+.12*f),(k,yy+.36*f)],sw,.03)
    return np.concatenate([np.clip(a,0,255)[...,::-1],m[...,None].astype(np.float32)],2)
GROSS={(a,h):malen(a,h) for a in range(5) for h in(0,1)}; _s={}
def bild_von(art,treff,r,kipp=0):
    k=(int(art),int(treff),int(round(r)),kipp)
    if k not in _s:
        g=GROSS[k[:2]]
        if kipp: g=cv2.warpAffine(g,cv2.getRotationMatrix2D((M,M),kipp,1),(D,D),flags=cv2.INTER_LINEAR)
        z=max(4,int(round(D*k[2]/Rk))); q=g.copy(); q[...,:3]*=q[...,3:]/255; q=cv2.resize(q,(z,z),interpolation=cv2.INTER_AREA if z<D else cv2.INTER_LINEAR); q[...,:3]/=np.maximum(q[...,3:],1)/255
        if len(_s)>900: _s.clear()
        _s[k]=q
    return _s[k]
def smiley(im,x,y,art,r,treff=0,kipp=0,al=1): lege(im,bild_von(art,treff,r,int(round(kipp/6))*6),x,y,1,al)
def schar(im,gl,p,art,alt,r,cx,cy,t,panik=False):
    n=len(p)
    if n<70:
        for i in range(n): cv2.circle(gl,(q8((cx+p[i,0])/2),q8((cy+p[i,1])/2)),q8(r*.62),tuple(k*.42 for k in FARBE[art[i]]),-1,cv2.LINE_AA,3)
    for i in range(n):
        x,y=cx+p[i,0],cy+p[i,1]
        if -80<x<W+80 and -80<y<H+80: e=alt[i]; h=e<.30 or panik; smiley(im,x,y,art[i],r*(1+.28*max(0,1-e/.2)),h,(12*math.sin(t*7+i*1.7) if r>17 else 0))
def strahlen(im,gl,c,t,cy=CY,k=.16):
    for i in range(12): a=t*.5+i*math.pi/6; cv2.fillPoly(gl,[np.array([(CX//2,cy//2)]+[(int(CX/2+1500*math.cos(a+d)),int(cy/2+1500*math.sin(a+d))) for d in(0,.26)])],tuple(x*k for x in c),cv2.LINE_AA)
    im+=cv2.resize(gl,(W,H)); gl[:]=0
def ring(im,gl,cx,cy,druck,t,beule=0,riss=0,al=1):
    u=np.linspace(0,2*math.pi,220); R=RW+5+beule*(4*np.sin(5*u+t*31)+3*np.sin(9*u-t*47)+9); q=np.stack([cx+np.cos(u)*R,cy+np.sin(u)*R],1); c=mix((255,140,200),(60,60,255),druck); c=tuple(x*al for x in c)
    cv2.polylines(gl,[np.round(q*4).astype(np.int32)],True,c,5,cv2.LINE_AA,3); cv2.polylines(im,[np.round(q*8).astype(np.int32)],True,mix(c,(255*al,)*3,.55),9,cv2.LINE_AA,3)
    for i,a in enumerate(KW[:int(riss*len(KW)+.5)]):
        g=np.random.default_rng(i); L=np.round(np.array([(cx+math.cos(a+g.normal(0,.022))*(RW+x),cy+math.sin(a+g.normal(0,.022))*(RW+x)) for x in range(-46,60,15)])*8).astype(np.int32); cv2.polylines(im,[L],False,(255,255,255),7,cv2.LINE_AA,3); cv2.polylines(gl,[(L/2).astype(np.int32)],False,(110,170,255),6,cv2.LINE_AA,3)
def krone(im,x,y,s): cv2.fillPoly(im,[np.round((np.array([(-1,.5),(-1.1,-.5),(-.5,0),(0,-.8),(.5,0),(1.1,-.5),(1,.5)])*s+(x,y))*8).astype(np.int32)],(50,215,255),cv2.LINE_AA,3)
def takt(g): return max(0,1-((g/FPS)%BEAT)/BEAT*2.2)                    # 1 auf dem Schlag, faellt schnell ab
def stand(im,f):
    q=QQ[f]; n=int(N[f]); d=n/LIM; seit=next((i for i in range(8) if f>=i and BI[f-i]),9); text(im,f'{n:,}',165,(255,255,255) if d<.7 else (255,int(255-170*(d-.7)/.3),int(255-190*(d-.7)/.3)),540,125,1+.10*max(0,1-seit/7)); v=int(q.argmax()); reif=n>12
    for i in range(5): x=108+i*216; b=reif and i==v; smiley(im,x-58,300,i,44 if b else 35); text(im,str(q[i]),60 if b else 52,(255,215,60) if b else (235,235,240),x+40,300); b and krone(im,x-58,240,21)
def bild(f,schrift_=True):
    if f>=FS: return ende((f-FS)/FPS)
    t=f/FPS; n=int(N[f]); o=OFF[f]; p=PP[o:o+n].astype(float); r=float(RR[f]); u=t-T1; rn=np.random.default_rng(f); dr=n/LIM; k=max(0,u)/KLEMM; b=takt(f+HK); am=(0 if n<64 else 1+4*dr) if u<0 else 5+15*k; cx,cy=CX+rn.normal()*am,CY+rn.normal()*am
    im,gl=leer(mix((78,26,62),(20,14,92),min(1,dr*1.1))); strahlen(im,gl,mix((150,60,120),(40,30,190),dr),t,CY,.10+.10*b)
    schar(im,gl,p,CC[o:o+n],AA[o:o+n],r*(1+.05*b*(n<200)),cx,cy,t,u>.25)
    if u<0:
        for i,(tx,x,y) in enumerate(XX[(XX[:,0]<=t)&(XX[:,0]>t-.24)][-10:]):
            q=(t-tx)/.24; R=(r*1.1)*(1+1.4*q); cv2.circle(im,(q8(cx+x),q8(cy+y)),q8(R),(255,255,255),max(1,int(9*(1-q))),cv2.LINE_AA,3)
            if n<90: text(im,'×2',int(max(46,r*1.5)),(255,255,255),cx+x,cy+y-r*1.2-70*q,1,1-q*q)
    ring(im,gl,cx,cy,dr if u<0 else 1,t,.25*b if u<0 else .5+2*k,0 if u<0 else k**.8); glanz(im,gl)
    if not schrift_: return im
    stand(im,f)
    if u>=0: text(im,'TOO MANY!!',185,(255,75,60),540,1590,1+.4*max(0,1-u/.12)+.03*math.sin(u*60))
    elif t<2.9: a=min(1,(2.9-t)/.2); text(im,'PICK ONE!',190,(255,255,255),540,1545,(1+.4*max(0,1-t/.12))*(1+.05*b),a); text(im,'BUMP = ×2',135,(255,215,60),540,1715,1,a*min(1,t*4))
    elif t<5.2: text(im,'BUMP = ×2',165,(255,215,60),540,1570,1+.06*b,min(1,(5.2-t)/.3))
    elif dr>.2: text(im,f'{NAME[int(QQ[f].argmax())]} IS WINNING!',125,(255,255,255),540,1570,1+.05*b)
    return im
P1=PP[OFF[FS-1]:].astype(float); C1=CC[OFF[FS-1]:]; _g=np.random.default_rng(2); _d=P1/(np.linalg.norm(P1,axis=1)[:,None]+1e-6); V1=_d*_g.uniform(350,2300,LIM)[:,None]+_g.normal(0,170,(LIM,2)); G1=_g.choice([13.,18.,24.,30.],LIM)
def ende(v):
    g=HK+FS+v*FPS; b=takt(g); rn=np.random.default_rng(int(v*FPS)+9); s0=min(1,max(0,(v-1.75)/.3)); im,gl=leer(mix((20,14,92),tuple(x*.36 for x in FARBE[SIEG]),s0)); strahlen(im,gl,mix((40,30,190),FARBE[SIEG],s0),v*1.6,CY,.10+.22*b*s0+.08*s0); am=48*math.exp(-v*3.2)
    q=P1+V1*(1-math.exp(-1.5*v))/1.5+np.array((0,900*v*v))
    if v<2.6:
        for i in np.nonzero((np.abs(q[:,0])<570)&(q[:,1]<1060)&(q[:,1]>-950))[0]: smiley(im,CX+q[i,0],CY+q[i,1],C1[i],10.8+(G1[i]-10.8)*min(1,v*3),1,round(((v*400*(1 if i%2 else -1)+i*40)%360)/24)*24 if v>.12 else 0)
    glanz(im,gl)
    if am>.5: im=cv2.warpAffine(im,np.float32([[1.03,0,rn.normal()*am-16],[0,1.03,rn.normal()*am-27]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    scherben(im,RW,v,(150,140,255),4,30,1.3,12); welle(im,200,v,(120,200,255),1.3,235); welle(im,60,v-.2,(200,120,255),1.2,200); im+=255*math.exp(-v*5)
    if v<1.6: text(im,'BOOM!',300,(255,215,60),540,CY,1+.6*max(0,1-v/.16),min(1,(1.6-v)/.2))
    k=v-2*BEAT*2                                           # Sieger kommt auf Schlag 4 nach dem BOOM
    if k>0:
        e=1-math.exp(-k*9)*math.cos(k*18); w=(g/FPS)/BEAT; hp=abs(math.sin(math.pi*w)); y=CY-20-60*hp*min(1,k*2); zr=300*max(.05,min(1.2,e)); smiley(im,CX,y,SIEG,zr,0,10*math.sin(math.pi*w)); krone(im,CX,y-zr*1.17,zr*.30)
        text(im,'WINNER!',230,(255,215,60),540,200,1+.5*max(0,1-k/.14)+.04*b); text(im,f'{NAME[SIEG]}: {int(QQ[-1][SIEG])}',110,(255,255,255),540,375)
        for j,i in enumerate(i for i in np.argsort(-QQ[-1]) if i!=SIEG): x=min(1,max(0,(k-.35-.1*j)/.12)); x>0 and (smiley(im,150+j*260,1375,i,72*x,1,8*math.sin(k*20+j)),text(im,str(int(QQ[-1][i])),64,(225,225,235),150+j*260,1490))
        if k>1.0: text(im,'DID YOU PICK IT?',140,(255,255,255),540,1640,1+.4*max(0,1-(k-1)/.14)+.04*b)
    return im
def aufhaenger(g):
    t=g/FPS; u=t-BEAT; im,gl=leer((90,30,70)); m=np.zeros((H,W,1),np.float32); x0=540
    im[:,:x0]=im[:,:x0]*.4+np.array((36,34,150),np.float32); im[:,x0:]=im[:,x0:]*.4+np.array((20,120,170),np.float32); strahlen(im,gl,(200,170,220),t*3,960,.14)
    if u<0:
        q=(t/BEAT)**2.4; d=505-(505-262)*q
        for w,a in((-1,1),(1,0)):
            for z in range(3): xx=540+w*(d+z*70); cv2.line(im,(int(xx+w*280),760+z*170),(int(xx+w*620),760+z*170),(255,255,255),9,cv2.LINE_AA)
            smiley(im,540+w*d,930,a,285,0,-w*10)
    else:
        e=1-math.exp(-u*3.6); am=40*math.exp(-u*6); rn=np.random.default_rng(g)
        for w,h,a in((-1,-1,1),(1,-1,0),(-1,1,1),(1,1,0)): smiley(im,540+w*(150+105*e)+rn.normal()*am,930+h*(40+245*e)+rn.normal()*am,a,285-60*e,u<.62,w*h*(22-18*e))
        if u<.5: q=u/.5; cv2.circle(im,(540*8,930*8),q8(120+1100*q),(255,255,255),max(1,int(46*(1-q))),cv2.LINE_AA,3)
        im+=235*math.exp(-u*9)
    s=1+.5*max(0,1-g/7); text(im,'WHO WINS?',205,(255,255,255),540,260,s+.04*takt(g))
    if u>=0: text(im,'BUMP = ×2',215,(255,225,60),540,1590,1+.6*max(0,1-u/.13)+.05*takt(g))
    else: text(im,'READY?',190,(255,225,60),540,1590)
    if g>HK-6: im=im+255*(g-HK+6)/6
    return im
def cover():
    im,gl=leer((90,30,80)); strahlen(im,gl,(220,120,190),.3,960,.20); r=np.random.default_rng(3)
    for i in range(120): x,y=r.uniform(-20,1100),r.uniform(430,1500); smiley(im,x,y,i%5,r.uniform(38,62),r.random()<.4,r.uniform(-24,24))
    for x,y,a,z in((255,760,3,190),(835,750,4,190),(250,1200,1,190),(845,1190,2,190),(545,985,0,265)): smiley(im,x,y,a,z*1.05,0,(540-x)*.03)
    im[:430]*=np.linspace(.35,1,430)[:,None,None]; im[1450:]*=np.linspace(.9,.25,470)[:,None,None]
    text(im,'WHO WINS?',215,(255,255,255),540,230); text(im,'1 BUMP = ×2',185,(255,225,60),540,1650); return im
def film(g): return aufhaenger(g) if g<HK else bild(g-HK) if g<HK+F else cover()
if __name__=='__main__':
    sp=lambda p,im:cv2.imwrite(p,np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95]); m=sys.argv[1]
    if m=='cover': sp('../covers/smileys-vertikal.jpg',cover())
    elif m=='probe': sp(sys.argv[2],np.vstack([np.hstack([cv2.resize(np.clip(film(int(g)),0,255).astype(np.uint8),(360,640),interpolation=cv2.INTER_AREA) for g in z]) for z in np.array_split(sys.argv[3:],2)]))
    else:
        os.makedirs('f',exist_ok=True)
        for g in range(int(m),GES,int(sys.argv[2])): sp(f'f/{g:05d}.jpg',film(g))
