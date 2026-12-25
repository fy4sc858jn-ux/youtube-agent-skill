from kern import *
from sim import END,XL,XR,TOP,KY,KR,KL,KO,OT,TB,HUB,NM,winkel,krone
Z=np.load('sim.npz'); P,A,N,RR=(Z[k] for k in('P','A','N','R')); F=len(N)
PAL=np.array([(255,70,140),(50,190,255),(255,205,50),(255,125,45),(50,225,150),(165,90,255),(80,125,255),(255,80,85)],float)[:,::-1]; COL=PAL[np.random.default_rng(4).integers(0,8,NM)]; COL[0]=(255,245,235)
# ---------- Metallteile einmal in doppelter Groesse malen
class Teil:
    def __init__(s,w,h): s.w,s.h=w,h; s.im=np.zeros((h*2,w*2,3),np.float32); s.a=np.zeros((h*2,w*2),np.float32); s.y,s.x=np.mgrid[0:h*2,0:w*2].astype(np.float32)/2; s.r=np.random.default_rng(1)
    def fuell(s,m,col):
        col=np.asarray(col,np.float32); s.im=s.im*(1-m[...,None])+(col if col.ndim==3 else np.broadcast_to(col,s.im.shape))*m[...,None]; s.a=np.maximum(s.a,m)
    def maske(s,x0,y0,x1,y1,rd=6):
        dx=np.maximum(np.maximum(x0+rd-s.x,s.x-(x1-rd)),0); dy=np.maximum(np.maximum(y0+rd-s.y,s.y-(y1-rd)),0); return np.clip((rd-np.hypot(dx,dy))*2+.5,0,1)
    def metall(s,x0,y0,x1,y1,rd=6,hell=1.,quer=True,ton=(205,196,200)):
        u=(s.x-x0)/(x1-x0) if quer else (s.y-y0)/(y1-y0); g=.30+.75*np.exp(-((u-.27)/.13)**2)+.28*np.exp(-((u-.80)/.10)**2)+.16*u*(1-u)*4; n=cv2.GaussianBlur(s.r.normal(0,1,s.a.shape).astype(np.float32),(0,0),sigmaX=.6 if quer else 9,sigmaY=9 if quer else .6)*.10
        s.fuell(s.maske(x0,y0,x1,y1,rd),(np.clip(g+n,.08,1.15)*hell)[...,None]*np.array(ton,np.float32))
    def kreis(s,x,y,r0,r1,col): d=np.hypot(s.x-x,s.y-y); s.fuell(np.clip((r1-d)*2+.5,0,1)*np.clip((d-r0)*2+.5,0,1),col)
    def poly(s,pts,col): m=np.zeros(s.a.shape,np.uint8); cv2.fillPoly(m,[np.round(np.array(pts)*2*16).astype(np.int32)],255,cv2.LINE_AA,4); s.fuell(m.astype(np.float32)/255,col)
    def fertig(s): return np.dstack([s.im,s.a*255])
def kolben():
    s=Teil(684,190); x0,x1=4,680; s.metall(x0,6,x1,140,10); s.metall(x0+50,120,x1-50,184,14,.8)
    s.fuell(s.maske(x0,4,x1,14,5),(250,244,246))
    for y in(30,52,74): s.fuell(s.maske(x0-2,y,x1+2,y+11,2),(24,20,22)); s.metall(x0-3,y+1,x1+3,y+9,2,1.25)
    s.kreis(342,81+KO-75,0,46,(70,62,66)); s.kreis(342,81,0,36,(150,142,146)); s.kreis(342,81,0,24,(48,42,46)); return s.fertig()
def pleuel():
    s=Teil(170,int(KL)+170); c=85; y0,y1=70,70+KL; g=(.55+.55*np.exp(-((s.x-c+14)/10)**2))[...,None]*np.array((170,160,165)); s.poly([(c-26,y0),(c+26,y0),(c+40,y1),(c-40,y1)],g); s.poly([(c-11,y0+50),(c+11,y0+50),(c+20,y1-78),(c-20,y1-78)],(66,58,62))
    for y,r in((y0,46),(y1,70)): s.kreis(c,y,0,r,g*1.05); s.kreis(c,y,0,r*.62,(42,36,40)); s.kreis(c,y,0,r*.54,(205,196,200)); s.kreis(c,y,0,r*.30,(120,112,116))
    return s.fertig()
def kurbel():
    D=640; s=Teil(D,D); c=D/2; an=np.arctan2(s.y-c,s.x-c); g=(.40+.30*np.cos(an*2+.9)**2)[...,None]*np.array((165,155,160)); d=np.hypot(s.x-c,s.y-c)
    s.fuell(np.clip((150-d)*2,0,1)*np.clip((s.y-c+20)*2,0,1),g); s.poly([(c-62,c+30),(c+62,c+30),(c+50,c-KR),(c-50,c-KR)],g*1.1); s.kreis(c,c-KR,0,62,g*1.15); s.kreis(c,c,0,80,g*1.3); s.kreis(c,c,0,54,(46,40,44)); s.kreis(c,c,0,44,(200,190,195)); return s.fertig()
WH=690                                                    # Hoehe der Zylinderwand
def wand():
    s=Teil(170,WH)
    for y in range(22,WH-60,46): s.metall(2,y,130,y+20,5,.72,False)
    s.metall(112,0,168,WH,3,1.0); s.fuell(s.maske(158,0,168,WH,1),(236,228,232)); return s.fertig()
def kopf():
    s=Teil(940,190)
    for y in(4,42,80): s.metall(20,y,920,y+22,6,.70,False)
    s.metall(60,0,880,150,14,.62,False); s.metall(30,120,910,184,8,.95,False)
    for x in(270,670): s.metall(x-9,0,x+9,170,2,1.1); s.poly([(x-10,146),(x+10,146),(x+78,184),(x-78,184)],(.5+.5*np.exp(-((s.x-x+20)/26)**2))[...,None]*np.array((190,180,185)))
    s.metall(448,20,492,112,6,1.3,True,(240,240,245)); s.metall(436,100,504,140,4,1.1); s.metall(452,138,488,186,2,1.15); return s.fertig()
KOL,PLE,KUR,WAN,KOP=kolben(),pleuel(),kurbel(),wand(),kopf(); WAR=WAN[:,::-1].copy()
def setze(im,t,x,y,w=0,ax=None,ay=None,tint=(1,1,1),al=1):
    """Teil so zeichnen, dass sein Punkt (ax,ay) bei (x,y) liegt, um w gedreht"""
    h,b=t.shape[0]/2,t.shape[1]/2; ax=b/2 if ax is None else ax; ay=h/2 if ay is None else ay; R=int(math.hypot(max(ax,b-ax),max(ay,h-ay)))+2; x0,y0=max(0,int(x)-R),max(0,int(y)-R); x1,y1=min(W,int(x)+R),min(H,int(y)+R)
    if x1<=x0 or y1<=y0 or al<=0: return
    c,q=math.cos(w)*.5,math.sin(w)*.5; M=np.array([[c,-q,x-x0-(c*ax-q*ay)*2],[q,c,y-y0-(q*ax+c*ay)*2]]); a=cv2.warpAffine(t,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA); m=a[...,3:]/255*al; ro=im[y0:y1,x0:x1]; ro[:]=ro*(1-m)+a[...,:3]*np.array(tint,np.float32)*m
# Zylinder innen: dunkler Stahl mit Honspuren
yy,xx=np.mgrid[0:660,0:680].astype(np.float32); u=xx/680; g=.13+.27*np.exp(-((u-.24)/.14)**2)+.10*np.exp(-((u-.82)/.10)**2); hon=(np.sin((xx+yy*.6)*.9)+np.sin((xx-yy*.6)*.9))*.010; INN=(np.clip(g+hon,0,1)[...,None]*np.array((205,190,200),np.float32))
def murmel():
    n=160; y,x=(np.mgrid[0:n,0:n].astype(np.float32)-n/2+.5)/(n/2); d=np.hypot(x,y); a=np.arctan2(y,x); st=np.clip(np.cos(a*2+d*3.2)*3-1.4,0,1)*np.clip(1-d,0,1)*1.6; return d,np.clip(st,0,1)
MD,MS=murmel()
def glas(im,x,y,r,col,w,neu):
    s=int(r+3); x0,y0=int(x)-s,int(y)-s; n=2*s+1
    if x0<0 or y0<0 or x0+n>W or y0+n>H: return
    f=r/80; c,q=math.cos(w)*f,math.sin(w)*f; M=np.array([[c,-q,x-x0-(c-q)*79.5],[q,c,y-y0-(q+c)*79.5]]); st=cv2.warpAffine(MS,M,(n,n),flags=cv2.INTER_AREA)[...,None]; Y,X=np.mgrid[0:n,0:n].astype(np.float32); X=(X+x0-x)/r; Y=(Y+y0-y)/r; d=np.hypot(X,Y); m=np.clip((1-d)*r+.5,0,1)[...,None]
    lum=(.42+.55*np.clip(d,0,1)**2.2*np.clip(.5+.8*(Y+X*.3),0,1)+.25*(1-d))[...,None]; k=col*lum*1.15; k=k*(1-st*.75)+np.array((250,245,250))*st*.75; k=k*(1-.35*np.clip((d-.86)/.14,0,1)[...,None]); sp=np.exp(-(((X+.36)/.20)**2+((Y+.42)/.13)**2))[...,None]; k=k+255*sp*.95+60*np.exp(-(((X-.35)/.25)**2+((Y-.5)/.18)**2))[...,None]; k=k*(1-neu)+255*neu
    ro=im[y0:y0+n,x0:x0+n]; ro[:]=ro*(1-m)+k*m
ROT=np.cumsum(np.vstack([np.zeros((1,256)),np.nan_to_num(np.diff(P[:,:256,0],axis=0))]),0)
def risse(im,al):
    h=np.random.default_rng(12)
    for i in range(16):
        s=-1 if i%2 else 1; x=(XL-4 if s<0 else XR+4); y=h.uniform(620,1000); L=[(x,y)]
        for _ in range(5): L.append((L[-1][0]+s*h.uniform(4,12),L[-1][1]+h.normal(0,26)))
        if i<16*al: pt=[np.array([(q8(a),q8(b)) for a,b in L])]; cv2.polylines(im,pt,False,(20,12,14),7,cv2.LINE_AA,3); cv2.polylines(im,pt,False,(90,190,255),3,cv2.LINE_AA,3)
def bild(f):
    t=f/FPS; n=int(N[f]); a=winkel(t); y1=krone(a); b=t-TB; ex=b>=0; q=math.log2(max(n,1))/HUB; hz=max(0,(q-.45)/.55); L=t-OT; k=int((L>=0).sum()); seit=L[k-1] if k else 9; g=np.random.default_rng(f)
    druck=q*np.clip(1-(y1-678)/260,0,1) if not ex else 0; zl=0 if not ex else (b if b<.05 else .05+(b-.05)*.14 if b<.5 else .113+(b-.5)*.5+max(0,b-.9)*.5)
    im,gl=leer(tuple(np.array((34,18,14))*(1-hz)+np.array((10,10,46))*hz)); amp=(2+7*q)*math.exp(-seit*9)*(1 if k else 0)+(4*max(0,(t-TB+1.2)/1.2) if not ex else 22*math.exp(-b*4)); sx,sy=g.normal()*amp,g.normal()*amp
    # Kurbelgehaeuse
    cv2.circle(im,(540,int(KY)),318,(30,25,28),-1,cv2.LINE_AA); cv2.circle(im,(540,int(KY)),318,(92,84,88),7,cv2.LINE_AA); cv2.circle(im,(540,int(KY)),304,(48,42,45),2,cv2.LINE_AA)
    lay=im
    inn=INN*(1-.0*q); lay[600:1260,200:880]=inn if not ex else inn*max(.0,1-zl*2.2)+lay[600:1260,200:880]*min(1,zl*2.2)
    if k and not ex and seit<.7:                      # Zuendung
        h=int(max(4,y1-TOP)); fl=math.exp(-seit*6); Y=np.linspace(0,1,h)[:,None,None]; lay[600:600+h,200:880]+=np.array((40,130,255),np.float32)*fl*(1-.6*Y)*(.7+.5*q)
    # Kurbeltrieb
    px,py=540+KR*math.sin(a),KY-KR*math.cos(a); pin=y1+KO; setze(im,KUR,540,KY,a); setze(im,PLE,540,pin,math.atan2(-(px-540),py-pin),85,70); setze(im,KOL,540,y1-5,0,342,0,mix((1,1,1),(.6,.75,1.35),hz*.6))
    # Waende, Kopf
    tw=mix((1,1,1),(.50,.62,1.45),hz*.85); bu=druck*9
    if not ex:
        setze(im,WAN,XL-168-bu,595,0,0,0,tw); setze(im,WAR,XR+bu-2,595,0,0,0,tw); setze(im,KOP,540,TOP-184-bu*.8,0,470,0,tw)
        for x in(XL-20-bu,XR+20+bu): cv2.line(gl,(q8(x/2),q8(305)),(q8(x/2),q8(420+100*hz)),(30*hz,60*hz,255*hz*(.35+.65*druck)),14,cv2.LINE_AA,3)
        cv2.line(gl,(120,300),(420,300),(30*hz,60*hz,230*hz*(.3+.7*druck)),10)
        if q>.55: risse(im,(q-.55)/.45)
    else:
        al=max(0,1-max(0,b-1.6)/1.2); h=np.random.default_rng(7)
        for s,T in((-1,WAN),(1,WAR)):
            for i in range(6):                        # Wand zerbricht in sechs Stuecke
                st=T[int(i*WH/6)*2:int((i+1)*WH/6)*2]; vx=s*h.uniform(350,900)*(1.25-.17*i); vy=h.uniform(-420,60); setze(im,st,(XL-84 if s<0 else XR+84)+vx*zl,595+(i+.5)*WH/6+vy*zl+500*zl*zl,s*h.uniform(.5,3)*zl,tint=tw,al=al)
        setze(im,KOP,540+60*zl,TOP-92-900*zl,-.7*zl,tint=tw)
    # Murmeln
    pn=P[f,:n]; po=P[max(0,f-3),:n]; al=1 if not ex else max(0,1-max(0,b-1.9)/1.2)
    if n<=256 and not ex:
        r=RR[f]
        for i in range(n):
            x,y=pn[i]; c=COL[i]; vor=(OT[k]-t if k<HUB else 9); neu=.85*max(0,1-A[f,i]/.16); glas(im,x,y,r,c,ROT[f,i]/r,neu); cv2.circle(gl,(q8(x/2),q8(y/2)),q8(r*.5),tuple(c*(.20+.6*neu)),-1,cv2.LINE_AA,3)
            if vor<.30 and A[f,i]>.3 and n<=128:      # Risse im Glas kurz vor dem Bruch
                h=np.random.default_rng(i+97*k); s=min(1,(.30-vor)/.18); x0,y0=x+h.normal(0,r*.15),y-r*.35
                for j in range(6):
                    w=j*1.047+h.normal(0,.25); L=[(x0,y0)]
                    for z in range(4): w+=h.normal(0,.35); L.append((L[-1][0]+math.cos(w)*r*.34*s,L[-1][1]+math.sin(w)*r*.34*s))
                    L=[p for p in L if math.hypot(p[0]-x,p[1]-y)<r*.97]
                    if len(L)>1: cv2.polylines(im,[np.array([(q8(a),q8(b)) for a,b in L])],False,(255,255,255),max(1,int(r/13)),cv2.LINE_AA,3)
    else: kugeln(im,gl,pn,po,COL[:n],A[f,:n]+.07,RR[f]*(1.0),0,0,al)
    if k and seit<.5 and not ex:                      # Glassplitter
        h=np.random.default_rng(k); m=min(60,14+6*k)
        for i in range(m): x=h.uniform(230,850) if k>3 else P[int(OT[k-1]*FPS),0,0]+h.normal(0,60*k); an=h.uniform(0,6.28); d=h.uniform(100,600)*seit; c=255*(1-seit/.5); X,Y=x+math.cos(an)*d,640+abs(math.sin(an))*d; cv2.line(im,(q8(X),q8(Y)),(q8(X+math.cos(an)*12),q8(Y+abs(math.sin(an))*12)),(c,c,c),3,cv2.LINE_AA,3)
    if ex: C0=kern.CY; kern.CY=640; welle(im,80,b,(170,220,255),1.1,230); kern.CY=C0
    glanz(im,gl)
    if sx or sy: im=cv2.warpAffine(im,np.array([[1,0,sx],[0,1,sy]],np.float32),(W,H),borderMode=cv2.BORDER_REPLICATE)
    # Anzeige
    hc=mix((255,255,255),(60,70,255),hz**1.3)[::-1]; hc=tuple(int(v//8*8) for v in hc); fa=1 if not ex else max(0,1-max(0,b-3.0)*4); im[:400]*=np.linspace(.35,1,400)[:,None,None]
    text(im,f'{n:,}'.replace(',','.'),200,hc if not ex else (255,70,50),540,190,1+.16*max(0,1-seit/.22)*(1 if not ex else 0),fa); text(im,'KUGELN IM ZYLINDER' if n>1 else 'KUGEL IM ZYLINDER',46,(170,166,176),540,318,1,1 if not ex else max(0,1-b*2),'Bold',4)
    def unten(s,z,c,y,sc=1,al=1): a_=schrift(s,z,c); bw=min(1040,a_.shape[1]*sc)/2+20; X0,X1=int(max(0,540-bw)),int(min(W,540+bw)); Y0,Y1=int(y-z*.68),int(y+z*.62); im[Y0:Y1,X0:X1]*=1-.72*al; text(im,s,z,c,540,y,sc,al)
    if t<3.3: e=min(1,(3.3-t)/.3); unten('Jeder Hub: Kugeln ×2',84,(255,255,255),1500,1,e); unten('Wie lange hält der Zylinder?',66,(255,170,60),1605,1,e)
    elif k and seit<.8 and 3<=k<10: unten(f'×2 = {2**k}',110,(255,200,80),1500,1+.35*max(0,1-seit/.15),min(1,(.8-seit)/.2))
    elif not ex and t>TB-1.7: w=t-TB+1.7; unten('HÄLT ER NOCH?',118,(255,255,255),1500,1+.35*max(0,1-w/.15)+.03*math.sin(w*24))
    if ex:
        im+=250*math.exp(-b*6)*np.array((.75,.92,1)); w=b-.4
        if w>0: unten('ZYLINDER GEPLATZT!',112,(255,255,255),905,1+.12*max(0,1-w/.16),fa); unten('Hättest du das gedacht?',66,(255,170,60),1015,1,min(1,max(0,w-.6)*4)*fa)
    return im
import kern
if __name__=='__main__': rendern(bild,F)
