# Schwarzes Loch: es frisst 1 Kugel und spuckt 2 aus, mit jeder waechst es. Nach 5000 stuerzt es in sich zusammen: Stille, dann BOOM.
import numpy as np
from kern import *
NM=16000; GRENZE=5000; NACH=4.6
radius=lambda e:26+330*(e/GRENZE)**.38
def lauf():
    rng=np.random.default_rng(8); p=np.zeros((NM,2)); v=np.zeros((NM,2)); an=np.zeros(NM,bool); alt=np.full(NM,9.); geb=0; p[0]=(-250,-330); v[0]=(250,40); an[0]=True; e=0; R=26.; T1=TB=None; f=0; P,V,A,E,RR,FR,BR=[],[],[],[],[],[],[]; frei=1
    while TB is None or f/FPS<TB+NACH:
        t=f/FPS; alt+=1/FPS; frass=0
        if TB is None:
            K=5.2e5*(1+t*.055)*(1 if T1 is None else 7)
            for k in range(SUB):
                dt=1/FPS/SUB; i=np.nonzero(an)[0]; r=np.linalg.norm(p[i],axis=1)+1e-6; v[i]-=p[i]/r[:,None]*(K/np.maximum(r,20))[:,None]*dt
                if T1 is not None or e==0: v[i]*=1-(.5 if e==0 else 2.5)*dt
                p[i]+=v[i]*dt; r2=np.linalg.norm(p[i],axis=1); rein=np.sum(p[i]*v[i],1)<0; m=i[(r2<R+2)&rein]
                if len(m):
                    an[m]=False; e+=len(m); frass+=len(m)
                    if T1 is None:
                        for j in m:
                            w0=np.arctan2(p[j,1],p[j,0])+np.pi
                            for q in(-1,1):
                                w=w0+q*rng.uniform(.15,.9); s=frei%NM; frei+=1; assert not an[s]; ap=max(max(R+130,500)*rng.uniform(.68,1.02),R+70); ge=np.sqrt(2*K*np.log(ap/(R+3))); b=rng.uniform(.12,.42)
                                n=np.array((np.cos(w),np.sin(w))); p[s]=n*(R+4); v[s]=ge*(n*np.cos(b)+np.array((-n[1],n[0]))*np.sin(b)); an[s]=True; alt[s]=0
            if T1 is None and e>=GRENZE: T1=t
            u=0 if T1 is None else t-T1
            if u<.75: R+=(radius(min(e,GRENZE*1.25))-R)*.16
            else: R*=.80
            if T1 is not None and u>1.75: TB=t; n=min(1500,NM); an[:]=False; an[:n]=True; w=rng.uniform(0,2*np.pi,n); s=rng.uniform(120,1900,n); p[:n]=0; v[:n]=np.stack([np.cos(w),np.sin(w)],1)*s[:,None]; alt[:]=9; R=0
        else: v*=.975; p[an]+=v[an]/FPS
        i=np.nonzero(an)[0]; P.append(p[i].astype(np.float32)); V.append(v[i].astype(np.float32)); A.append(np.stack([alt[i],i%7],1).astype(np.float32)); E.append(e); RR.append(R); FR.append(frass); f+=1
        assert f<50*FPS
    N=np.array([len(x) for x in P]); print('Kollaps',round(T1,2),'BOOM',round(TB,2),'Bilder',f,'gefressen',e,'max',N.max()); print(E[::60]); print(N[::60]); print(np.round(RR[::60]))
    np.savez('sim.npz',P=np.concatenate(P),V=np.concatenate(V),A=np.concatenate(A),N=N,E=E,R=RR,FR=FR,T1=T1,TB=TB)
if __name__=='__main__': lauf()
