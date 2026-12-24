# Zeichnet die Bilder nach f/. Aufruf: bild.py k n | bild.py probe t1 t2 ..
import cv2, numpy as np, sys, os, math
from PIL import Image, ImageDraw, ImageFont
from sim import FPS,R,HUB,ARM,STUFEN,NMAX,END
cv2.setNumThreads(1)
Z=np.load('sim.npz'); P,N,RR,B,S,TH,TB=Z['P'],Z['N'],Z['R'],Z['B'],Z['S'],Z['TH'],float(Z['tb'])
W,H=1080,1920; CX,CY=540,905; F=len(N)
PAL=np.array([(255,58,150),(40,200,255),(255,214,40),(255,130,40),(40,235,150),(160,80,255),(70,120,255),(255,70,85)],float)[:,::-1]
rng=np.random.default_rng(5); COL=PAL[rng.integers(0,len(PAL),NMAX)]; COL[0]=(255,255,255)
FT=lambda z,w='Black':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf',z)
_c={}
def schrift(s,z,col,w='Black',track=0):
    k=(s,z,col,w,track)
    if k not in _c:
        f=FT(z,w); L=sum(f.getlength(c)+track for c in s) if track else f.getlength(s); im=Image.new('RGBA',(int(L)+40,int(z*1.4)),(0,0,0,0)); d=ImageDraw.Draw(im)
        if track:
            x=20
            for c in s: d.text((x,0),c,font=f,fill=col+(255,)); x+=f.getlength(c)+track
        else: d.text((20,0),s,font=f,fill=col+(255,))
        _c[k]=np.asarray(im).astype(np.float32)
    return _c[k]
def lege(im,a,cx,cy,sc=1,al=1):
    if sc!=1: a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR)
    h,w=a.shape[:2]; x=int(round(cx-w/2)); y=int(round(cy-h/2)); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    q=a[y0-y:y1-y,x0-x:x1-x]; m=q[...,3:]/255*al; im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-m)+q[...,2::-1]*m
def mixc(a,b,p): return tuple(a[i]+(b[i]-a[i])*p for i in range(3))
def hitze(n):
    p=np.log(max(n,1))/np.log(NMAX); q=max(0,(p-.70)/.30); return mixc((255,255,255),(40,60,255),q**1.2),q      # BGR
# Turbine einmal gross zeichnen, danach nur drehen
def turbine():
    k=2; D=int(ARM*2+80)*k; c=D//2; im=np.zeros((D,D,4),np.float32)
    def poly(pts,col): m=np.zeros((D,D),np.uint8); cv2.fillPoly(m,[np.round(np.array(pts)*16).astype(np.int32)],255,cv2.LINE_AA,4); a=m[...,None]/255.; im[...,:3]=im[...,:3]*(1-a)+np.array(col)*a; im[...,3:]=np.maximum(im[...,3:],a*255)
    for i in range(4):
        a=i*math.pi/2; u=np.array((math.cos(a),math.sin(a))); n=np.array((-u[1],u[0])); q=lambda l,s:c+(u*l+n*s)*k
        poly([q(40,-9),q(ARM-9,-9),q(ARM,-3),q(ARM,3),q(ARM-9,9),q(40,9)],(176,160,164)); poly([q(40,-9),q(ARM-9,-9),q(ARM,-3),q(ARM,0),q(40,0)],(226,214,216)); poly([q(ARM-46,-8.5),q(ARM-9,-8.5),q(ARM,-3),q(ARM,3),q(ARM-9,8.5),q(ARM-46,8.5)],(70,130,255))
    y,x=np.mgrid[0:D,0:D].astype(np.float32); d=np.hypot(x-c,y-c)/k; ang=np.arctan2(y-c,x-c)
    def disk(r0,r1,col):
        a=np.clip(r1-d+.5,0,1)*np.clip(d-r0+.5,0,1); a=a[...,None]; im[...,:3]=im[...,:3]*(1-a)+col*a; im[...,3:]=np.maximum(im[...,3:],a*255)
    br=(.62+.38*np.cos(ang*2+.9)**2)[...,None]; disk(0,HUB,np.array((190,176,180))*br); disk(0,HUB-9,np.array((60,50,52))); 
    sch=(.35+.65*((ang*12/(2*math.pi)+d*.035)%1))[...,None]; disk(52,HUB-12,np.array((205,190,194))*sch); disk(0,52,np.array((26,20,22)))
    return im,c
TI,TC=turbine()
YY,XX=np.mgrid[0:H//4,0:W//4].astype(np.float32); VG=np.exp(-((XX*4-CX)**2+(YY*4-CY)**2)/(2*560**2))
def bild(f):
    t=f/FPS; n=int(N[f]); r=RR[f]; hc,q=hitze(n); boom=t-TB; im=np.zeros((H,W,3),np.float32); gl=np.zeros((H//2,W//2,3),np.float32)
    ende=t>END-1.3; ex=boom>=0
    base=np.array((26,10,18))*(1-q)+np.array((14,8,46))*q; im+=cv2.resize(VG,(W,H))[...,None]*base*(1 if not ex else max(0,1-boom))+np.array((7,4,5))
    sh=np.zeros(2)
    if q>0 and not ex: sh=np.random.default_rng(f).normal(0,q**2*3.2+(6 if n>=NMAX else 0),2)
    if ex: sh=np.random.default_rng(f).normal(0,22*math.exp(-boom*4),2)
    cx,cy=CX+sh[0],CY+sh[1]; q8=lambda v:int(round(v*8))
    # Skala
    for i in range(120):
        a=-math.pi/2+2*math.pi*i/120; on=i/120<=min(n/NMAX,1) and not ex; big=i%10==0; l=(26 if big else 15)+(8 if on else 0); c0=(88,82,84)
        if on: c0=mixc((255,255,255),(40,60,255),max(0,(i/120-.6)/.4))
        off=0
        if ex: off=boom*(500+300*((i*37)%11)/11); 
        fa=1 if not ex else max(0,1-boom*1.3)
        r0=R+24+off; cv2.line(im,(q8(cx+math.cos(a)*r0),q8(cy+math.sin(a)*r0)),(q8(cx+math.cos(a)*(r0+l)),q8(cy+math.sin(a)*(r0+l))),tuple(v*fa for v in c0),4 if on or big else 2,cv2.LINE_AA,3)
    # Ring
    if not ex:
        cv2.circle(im,(q8(cx),q8(cy)),q8(R+5),hc,7,cv2.LINE_AA,3); cv2.circle(gl,(q8(cx/2),q8(cy/2)),q8((R+5)/2),tuple(v*(.55+q*.8) for v in hc),5,cv2.LINE_AA,3)
        if n>=NMAX*.55:                       # Risse kuendigen den Knall an
            g=np.random.default_rng(3); k=int(14*(n-NMAX*.55)/(NMAX*.45))
            for i in range(14):
                a=g.uniform(0,6.28); pts=[(R+5,a)]
                for _ in range(4): pts.append((pts[-1][0]+g.uniform(8,22),pts[-1][1]+g.normal(0,.03)))
                if i<k: cv2.polylines(im,[np.array([(q8(cx+math.cos(b)*u),q8(cy+math.sin(b)*u)) for u,b in pts])],False,(90,170,255),4,cv2.LINE_AA,3)
    elif boom<1.6:
        g=np.random.default_rng(9)
        for i in range(26):
            a=i/26*2*math.pi; sp=g.uniform(500,1300); sl=.18+.82*min(1,max(0,(boom-.35)/.3)); d=sp*(boom*.35 if boom<.35 else .12+(boom-.35)); ro=g.uniform(-5,5)*boom; mx,my=cx+math.cos(a+.12)*(R+5+d),cy+math.sin(a+.12)*(R+5+d); al=max(0,1-boom/1.6); w=.11
            pts=[(mx+(math.cos(a+.12+b)-math.cos(a+.12))*(R+5),my+(math.sin(a+.12+b)-math.sin(a+.12))*(R+5)) for b in np.linspace(-w,w,6)]; c,s=math.cos(ro),math.sin(ro)
            cv2.polylines(im,[np.array([(q8(mx+(x-mx)*c-(y-my)*s),q8(my+(x-mx)*s+(y-my)*c)) for x,y in pts])],False,tuple(v*al for v in (120,170,255)),8,cv2.LINE_AA,3)
    # Turbine
    if not ex:
        M=cv2.getRotationMatrix2D((TC,TC),-math.degrees(TH[f]),.5); M[:,2]+=(cx-TC,cy-TC); acc=np.zeros((H,W,4),np.float32)
        for d in(-.75,-.25,.25,.75):
            f2=min(F-1,f+1); dth=(TH[f2]-TH[f])*d*.5; M=cv2.getRotationMatrix2D((TC,TC),-math.degrees(TH[f]+dth),.5); M[:,2]+=(cx-TC,cy-TC); T=TI.copy() if False else TI; acc+=cv2.warpAffine(T,M,(W,H),flags=cv2.INTER_AREA)/4
        a=np.clip(acc[...,3:]/255,0,1); tint=np.array((1,1,1))*(1-q*.6)+np.array((.45,.55,1.25))*q*.6; im=im*(1-a)+acc[...,:3]*tint
    # Kugeln: Schweif, Koerper, Glanz
    al=1 if not ex else max(0,1-max(0,boom-1.2)/1.4)
    pn=P[f,:n]; ok=~np.isnan(pn[:,0]); f0=max(0,f-(5 if n<600 else 3)); po=P[f0,:n]; age=t-B[:n]; age[0]=9
    xs,ys=cx+pn[:,0],cy+pn[:,1]
    dn=min(1,max(0,(n-150)/900)); hk=.45+.4*dn; hl=140-95*dn
    for i in np.nonzero(ok)[0]:
        x,y=xs[i],ys[i]
        if x<-60 or x>W+60 or y<-60 or y>H+60: continue
        c=COL[i]; e=age[i]; pop=1+.55*max(0,1-e/.18) if e<.18 else 1; rr=r*pop; wi=max(0,1-e/.22)*(1-.55*dn); c1=(c*(1-wi)+255*wi)*al
        if not np.isnan(po[i,0]): cv2.line(gl,(q8(x/2),q8(y/2)),(q8((cx+po[i,0])/2),q8((cy+po[i,1])/2)),tuple(c1*(.30-.16*dn)),max(1,int(r*.7)),cv2.LINE_AA,3)
        cv2.circle(gl,(q8(x/2),q8(y/2)),q8(rr*.5),tuple(c1*(.62 if n<300 else .62-.40*min(1,(n-300)/1500))),-1,cv2.LINE_AA,3)
        cv2.circle(im,(q8(x),q8(y)),q8(rr),tuple(c1*.80),-1,cv2.LINE_AA,3); cv2.circle(im,(q8(x-rr*.10),q8(y-rr*.12)),q8(rr*.80),tuple(c1),-1,cv2.LINE_AA,3)
        cv2.circle(im,(q8(x-rr*.28),q8(y-rr*.32)),q8(rr*.32),tuple(c1*hk+hl*al),-1,cv2.LINE_AA,3)
    for f1 in range(max(0,f-9),f+1):              # kleine Lichtringe bei Teilungen
        if n>500: break
        u=(f-f1)/10
        for i in np.nonzero(S[f1])[0]: cv2.circle(gl,(q8((cx+P[f1,i,0])/2),q8((cy+P[f1,i,1])/2)),q8((14+u*46)/2*1.3),(190*(1-u),)*3,2,cv2.LINE_AA,3)
    g4=cv2.resize(gl,(W//4,H//4),interpolation=cv2.INTER_AREA); b1=cv2.GaussianBlur(g4,(0,0),4); b2=cv2.GaussianBlur(g4,(0,0),16); im+=cv2.resize(b1*.95+b2*.9,(W,H),interpolation=cv2.INTER_LINEAR)
    # Zaehler
    if not ex or boom<END:
        last=f
        while last>0 and N[last-1]==n and f-last<12: last-=1
        pul=1+.07*max(0,1-(f-last)/8)*(1 if n<400 else .4); hx=(hc[2],hc[1],hc[0]); hx=tuple(int(v//8*8) if v<255 else 255 for v in hx)
        nr=n if not ende else 1
        jx,jy=np.random.default_rng(f+9).normal(0,q*q*4,2) if not ex else (0,0)
        if not ex or boom>2.9 or True:
            lege(im,schrift(f'{n:,}'.replace(',','.')+' PS',178,hx if not ex else (255,70,50)),540+jx,205+jy,pul,1 if not ex else max(0,1-max(0,boom-2.6)*3)); lege(im,schrift('LIMIT 3.000 PS',44,(150,146,156),'Bold',4),540,322,1,1 if not ex else max(0,1-boom*2))
    st=[(a,m) for a,m in STUFEN if t>=a][-1]
    if not ex: lege(im,schrift(f'×{st[1]}',54,(255,255,255)),cx,cy+4,1+.9*max(0,1-(t-st[0])/.35) if st[0]>0 else 1)
    if st[0]>0 and t-st[0]<1.5 and not ex: u=(t-st[0]); lege(im,schrift(f'TURBO ×{st[1]}!',120,(255,170,60)),540,1500,1+.5*max(0,1-u/.18),min(1,(1.5-u)/.3))
    if t<3.6: lege(im,schrift('Jeder Treffer = mehr PS',74,(255,255,255)),540,1475,1,min(1,(3.6-t)/.4)); lege(im,schrift('Bei 3.000 explodiert der Motor',60,(255,120,90)),540,1555,1,min(1,(3.6-t)/.4))
    if ex:
        im+=255*math.exp(-boom*7)*np.array((.85,.95,1)); 
        if boom<1.2:
            sw=np.zeros((H//2,W//2,3),np.float32); cv2.circle(sw,(q8(cx/2),q8(cy/2)),q8(80+boom*900),(200*(1-boom/1.2),)*3,max(1,int(26*(1-boom/1.2))),cv2.LINE_AA,3); im+=cv2.resize(cv2.GaussianBlur(sw,(0,0),6),(W,H))
        if boom>.35: u=boom-.35; lege(im,schrift('MOTOR KAPUTT!',106,(255,255,255)),540,CY-40,1+.12*max(0,1-u/.16),max(0,1-max(0,boom-2.5)*3)); lege(im,schrift('Noch einmal?',74,(255,170,60)),540,CY+90,1,max(0,min(1,(u-.6)*4))*max(0,1-max(0,boom-2.5)*3))
    return np.clip(im,0,255).astype(np.uint8)
# letzte Sekunde blendet in Bild 0 ueber, damit die Schleife nahtlos ist
def fertig(f):
    t=f/FPS; im=bild(f); u=(t-(END-.7))/.7
    if u>0: im=cv2.addWeighted(im,1-u,bild(0),u,0)
    return im
if __name__=='__main__':
    os.makedirs('f',exist_ok=True)
    if sys.argv[1]=='probe':
        cv2.imwrite('probe.jpg',np.hstack([cv2.resize(fertig(int(float(a)*FPS)),(540,960),interpolation=cv2.INTER_AREA) for a in sys.argv[2:]]))
    else:
        k,n=int(sys.argv[1]),int(sys.argv[2])
        for f in range(k,F,n): cv2.imwrite(f'f/{f:05d}.jpg',fertig(f),[cv2.IMWRITE_JPEG_QUALITY,95])
