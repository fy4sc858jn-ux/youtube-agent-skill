# Bild + Schnitt: Aufhaenger (kurz vor dem Platzen, dann Rueckspulen auf 1 Kugel), Hauptteil, Titelbild
from kern import *
from sim import RW,RA,RI,JA,JI,ZN,HT,HB,IT,IB,LIM,KLEMM,NACH
Z=np.load('sim.npz'); N,WI,RR,BI=(Z[k] for k in('N','W','R','B')); T1,TB=float(Z['T1']),float(Z['TB']); OFF=np.concatenate([[0],np.cumsum(N)]); PP,AA,CC,XX=Z['P'],Z['A'],Z['C'],Z['X']; FS=len(N); F=FS+int(NACH*FPS)
STAND,SPUL=46,50; HK=STAND+SPUL; CV=12; GES=HK+F+CV
PAL=np.array([(255,70,120),(40,205,255),(255,150,40),(70,235,140),(175,95,255),(255,225,70)],float)[:,::-1]; GOLD=np.array((50,205,255),float)
KW=[_ for _ in np.random.default_rng(7).uniform(0,6.283,13)]
def zahnform(w,k=0.,innen=False):
    """Umriss des Zahnrads (aussen oder innen), k: ins Metall hinein versetzt"""
    ra,ri,ht,hb,k2=(JI+k,JA+k,IT,IB,.0062) if innen else (RA-k,RI-k,HT,HB,.0033); q=[]
    for z in range(ZN):
        a=w+z*2*math.pi/ZN
        for h,r in((-hb+k*k2,ri),(-ht+k*k2,ra),(ht-k*k2,ra),(hb-k*k2,ri)): q.append((math.cos(a+h)*r,math.sin(a+h)*r))
    return np.array(q)
S=324; _y,_x=np.mgrid[-S:S,-S:S].astype(np.float32); _r=np.sqrt(_x*_x+_y*_y); _a=np.arctan2(_y,_x)
STAHL=(150+42*np.cos(2*_a+1.6)+22*np.cos(4*_a-.7)+np.interp(_r,np.arange(340),np.convolve(np.random.default_rng(1).normal(0,7,342),np.ones(3)/3,'valid')).astype(np.float32))[...,None]*np.array((1.06,1.0,.95),np.float32)
def zahnrad(im,w,cx,cy,sc=1,heiss=0,al=1):
    a=np.zeros((2*S,2*S,3),np.float32); q=lambda p:np.round((p+S)*8).astype(np.int32); a[:]=(70,64,62); masken=[]
    for k in(0,9):
        m=np.zeros((2*S,2*S),np.uint8); l=np.zeros_like(m); cv2.fillPoly(m,[q(zahnform(w,k))],255,cv2.LINE_AA,3); cv2.fillPoly(l,[q(zahnform(w,k,True))],255,cv2.LINE_AA,3); masken.append((m.astype(np.float32)*(1-l/255.)).astype(np.float32))
    for inn in(False,True):                              # Fase: jede Kante nach ihrer Lage zum Licht
        A,B=zahnform(w,0,inn),zahnform(w,9,inn)
        for i in range(len(A)):
            j=(i+1)%len(A); e=A[j]-A[i]; nx,ny=(-e[1],e[0]) if inn else (e[1],-e[0]); c=118+112*(nx*-.55+ny*-.83)/(math.hypot(*e)+1e-6); cv2.fillPoly(a,[q(np.array([A[i],A[j],B[j],B[i]]))],(c*1.05,c,c*.96),cv2.LINE_AA,3)
    k=(masken[1]/255.)[...,None]; a=(a*(1-k)+STAHL*k).astype(np.float32).copy(order='C')
    for i in range(ZN):                                  # Schrauben auf dem Ring
        x,y=S+math.cos(w+(i+.5)*2*math.pi/ZN)*216,S+math.sin(w+(i+.5)*2*math.pi/ZN)*216; o=(q8(x),q8(y)); cv2.circle(a,o,q8(9),(58,52,54),-1,cv2.LINE_AA,3); cv2.circle(a,o,q8(7),(196,192,186),-1,cv2.LINE_AA,3); cv2.circle(a,o,q8(3),(60,54,56),-1,cv2.LINE_AA,3)
    if heiss>0: h=np.clip((np.abs(_r-216)-14)/70,0,1)[...,None]*heiss; a=a*(1-h*.55)+np.array((30,85,255),np.float32)*h*.95
    lege(im,np.concatenate([np.clip(a,0,255)[...,::-1],masken[0][...,None]],2),cx,cy,sc,al)
def ring(im,gl,cx,cy,druck,t,beule=0,riss=0,al=1):
    u=np.linspace(0,2*math.pi,220); R=RW+4+beule*(4*np.sin(5*u+t*31)+3*np.sin(9*u-t*47)+9); q=np.stack([cx+np.cos(u)*R,cy+np.sin(u)*R],1); c=mix(mix((255,190,120),(90,190,255),min(1,druck*2)),(60,60,255),max(0,druck*2-1)); c=tuple(x*al for x in c)
    cv2.polylines(gl,[np.round(q*4).astype(np.int32)],True,c,5,cv2.LINE_AA,3); cv2.polylines(im,[np.round(q*8).astype(np.int32)],True,mix(c,(255*al,)*3,.55),9,cv2.LINE_AA,3)
    for i,a in enumerate(KW[:int(riss*len(KW)+.5)]):       # Risse
        g=np.random.default_rng(i); L=[(cx+math.cos(a+g.normal(0,.022))*(RW+x),cy+math.sin(a+g.normal(0,.022))*(RW+x)) for x in range(-46,60,15)]; L=[np.round(np.array(L)*8).astype(np.int32)]; cv2.polylines(im,L,False,(255,255,255),7,cv2.LINE_AA,3); cv2.polylines(gl,[(L[0]/2).astype(np.int32)],False,(110,170,255),6,cv2.LINE_AA,3)
def funken(im,gl,x,y,k,seed,n=9):
    g=np.random.default_rng(seed)
    for _ in range(n):
        a=math.atan2(y-CY,x-CX)+g.normal(0,1.0); d=g.uniform(40,170); x0,y0=x+math.cos(a)*d*k,y+math.sin(a)*d*k; l=(1-k)*26; cv2.line(im,(q8(x0),q8(y0)),(q8(x0+math.cos(a)*l),q8(y0+math.sin(a)*l)),(150,230,255),max(1,int(5*(1-k))),cv2.LINE_AA,3)
    cv2.circle(gl,(q8(x/2),q8(y/2)),q8((26 if n>9 else 12)*(1-k)),tuple(c*(1-k)*(1 if n>9 else .4) for c in(120,200,255)),-1,cv2.LINE_AA,3)
def kopf(im,n,seit,q):
    text(im,f'{n:,}',205,(255,255,255) if q<.7 else (255,int(255-170*(q-.7)/.3),int(255-190*(q-.7)/.3)),540,185,1+.12*max(0,1-seit/7)); text(im,'BALLS' if n>1 else 'BALL',56,(205,205,215),540,318,1,1,'Bold',5)
def bild(f,schrift_=True,spul=False):
    t=f/FPS
    if f>=FS: return ende((f-FS)/FPS)
    n=int(N[f]); o=OFF[f]; p=PP[o:o+n].astype(float); r=float(RR[f]); u=t-T1; rn=np.random.default_rng(f); dr=n/LIM; k=max(0,u)/KLEMM; am=(0 if n<64 else 1.5+5*dr) if u<0 else 6+16*k; ox,oy=rn.normal()*am,rn.normal()*am; cx,cy=CX+ox,CY+oy
    im,gl=leer(mix((64,34,20),(20,14,84),min(1,dr*1.1))); f2=max(0,f-2); m=int(N[f2]); po=np.full((n,2),np.nan); po[:m]=PP[OFF[f2]:OFF[f2]+m]; al=AA[o:o+n]
    if spul: po=p
    po[al<2.5/FPS]=np.nan; c=PAL[CC[o:o+n]]; c=np.where((np.arange(n)[:,None]==0)&(n<9),GOLD,c); kugeln(im,gl,p,po,c,al,r,cx,cy)
    zahnrad(im,WI[f],cx,cy,1,0 if u<0 else min(1,k*1.4))
    ex=XX[(XX[:,0]<=t)&(XX[:,0]>t-.22)] if not spul else XX[:0]
    for i,(tx,x,y) in enumerate(ex[-14:]): funken(im,gl,cx+x,cy+y,(t-tx)/.22,int(tx*6000)+i,12 if n<64 else 5)
    ring(im,gl,cx,cy,dr if u<0 else 1,t,0 if u<0 else .5+2*k,0 if u<0 else k**.8); glanz(im,gl)
    if u>0: im*=1+.25*k*math.sin(t*60)
    if not schrift_: return im
    kopf(im,n,next((i for i in range(8) if f>=i and BI[f-i]),9),dr)
    if spul: return im
    if u>=0: text(im,'JAMMED!!',190,(255,75,60),540,1580,1+.4*max(0,1-u/.12)+.03*math.sin(u*60))
    elif t<4.6: a=min(1,(4.6-t)/.3); text(im,'STUCK IN THE GEAR',110,(255,255,255),540,1535,1,a); text(im,'= SPLIT IN 2',140,(255,205,60),540,1675,1,a)
    else:
        text(im,'PRESSURE',62,(205,205,215),540,1510,1,1,'Bold',4); cv2.rectangle(im,(150,1560),(930,1604),(62,44,48),-1); pq=np.log2(n)/12*.35+.65*dr; cv2.rectangle(im,(150,1560),(150+int(780*pq),1604),mix((110,235,90),(60,60,255),pq**1.2),-1)
        if dr>.42 and (f//8)%2: text(im,'TOO MANY!',150,(255,75,60),540,1705)
    return im
P1=PP[OFF[FS-1]:].astype(float); _g=np.random.default_rng(2); _d=P1/(np.linalg.norm(P1,axis=1)[:,None]+1e-6); V1=_d*(_g.uniform(350,2300,LIM)[:,None])+_g.normal(0,170,(LIM,2)); C1=PAL[CC[OFF[FS-1]:]]
flug=lambda v:P1+V1*(1-math.exp(-1.5*v))/1.5+np.array((0,950*v*v))
def ende(v):
    rn=np.random.default_rng(int(v*FPS)+9); im,gl=leer(mix((20,14,84),(64,34,20),min(1,v/1.5))); am=48*math.exp(-v*3.2); w=float(WI[-1])+7*v*math.exp(-v*.9)+(0 if v<2 else 0)
    q=flug(v); s=(np.abs(q[:,0])<580)&(q[:,1]<1090)&(q[:,1]>-960)
    if s.any() and v<2.6: kugeln(im,gl,q[s],flug(max(0,v-.03))[s],C1[s],np.full(s.sum(),9.),7.5)
    k=min(1,max(0,(v-2.0)/.35)); zahnrad(im,w,CX+rn.normal()*am,CY+rn.normal()*am,1+.55*math.exp(-v*2.2)*min(1,v*14),max(0,1-v*1.2))
    if k>0:
        ring(im,gl,CX,CY,0,v,0,0,k); x=min(1,max(0,(v-2.35)/1.0)); b=v-3.45      # eine Kugel ist uebrig
        if b<0: y=-440+160*x*x; kugeln(im,gl,np.array([(0.,y)]),np.array([(0.,y-14*x)]),GOLD[None],np.array([9.]),25,CX,CY,k)
        else:
            y1=-RA-26-120*math.sin(min(1,b/1.1)*math.pi/2); y2=min(118,-JI+28+60*b+420*b*b)
            for yy,c,g in((y1,GOLD,-1),(y2,PAL[1],1)): kugeln(im,gl,np.array([(g*14*b,yy)]),np.array([(g*14*b,yy-g*10)]),c[None],np.array([b]),23)
            if b<.22: funken(im,gl,CX,CY-275,b/.22,5,16); funken(im,gl,CX,CY-JI,b/.22,6,12)
    glanz(im,gl)
    if am>.5: im=cv2.warpAffine(im,np.float32([[1.03,0,rn.normal()*am-16],[0,1.03,rn.normal()*am-27]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    scherben(im,RW,v,(120,150,255),4,30,1.3,12); scherben(im,RW,v,(255,255,255),8,22,1.0,6,1.5); welle(im,310,v,(120,200,255),1.3,235); welle(im,60,v-.2,(200,120,255),1.2,200); im+=255*math.exp(-v*5)
    if v<1.8: text(im,'BOOM!',300,(255,205,60),540,CY,1+.6*max(0,1-v/.16),min(1,(1.8-v)/.25))
    if 2.3<v<3.45: text(im,'1 BALL LEFT…',140,(255,255,255),540,1560,1+.3*max(0,1-(v-2.3)/.14))
    if v>=3.45: text(im,'OH NO!',230,(255,75,60),540,1590,1+.5*max(0,1-(v-3.45)/.14)); text(im,'×2',200,(255,205,60),540,200,1+.5*max(0,1-(v-3.45)/.14))
    return im
def aufhaenger(g):
    if g<STAND:                                          # Zoom auf das klemmende Rad
        im=bild(FS-STAND+g,False); z=1.34-.34*(g/STAND)**.7; im=cv2.warpAffine(im.astype(np.float32),np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]),(W,H)); s=1+.5*max(0,1-g/7)
        im[:420]*=np.linspace(.15,1,420)[:,None,None]; im[1430:]*=np.linspace(1,.15,490)[:,None,None]
        text(im,'4,096',260,(255,75,60),540,190,s); text(im,'DON\'T BLINK!',190,(255,255,255),540,1640,s+.02*math.sin(g)); return im+170*math.exp(-g/2.5)
    x=(g-STAND)/(SPUL-1); n=LIM**(1-x); f=int(np.searchsorted(N,n)); im=bild(min(f,FS-1),True,True)      # Rueckspulen: 4096 -> 1
    for y in range((g*53)%240,H,240): im[y:y+14]=np.roll(im[y:y+14],38,1)*1.25
    text(im,'REWIND',150,(255,255,255),610,1620)
    for i in(0,1): cv2.fillPoly(im,[np.array([(120+i*66,1612),(180+i*66,1570),(180+i*66,1654)])],(60,205,255),cv2.LINE_AA)
    return im
def cover():
    f=FS-10; im=bild(f,False); im[:470]*=np.linspace(.12,1,470)[:,None,None]; im[1360:]*=np.linspace(1,.10,560)[:,None,None]
    text(im,'1 BALL',270,(255,205,60),540,190); text(im,'VS GEAR',235,(255,255,255),540,1545); text(im,'IT SPLITS ×2',165,(255,75,60),540,1735); return im
def film(g): return aufhaenger(g) if g<HK else bild(g-HK) if g<HK+F else cover()
if __name__=='__main__':
    sp=lambda p,im:cv2.imwrite(p,np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95]); m=sys.argv[1]
    if m=='cover': sp('../covers/zahnrad-vertikal.jpg',cover())
    elif m=='probe': sp(sys.argv[2],np.vstack([np.hstack([cv2.resize(np.clip(film(int(g)),0,255).astype(np.uint8),(360,640),interpolation=cv2.INTER_AREA) for g in z]) for z in np.array_split(sys.argv[3:],2)]))
    else:
        os.makedirs('f',exist_ok=True)
        for g in range(int(m),GES,int(sys.argv[2])): sp(f'f/{g:05d}.jpg',film(g))
