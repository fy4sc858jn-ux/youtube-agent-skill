# Kolben im Zylinder: bei jedem Hub zerdrueckt er die Murmeln, aus jeder werden zwei, bis der Zylinder platzt.
import numpy as np, numba as nb
from kern import *
END=26.; XL,XR=200.,880.; TOP=600.; KY=1403.; KR=220.; KL=430.; KO=75.; HUB=11; NM=2**HUB
PER=[2.3,2.2,2.1,2.0,1.9,1.8,1.7,1.6,1.6,1.8,3.4]; ANF=np.concatenate([[0],np.cumsum(PER)]); OT=np.array([ANF[k]+PER[k]*(.5 if k<10 else .72) for k in range(HUB)]); TB=float(OT[-1])
def winkel(t):
    """0 = oberer Totpunkt, pi = unterer. Im letzten Hub quaelt sich der Kolben nach oben"""
    if t>=TB: return 2*np.pi*HUB
    k=int(np.searchsorted(ANF,t,'right')-1); u=(t-ANF[k])/PER[k]
    if k==10: u=u/.72; return np.pi+2*np.pi*k+np.pi*(1-(1-u)**1.7)
    return np.pi+2*np.pi*(k+u)
krone=lambda a:KY-(KR*np.cos(a)+np.sqrt(KL**2-(KR*np.sin(a))**2))-KO
@nb.njit(cache=True)
def schritt2(p,v,n,r,y0,y1,dt,g,wa):
    old=p[:n].copy()
    for i in range(n): v[i,1]+=g*dt; p[i,0]+=v[i,0]*dt; p[i,1]+=v[i,1]*dt
    c=2*r+.2; GX=int(700/c)+3; GY=int(620/c)+4
    for it in range(4):
        head=-np.ones((GX,GY),nb.int64); nxt=-np.ones(n,nb.int64)
        for i in range(n):
            a=min(max(int((p[i,0]-190)/c)+1,0),GX-1); b=min(max(int((p[i,1]-590)/c)+1,0),GY-1); nxt[i]=head[a,b]; head[a,b]=i
        for a in range(GX):
            for b in range(GY):
                i=head[a,b]
                while i>=0:
                    for q in range(5):
                        e=a+(0,1,1,0,-1)[q]; f=b+(0,0,1,1,1)[q]
                        if e<0 or f<0 or e>=GX or f>=GY: continue
                        j=nxt[i] if q==0 else head[e,f]
                        while j>=0:
                            dx=p[j,0]-p[i,0]; dy=p[j,1]-p[i,1]; d2=dx*dx+dy*dy
                            if d2<4*r*r:
                                d=np.sqrt(d2)+1e-6; o=(2*r-d)*.42/d
                                if d<.01: dx=np.random.uniform(-1,1); dy=np.random.uniform(-1,1); o=.5
                                p[i,0]-=dx*o; p[i,1]-=dy*o; p[j,0]+=dx*o; p[j,1]+=dy*o
                            j=nxt[j]
                    i=nxt[i]
        for i in range(n):
            if p[i,1]>y1-r: p[i,1]=y1-r
            if p[i,1]<y0+r: p[i,1]=min(y0+r,.5*(y0+y1))
            p[i,0]=min(max(p[i,0],200+r),880-r)
    for i in range(n):
        vx=(p[i,0]-old[i,0])/dt; vy=(p[i,1]-old[i,1])/dt
        if p[i,0]<=200+r+.01 or p[i,0]>=880-r-.01: vx=-.6*v[i,0]
        if p[i,1]>=y1-r-.01 and v[i,1]>250: vy=min(vy,-.42*v[i,1]); wa[i]=1
        q=np.sqrt(vx*vx+vy*vy)+1e-9; m=min(1.,1500/q); v[i,0]=vx*m*.9995; v[i,1]=vy*m
def lauf():
    F=int(END*FPS); saat(5); rng=np.random.default_rng(5); p=np.zeros((NM,2)); v=np.zeros((NM,2)); n=1; p[0]=(455,650); v[0]=(130,0); alt=np.full(NM,9.); r=43.; K=0; plan=[]
    P=np.full((F,NM,2),np.nan,np.float32); AL=np.zeros((F,NM),np.float32); N=np.zeros(F,int); RR=np.zeros(F); S=np.zeros(F,int); WA=np.zeros(F,int)
    soll=lambda n:min(43.,np.sqrt(1.9*680*78*.8/np.pi/n))
    for f in range(F):
        t=f/FPS; boom=t>=TB; zl=1.; alt+=1/FPS
        if boom: u=t-TB; zl=1. if u<.05 else .14+.86*min(1,max(0,(u-.5)/.4))
        while K<HUB and t>=OT[K]-.10:                     # kurz vor dem Totpunkt brechen alle Murmeln, jede zu ihrer Zeit
            plan=sorted((OT[K]-.10+rng.uniform(0,.13 if K<10 else .10),i) for i in range(n)); K+=1
        while plan and plan[0][0]<=t:
            _,i=plan.pop(0); a=rng.uniform(-.5,.5); d=np.array((np.cos(a),np.sin(a)))*soll(2**K)*.8; p[n]=p[i]+d; p[i]-=d; v[n]=v[i]; alt[n]=alt[i]=0; n+=1; S[f]+=1
        for k in range(SUB+2):
            dt=zl/FPS/(SUB+2)
            if boom: v[:n,1]+=900*dt; p[:n]+=v[:n]*dt; continue
            wa=np.zeros(NM,np.int64); y1=krone(winkel(t+k*dt)); schritt2(p,v,n,r,TOP,y1,dt,2300.,wa); WA[f]+=wa.sum()
        for o in OT[:-1]:
            if 0<=t-o-.05<1/FPS: v[:n]+=np.stack([rng.normal(0,520,n),rng.uniform(-300,900,n)],1)       # Zuendung wirbelt alles auf
        r+=(soll(2**K if boom or K else 1)-r)*(.35 if K else 1)
        if not boom and t+1/FPS>=TB: s=np.sign(p[:n,0]-540+rng.normal(0,90,n)); v[:n]=np.stack([s*rng.uniform(150,1900,n),rng.normal(-250,520,n)],1)
        P[f,:n]=p[:n]; AL[f]=alt; N[f]=n; RR[f]=r; S[f]=S[f]
    print('OT',OT.round(2),'n',N[::90],'r',RR[::180].round(1)); np.savez('sim.npz',P=P,A=AL,N=N,R=RR,S=S,W=WA)
if __name__=='__main__': lauf()
