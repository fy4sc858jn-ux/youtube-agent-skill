from kern import *
from sim import END,R,HUB,TURBO,ARC
Z=np.load('sim.npz'); P,T,N,RR,A,TA=(Z[k] for k in('P','T','N','R','A','TA')); SG=float(Z['sieg'])
D=np.array((30,170,255.)); B=np.array((255,205,40.)); rgb=lambda c:tuple(c[::-1])
def bild(f):
    t=f/FPS; n=int(N[f]); T1=T[f,:n]; nb=int(T1.sum()); nd=n-nb; s=nb/n; tu=t-TURBO; u=t-SG
    im,gl=leer(tuple((D*(1-s)+B*s)*.13)); g=np.random.default_rng(f); amp=(9*math.exp(-tu*4) if tu>=0 else 0)+(16*math.exp(-u*4) if u>=0 else 0); cx,cy=CX+g.normal()*amp,CY+g.normal()*amp
    # Skala zeigt den Anteil: links Diesel, rechts Benzin
    for i in range(120):
        a=-math.pi/2+2*math.pi*(i+.5)/120; w=i/120; c=B if w<s else D; l=26 if i%10==0 else 16; cv2.line(im,(q8(cx+math.cos(a)*(R+30)),q8(cy+math.sin(a)*(R+30))),(q8(cx+math.cos(a)*(R+30+l)),q8(cy+math.sin(a)*(R+30+l))),tuple(c),4,cv2.LINE_AA,3)
    cv2.circle(im,(q8(cx),q8(cy)),q8(R+5),(200,195,205),5,cv2.LINE_AA,3); cv2.circle(gl,(q8(cx/2),q8(cy/2)),q8((R+5)/2),(90,85,95),4,cv2.LINE_AA,3)
    for c,m,on in((D,TA[f]+math.pi,nd),(B,TA[f],nb)):          # Zapfsaeulen
        if on: bogen(im,cx,cy,R+8,m-ARC,m+ARC,c,20); bogen(im,cx,cy,R+4,m-ARC,m+ARC,c*.4+150,5); bogen(gl,cx/2,cy/2,(R+8)/2,m-ARC,m+ARC,c*.8,12)
    ed=D if tu>=0 else np.array((120,110,125.)); pu=1+(.05*math.sin(t*20) if 0<=tu and u<0 else 0); cv2.circle(im,(q8(cx),q8(cy)),q8(HUB*pu),tuple(ed),-1,cv2.LINE_AA,3); cv2.circle(im,(q8(cx),q8(cy)),q8(HUB*pu-8),(24,18,20),-1,cv2.LINE_AA,3); cv2.circle(gl,(q8(cx/2),q8(cy/2)),q8(HUB/2),tuple(ed*.6),5,cv2.LINE_AA,3)
    text(im,'VS' if tu<0 else 'TURBO',62 if tu<0 else 36,(255,255,255),cx,cy+4)
    f0=max(0,f-(5 if n<300 else 3)); kugeln(im,gl,P[f,:n],P[f0,:n],np.where(T1[:,None]==1,B,D),A[f,:n]+.09,RR[f],cx,cy); welle(im,HUB,tu,tuple(D)); welle(im,0,u,tuple(D)); glanz(im,gl)
    # Anzeige
    pd=1+.10*max(0,1-tu/.4) if tu>=0 else 1
    if u<0 or u>2.6:
        text(im,'DIESEL',58,rgb(D),270,130); text(im,'BENZIN',58,rgb(B),810,130); text(im,str(nd),150,(255,255,255),270,238,pd); text(im,str(nb),150,(255,255,255),810,238)
        x=60+int(960*(1-s)); cv2.line(im,(60,345),(1020,345),tuple(B),20,cv2.LINE_AA); cv2.line(im,(60,345),(max(60,x),345),tuple(D),20,cv2.LINE_AA); cv2.line(im,(x,325),(x,365),(255,255,255),8,cv2.LINE_AA)
    else: k=1+.5*max(0,1-u/.16); text(im,'DIESEL GEWINNT!',120,rgb(D),540,215,k)
    if t<3.4: al=min(1,(3.4-t)/.4); text(im,'Diesel oder Benzin?',88,(255,255,255),540,1490,1,al); text(im,'Auf wen tippst du?',62,(255,190,70),540,1585,1,al)
    elif 12.3<t<14.4: text(im,'Diesel fast raus!',88,(255,255,255),540,1500,1+.4*max(0,1-(t-12.3)/.16),min(1,(14.4-t)/.3))
    elif 0<=tu<2.4: text(im,'TURBO-DIESEL!',120,rgb(D),540,1500,1+.5*max(0,1-tu/.18),min(1,(2.4-tu)/.3))
    elif u>.7: text(im,'Team Diesel oder Team Benzin?',66,(255,255,255),540,1500,1,min(1,(u-.7)*4))
    if u>=0: im+=170*math.exp(-u*7)
    if 0<=tu: im+=60*math.exp(-tu*8)
    return im
if __name__=='__main__': rendern(bild,len(N))
