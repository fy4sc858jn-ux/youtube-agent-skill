from kern import *
from sim import END,TB,T1,HPG,B,X0,X1,Y0,Y1,SCHLAG,steine
Z=np.load('sim.npz'); P,N,RR,A,HP,RE,TR,S,HP0=(Z[k] for k in('P','N','R','A','HP','RE','TR','S','HP0')); F=len(N); LZ=int(Z['LETZT']); rg=np.random.default_rng(6)
PAL=np.array([(255,58,150),(40,200,255),(255,130,40),(40,235,150),(160,80,255),(70,120,255),(255,70,85)],float)[:,::-1]; COL=PAL[rg.integers(0,7,512)]; GOLD=np.array((60,205,255),float); COL[0]=GOLD
M=len(S); ZF=np.array([(255,190,60),(255,120,90),(255,70,170),(235,60,255)],float); HOT=np.array((60,60,255),float)     # Ziffernfarben BGR
TOD=np.array([np.argmax(HP[:,k]<=0) for k in range(M)]); LT=np.full((F,M),-99); l=np.full(M,-99)
for f in range(F): l=np.where(TR[f]>0,f,l); LT[f]=l
DV=np.stack([rg.normal(0,190,M),rg.uniform(-420,60,M)],1); DW=rg.uniform(-9,9,M)
def quad(im,x,y,h,a,col): c,s=math.cos(a)*h,math.sin(a)*h; cv2.fillConvexPoly(im,np.array([(q8(x-c+s),q8(y-s-c)),(q8(x+c+s),q8(y+s-c)),(q8(x+c-s),q8(y+s+c)),(q8(x-c-s),q8(y-s+c))]),tuple(col),cv2.LINE_AA,3)
def herz(im,x,y,s,col): u=np.linspace(0,2*np.pi,48); cv2.fillPoly(im,[np.stack([(x+s*16*np.sin(u)**3)*8,(y-s*(13*np.cos(u)-5*np.cos(2*u)-2*np.cos(3*u)-np.cos(4*u)))*8],1).round().astype(np.int32)],tuple(col),cv2.LINE_AA,3)
FW=[(TB+a,x,y,c) for a,x,y,c in((.0,540,905,0),(2.3,230,620,1),(2.6,850,560,2),(3.0,540,520,4),(3.4,200,1240,3),(3.7,880,1220,6))]
def leben(im,wert,ganz,puls,col=(255,255,255)):
    s=f'{wert:,}'; w=schrift(s,120,col).shape[1]; x=540+45; herz(im,x-w/2-45,322,2.9*(1+.18*puls),(70,50,255)); text(im,s,120,col,x,325); cv2.rectangle(im,(190,398),(890,412),(46,40,44),-1,cv2.LINE_AA); q=wert/ganz
    if q>0: cv2.rectangle(im,(190,398),(int(190+700*q),412),(70,50,255) if q<.35 else (120,90,255),-1,cv2.LINE_AA)
def bild(f):
    t=f/FPS; n=int(N[f]); u=t-TB; ruhe=t>=T1 and u<0; q=1-RE[f]/HPG; dr=TR[max(0,f-4):f+1].sum(); rn=np.random.default_rng(f)
    im,gl=leer((46+40*q,16,24+46*q) if u<0 else (20+30*math.exp(-u),40,62)); amp=(min(9,dr*.10) if t<T1 else 0)+(34*math.exp(-u*4) if u>=0 else 0); cx,cy=rn.normal()*amp,rn.normal()*amp; z=1.; r=RR[f]
    rahmen=(150,130,140) if not ruhe else (70,190,235)
    cv2.rectangle(im,(q8(X0+cx-5),q8(Y0+cy-5)),(q8(X1+cx+5),q8(Y1+cy+5)),rahmen,6,cv2.LINE_AA,3); cv2.rectangle(gl,(q8((X0+cx)/2),q8((Y0+cy)/2)),(q8((X1+cx)/2),q8((Y1+cy)/2)),tuple(c*.35 for c in rahmen),3,cv2.LINE_AA,3)
    for k in range(M):
        x,y=S[k,:2]+(cx,cy); h=HP[f,k]
        if h>0:
            e=min(1,h/HP0[k]); c=ZF[int(S[k,2])]*e+HOT*(1-e); bl=max(0,1-(f-LT[f,k])/7); c=c*(.45+.45*e)*(1-bl)+255*bl; g=B/2-1.2
            if k==LZ and ruhe: pu=.5+.5*math.sin((t-T1)*11); c=np.array((60,60,255))*(1-pu*.5)+127*pu; g+=3+3*pu; cv2.circle(gl,(q8(x/2),q8(y/2)),q8(22+14*pu),(60,60,255),-1,cv2.LINE_AA,3)
            cv2.rectangle(im,(int(round(x-g)),int(round(y-g))),(int(round(x+g)),int(round(y+g))),tuple(c),-1); cv2.line(im,(int(x-g+2),int(y-g+2)),(int(x+g-2),int(y-g+2)),tuple(c*.6+100),2)
            cv2.rectangle(gl,(int((x-g)/2),int((y-g)/2)),(int((x+g)/2),int((y+g)/2)),tuple(c*(.10+.5*bl)),-1)
        else:
            w=(f-TOD[k])/FPS
            if w<1.1 and t<TB+1: vx,vy=DV[k]; quad(im,x+vx*w,y+vy*w+650*w*w,B*.42*(1-w/1.1),DW[k]*w,ZF[int(S[k,2])]*(1-w/1.1))
    col=COL[:n]*(.30 if ruhe else 1); g=0
    if u>1.25: g=ez=min(1,(u-1.25)/1.0); col=COL[:n]*(1-g)+GOLD*g
    f0=max(0,f-(6 if n<60 else 3)); al=A[f,:n]
    if n>1: kugeln(im,gl,P[f,1:n],P[f0,1:n],col[1:],al[1:],r,cx,cy)
    if g and u>2.2:                                   # 2027 funkelt
        for k in np.random.default_rng(f//4).integers(0,n,26): cv2.circle(gl,(q8((P[f,k,0]+cx)/2),q8((P[f,k,1]+cy)/2)),q8(r*.9),(200,235,255),-1,cv2.LINE_AA,3)
    if u<.05:
        weg=[P[j,0] for j in range(max(0,f-(26 if ruhe else 12)),f+1)]
        for j in range(1,len(weg)): cv2.line(gl,(q8((weg[j-1][0]+cx)/2),q8((weg[j-1][1]+cy)/2)),(q8((weg[j][0]+cx)/2),q8((weg[j][1]+cy)/2)),tuple(GOLD*(j/len(weg))*.8),max(2,int(r*.8)),cv2.LINE_AA,3)
        kugeln(im,gl,P[f,:1],P[f0,:1],GOLD[None],al[:1],max(r,15) if n>8 else r,cx,cy)
    if u>END-TB-1.6:                                  # neue goldene Kugel fliegt zum Startpunkt
        a=min(1,(u-(END-TB-1.6))/.85); a=1-(1-a)**2; x,y=80+(P[0,0,0]-80)*a,452+(P[0,0,1]-452)*a; cv2.circle(gl,(q8(x/2),q8(y/2)),q8(20),tuple(GOLD),-1,cv2.LINE_AA,3); kugeln(im,gl,np.array([(x,y)]),np.array([(x-14,y-4)]),GOLD[None],np.array([9.]),25,0,0)
    for a,x,y,c in FW[1:]:
        w=t-a
        if 0<=w<1.3:
            for j in range(34): b=j*2*math.pi/34; s=(330 if j%2 else 230)*(1-math.exp(-w*3.2)); e=1-w/1.3; X,Y=x+math.cos(b)*s,y+math.sin(b)*s+130*w*w; X2,Y2=x+math.cos(b)*s*.86,y+math.sin(b)*s*.86+110*w*w; cv2.line(im,(q8(X2),q8(Y2)),(q8(X),q8(Y)),tuple(PAL[c]*e),4,cv2.LINE_AA,3); cv2.line(gl,(q8(X2/2),q8(Y2/2)),(q8(X/2),q8(Y/2)),tuple(PAL[c]*e*.8),4,cv2.LINE_AA,3)
    glanz(im,gl); welle(im,60,u,(90,210,255),1.3)
    if u>=0: im+=230*math.exp(-u*6)
    rest=int(math.ceil(T1-t)) if t<T1 else 0; uhr=f'23:59:{59-rest:02d}' if u<0 else '00:00:00'; sec=(T1-t)%1 if t<T1 else 0
    if u<0: text(im,uhr,130,(255,205,60) if ruhe else (255,255,255),540,170,1+(.05*sec**6 if t<T1 else .03*math.sin((t-T1)*11)),1,'Black',2); leben(im,int(RE[f]),HPG,min(1,dr/30) if not ruhe else .5+.5*math.sin((t-T1)*11),(255,255,255) if not ruhe else (255,90,80))
    elif u<3.9: text(im,uhr,130,(255,205,60),540,170,1+.3*max(0,1-u/.2),min(1,(3.9-u)/.3),'Black',2); text(im,'HAPPY NEW YEAR!',118,(255,255,255),540,330,1+.35*max(0,1-(u-1.9)/.18),min(1,max(0,u-1.9)*8)*min(1,(3.9-u)/.3))
    else: a=min(1,(u-3.9)/.3); leben(im,10000,HPG,0); text(im,'NEXT BOSS',130,(255,90,80),540,170,1+.3*(1-a),1)
    if t<2.2: a=min(1,(2.2-t)/.3); text(im,'1 BALL vs 2026',124,(255,205,60),540,1500,1,a); text(im,'10,000 hits before midnight?',58,(255,255,255),540,1605,1,a)
    elif t<T1:
        for k,s in enumerate(SCHLAG):
            w=t-s
            if 0<=w<1.0 and s>2.1: text(im,f'×2 = {2**(k+1)}',120,(255,255,255),540,1510,1+.45*max(0,1-w/.15),min(1,(1.-w)/.25))
    elif ruhe: text(im,'1 HIT LEFT…',120,(255,90,80),540,1510,1+.4*max(0,1-(t-T1)/.18))
    if u>4.0: text(im,'1 BALL vs 2027',124,(255,205,60),540,1500,1+.3*max(0,1-(u-4)/.18))
    return im
if __name__=='__main__': rendern(bild,F,1)
