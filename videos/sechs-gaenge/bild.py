from kern import *
from sim import END,RG
Z=np.load('sim.npz'); P,N,RR,A,G,HI,TW,BR,HP=(Z[k] for k in('P','N','R','A','G','H','TW','BR','HP')); F=len(N)
RC=[np.array(c,float) for c in((120,240,60),(60,245,190),(40,225,255),(30,160,255),(50,100,255),(90,50,255))]     # Gangfarben BGR
PAL=np.array([(255,58,150),(40,200,255),(255,214,40),(255,130,40),(40,235,150),(160,80,255),(70,120,255),(255,70,85)],float)[:,::-1]; COL=PAL[np.random.default_rng(6).integers(0,8,729)]; COL[0]=255
rgb=lambda c:tuple(c[::-1])
def bild(f):
    t=f/FPS; g=int(G[f]); n=int(N[f]); q=HI[f]/HP[g] if g<6 else 1; hc=RC[min(g,5)]; seit=t-BR[g-1] if g else 9; end=t-BR[5]
    im,gl=leer(tuple(hc*(.10+.05*q) if g<6 else (14,8,20))); rn=np.random.default_rng(f); amp=(4+2.4*g)*math.exp(-seit*7)+(q**4*1.2*g if g<6 else 0); cx,cy=CX+rn.normal()*amp,CY+rn.normal()*amp
    for k in range(g,6):
        c=RC[k]; o=(q8(cx),q8(cy)); R=RG[k]+4
        if k>g:
            cv2.circle(im,o,q8(R),tuple(c*.42),4,cv2.LINE_AA,3); w=t*(.35 if k%2 else -.35)+k
            for j in range(3): bogen(im,cx,cy,R,w+j*2.094,w+j*2.094+.5,c*.75,6)
        else:
            cv2.circle(im,o,q8(R),tuple(c*.35),12,cv2.LINE_AA,3); bogen(im,cx,cy,R,-math.pi/2+2*math.pi*q,1.5*math.pi,c,12); bogen(im,cx,cy,R-3,-math.pi/2+2*math.pi*q,1.5*math.pi,c*.4+150,3); bogen(gl,cx/2,cy/2,R/2,-math.pi/2+2*math.pi*q,1.5*math.pi,c*.75,8)
            h=np.random.default_rng(40+k)
            for j in range(12):                       # Risse
                a=h.uniform(0,6.28); L=[(R-6,a)]
                for _ in range(3): L.append((L[-1][0]+h.uniform(6,14),L[-1][1]+h.normal(0,9/R)))
                if j<12*(q-.25)/.75: cv2.polylines(im,[np.array([(q8(cx+math.cos(b)*u),q8(cy+math.sin(b)*u)) for u,b in L])],False,(255,255,255),4,cv2.LINE_AA,3)
    m=TW[(TW[:,0]<=t)&(TW[:,0]>t-.22)][-60:]          # Aufblitzen an der Trefferstelle
    for a0,k,a in m:
        if k==g: s=1-(t-a0)/.22; R=RG[int(k)]+4; d=min(.3,34/R); bogen(im,cx,cy,R,a-d,a+d,mix(RC[g],(255,255,255),s*(1 if g<3 else .45)),12); bogen(gl,cx/2,cy/2,R/2,a-d,a+d,tuple(RC[g]*s*(.9 if g<3 else .4)),14)
    for k,b in enumerate(BR): scherben(im,RG[k],t-b,RC[k]*.6+100,k,14+4*k,1.1 if k<5 else 1.8,9,1 if k<5 else .8); welle(im,RG[k],t-b,tuple(RC[k]),.7 if k<5 else 1.2)
    f0=max(0,f-(5 if n<100 else 3)); kugeln(im,gl,P[f,:n],P[f0,:n],COL[:n],A[f,:n],RR[f],cx,cy,1 if g<6 else max(0,1-max(0,end-2.2)/1.2)); glanz(im,gl)
    if g<6:
        text(im,f'{g+1}. GANG',185,rgb(hc*.8+50),540,195,1+.35*max(0,1-seit/.2)); k=int(HP[g]-HI[f]); text(im,f'NOCH {k} TREFFER',58,(255,255,255),540,325,1,1,'Bold',3)
        if g and seit<1.3: text(im,f'×3 = {n} KUGELN',96,(255,255,255),540,1490,1+.4*max(0,1-seit/.16),min(1,(1.3-seit)/.25))
    else: text(im,'VOLLGAS!',190,(255,70,60),540,CY-30,1+.12*max(0,1-end/.2),max(0,1-max(0,end-2.7)*4)); text(im,'729 Kugeln sind frei',70,(255,255,255),540,CY+100,1,min(1,max(0,end-.6)*4)*max(0,1-max(0,end-2.7)*4)); im+=190*math.exp(-end*6)
    if t<3.1: al=min(1,(3.1-t)/.3); text(im,'1 Kugel gegen 6 Gänge',84,(255,255,255),540,1490,1,al); text(im,'Kommt sie bis zum letzten Ring?',60,(255,190,70),540,1585,1,al)
    elif g==5 and 1.6<seit<3.4: text(im,'LETZTER GANG!',110,rgb(hc*.8+50),540,1490,1+.4*max(0,1-(seit-1.6)/.16),min(1,(3.4-seit)/.25))
    if 0<g<6: im+=45*math.exp(-seit*9)
    return im
if __name__=='__main__': rendern(bild,F)
