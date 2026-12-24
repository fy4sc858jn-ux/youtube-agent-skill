# Kugelphysik: jede Beruehrung mit der Turbine macht aus einer Kugel zwei. Ergebnis: sim.npz
import numpy as np, numba as nb
FPS=60; SUB=6; R=462.; STUFEN=((0,2),(6,3),(12.5,5)); HUB=78.; ARM=250.; NMAX=3000; T0=.5; TB=21.5; END=26.0
def ziel(t): return np.exp(np.log(NMAX)*np.clip((t-T0)/(TB-T0),0,1)**.74)
def radius(n): return min(21.,np.sqrt(.47*(R*R-HUB*HUB)/max(n,1)))
@nb.njit(cache=True)
def schritt(p,v,cd,n,r,dt,w,th,mu,nmax,erlaubt,rng_seed,split,geb,hits,boom):
    np.random.seed(rng_seed); ns=n; nw=0
    for i in range(n):
        x,y=p[i]; d=np.sqrt(x*x+y*y)+1e-9
        if not boom:
            g=1000.+max(0.,w-2.6)*420; v[i,0]-=g*x/d*dt; v[i,1]-=g*y/d*dt
        p[i,0]+=v[i,0]*dt; p[i,1]+=v[i,1]*dt; cd[i]-=dt
    c=2*r+.5; G=int(2*462/c)+3; head=-np.ones((G,G),nb.int64); nxt=-np.ones(n,nb.int64)
    if not boom:
        for i in range(n):
            a=int((p[i,0]+462)/c)+1; b=int((p[i,1]+462)/c)+1; a=min(max(a,0),G-1); b=min(max(b,0),G-1); nxt[i]=head[a,b]; head[a,b]=i
        for a in range(G):
            for b in range(G):
                i=head[a,b]
                while i>=0:
                    for q in range(5):
                        da=(0,1,1,0,-1)[q]; db=(0,0,1,1,1)[q]; e,f=a+da,b+db
                        if e<0 or f<0 or e>=G or f>=G: continue
                        j=nxt[i] if q==0 else head[e,f]
                        while j>=0:
                            dx=p[j,0]-p[i,0]; dy=p[j,1]-p[i,1]; d2=dx*dx+dy*dy
                            if d2<4*r*r and d2>1e-9:
                                d=np.sqrt(d2); nx=dx/d; ny=dy/d; o=(2*r-d)*.5; p[i,0]-=nx*o; p[i,1]-=ny*o; p[j,0]+=nx*o; p[j,1]+=ny*o
                                vn=(v[j,0]-v[i,0])*nx+(v[j,1]-v[i,1])*ny
                                if vn<0: k=vn*.97; v[i,0]+=nx*k; v[i,1]+=ny*k; v[j,0]-=nx*k; v[j,1]-=ny*k
                            j=nxt[j]
                    i=nxt[i]
        for i in range(n):
            x,y=p[i]; d=np.sqrt(x*x+y*y)+1e-9; nx=x/d; ny=y/d
            if d>462-r:
                p[i,0]=nx*(462-r); p[i,1]=ny*(462-r); vn=v[i,0]*nx+v[i,1]*ny
                if vn>0:
                    v[i,0]-=1.93*vn*nx; v[i,1]-=1.93*vn*ny
                    if vn>150: nw+=1
            hit=False
            if d<78+r:
                p[i,0]=nx*(78+r); p[i,1]=ny*(78+r); hit=True
                s=np.random.uniform(700,900); tq=np.random.uniform(60,330); v[i,0]=nx*s-ny*tq; v[i,1]=ny*s+nx*tq
            elif d<250+r:
                for k in range(4):
                    a=th+k*np.pi/2; ux,uy=np.cos(a),np.sin(a); al=p[i,0]*ux+p[i,1]*uy; pe=-p[i,0]*uy+p[i,1]*ux
                    if al>0 and al<250+r*.5 and abs(pe)<r+9:
                        sg=1. if pe>=0 else -1.; o=(r+9-abs(pe))*sg; p[i,0]-=uy*o; p[i,1]+=ux*o
                        vn=-v[i,0]*uy+v[i,1]*ux-w*al                      # Relativgeschwindigkeit zum Fluegel
                        if vn*sg<0:
                            hit=True; b=-(1.95-.09*(w-2.6))*vn; v[i,0]-=uy*b; v[i,1]+=ux*b; e=np.random.uniform(40,220); v[i,0]+=ux*e; v[i,1]+=uy*e
                        break
            if hit:
                if cd[i]<=0 and ns<erlaubt and ns<nmax:
                    for z in range(mu-1):
                        if ns>=erlaubt or ns>=nmax: break
                        a=np.random.uniform(.10,.5)*(1 if z%2 else -1)*(1+z*.4); ca,sa=np.cos(a),np.sin(a); vx,vy=v[i]
                        v[ns,0]=(vx*ca-vy*sa)*(.96-.05*z); v[ns,1]=(vx*sa+vy*ca)*(.96-.05*z); p[ns,0]=p[i,0]+nx*r*1.2+a*r*-ny; p[ns,1]=p[i,1]+ny*r*1.2+a*r*nx; cd[ns]=.10; cd[i]=.10; split[i]=1; geb[ns]=1; ns+=1
        for i in range(ns):
            q=np.sqrt(v[i,0]**2+v[i,1]**2)
            if q>1250: v[i,0]*=1250/q; v[i,1]*=1250/q
    return ns,nw
def lauf():
    F=int(END*FPS); p=np.zeros((NMAX,2)); v=np.zeros((NMAX,2)); cd=np.zeros(NMAX); p[0]=(0,-R+60); v[0]=(0,0); n=1; P=np.full((F,NMAX,2),np.nan,np.float32); N=np.zeros(F,int); RR=np.zeros(F); B=np.full(NMAX,9e9); FL=np.full((F,NMAX),False); wall=np.zeros(F,int); W=np.zeros(F); TH=np.zeros(F); th=.35; tb=None; r=radius(1); rng=np.random.default_rng(2)
    for f in range(F):
        t=f/FPS; boom=tb is not None and t>=tb
        w=2.6+6.0*(np.log(n)/np.log(NMAX))**1.5
        mu=[m for a,m in STUFEN if t>=a][-1]
        for k in range(SUB):
            th+=w/FPS/SUB*(0 if boom else 1)
            sp=np.zeros(NMAX,np.int64); gb=np.zeros(NMAX,np.int64); dt=1/FPS/SUB
            if boom:
                u=t-tb; dt*=.18+.82*min(1,max(0,(u-.35)/.3)) if u>.04 else 1
            er=int(np.ceil(ziel(t)))+(1 if t<3 else 0)
            m,nw=schritt(p,v,cd,n,r,dt,w,th,mu,NMAX,er,int(rng.integers(1<<30)),sp,gb,None,boom)
            B[n:m]=t; FL[f]|=sp>0; wall[f]+=nw; n=m
        r+=(radius(n)-r)*.2
        if n>=NMAX and tb is None:
            tb=t+.45; print('voll bei',t)
        if tb and not boom and t+1/FPS>=tb:
            d=np.linalg.norm(p[:n],axis=1,keepdims=True); v[:n]=p[:n]/d*(rng.uniform(500,2300,(n,1)))+rng.normal(0,260,(n,2))
        P[f,:n]=p[:n]; N[f]=n; RR[f]=r; TH[f]=th
    for s in range(2,27,3): print(s-1,N[(s-1)*60],round(RR[(s-1)*60],1))
    np.savez_compressed('sim.npz',P=P,N=N,R=RR,B=B,S=FL,W=wall,TH=TH,tb=tb); print('tb',tb)
if __name__=='__main__': lauf()
