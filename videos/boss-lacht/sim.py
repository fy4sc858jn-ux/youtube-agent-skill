# Der Boss ist kitzlig: jedes Lachen verdoppelt die Kugeln. Bei 1 HP steht alles still, nur die goldene Kugel bewegt sich.
import numpy as np
from kern import *
HP=5000; RW=505; HUB=215; LACH=[1.9+1.27*i for i in range(10)]      # Lacher = Verdopplungen, bis 1024 Kugeln
ANF,HALT,WEG,ZUR=1.5,2.2,3.0,3.42                                    # nach T1: Anflug, Zoegern, Rueckzug, Rueckprall -> BOOM
rad=lambda n:max(8.,24*n**-.16)
def lauf():
    saat(4); rng=np.random.default_rng(4); p=np.zeros((1024,2)); v=np.zeros((1024,2)); n=1; p[0]=(-330,-300); v[0]=(700,560); alt=np.full(1024,9.); r=24.; hp=HP; T1=None; f=0; P,A,N,L,TR,RA=[],[],[],[],[],[]; X=[]
    te=np.zeros(1024,np.int64)
    while T1 is None:
        t=f/FPS; alt+=1/FPS; r+=(rad(n)-r)*.2
        if n<1024 and t>=LACH[int(np.log2(n))]:
            w=rng.uniform(0,2*np.pi,n); p[n:2*n]=p[:n]+np.stack([np.cos(w),np.sin(w)],1)*r; v[n:2*n]=np.stack([-v[:n,1],v[:n,0]],1); alt[n:2*n]=0; n*=2
        sp=900+30*t; tr=0
        for _ in range(SUB):
            fl=np.zeros(1024,np.int64); wa=np.zeros(1024,np.int64); d0=np.linalg.norm(p[:n],axis=1); schritt(p,v,n,r,RW,HUB,sp,1/FPS/SUB,te,-1.,fl,wa)
            d=np.linalg.norm(p[:n],axis=1); m=np.nonzero((np.abs(d-HUB-r)<1e-6)&(d0>HUB+r+1e-6))[0]; tr+=len(m); X+=[(t,*(p[i]/d[i])) for i in m[:3]]
        hp=max(1,hp-tr); P.append(p[:n].astype(np.float32).copy()); A.append(alt[:n].astype(np.float32).copy()); N.append(n); L.append(hp); TR.append(tr); RA.append(r); f+=1
        if hp==1: T1=f/FPS
        assert f<40*FPS
    print('1 HP bei',round(T1,2),'Bilder',f,'| HP je s',L[::60],'| Radius',round(r,1),'| Gold',p[0])
    np.savez('sim.npz',P=np.concatenate(P),A=np.concatenate(A),N=N,HP=L,TR=TR,RA=RA,X=np.array(X),T1=T1,TB=T1+ZUR)
if __name__=='__main__': lauf()
