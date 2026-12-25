# Turbo-Kugeln 2: erst eine Turbine, dann Bi-Turbo, dann Quad-Turbo. Jeder Treffer = mehr PS, bei 5000 knallt es.
import numpy as np, numba as nb
from kern import *
END=26.4; R=462.; NMAX=5000; T0=.4; TV=20.6; STUFE=((0,1),(6.2,2),(12.6,4)); HALT=1.0
ziel=lambda t:np.exp(np.log(NMAX)*np.clip((t-T0)/(TV-T0),0,1)**.78)
glatt=lambda u:(lambda x:x*x*(3-2*x))(min(1,max(0,u)))
def turbinen(t,dreh):
    """Liste (x,y,Fluegellaenge); neue Turbinen loesen sich aus den alten"""
    a,b=glatt((t-STUFE[1][0])/.7),glatt((t-STUFE[2][0])/.7); L=[]
    arm=215-60*a-37*b; rad=225*a+45*b
    for k in range(1 if t<STUFE[1][0] else 2 if t<STUFE[2][0] else 4):
        w=dreh+(k%2)*np.pi+(np.pi/2*b if k>=2 else 0); L.append((np.cos(w)*rad,np.sin(w)*rad,arm))
    return L
@nb.njit(cache=True)
def fluegel(p,v,n,r,tx,ty,arm,th,w,sp,cd,hit):
    hub=.30*arm
    for i in range(n):
        x=p[i,0]-tx; y=p[i,1]-ty; d=np.sqrt(x*x+y*y)+1e-9
        if d>arm+r: continue
        if d<hub+r:
            nx=x/d; ny=y/d; p[i,0]=tx+nx*(hub+r); p[i,1]=ty+ny*(hub+r); vn=v[i,0]*nx+v[i,1]*ny
            if vn<0: v[i,0]-=2*vn*nx; v[i,1]-=2*vn*ny; hit[i]=1
            continue
        for k in range(4):
            a=th+k*np.pi/2; ux=np.cos(a); uy=np.sin(a); al=x*ux+y*uy; pe=-x*uy+y*ux; h=.042*arm+r
            if al>0 and al<arm+r*.4 and abs(pe)<h:
                s=1. if pe>=0 else -1.; o=(h-abs(pe))*s; p[i,0]-=uy*o; p[i,1]+=ux*o; vn=-v[i,0]*uy+v[i,1]*ux-w*al
                if vn*s<0: v[i,0]+=uy*2*vn; v[i,1]-=ux*2*vn; q=np.random.uniform(20,160); v[i,0]+=ux*q; v[i,1]+=uy*q; hit[i]=1
                break
def lauf():
    F=int(END*FPS); saat(8); rng=np.random.default_rng(8); p=np.zeros((NMAX,2)); v=np.zeros((NMAX,2)); n=1; p[0]=(60,-400); v[0]=(-60,420); T=np.zeros(NMAX,np.int64); fl=T.copy(); cd=np.zeros(NMAX); alt=np.full(NMAX,9.); r=24.; th=.3; dreh=np.pi; voll=tb=None
    P=np.full((F,NMAX,2),np.nan,np.float32); AL=np.zeros((F,NMAX),np.float32); N=np.zeros(F,int); RR=np.zeros(F); TH=np.zeros(F); DR=np.zeros(F); S=np.zeros(F,int); ZL=np.ones(F)
    for f in range(F):
        t=f/FPS; q=np.log(n)/np.log(NMAX); w=3.2+8*q**1.5; sp=600+420*q; boom=tb is not None and t>=tb
        zl=1. if voll is None else max(.10,1-(t-voll)/.35)                    # Zeitlupe vor dem Knall
        if boom: u=t-tb; zl=1. if u<.05 else .16+.84*min(1,max(0,(u-.45)/.35))
        alt+=1/FPS
        for k in range(SUB):
            dt=zl/FPS/SUB
            if boom: p[:n]+=v[:n]*dt; continue
            th+=w*dt; dreh+=.28*dt; cd-=dt;
            if n<60: v[:n]-=p[:n]/(np.linalg.norm(p[:n],axis=1,keepdims=True)+1e-9)*2600*(1-n/60)*dt     # am Anfang zur Mitte ziehen, sonst passiert zu wenig
            wa=np.zeros(NMAX,np.int64); schritt(p,v,n,r,R,0.,sp,dt,T,-1.,fl,wa); hit=np.zeros(NMAX,np.int64)
            for j,(x,y,a) in enumerate(turbinen(t,dreh)): fluegel(p,v,n,r,x,y,a,th*(1 if j%2==0 else -1),w*(1 if j%2==0 else -1),sp,cd,hit)
            z=int(np.ceil(ziel(t))) if t>T0 else 1
            for i in np.nonzero(hit[:n])[0]:
                if cd[i]>0 or n>=min(z,NMAX): continue
                for m in range(2 if n<.6*z else 1):
                    if n>=NMAX: break
                    b=rng.uniform(.2,.6)*(1-2*(m%2)); c,s=np.cos(b),np.sin(b); vx,vy=v[i]; v[n]=(vx*c-vy*s,vx*s+vy*c); p[n]=p[i]+rng.normal(0,r*.5,2); alt[n]=0; cd[n]=.1; n+=1; S[f]+=1
                cd[i]=.1; alt[i]=min(alt[i],.06)
        r+=(min(24,np.sqrt(.36*R*R/n))-r)*.15
        if n>=NMAX and voll is None: voll=t; tb=t+HALT; print('voll',t)
        if tb and not boom and t+1/FPS>=tb: d=np.linalg.norm(p[:n],axis=1,keepdims=True)+1e-9; v[:n]=p[:n]/d*rng.uniform(250,1900,(n,1))+rng.normal(0,260,(n,2))
        P[f,:n]=p[:n]; AL[f]=alt; N[f]=n; RR[f]=r; TH[f]=th; DR[f]=dreh; ZL[f]=zl
    print([(s,int(N[s*60]),round(RR[s*60],1)) for s in range(1,26,2)]); np.savez('sim.npz',P=P,A=AL,N=N,R=RR,TH=TH,DR=DR,S=S,ZL=ZL,voll=voll,tb=tb)
if __name__=='__main__': lauf()
