# Ein hohles Zahnrad mit Zaehnen aussen UND innen dreht sich im Kreis. Geraet eine Kugel zwischen die Zaehne, wird sie in 2 geteilt: eine Haelfte bleibt, die andere fliegt auf die andere Seite. Bei 4096 klemmt es, dann platzt der Kreis.
import numpy as np, numba as nb
from kern import *
RW=505.; RA=300.; RI=236.; JA=196.; JI=138.; ZN=10; HT,HB=.080,.135; IT,IB=.095,.150; LIM=4096; KLEMM=1.75; NACH=4.7; SEED=35
rad=lambda n:max(6.3,25*n**-.17)
_seg=lambda ra,ri,ht,hb:np.array([(r*np.cos(a),r*np.sin(a)) for r,a in((ri,-np.pi/ZN),(ri,-hb),(ra,-ht),(ra,ht),(ri,hb),(ri,np.pi/ZN))])
SEG=np.stack([_seg(RA,RI,HT,HB),_seg(JI,JA,IT,IB)])                  # Profil aussen, Profil innen
@nb.njit(cache=True)
def rad_stoss(p,v,n,r,w,om,alt,S,biss):
    """Kugeln gegen das drehende Zahnrad; biss[i]=1: Kugel steckt zwischen den Zaehnen"""
    s=2*np.pi/10
    for i in range(n):
        x,y=p[i]; d=np.sqrt(x*x+y*y)
        g=1 if d<216 else 0
        if (g==0 and d>300+r) or (g==1 and d<138-r): continue
        k0=np.round((np.arctan2(y,x)-w)/s); best=1e18; qx=qy=0.
        for dk in(-1,0,1):
            a=w+(k0+dk)*s; c,q=np.cos(a),np.sin(a)
            for j in range(5):
                ax=S[g,j,0]*c-S[g,j,1]*q; ay=S[g,j,0]*q+S[g,j,1]*c; bx=S[g,j+1,0]*c-S[g,j+1,1]*q; by=S[g,j+1,0]*q+S[g,j+1,1]*c; ex=bx-ax; ey=by-ay; u=((x-ax)*ex+(y-ay)*ey)/(ex*ex+ey*ey); u=min(1.,max(0.,u)); hx=ax+u*ex; hy=ay+u*ey; dd=(x-hx)**2+(y-hy)**2
                if dd<best: best=dd; qx=hx; qy=hy
        th=np.arctan2(y,x)-w-k0*s; innen=(d<233 or (d<300 and abs(th)<.135-.055*(d-236)/64)) if g==0 else (d>199 or (d>138 and abs(th)<.150-.055*(196-d)/58)); b=np.sqrt(best)+1e-9
        if innen or b<r:
            nx=(x-qx)/b; ny=(y-qy)/b; t=r-b
            if innen: nx=-nx; ny=-ny; t=r+b
            p[i,0]+=nx*t; p[i,1]+=ny*t; ux=-om*y; uy=om*x; vn=(v[i,0]-ux)*nx+(v[i,1]-uy)*ny
            if vn<0: v[i,0]-=2*vn*nx; v[i,1]-=2*vn*ny
        if alt[i]>.2 and (d<300-min(22.,r*.8) if g==0 else d>138+min(20.,r*.7)): biss[i]=1
def lauf(seed=SEED,nur=False):
    saat(seed); rng=np.random.default_rng(seed); M=LIM; p=np.zeros((M,2)); v=np.zeros((M,2)); alt=np.full(M,9.); fa=rng.integers(0,6,M); n=1; p[0]=(-60,-450); v[0]=(60,500); r=25.; w=0.; om=1.5; T1=None; f=0; te=np.zeros(M,np.int64); P,A,C,N,WI,RR,B,X=[],[],[],[],[],[],[],[]
    while T1 is None or f/FPS<T1+KLEMM:
        t=f/FPS; r+=((rad(n) if T1 is None else 6.65)-r)*(.15 if T1 is None else .02); q=np.log2(n)/12; alt+=1/FPS; nb_=0
        if T1 is None: om=1.5+2.6*q; sp=800+420*min(1,t/9)
        else: u=t-T1; om=om*.86+.0; sp=260+500*u; w+=.012*np.sin(u*95); d=np.linalg.norm(p,axis=1)[:,None]; p-=p/d*(d>RA+20)*1.1
        for _ in range(SUB):
            fl=np.zeros(M,np.int64); wa=np.zeros(M,np.int64); schritt(p,v,n,r,RW,0.,sp,1/FPS/SUB,te,-1.,fl,wa); w+=om/FPS/SUB
            if n<1500:                                # am Anfang prallt jede Kugel wieder Richtung Zahnrad
                for i in np.nonzero(wa[:n])[0]: a=np.arctan2(-p[i,1],-p[i,0])+rng.normal(0,.16); s=np.linalg.norm(v[i]); v[i]=(np.cos(a)*s,np.sin(a)*s)
            bi=np.zeros(M,np.int64); rad_stoss(p,v,n,r,w,om,alt,SEG,bi)
            if T1 is None:
                m=np.nonzero(bi[:n])[0]; ziel=2**((t+2.2)/1.25)
                if n>16 and n+len(m)>ziel: m=m[:max(0,int(ziel-n))]
                for i in m[:M-n]:
                    a=np.arctan2(p[i,1],p[i,0]); X.append((t,p[i,0],p[i,1])); drin=np.hypot(*p[i])<216; din=int((np.linalg.norm(p[:n],axis=1)<216).sum()); rb=drin or (din+1)*np.pi*r*r<.60*np.pi*165**2; s=np.linalg.norm(v[i])*1.1; e=np.array((-np.sin(a),np.cos(a))); pi=p[i].copy()
                    for j,g in((i,-1),(n,1)): b=a+g*rng.uniform(.18,.5); p[j]=pi+e*g*r*.55; v[j]=(np.cos(b)*s,np.sin(b)*s); alt[j]=0
                    if drin: v[i]*=-1; p[i]=pi
                    if rb: q2=RA+r+1 if drin else JI-r-1; b=a+rng.uniform(-.3,.3); g=1 if drin else -1; p[n]=(np.cos(a)*q2,np.sin(a)*q2); v[n]=(np.cos(b)*s*g,np.sin(b)*s*g); X.append((t,*p[n]))
                    elif drin: v[n]*=-1
                    fa[n]=(fa[i]+1+rng.integers(0,4))%6; n+=1; nb_+=1
            if T1 is None and n>=LIM: T1=t
        P.append(p[:n].astype(np.float32).copy()); A.append(alt[:n].astype(np.float32).copy()); C.append(fa[:n].astype(np.int8).copy()); N.append(n); WI.append(w); RR.append(r); B.append(nb_); f+=1
        if nur and t>9: return [round(x[0],2) for x in X[:7]],n
        assert f<40*FPS,(n,)
    d=np.linalg.norm(p,axis=1); print('klemmt',round(T1,2),'Bilder',f,'| Kugeln je s',N[::60],'| r',round(r,2),'| ausserhalb',int((d>RW).sum()),'im Hohlraum',int((d<216).sum()),'im Metall',int(((d>JA)&(d<RI)).sum())); print('erste Bisse',[round(x[0],2) for x in X[:8]])
    np.savez('sim.npz',P=np.concatenate(P),A=np.concatenate(A),C=np.concatenate(C),V=v,N=N,W=WI,R=RR,B=B,X=np.array(X),T1=T1,TB=f/FPS)
if __name__=='__main__': lauf()
