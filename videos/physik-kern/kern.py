# Gemeinsamer Kern der Physik-Shorts: Kugelphysik, Zeichnen, Toene
import numpy as np, numba as nb, cv2, math, wave, os, sys
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
FPS=60; SUB=6; W,H=1080,1920; CX,CY=540,905; SR=44100
@nb.njit(cache=True)
def schritt(p,v,n,r,R,hub,speed,dt,team,pb,flip,wand):
    """Schwerelos, Tempo bleibt bei speed. team/pb: treffen sich zwei Farben, gewinnt Farbe 1 mit Wahrscheinlichkeit pb.
    flip[i]=1: Farbe gewechselt, wand[i]=1: Wand getroffen"""
    for i in range(n): p[i,0]+=v[i,0]*dt; p[i,1]+=v[i,1]*dt
    c=2*r+.5; G=int(2*R/c)+3; head=-np.ones((G,G),nb.int64); nxt=-np.ones(n,nb.int64)
    for i in range(n):
        a=min(max(int((p[i,0]+R)/c)+1,0),G-1); b=min(max(int((p[i,1]+R)/c)+1,0),G-1); nxt[i]=head[a,b]; head[a,b]=i
    for a in range(G):
        for b in range(G):
            i=head[a,b]
            while i>=0:
                for q in range(5):
                    e=a+(0,1,1,0,-1)[q]; f=b+(0,0,1,1,1)[q]
                    if e<0 or f<0 or e>=G or f>=G: continue
                    j=nxt[i] if q==0 else head[e,f]
                    while j>=0:
                        dx=p[j,0]-p[i,0]; dy=p[j,1]-p[i,1]; d2=dx*dx+dy*dy
                        if d2<4*r*r and d2>1e-9:
                            d=np.sqrt(d2); nx=dx/d; ny=dy/d; o=(2*r-d)*.5; p[i,0]-=nx*o; p[i,1]-=ny*o; p[j,0]+=nx*o; p[j,1]+=ny*o
                            vn=(v[j,0]-v[i,0])*nx+(v[j,1]-v[i,1])*ny
                            if vn<0:
                                v[i,0]+=nx*vn; v[i,1]+=ny*vn; v[j,0]-=nx*vn; v[j,1]-=ny*vn
                                if pb>=0 and team[i]!=team[j]:
                                    s=1 if np.random.random()<pb else 0; k=i if team[i]!=s else j; team[k]=s; flip[k]=1
                        j=nxt[j]
                i=nxt[i]
    for i in range(n):
        x,y=p[i]; d=np.sqrt(x*x+y*y)+1e-9; nx=x/d; ny=y/d; vn=v[i,0]*nx+v[i,1]*ny
        if d>R-r:
            p[i,0]=nx*(R-r); p[i,1]=ny*(R-r)
            if vn>0:
                v[i,0]-=2*vn*nx; v[i,1]-=2*vn*ny; wand[i]=1; a=np.random.normal(0,.12); ca,sa=np.cos(a),np.sin(a); vx,vy=v[i]; v[i,0]=vx*ca-vy*sa; v[i,1]=vx*sa+vy*ca
        elif d<hub+r:
            p[i,0]=nx*(hub+r); p[i,1]=ny*(hub+r)
            if vn<0: v[i,0]-=2*vn*nx; v[i,1]-=2*vn*ny
        q=np.sqrt(v[i,0]**2+v[i,1]**2)+1e-9; k=1+(speed/q-1)*.2; v[i,0]*=k; v[i,1]*=k
@nb.njit
def saat(s): np.random.seed(s)
# ---------- Zeichnen
q8=lambda v:int(round(v*8))
_c={}
def schrift(s,z,col,w='Black',track=0):
    col=tuple(int(c) for c in col); k=(s,z,col,w,track)
    if k not in _c:
        f=ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf',z); L=sum(f.getlength(c)+track for c in s) if track else f.getlength(s)
        im=Image.new('RGBA',(int(L)+40,int(z*1.4)),(0,0,0,0)); d=ImageDraw.Draw(im); x=20
        if track:
            for c in s: d.text((x,0),c,font=f,fill=col+(255,)); x+=f.getlength(c)+track
        else: d.text((20,0),s,font=f,fill=col+(255,))
        _c[k]=np.asarray(im).astype(np.float32)
    return _c[k]
def lege(im,a,cx,cy,sc=1,al=1):
    if al<=0: return
    if sc!=1: a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR)
    h,w=a.shape[:2]; x=int(round(cx-w/2)); y=int(round(cy-h/2)); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    q=a[y0-y:y1-y,x0-x:x1-x]; m=q[...,3:]/255*al; im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-m)+q[...,2::-1]*m
def text(im,s,z,col,cx,cy,sc=1,al=1,w='Black',track=0):
    a=schrift(s,z,col,w,track); g=min(1,1040/(a.shape[1]*sc)); lege(im,a,cx,cy,sc*g,al)          # nie breiter als das Bild
def mix(a,b,p): return tuple(a[i]+(b[i]-a[i])*p for i in range(3))
_Y,_X=np.mgrid[0:H//4,0:W//4].astype(np.float32); VG=cv2.resize(np.exp(-((_X*4-CX)**2+(_Y*4-CY)**2)/(2*560**2)),(W,H))[...,None]
def leer(col): return VG*np.array(col,np.float32)+np.array((7,4,5),np.float32), np.zeros((H//2,W//2,3),np.float32)
def glanz(im,gl):
    g=cv2.resize(gl,(W//4,H//4),interpolation=cv2.INTER_AREA); im+=cv2.resize(cv2.GaussianBlur(g,(0,0),4)*.95+cv2.GaussianBlur(g,(0,0),16)*.9,(W,H),interpolation=cv2.INTER_LINEAR)
def kugeln(im,gl,pn,po,col,alt,r,cx=CX,cy=CY,al=1):
    n=len(pn); dn=min(1,max(0,(n-150)/900)); hk=.45+.4*dn; hl=140-95*dn; ga=.62-.4*min(1,max(0,n-200)/1000)
    for i in range(n):
        x,y=cx+pn[i,0],cy+pn[i,1]
        if not(-60<x<W+60 and -60<y<H+60): continue
        e=alt[i]; pop=1+.45*max(0,1-e/.18); rr=r*pop; wi=max(0,1-e/.22)*(1-.55*dn); c=(col[i]*(1-wi)+255*wi)*al
        if not np.isnan(po[i,0]): cv2.line(gl,(q8(x/2),q8(y/2)),(q8((cx+po[i,0])/2),q8((cy+po[i,1])/2)),tuple(c*(.34-.16*dn)),max(1,int(r*.7)),cv2.LINE_AA,3)
        cv2.circle(gl,(q8(x/2),q8(y/2)),q8(rr*.5),tuple(c*ga),-1,cv2.LINE_AA,3); o=(q8(x),q8(y))
        cv2.circle(im,o,q8(rr),tuple(c*.8),-1,cv2.LINE_AA,3); cv2.circle(im,(q8(x-rr*.10),q8(y-rr*.12)),q8(rr*.8),tuple(c),-1,cv2.LINE_AA,3); cv2.circle(im,(q8(x-rr*.28),q8(y-rr*.32)),q8(rr*.32),tuple(c*hk+hl*al),-1,cv2.LINE_AA,3)
def bogen(im,cx,cy,R,a,b,col,d):
    cv2.polylines(im,[np.array([(q8(cx+math.cos(u)*R),q8(cy+math.sin(u)*R)) for u in np.linspace(a,b,max(3,int(abs(b-a)*30)))])],False,tuple(col),d,cv2.LINE_AA,3)
def scherben(im,R,u,col,seed,n=26,dauer=1.1,d=8,tempo=1):
    if not 0<=u<dauer: return
    g=np.random.default_rng(seed); al=1-u/dauer
    for i in range(n):
        a=(i+.5)/n*2*math.pi; s=g.uniform(350,1100)*u*tempo; ro=g.uniform(-6,6)*u; mx,my=CX+math.cos(a)*(R+s),CY+math.sin(a)*(R+s); hw=math.pi/n*.8; c,q=math.cos(ro),math.sin(ro); P=[]
        for b in np.linspace(-hw,hw,5): x=(math.cos(a+b)-math.cos(a))*R; y=(math.sin(a+b)-math.sin(a))*R; P.append((q8(mx+x*c-y*q),q8(my+x*q+y*c)))
        cv2.polylines(im,[np.array(P)],False,tuple(v*al for v in col),d,cv2.LINE_AA,3)
def welle(im,R,u,col=(255,255,255),dauer=.8,st=200):
    if not 0<=u<dauer: return
    s=np.zeros((H//4,W//4,3),np.float32); k=1-u/dauer; cv2.circle(s,(q8(CX/4),q8(CY/4)),q8((R+u*1500)/4),tuple(c*k*st/255 for c in col),max(1,int(12*k)),cv2.LINE_AA,3); im+=cv2.resize(cv2.GaussianBlur(s,(0,0),3),(W,H))
def rendern(bild,F,blend=42):
    """bild.py probe t1 t2 .. | bild.py k n ; das Ende blendet in Bild 0 (nahtlose Schleife)"""
    def fertig(f):
        im=np.clip(bild(f),0,255).astype(np.uint8); u=(f-(F-blend))/blend
        return cv2.addWeighted(im,1-u,np.clip(bild(0),0,255).astype(np.uint8),u,0) if u>0 else im
    os.makedirs('f',exist_ok=True)
    if sys.argv[1]=='probe': cv2.imwrite('probe.jpg',np.hstack([cv2.resize(fertig(int(float(a)*FPS)),(540,960),interpolation=cv2.INTER_AREA) for a in sys.argv[2:]]))
    else:
        for f in range(int(sys.argv[1]),F,int(sys.argv[2])): cv2.imwrite(f'f/{f:05d}.jpg',fertig(f),[cv2.IMWRITE_JPEG_QUALITY,95])
# ---------- Ton
tt=lambda d:np.arange(int(d*SR))/SR
tief=lambda x,k:np.convolve(x,np.ones(k)/k,'same')
SK=[0,3,5,7,10]; note=lambda k:220*2**((SK[k%5]+12*(k//5))/12)
_z={}
def zupf(k):
    if k not in _z:
        f=note(k); t=tt(.55); _z[k]=(np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.22*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*18))*np.exp(-t*8)*np.minimum(1,t/.002)
    return _z[k]
def add(b,x,t,g=1):
    i=int(t*SR)
    if 0<=i<len(b): m=min(len(x),len(b)-i); b[i:i+m]+=x[:m]*g
def motor(rpm,laut,rng,diesel=0):
    ph=np.cumsum(rpm/60)/SR; x=np.zeros(len(rpm))
    for h,a in((.5,.25),(1,.35),(1.5,.3),(2,.6),(3,.35),(4,1),(6,.4),(8,.55),(12,.3)): x+=a*np.sin(2*np.pi*ph*h+h*1.7+.5*np.sin(np.pi*ph))
    n=tief(rng.normal(size=len(rpm)),10)*.5; k=(np.sin(4*np.pi*ph)>.8)*tief(rng.normal(size=len(rpm)),3)*diesel
    return tief(np.tanh(x*1.5)+n+k,5)*laut
def knall(rng,d=3.2): t=tt(d); return np.tanh(np.sin(2*np.pi*np.cumsum(32+120*np.exp(-t*9))/SR)*np.exp(-t*2.1)*1.3+tief(rng.normal(size=len(t)),30)*np.exp(-t*2.6)*5+tief(rng.normal(size=len(t)),4)*np.exp(-t*7))
def klirr(rng): t=tt(.2); return np.sin(2*np.pi*rng.uniform(1200,5200)*t)*np.exp(-t*30)
def schreibe(y):
    y=np.tanh(y*1.15)*.9; e=int(.02*SR); y[-e:]*=np.linspace(1,0,e); w=wave.open('ton.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes())
