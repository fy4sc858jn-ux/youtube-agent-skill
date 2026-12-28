# Bild + Schnitt: Aufhaenger (das Loch verschlingt den Titel), Hauptteil, Titelbild
from kern import *
import sim
Z=np.load('sim.npz'); N,E,RR,FR=(Z[k] for k in('N','E','R','FR')); T1,TB=float(Z['T1']),float(Z['TB']); OFF=np.concatenate([[0],np.cumsum(N)]); PP,VV,AA=Z['P'],Z['V'],Z['A']; F=len(N)
HK=100; CV=12; GES=HK+F+CV; T1F=int(round(T1*FPS)); H0=T1F-88                 # Aufhaenger endet, wenn das Loch am groessten ist
PAL=np.array([(255,58,150),(40,200,255),(255,130,40),(40,235,150),(160,80,255),(255,214,40),(255,70,85)],float)[:,::-1]; GOLD=np.array((60,205,255),float)
rg=np.random.default_rng(3); S=np.zeros((H,W,3),np.float32)                      # Sternenhimmel mit Nebel und Gitter
nb_=sum(cv2.resize(rg.random((k*16//9+1,k+1)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*a for k,a in((4,.5),(9,.3),(20,.2)))
nb2=cv2.resize(rg.random((9,5)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); nb_=np.clip((nb_-.42)*2.6,0,1)[...,None]; S+=nb_*(np.array((95,28,60),np.float32)*nb2[...,None]+np.array((70,45,8),np.float32)*(1-nb2[...,None]))+np.array((16,7,9),np.float32)
for x in range(0,W+1,90): cv2.line(S,(x,0),(x,H),(74,44,52),2,cv2.LINE_AA)
for y in range(5,H+1,90): cv2.line(S,(0,y),(W,y),(74,44,52),2,cv2.LINE_AA)
for _ in range(900): b=rg.random()**3; cv2.circle(S,(q8(rg.uniform(0,W)),q8(rg.uniform(0,H))),q8(.8+2.4*b),tuple(np.array((255,235,220))*(.35+.65*b)),-1,cv2.LINE_AA,3)
h2,w2=H//2,W//2; Y,X=np.mgrid[0:h2,0:w2].astype(np.float32); DX,DY=X*2-CX,Y*2-CY; RD=np.sqrt(DX*DX+DY*DY)+1e-3; TH=np.arctan2(DY,DX); S2=cv2.resize(S,(w2,h2),interpolation=cv2.INTER_AREA)
RN=cv2.GaussianBlur(np.tile(rg.random((64,256)).astype(np.float32),(1,3)),(0,0),sigmaX=9,sigmaY=1.1)[:,256:512]; RN=(RN-RN.min())/(RN.max()-RN.min())
def raum(R,t,hell=1.):
    """Himmel mit Gravitationslinse, Akkretionsscheibe und Photonenring, halbe Aufloesung"""
    if R<1: return S2*hell
    a=R*1.55; q=np.maximum(0,RD-a*a/RD*np.exp(-np.maximum(0,RD-R*3)/(R*3+200))); k=q/RD; im=cv2.remap(S2,((DX*k+CX)/2).astype(np.float32),((DY*k+CY)/2).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*hell
    u=(RD-R)/(R*.75+26); m=(u>0)&(u<1.5); uu,th=u[m],TH[m]; w=(th/(2*np.pi)*2+t*(.55+.9/(1+uu*2))+uu*.35)%1*255
    n=RN[np.clip((uu/1.5*63),0,63).astype(int),w.astype(int)]; I=np.exp(-uu*2.3)*(1-np.exp(-uu*30))*(.35+1.25*n)*(1+.55*np.cos(th-2.6))
    im[m]+=np.stack([40+130*np.exp(-uu*7),120+110*np.exp(-uu*3.5),np.full_like(uu,255)],1)*I[:,None]*1.35
    im+=np.exp(-((RD-R*1.03-2)/(2.2+R*.012))**2)[...,None]*np.array((190,225,255),np.float32)
    return im*np.clip((RD-R+2)/4,0,1)[...,None]
def zahl(im,e,seit,rot): text(im,f'{e:,}',185,rot,540,215,1+.10*max(0,1-seit/5))
def bild(f,kopf=True):
    t=f/FPS; u=t-TB; R=float(RR[f]); n=int(N[f]); o=OFF[f]; p,v,a=PP[o:o+n],VV[o:o+n],AA[o:o+n]; rn=np.random.default_rng(f); q=min(1,E[f]/sim.GRENZE); koll=T1<=t and u<0; still=koll and t-T1>.95
    if still:                                          # Stille: nur ein Punkt
        im=np.zeros((H,W,3),np.float32); w=t-T1-.95; im+=S*max(0,.35-w*1.2); s=np.zeros((H//4,W//4,3),np.float32); g=2+2.2*(.5+.5*math.sin(w*34))*(w/.8); cv2.circle(s,(CX//4,CY//4),int(3+g),(255,240,220),-1,cv2.LINE_AA); im+=cv2.resize(cv2.GaussianBlur(s,(0,0),2+g),(W,H)); cv2.circle(im,(CX,CY),6,(255,255,255),-1,cv2.LINE_AA)
        if w>.12: text(im,'…',200,(150,150,160),540,1510,1,min(1,(w-.12)*6))
        return im
    amp=(1.5+9*q**3)*(q>.12)+(12 if koll else 0)+(42*math.exp(-u*3.2) if u>=0 else 0); cx,cy=rn.normal()*amp,rn.normal()*amp; R2=0
    if u>2.5: x=min(1,(u-2.5)/.5); R2=26*(1+2.2*(x-1)**3+1.2*(x-1)**2)
    im=cv2.resize(raum(max(R,R2),t,1 if u<0 else 1+1.2*math.exp(-u*1.6)),(W,H),interpolation=cv2.INTER_LINEAR); gl=np.zeros((H//2,W//2,3),np.float32)
    if n: al=max(0,1-max(0,u-1.7)/.8) if u>0 else 1; c=PAL[a[:,1].astype(int)]; c=np.where((np.arange(n)[:,None]==0)&(E[f]==0),GOLD,c)
    if n and al>0: kugeln(im,gl,p,p-v*(.05 if u<0 else .035),c,a[:,0],max(5.2,20*n**-.17) if u<0 else 8,CX,CY,al)
    if u>2.9: w=min(1,(u-2.9)/1.5); x=-250-420*(1-w)**1.4; y=-330-60*(1-w); kugeln(im,gl,np.array([(x,y)]),np.array([(x-22,y-3)]),GOLD[None],np.array([9.]),20)
    glanz(im,gl)
    if max(R,R2)>1: r=max(R,R2); y0,y1,x0,x1=max(0,int(CY-r)-3),int(CY+r)+3,max(0,int(CX-r)-3),int(CX+r)+3; im[y0:y1,x0:x1]*=np.clip((cv2.resize(RD[y0//2:(y1+1)//2+1,x0//2:(x1+1)//2+1],None,fx=2,fy=2)[y0%2:y0%2+y1-y0,x0%2:x0%2+min(W,x1)-x0]-r+2)/4,0,1)[...,None]
    if (amp>.5): im=cv2.warpAffine(im,np.float32([[1.02,0,cx-CX*.02],[0,1.02,cy-CY*.02]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    if u<0:
        l=np.nonzero(FR[max(0,f-6):f+1])[0]; seit=6-l[-1] if len(l) and f>6 else 9; zahl(im,int(E[f]),seit,(255,255,255) if q<.6 else (255,int(255-150*q),int(255-190*q)))
        if kopf: text(im,'BALLS EATEN',56,(200,200,210),540,335,1,1,'Bold',4)
        if not kopf: pass
        elif t<4.2: a_=min(1,(4.2-t)/.3); text(im,'IT EATS 1',120,(255,255,255),540,1500,1,a_); text(im,'SPITS OUT 2',130,(255,205,60),540,1640,1,a_)
        elif q>.45 and not koll and (f//9)%2: text(im,'TOO BIG!',160,(255,70,60),540,1560)
        elif koll: text(im,'UH OH…',160,(255,255,255),540,1560,1+.4*max(0,1-(t-T1)/.15))
    else:
        welle(im,20,u,(120,210,255),1.5,230); welle(im,20,u-.22,(255,120,200),1.4,200); im+=255*math.exp(-u*4.5)
        if u<2.5: text(im,'BOOM!',300,(255,205,60),540,CY,1+.5*max(0,1-u/.18),min(1,(2.5-u)/.3))
        else: text(im,'HUNGRY AGAIN…',118,(255,255,255),540,1500,1+.3*max(0,1-(u-2.5)/.18)); text(im,'DON\'T FEED IT!',118,(255,205,60),540,1640,1,min(1,max(0,u-3.0)*5))
    return im
def aufhaenger(g):
    im=bild(min(H0+g,T1F-1),False); s=max(0,(g-46)/54)       # Schrift dreht sich ins Loch
    if s<1:
        L=np.zeros((H,W,3),np.float32); M=np.zeros((H,W,3),np.float32); k=1+.35*max(0,1-g/7)
        for z,c,y,z2 in(('DON\'T',(255,255,255),450,250),('FEED IT!',(255,60,50),1390,250)): text(L,z,z2,c,540,y,k); text(M,z,z2,(255,255,255),540,y,k); 
        if s>0:
            r=RD; e=s*s*2.1; q=(r**1.0+e*1500*(1-np.exp(-r/900))+e*260); w=TH-e*5.5*np.exp(-r/700); mx=cv2.resize((np.cos(w)*q+CX).astype(np.float32),(W,H)); my=cv2.resize((np.sin(w)*q+CY).astype(np.float32),(W,H)); L=cv2.remap(L,mx,my,cv2.INTER_LINEAR,borderValue=0); M=cv2.remap(M,mx,my,cv2.INTER_LINEAR,borderValue=0)
        d=cv2.GaussianBlur(cv2.resize(M,(w2,h2)),(0,0),7); im*=1-np.clip(cv2.resize(d,(W,H))/255*1.5,0,.85); m=M/255; im=im*(1-m)+L
    im+=170*math.exp(-g/3)
    if g>78:                                          # Kamera stuerzt ins Schwarze
        z=1+((g-78)/21)**2*4.2; im=cv2.warpAffine(im,np.float32([[z,0,CX*(1-z)],[0,z,CY*(1-z)]]),(W,H))
    return im
def cover():
    im=cv2.resize(raum(330,2.2),(W,H)); gl=np.zeros((H//2,W//2,3),np.float32); r=np.random.default_rng(5); a=r.uniform(0,6.28,240); d=r.uniform(380,860,240); p=np.stack([np.cos(a)*d,np.sin(a)*d],1); q=p*1.07+np.stack([p[:,1],-p[:,0]],1)*.09; kugeln(im,gl,p,q,PAL[r.integers(0,7,240)],np.full(240,9.),13); glanz(im,gl)
    im*=np.clip((cv2.resize(RD,(W,H))-330)/4,0,1)[...,None]; k=np.ones(H,np.float32); k[:470]=.35; k[1400:]=.35; im*=cv2.GaussianBlur(k[:,None],(1,121),0).reshape(H,1,1)
    text(im,'DON\'T',330,(255,255,255),540,300); text(im,'FEED IT!',290,(255,60,50),540,1590); text(im,f'{int(E[-1]):,}',165,(255,205,60),540,CY-30); text(im,'EATEN',90,(255,255,255),540,CY+105); return im
def film(g): return aufhaenger(g) if g<HK else bild(g-HK) if g<HK+F else cover()
if __name__=='__main__':
    sp=lambda p,im:cv2.imwrite(p,np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95]); m=sys.argv[1]
    if m=='cover': sp('../covers/schwarzes-loch-vertikal.jpg',cover())
    elif m=='probe': sp('probe.jpg',np.vstack([np.hstack([cv2.resize(np.clip(film(int(g)),0,255).astype(np.uint8),(432,768),interpolation=cv2.INTER_AREA) for g in z]) for z in np.array_split(sys.argv[2:],2)]))
    else:
        os.makedirs('f',exist_ok=True)
        for g in range(int(m),GES,int(sys.argv[2])): sp(f'f/{g:05d}.jpg',film(g))
