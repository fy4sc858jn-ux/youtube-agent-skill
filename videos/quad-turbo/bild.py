from kern import *
from sim import END,R,NMAX,STUFE,turbinen
Z=np.load('sim.npz'); P,A,N,RR,TH,DR=(Z[k] for k in('P','A','N','R','TH','DR')); VO,TB=float(Z['voll']),float(Z['tb']); F=len(N)
# Farbe nach Geburt: weiss, gelb, orange, rot, pink, violett, blau, tuerkis -> die Generationen leuchten wie Feuer
GR=np.array([(255,255,255),(255,232,90),(255,176,40),(255,96,50),(255,50,120),(200,70,255),(90,110,255),(40,215,255)],float)[:,::-1]
u=np.log(np.arange(1,NMAX+1))/np.log(NMAX)*7+np.random.default_rng(2).normal(0,1,NMAX)*np.interp(np.arange(NMAX),[0,40,1500],[.5,.8,2.4]); u[0]=0; u=np.where(u>6.999,13.998-u,u); u=np.clip(np.abs(u),0,6.999); u[40:]=np.maximum(u[40:],.8); i0=u.astype(int); COL=GR[i0]+(GR[i0+1]-GR[i0])*(u-i0)[:,None]
def sprite():
    D=880; c=D//2; A0=400.; im=np.zeros((D,D,4),np.float32); y,x=np.mgrid[0:D,0:D].astype(np.float32)-c
    for k in range(4):
        a=k*math.pi/2; al=x*math.cos(a)+y*math.sin(a); pe=-x*math.sin(a)+y*math.cos(a); h=17-4*np.clip(al/A0,0,1); m=np.clip(h-np.abs(pe)+.5,0,1)*np.clip(A0-al,0,1)*(al>60)
        g=np.clip(.72+.34*(pe/h)+.12*np.sin(al*.05),.3,1.1); col=np.stack([205*g,192*g,196*g],-1); tip=(al>A0-70)[...,None]; col=np.where(tip,np.stack([60*g,150*g,255*g],-1),col); im[...,:3]=im[...,:3]*(1-m[...,None])+col*m[...,None]; im[...,3]=np.maximum(im[...,3],m*255)
    d=np.hypot(x,y); an=np.arctan2(y,x)
    def ring(r0,r1,col): m=(np.clip(r1-d+.5,0,1)*np.clip(d-r0+.5,0,1))[...,None]; im[...,:3]=im[...,:3]*(1-m)+col*m; im[...,3]=np.maximum(im[...,3],m[...,0]*255)
    ring(0,120,np.array((205,190,196))*(.55+.45*np.cos(an*2+.8)**2)[...,None]); ring(0,104,np.array((46,36,40.))); ring(24,98,np.array((215,200,205))*(.28+.72*((an*11/(2*math.pi)+d*.016)%1))[...,None]); ring(0,34,np.array((235,225,230))*(.6+.4*np.cos(an+.8))[...,None])
    return im
SP=sprite()
def bild(f):
    t=f/FPS; n=int(N[f]); q=math.log(n)/math.log(NMAX); hz=max(0,(q-.72)/.28); boom=t-TB; ex=boom>=0; war=t>=VO and not ex; hc=mix((255,250,255),(40,60,255),hz**1.2); st=[(a,m) for a,m in STUFE if t>=a][-1]; ss=t-st[0]
    im,gl=leer(tuple(np.array((34,12,20))*(1-hz)+np.array((14,8,52))*hz) if not ex else tuple(np.array((16,8,40))*max(0,1-boom/2))); g=np.random.default_rng(f)
    amp=hz**2*(3 if not war else 2+7*(t-VO))+(10*math.exp(-ss*5) if st[1]>1 else 0) if not ex else 24*math.exp(-boom*4); cx,cy=CX+g.normal()*amp,CY+g.normal()*amp
    for i in range(120):                              # Drehzahlmesser
        a=-math.pi/2+2*math.pi*i/120; on=i/120<=n/NMAX and not ex; l=(26 if i%10==0 else 15)+(8 if on else 0); off=boom*(500+300*((i*37)%11)/11) if ex else 0; fa=max(0,1-boom*1.3) if ex else 1; c=mix((255,255,255),(40,60,255),max(0,(i/120-.5)/.5)) if on else (92,84,88); r0=R+24+off
        cv2.line(im,(q8(cx+math.cos(a)*r0),q8(cy+math.sin(a)*r0)),(q8(cx+math.cos(a)*(r0+l)),q8(cy+math.sin(a)*(r0+l))),tuple(v*fa for v in c),4 if on or i%10==0 else 2,cv2.LINE_AA,3)
    if not ex:
        cv2.circle(im,(q8(cx),q8(cy)),q8(R+5),hc,8,cv2.LINE_AA,3); cv2.circle(gl,(q8(cx/2),q8(cy/2)),q8((R+5)/2),tuple(v*(.5+hz*.9) for v in hc),6,cv2.LINE_AA,3)
        h=np.random.default_rng(3); k=18*max(0,(n/NMAX-.35)/.65)
        for i in range(18):
            a=h.uniform(0,6.28); L=[(R+5,a)]
            for _ in range(4): L.append((L[-1][0]+h.uniform(8,24),L[-1][1]+h.normal(0,.03)))
            if i<k: cv2.polylines(im,[np.array([(q8(cx+math.cos(b)*w),q8(cy+math.sin(b)*w)) for w,b in L])],False,(90,180,255),4,cv2.LINE_AA,3)
        f2=min(F-1,f+1); dth=TH[f2]-TH[f]
        for j,(x,y,arm) in enumerate(turbinen(t,DR[f])):
            s=1 if j%2==0 else -1; acc=0; sc=arm/400; m=int(arm*1.1)+4; X,Y=cx+x,cy+y; x0,y0=int(X)-m,int(Y)-m
            for d in(-.4,0,.4):
                M=cv2.getRotationMatrix2D((440,440),-math.degrees((TH[f]+dth*d)*s),sc); M[:,2]+=(X-x0-440,Y-y0-440); acc=acc+cv2.warpAffine(SP,M,(2*m,2*m),flags=cv2.INTER_AREA)/3
            a=acc[...,3:]/255; ro=im[y0:y0+2*m,x0:x0+2*m]; ro[:]=ro*(1-a)+acc[...,:3]*np.array(mix((1,1,1),(.55,.7,1.3),hz*.7))
            cv2.circle(gl,(q8(X/2),q8(Y/2)),q8(arm*.15),tuple(v*(.25+.5*hz) for v in mix((255,190,120),(40,80,255),hz)),4,cv2.LINE_AA,3)
            if st[1]>1 and ss<.6: cv2.circle(gl,(q8(X/2),q8(Y/2)),q8((arm*.3+ss*260)/2),(255*(1-ss/.6),)*3,5,cv2.LINE_AA,3)
    else: scherben(im,R,boom,(120,170,255),9,30,1.9,9,.85)
    f0=max(0,f-(5 if n<600 else 3)); kugeln(im,gl,P[f,:n],P[f0,:n],COL[:n],A[f,:n]+(.05 if n>300 else 0),RR[f],cx,cy,1 if not ex else max(0,1-max(0,boom-2.0)/1.3))
    if ex: welle(im,60,boom,(200,230,255),1.2,230)
    glanz(im,gl)
    lx=f
    while lx>0 and N[lx-1]==n and f-lx<12: lx-=1
    jx,jy=g.normal(0,hz*hz*4+(5 if war else 0),2) if not ex else (0,0); al=1 if not ex else max(0,1-max(0,boom-2.9)*4)
    text(im,f'{n:,}'.replace(',','.')+' PS',178,tuple(int(v//8*8) for v in hc[::-1]) if not ex else (255,70,50),540+jx,205+jy,1+.07*max(0,1-(f-lx)/8)*(1 if n<400 else .3),al); text(im,'LIMIT 5.000 PS',44,(150,146,156),540,322,1,1 if not ex else max(0,1-boom*2),'Bold',4)
    if t<3.6: a=min(1,(3.6-t)/.4); text(im,'Jeder Treffer = mehr PS',78,(255,255,255),540,1480,1,a); text(im,'Schafft der Motor 5.000?',62,(255,170,60),540,1570,1,a)
    elif st[1]>1 and ss<1.9 and not war: text(im,'BI-TURBO!' if st[1]==2 else 'QUAD-TURBO!',130,(255,170,60) if st[1]==2 else (255,80,60),540,1500,1+.5*max(0,1-ss/.18),min(1,(1.9-ss)/.3))
    elif war: w=t-VO; text(im,'HÄLT ER?',140,(255,255,255),540,1500,1+.4*max(0,1-w/.16)+.05*math.sin(w*22))
    if ex:
        im+=255*math.exp(-boom*6.5)*np.array((.8,.93,1)); w=boom-.35
        if w>0: a=max(0,1-max(0,boom-2.9)*4); text(im,'MOTOR GEPLATZT!',118,(255,255,255),540,CY-40,1+.12*max(0,1-w/.16),a); text(im,'Wie viel PS nächstes Mal?',66,(255,170,60),540,CY+85,1,min(1,max(0,w-.6)*4)*a)
    elif st[1]>1: im+=70*math.exp(-ss*8)
    return im
if __name__=='__main__': rendern(bild,F)
