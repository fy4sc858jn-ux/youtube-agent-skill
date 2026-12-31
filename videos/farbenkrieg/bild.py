# Bild + Schnitt: Aufhaenger (Gelb ist fast tot), Krieg, 100 %, BOOM, Sieger, Titelbild
from kern import *
from sim import G,Z as ZE,RR
D=np.load('sim.npz'); PP,KK,OO,QQ,RG,raus,wut=(D[k] for k in('P','K','O','Q','RG','raus','wut')); FS=len(PP); PCT=QQ*100./(G*G); SIEG=int(QQ[-1].argmax())
NAME=('RED','BLUE','GREEN','YELLOW'); FB=np.array([(70,70,250),(255,140,40),(90,215,60),(40,205,255)],np.float32)      # BGR
ruhe=min(w for w in wut if w>0)-1.6                                      # der ruhige Anfang laeuft 1,5-fach
_zeit=[]; x=0.
while x<FS-1: _zeit.append(int(x)); x+=1.5 if x/60<ruhe else 1.
ZT=np.array(_zeit); FM=len(ZT); aus=lambda t:int(np.searchsorted(ZT,t*60))/FPS      # Simulationszeit -> Filmzeit
HK=112; STOP=54; NACH=int(5.6*FPS); F=FM+STOP+NACH; CV=12; GES=HK+F+CV
BOOM=(HK+FM+STOP)/FPS; SCHL=int(round(BOOM*140/60/4))*4; BEAT=BOOM/SCHL; AX,AY,AW=40,425,1000; MX,MY=540,925
_t=np.zeros((AW,AW),np.float32); _y,_x=np.mgrid[0:AW,0:AW]; _u=np.minimum(np.minimum(_x%ZE,ZE-_x%ZE),np.minimum(_y%ZE,ZE-_y%ZE)); TEX=(np.clip(_u/2.2,.35,1)*(1.06-.12*((_x%ZE+_y%ZE)/(2*ZE))))[...,None].astype(np.float32); IX=np.minimum((np.arange(AW)/ZE).astype(int),G-1)
takt=lambda g:max(0,1-((g/FPS)%BEAT)/BEAT*2.2)
def kugel(r,k,gesicht=None):
    """Kugel als Sprite; gesicht: None, 'wut' oder 'cool'"""
    S=int(r*1.25)+3; y,x=np.mgrid[-S:S,-S:S].astype(np.float32)/r; c=FB[k]; l=np.clip(1.28-.45*np.sqrt((x+.3)**2+(y+.42)**2),.5,1.2); a=(c*l[...,None]+np.exp(-((x+.38)**2+(y+.5)**2)/.05)[...,None]*150).clip(0,255).astype(np.float32).copy(order='C'); d=np.sqrt(x*x+y*y); P=lambda u,v:(q8(S+u*r),q8(S+v*r))
    if gesicht:
        for w in(-1,1): cv2.circle(a,P(w*.36,-.08),q8(.215*r),(255,255,255),-1,cv2.LINE_AA,3); cv2.circle(a,P(w*.32,-.04),q8(.11*r),(28,12,22),-1,cv2.LINE_AA,3)
        L=lambda q,f,b:cv2.polylines(a,[np.array([P(*z) for z in q])],False,f,max(1,int(b*r)),cv2.LINE_AA,3); X=np.linspace(-1,1,24)
        if gesicht=='wut':
            for w in(-1,1): L([(w*.68,-.50),(w*.12,-.22)],(28,12,22),.13)
            q=[(k*.44,.66-.22*(1-k*k)) for k in X]; cv2.fillPoly(a,[np.array([P(*z) for z in q+[(k*.44,.66-.02*(1-k*k)) for k in X[::-1]]])],(255,255,255),cv2.LINE_AA,3); L(q,(28,12,22),.05); L([(k*.44,.66-.02*(1-k*k)) for k in X],(28,12,22),.05); [L([(z,.46),(z,.64)],(28,12,22),.03) for z in(-.2,0,.2)]
        else:
            q=[(k*.52,.20) for k in X]+[(k*.52,.20+.52*math.sqrt(1-k*k)) for k in X[::-1]]; cv2.fillPoly(a,[np.array([P(*z) for z in q])],(40,14,70),cv2.LINE_AA,3); cv2.ellipse(a,P(0,.60),(q8(.24*r),q8(.10*r)),0,0,360,(110,95,240),-1,cv2.LINE_AA,3); cv2.fillPoly(a,[np.array([P(*z) for z in [(k*.50,.20) for k in X]+[(k*.48,.32) for k in X[::-1]]])],(255,255,255),cv2.LINE_AA,3)
    b=max(2.2,r*.07); a=np.where((d*r>r-b)[...,None],np.array((255,255,255),np.float32) if not gesicht else np.array((30,16,26),np.float32),a); return np.concatenate([a[...,::-1],np.clip((1-d)*r+.5,0,1)[...,None]*255],2).astype(np.float32)
_k={}
def setz(im,x,y,r,k,ges=None,kipp=0,al=1):
    q=(int(r),int(k),ges); _k.setdefault(q,None)
    if _k[q] is None: _k[q]=kugel(max(3,int(r)),k,ges)
    a=_k[q]
    if kipp: h=a.shape[0]; a=cv2.warpAffine(a,cv2.getRotationMatrix2D((h/2,h/2),kipp,1),(h,h))
    lege(im,a,x,y,1,al)
def krone(im,x,y,s): cv2.fillPoly(im,[np.round((np.array([(-1,.5),(-1.1,-.5),(-.5,0),(0,-.8),(.5,0),(1.1,-.5),(1,.5)])*s+(x,y))*8).astype(np.int32)],(50,215,255),cv2.LINE_AA,3)
def karte(i,hell=1.):
    """Spielfeld als 1000x1000-Bild; frisch eroberte Felder blitzen"""
    o=OO[i]; c=FB[o]*(.43*hell); bl=np.zeros((G,G),np.float32)
    for d in range(1,13):
        if i-d>=0: bl=np.maximum(bl,(OO[i-d]!=OO[i-d+1])*(1-(d-1)/12.))
    c=c+(np.array((255,255,255),np.float32)-c)*(bl[...,None]*.60); a=c[IX][:,IX]*TEX; oo=o[IX][:,IX]; e=np.zeros((AW,AW),np.float32); e[1:]+=oo[1:]!=oo[:-1]; e[:,1:]+=oo[:,1:]!=oo[:,:-1]; e=cv2.dilate(np.minimum(e,1),np.ones((5,5))); return (a*(1-e[...,None])+e[...,None]*np.array((255,250,250),np.float32)*.9).astype(np.float32),e
def feld(im,gl,i,ox=0,oy=0,kug=True):
    a,e=karte(i); x,y=int(AX+ox),int(AY+oy); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+AW),min(H,y+AW); im[y0:y1,x0:x1]=a[y0-y:y1-y,x0-x:x1-x]; ec=(e[...,None]*FB[OO[i][IX][:,IX]]*.5)[::2,::2]; gx,gy=x//2,y//2; gx0,gy0=max(0,gx),max(0,gy); gx1,gy1=min(W//2,gx+AW//2),min(H//2,gy+AW//2); gl[gy0:gy1,gx0:gx1]+=ec[gy0-gy:gy1-gy,gx0-gx:gx1-gx]
    cv2.rectangle(im,(x-6,y-6),(x+AW+5,y+AW+5),(255,240,245),7,cv2.LINE_AA); cv2.rectangle(gl,((x-6)//2,(y-6)//2),((x+AW+6)//2,(y+AW+6)//2),(200,120,170),6)
    if not kug: return
    p,k=PP[i],KK[i]; pv=PP[max(0,i-3)]; kv=KK[max(0,i-3)]; gross=[]
    for j in np.nonzero(k>=0)[0]:
        X,Y=x+p[j,0],y+p[j,1]; f=int(k[j]%4)
        if k[j]>=4: gross.append((j,f)); continue
        if kv[j]==k[j] and np.hypot(*(p[j]-pv[j]))<90: cv2.line(gl,(q8(X/2),q8(Y/2)),(q8((x+pv[j,0])/2),q8((y+pv[j,1])/2)),(FB[f]*.75).tolist(),7,cv2.LINE_AA,3)
        setz(im,X,Y,13,f)
    for j,f in gross:
        for d in range(12,0,-1):
            if i-d>=0 and KK[i-d][j]==k[j]: q=PP[i-d][j]; cv2.circle(gl,(q8((x+q[0])/2),q8((y+q[1])/2)),q8(31*(1-d/14)),(FB[f]*.34*(1-d/13)).tolist(),-1,cv2.LINE_AA,3)
        for n in range(14): a=n*math.pi/7+i*.13; r1=RR*(1.12+.30*abs(math.sin(i*.5+n*2.1))); cv2.fillPoly(im,[np.round(np.array([(x+p[j,0]+math.cos(a+s)*q,y+p[j,1]+math.sin(a+s)*q) for s,q in((-.2,RR*.9),(0,r1),(.2,RR*.9))])*8).astype(np.int32)],(40,150,255) if n%2 else (60,220,255),cv2.LINE_AA,3)
        setz(im,x+p[j,0],y+p[j,1],RR,f,'wut',8*math.sin(i*.7))
def grund(t,b): im,gl=leer((74,30,56)); return im,gl
def tafel(im,i):
    t=i/60; q=PCT[i]; fu=int(q.argmax()); x=60.; cv2.rectangle(im,(54,338),(1026,394),(255,240,245),-1)
    for k in range(4):
        w=960*q[k]/100; w>0 and cv2.rectangle(im,(int(round(x)),344),(int(round(x+w)),388),tuple(float(c) for c in FB[k]),-1); x+=w
        X=150+k*260; tot=raus[k]>0 and t>=raus[k]; rag=RG[i][k]>0; al=.35 if tot else 1; setz(im,X-90,275,28,k,None,0,al); text(im,'OUT' if tot else f'{q[k]:.0f}%',62 if k!=fu or tot else 70,(150,150,160) if tot else (255,120,60) if rag or q[k]<8 else (255,255,255),X+20,275,1+(.10*math.sin(i*.6) if rag else 0),1)
        if k==fu and not tot and t>2: krone(im,X-90,231,19)
WE=sorted([(wut[k],'w',k) for k in range(4) if wut[k]>0]+[(raus[k],'r',k) for k in range(4) if raus[k]>0])
def ansage(im,i,m,b):
    """Text unter dem Feld: letztes Ereignis"""
    t=i/60; s=m/FPS; ev=[(a,z,k) for a,z,k in WE if a<=t and aus(t)-aus(a)<(1.7 if z=='w' else 1.25)]
    if ev:
        a,z,k=ev[-1]; u=aus(t)-aus(a); c=tuple(int(v) for v in np.minimum(255,FB[k][::-1]*1.05+20)); p=1+.45*max(0,1-u/.12)
        if z=='w': text(im,f'{NAME[k]}:',130,c,540,1545,p); text(im,'RAGE MODE!',185,(255,255,255),540,1695,p*(1+.03*math.sin(i*.9)))
        else: text(im,f'{NAME[k]} IS OUT!',160,c,540,1590,p)
    elif s<2.5: text(im,'PICK A COLOR!',165,(255,255,255),540,1550,(1+.35*max(0,1-s/.12))*(1+.05*b),min(1,(2.5-s)/.15)); text(im,'MORE LAND = MORE BALLS',88,(255,215,60),540,1700,1,min(1,(2.5-s)/.15))
    elif s<5: text(im,'MORE LAND = MORE BALLS',100,(255,215,60),540,1580,1+.04*b)
    elif t>max(wut)+1.5 and sum(1 for k in range(4) if raus[k]<0 or t<raus[k])==2: text(im,'FINAL 2!',190,(255,255,255),540,1600,1+.05*b)
    else: k=int(PCT[i].argmax()); text(im,f'{NAME[k]} IS WINNING',120,tuple(int(v) for v in np.minimum(255,FB[k][::-1]*1.05+20)),540,1580,1+.04*b)
def titel(im,s,c=(255,255,255),z=170,k=1): text(im,s,z,c,540,115,k)
def bild(m,schrift_=True):
    b=takt(m+HK)
    if m>=FM+STOP: return ende((m-FM-STOP)/FPS)
    i=int(ZT[min(m,FM-1)]) if m<FM else FS-1; rn=np.random.default_rng(m); im,gl=grund(m/FPS,b); wild=(RG[i]>0).any(); st=max(0,(m-FM)/STOP); am=(5 if wild else 0)+(3+22*st if m>=FM else 0); feld(im,gl,i,rn.normal()*am,rn.normal()*am)
    if st>0: im[:]=im*(1+.35*st*math.sin(m*1.1)*st)
    glanz(im,gl)
    if not schrift_: return im
    if m>=FM: titel(im,'100%',(255,215,60),230,1+.4*max(0,1-(m-FM)/7)); text(im,f'ALL {NAME[SIEG]}!!',180,(255,255,255),540,1590,1+.4*max(0,1-(m-FM)/7)+.02*math.sin(m))
    else: titel(im,'COLOR WAR'); ansage(im,i,m,b)
    tafel(im,i); return im
_g=np.random.default_rng(4); TX,TY=[q.ravel() for q in np.meshgrid(np.arange(G),np.arange(G))]; TP=np.stack([TX*ZE+ZE/2-500,TY*ZE+ZE/2-500],1); _d=TP/(np.linalg.norm(TP,axis=1)[:,None]+1); TV=_d*_g.uniform(300,2000,len(TP))[:,None]+_g.normal(0,220,TP.shape); TW=_g.uniform(-14,14,len(TP)); TF=OO[0][TY,TX]
def ende(v):
    m=FM+STOP+v*FPS; g=HK+m; b=takt(g); rn=np.random.default_rng(int(m)); s0=min(1,max(0,(v-1.5)/.3)); im,gl=leer(mix((60,24,50),(FB[SIEG]*.36).tolist(),s0)); c=mix((120,60,110),FB[SIEG].tolist(),s0)
    for i in range(12): a=v*.8+i*math.pi/6; cv2.fillPoly(gl,[np.array([(270,462)]+[(int(270+1500*math.cos(a+d)),int(462+1500*math.sin(a+d))) for d in(0,.26)])],tuple(float(q)*(.10+.16*b*s0+.05*s0) for q in c),cv2.LINE_AA)
    im+=cv2.resize(gl,(W,H)); gl[:]=0
    if v<2.4:                                              # die Felder fliegen in allen vier Farben auseinander
        q=TP+TV*(1-math.exp(-1.4*v))/1.4+np.array((0,900*v*v))+(MX,MY); h=ZE*.52
        for i in np.nonzero((np.abs(q[:,0]-540)<580)&(np.abs(q[:,1]-960)<1000))[0]:
            a=TW[i]*v; cs,sn=math.cos(a)*h,math.sin(a)*h; e=np.round((np.array([(-cs+sn,-sn-cs),(cs+sn,sn-cs),(cs-sn,sn+cs),(-cs-sn,-sn+cs)])+q[i])*8).astype(np.int32); f=FB[SIEG if v<.12 else TF[i]]; cv2.fillPoly(im,[e],tuple(float(z)*.85 for z in f),cv2.LINE_AA,3); cv2.polylines(im,[e],True,(255,255,255),2,cv2.LINE_AA,3)
    glanz(im,gl); am=50*math.exp(-v*3.2)
    if am>.5: im=cv2.warpAffine(im,np.float32([[1.03,0,rn.normal()*am-16],[0,1.03,rn.normal()*am-27]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    welle(im,200,v,(120,220,255),1.3,235); welle(im,60,v-.2,(200,140,255),1.2,200); im+=255*math.exp(-v*5)
    if v<4*BEAT: text(im,'BOOM!',300,(255,255,255),540,925,1+.6*max(0,1-v/.16),min(1,(4*BEAT-v)/.15))
    k=v-4*BEAT
    if k>0:
        e=1-math.exp(-k*9)*math.cos(k*18); w=(g/FPS)/BEAT; hp=abs(math.sin(math.pi*w)); y=900-60*hp*min(1,k*2); r=int(280*max(.05,min(1.15,e)))//4*4; setz(im,540,y,r,SIEG,'cool',10*math.sin(math.pi*w)); krone(im,540,y-r*1.17,r*.32)
        text(im,f'{NAME[SIEG]} WINS!',220,(255,215,60),540,190,1+.5*max(0,1-k/.14)+.04*b); lo=PCT[:,SIEG].min(); text(im,f'FROM {lo:.0f}% TO 100%',118,(255,255,255),540,365,1,min(1,k*3))
        n=0
        for j in range(4):
            if j==SIEG: continue
            z=min(1,max(0,(k-.35-.1*n)/.12)); X=290+n*250; n+=1
            if z>0: setz(im,X,1350,int(64*z),j); a=26*z; [cv2.line(im,(q8(X-a),q8(1350-a*s)),(q8(X+a),q8(1350+a*s)),(255,255,255),14,cv2.LINE_AA,3) for s in(-1,1)]
        if k>.9: text(im,'DID YOU PICK IT?',140,(255,255,255),540,1590,1+.4*max(0,1-(k-.9)/.14)+.04*b)
    return im
MIN=int(PCT[:,SIEG].argmin())
def aufhaenger(g):
    i=int(wut[SIEG]*60)+2+int(g*.95); im,gl=grund(0,0); feld(im,gl,i); glanz(im,gl); j=[z for z in np.nonzero(KK[i]>=0)[0] if KK[i][z]==SIEG+4]; q=PP[i][j[0]] if j else (500,500); z=1.9-.72*(g/HK)**1.4; w=min(1,g/14); cx=np.clip(AX+q[0],28+540/z,1052-540/z); cy=AY+np.clip(q[1],230,770); im=cv2.warpAffine(im.astype(np.float32),np.float32([[z,0,540-z*cx],[0,z,930-z*cy]]),(W,H))
    im[:470]*=np.linspace(.10,1,470)[:,None,None]; im[1330:]*=np.linspace(1,.08,590)[:,None,None]; s=1+.5*max(0,1-g/7); c=tuple(int(v) for v in np.minimum(255,FB[SIEG][::-1]*1.05+10)); text(im,f'{NAME[SIEG]}: {max(1,PCT[MIN][SIEG]):.0f}%',240,c,540,170,s+.05*takt(g)); text(im,'ALMOST DEAD…',120,(255,255,255),540,335,1,min(1,g/8+.4)); text(im,'CAN IT WIN?',210,(255,255,255),540,1640,s+.05*takt(g))
    if g>HK-6: im=im+255*(g-HK+6)/6
    return im
def cover():
    i=int(wut[SIEG]*60)+45; im,gl=grund(0,0); feld(im,gl,i); glanz(im,gl); z=1.12; im=cv2.warpAffine(im.astype(np.float32),np.float32([[z,0,540-z*540],[0,z,950-z*925]]),(W,H)); im[:480]*=np.linspace(.05,1,480)[:,None,None]; im[1380:]*=np.linspace(1,.05,540)[:,None,None]; setz(im,540,950,260,SIEG,'wut',-8); text(im,f'{PCT[:,SIEG].min():.0f}% LEFT',250,(255,80,60),540,200); text(im,'CAN IT WIN?',205,(255,255,255),540,1640); return im
def film(g): return aufhaenger(g) if g<HK else bild(g-HK) if g<HK+F else cover()
if __name__=='__main__':
    sp=lambda p,im:cv2.imwrite(p,np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95]); m=sys.argv[1]
    if m=='cover': sp('../covers/farbenkrieg-vertikal.jpg',cover())
    elif m=='probe': sp(sys.argv[2],np.vstack([np.hstack([cv2.resize(np.clip(film(int(g)),0,255).astype(np.uint8),(360,640),interpolation=cv2.INTER_AREA) for g in z]) for z in np.array_split(sys.argv[3:],2)]))
    else:
        os.makedirs('f',exist_ok=True)
        for g in range(int(m),GES,int(sys.argv[2])): sp(f'f/{g:05d}.jpg',film(g))
