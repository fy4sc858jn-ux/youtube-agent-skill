# Zwischenbilder, Filmlook, Staub, Schrift -> f/ ; fertig.py <ordner mit bildern> k n  |  fertig.py <ordner> probe 1 2 3
import sys; from kern import *; from daten import FPS as BF,START,LANG,ENDE,KNALL,TON
FR=sys.argv[1]; O=sorted(START,key=START.get); weich=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); rd=lambda i:cv2.imread(f'{FR}/{i:05d}.jpg') if os.path.exists(f'{FR}/{i:05d}.jpg') else None
def warp(im,fl,k): h,w=fl.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); return cv2.remap(im,x+fl[...,0]*k,y+fl[...,1]*k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def quelle(i):
    im=rd(i)
    if im is None: a,b=rd(i-1),rd(i+1); A,B=(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in(a,b)); im=cv2.addWeighted(warp(a,weich.calc(A,B,None),-.5),.5,warp(b,weich.calc(B,A,None),-.5),.5,0)
    return im
Yv,Xv=np.mgrid[-1:1:1920j,-1:1:1080j]; VIG=(1-.24*np.clip(Xv**2*.5+Yv**2*.8,0,1.3)**1.4)[...,None].astype(np.float32)
def film(im,i):
    x=im.astype(np.float32)/255; h=np.clip(x-.80,0,1); x=x+cv2.resize(cv2.GaussianBlur(cv2.resize(h,(270,480),interpolation=cv2.INTER_AREA),(0,0),8),(1080,1920))*.7; x=np.clip(x,0,1); x=x+(x*x*(3-2*x)-x)*.55; l=x.mean(2,keepdims=True); x=l+(x-l)*1.10; x*=1+(l-.45)*np.array([-.06,0,.05],np.float32); x*=VIG*.95
    g=cv2.resize(np.random.default_rng(i).normal(0,.014,(960,540)).astype(np.float32),(1080,1920))[...,None]; return np.clip(x+g*(1.1-l),0,1)*255
def fbm(s,n=256):
    r=np.random.default_rng(s); a=0; w=1
    for k in(4,8,16,32,64): a=a+w*cv2.resize(r.random((k,k)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC); w*=.55
    a-=a.min(); return a/a.max()
_y,_x=np.mgrid[-1:1:256j,-1:1:256j].astype(np.float32); _r=np.hypot(_x,_y); WO=[(np.clip(1-_r-(fbm(50+k)-.5)*.55,0,1)**1.3*np.clip((fbm(k)-.15)*1.6,0,1),fbm(k+9)) for k in range(8)]
def staub(im,u,n,col,cx,cy,br,st,seed,hoch=0):
    """Staubwolke u Sekunden nach dem Knall"""
    if not 0<=u<2.6: return
    g=np.random.default_rng(seed); A=np.zeros((960,540),np.float32); S=np.zeros_like(A)
    for i in range(n):
        a,q=WO[i%8]; w=g.uniform(0,6.28); d=br*(1-math.exp(-u*g.uniform(2,5)))*g.uniform(.2,1); R=(60+150*(1-math.exp(-u*2.2)))*g.uniform(.6,1.2); x=(cx+math.cos(w)*d)/2; y=(cy+math.sin(w)*d*.45-hoch*u+20*u)/2; M=cv2.getRotationMatrix2D((128,128),i*47+u*20,R/128); M[:,2]+=(x-128,y-128); al=cv2.warpAffine(a,M,(540,960))*st*math.exp(-u*1.7)*min(1,u*14); S=S*(1-al)+(.62+.38*cv2.warpAffine(q,M,(540,960)))*al; A=A*(1-al)+al
    A=cv2.resize(A,(1080,1920))[...,None]; im[:]=im*(1-A)+cv2.resize(S,(1080,1920))[...,None]*np.array(col[::-1],np.float32)
def zeile(im,s,z,col,y,sc=1,al=1,grund=None):
    """Schrift mit dunklem Rand, wahlweise auf farbigem Balken"""
    if al<=0: return
    a=schrift(s,z,col); g=min(1,1010/(a.shape[1]*sc)); sc*=g; b,h=a.shape[1]*sc,z*sc
    if grund: x0,x1=int(540-b/2-14),int(540+b/2+14); y0,y1=int(y-h*.66),int(y+h*.60); X0,X1=max(0,x0),min(W,x1); im[y0:y1,X0:X1]=im[y0:y1,X0:X1]*(1-al)+np.array(grund[::-1],np.float32)*al
    else:
        m=np.pad(a[...,3],24); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((13,13),np.uint8)),(0,0),4); k=np.dstack([np.full(m.shape,8.,np.float32)]*3+[np.clip(m*1.15,0,255)]); lege(im,k,540,y,sc,al*.9)
    lege(im,a,540,y,sc,al)
pop=lambda u,k=.45:1+k*max(0,1-u/.16)
aus=lambda t,a,b:0 if not a<=t<b else min(1,(b-t)/.2)
def wert(P,f):
    for (a,x),(b,y) in zip(P,P[1:]):
        if a<=f<=b: return x+(y-x)*(f-a)/(b-a)
    return P[-1][1]
NAME={2:'GARTENZWERG',1:'EISBLOCK',3:'GUMMIENTE',4:'DIAMANT'}; GELB=(255,214,60); WEISS=(255,255,255)
def bild(i):
    n=[k for k in O if START[k]<=i][-1]; f=i-START[n]+1; u=(f-1)/24; im=cv2.resize(quelle(i),(1080,1920),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); im=np.clip(im*1.35-cv2.GaussianBlur(im,(0,0),1.6)*.35,0,255)
    s=lambda k:(f-k)/24
    if n==2: staub(im,s(52),16,(214,190,172),540,820,520,.55,1)
    if n==1: staub(im,s(44),14,(236,244,255),540,800,520,.42,2)
    if n==4: staub(im,s(121),30,(120,112,108),540,850,800,.62,3,140)
    im=film(im,i)
    if n==4 and f>=121: im+=255*math.exp(-s(121)*9)*np.array((.7,.9,1))
    # Kopfzeile: Runde und Presskraft
    r=O.index(n)+1; al=1 if not(n==4 and f>=121) else max(0,1-s(121)*3); im[:470]*=np.linspace(.45,1,470)[:,None,None]
    if al>0: zeile(im,f'{r}. {NAME[n]}',92,WEISS,190,pop(u,.35),al)
    t=wert(TON[n],f); q=min(1,t/100)**.6; j=np.random.default_rng(i).normal(0,1.6*q if n==4 else 0,2)
    if t>0 and al>0: zeile(im,(f'{t:.1f}'.replace('.',',') if t<10 else f'{int(t)}')+' TONNEN',84,tuple(int(v) for v in mix(GELB,(255,60,45),q if n==4 else 0)),318+j[1],1+.12*q*(n==4),al)
    if n==2:
        zeile(im,'Kann der Kolben ALLES zerdrücken?',74,(20,16,18),1540,1,aus(u,-1,1.75),GELB); zeile(im,'KNACK!',190,GELB,1440,pop(s(52)),aus(s(52),0,.9)); zeile(im,'Kolben 1 : 0 Zwerg',88,WEISS,1440,pop(s(76)),aus(s(76),0,1.7))
    if n==1: zeile(im,'KRRRK!',190,(170,225,255),1440,pop(s(44)),aus(s(44),0,.9)); zeile(im,'Kolben 2 : 0 Eis',88,WEISS,1440,pop(s(68)),aus(s(68),0,1.4))
    if n==3: zeile(im,'QUIETSCH!',170,GELB,1440,pop(s(38)),aus(s(38),0,.85)); zeile(im,'PLATT!',190,WEISS,1440,pop(s(58)),aus(s(58),0,.55)); zeile(im,'Ente ÜBERLEBT!',124,GELB,1440,pop(s(78)),aus(s(78),0,1.8))
    if n==4:
        zeile(im,'Letzte Runde...',92,WEISS,1440,1,aus(u,.2,1.6)); zeile(im,'HÄLT DER MOTOR?',118,(255,90,60),1440,pop(s(76))+.02*math.sin(f*1.4),aus(s(76),0,1.85))
        zeile(im,'MOTOR KAPUTT!',146,(255,70,50),330,pop(s(133)),aus(s(133),0,2.6)); zeile(im,'DIAMANT GEWINNT!',116,GELB,330,pop(s(196)),aus(s(196),0,9)); zeile(im,'Was soll er als Nächstes zerdrücken?',70,(20,16,18),1440,pop(s(176),.2),aus(s(176),0,9),GELB)
        if f>=170:                                       # Funkeln am Diamanten
            for k,(x,y,p) in enumerate(((470,690,0),(640,760,1.7),(560,620,3.1))):
                e=max(0,math.sin(s(170)*3.2+p))**6*70
                if e>4: gl=np.zeros((480,270,3),np.float32); X,Y=x/4,y/4; cv2.line(gl,(q8(X-e/4),q8(Y)),(q8(X+e/4),q8(Y)),(255,)*3,1,cv2.LINE_AA,3); cv2.line(gl,(q8(X),q8(Y-e/4)),(q8(X),q8(Y+e/4)),(255,)*3,1,cv2.LINE_AA,3); im+=cv2.resize(gl+cv2.GaussianBlur(gl,(0,0),3)*5,(W,H))*.8
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':
    os.makedirs('f',exist_ok=True)
    if sys.argv[2]=='probe': cv2.imwrite('probe.jpg',np.hstack([cv2.resize(bild(int(a)),(405,720),interpolation=cv2.INTER_AREA) for a in sys.argv[3:]]))
    else:
        for i in range(int(sys.argv[2]),ENDE,int(sys.argv[3])): cv2.imwrite(f'f/{i:05d}.jpg',bild(i),[cv2.IMWRITE_JPEG_QUALITY,95])
