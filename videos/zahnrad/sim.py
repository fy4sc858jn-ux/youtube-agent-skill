# Ein Zahnrad dreht sich im Kreis. Geraet eine Kugel zwischen die Zaehne, wird sie in 2 geteilt. Bei 4096 klemmt es, dann platzt der Kreis.
import numpy as np, numba as nb
from kern import *
RW=505.; RA=262.; RI=178.; ZN=10; HT,HB=.085,.150; LIM=4096; KLEMM=1.75; NACH=4.7; SEED=3
rad=lambda n:max(6.3,25*n**-.17)
SEG=np.array([(RI*np.cos(a),RI*np.sin(a)) if q==0 else (RA*np.cos(a),RA*np.sin(a)) for q,a in((0,-np.pi/ZN),(0,-HB),(1,-HT),(1,HT),(0,HB),(0,np.pi/ZN))])
@nb.njit(cache=True)
def rad_stoss(p,v,n,r,w,om,alt,S,biss):
    """Kugeln gegen das drehende Zahnrad; biss[i]=1: Kugel steckt zwischen den Zaehnen"""
    s=2*np.pi/10
    for i in range(n):
        x,y=p[i]; d=np.sqrt(x*x+y*y)
        if d>262+r: continue
        k0=np.round((np.arctan2(y,x)-w)/s); best=1e18; qx=qy=0.
        for dk in(-1,0,1):
            a=w+(k0+dk)*s; c,q=np.cos(a),np.sin(a)
            for j in range(5):
                ax=S[j,0]*c-S[j,1]*q; ay=S[j,0]*q+S[j,1]*c; bx=S[j+1,0]*c-S[j+1,1]*q; by=S[j+1,0]*q+S[j+1,1]*c; ex=bx-ax; ey=by-ay; u=((x-ax)*ex+(y-ay)*ey)/(ex*ex+ey*ey); u=min(1.,max(0.,u)); hx=ax+u*ex; hy=ay+u*ey; dd=(x-hx)**2+(y-hy)**2
                if dd<best: best=dd; qx=hx; qy=hy
        th=np.arctan2(y,x)-w-k0*s; innen=d<175 or (d<262 and abs(th)<.150-.065*(d-178)/84); b=np.sqrt(best)+1e-9
        if innen or b<r:
            nx=(x-qx)/b; ny=(y-qy)/b; t=r-b
            if innen: nx=-nx; ny=-ny; t=r+b
            p[i,0]+=nx*t; p[i,1]+=ny*t; ux=-om*y; uy=om*x; vn=(v[i,0]-ux)*nx+(v[i,1]-uy)*ny
            if vn<0: v[i,0]-=2*vn*nx; v[i,1]-=2*vn*ny
        if d<262-min(22.,r*.8) and alt[i]>.2: biss[i]=1
def lauf(seed=SEED,nur=False):
    saat(seed); rng=np.random.default_rng(seed); M=LIM; p=np.zeros((M,2)); v=np.zeros((M,2)); alt=np.full(M,9.); fa=rng.integers(0,6,M); n=1; p[0]=(-60,-440); v[0]=(60,500); r=25.; w=0.; om=1.5; T1=None; f=0; te=np.zeros(M,np.int64); P,A,C,N,WI,RR,B,X=[],[],[],[],[],[],[],[]
    while T1 is None or f/FPS<T1+KLEMM:
        t=f/FPS; r+=((rad(n) if T1 is None else 6.65)-r)*(.15 if T1 is None else .02); q=np.log2(n)/12; alt+=1/FPS; nb_=0
        if T1 is None: om=1.5+2.6*q; sp=800+420*min(1,t/9)
        else: u=t-T1; om=om*.86+.0; sp=260+500*u; w+=.012*np.sin(u*95); d=np.linalg.norm(p,axis=1)[:,None]; p-=p/d*(d>RI+20)*1.1
        for _ in range(SUB):
            fl=np.zeros(M,np.int64); wa=np.zeros(M,np.int64); schritt(p,v,n,r,RW,0.,sp,1/FPS/SUB,te,-1.,fl,wa); w+=om/FPS/SUB
            if n<1500:                                # am Anfang prallt jede Kugel wieder Richtung Zahnrad
                for i in np.nonzero(wa[:n])[0]: a=np.arctan2(-p[i,1],-p[i,0])+rng.normal(0,.16); s=np.linalg.norm(v[i]); v[i]=(np.cos(a)*s,np.sin(a)*s)
            bi=np.zeros(M,np.int64); rad_stoss(p,v,n,r,w,om,alt,SEG,bi)
            if T1 is None:
                m=np.nonzero(bi[:n])[0]; ziel=2**((t+1.4)/1.2)
                if n>64 and n+len(m)>ziel: m=m[:max(0,int(ziel-n))]
                for i in m[:M-n]:
                    a=np.arctan2(p[i,1],p[i,0]); X.append((t,p[i,0],p[i,1])); s=np.linalg.norm(v[i])*1.1; e=np.array((-np.sin(a),np.cos(a))); pi=p[i].copy()
                    for j,g in((i,-1),(n,1)): b=a+g*rng.uniform(.18,.5); p[j]=pi+e*g*r*.55; v[j]=(np.cos(b)*s,np.sin(b)*s); alt[j]=0
                    fa[n]=(fa[i]+1+rng.integers(0,4))%6; n+=1; nb_+=1
            if T1 is None and n>=LIM: T1=t
        P.append(p[:n].astype(np.float32).copy()); A.append(alt[:n].astype(np.float32).copy()); C.append(fa[:n].astype(np.int8).copy()); N.append(n); WI.append(w); RR.append(r); B.append(nb_); f+=1
        if nur and t>9: return [round(x[0],2) for x in X[:7]],n
        assert f<40*FPS,(n,)
    d=np.linalg.norm(p,axis=1); print('klemmt',round(T1,2),'Bilder',f,'| Kugeln je s',N[::60],'| r',round(r,2),'| ausserhalb',int((d>RW).sum()),'im Rad',int((d<RI).sum())); print('erste Bisse',[round(x[0],2) for x in X[:8]])
    np.savez('sim.npz',P=np.concatenate(P),A=np.concatenate(A),C=np.concatenate(C),V=v,N=N,W=WI,R=RR,B=B,X=np.array(X),T1=T1,TB=f/FPS)
if __name__=='__main__': lauf()
