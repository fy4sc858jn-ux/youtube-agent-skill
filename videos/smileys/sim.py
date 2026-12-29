# 5 Smileys im Kreis. Stossen zwei verschiedene zusammen, teilt sich jeder in 2. Bei 2000 platzt der Kreis.
import numpy as np, numba as nb, sys
from kern import *
RW=505.; ART=5; LIM=2000; KLEMM=1.7; NACH=5.65; SEED=9
rad=lambda n:max(10.3,64*(5/n)**.305)
@nb.njit(cache=True)
def treffer(p,n,r,art,alt,wart,aus):
    """Paare verschiedener Smileys, die sich gerade beruehren"""
    c=2*r+1.; G=int(1010/c)+3; head=-np.ones((G,G),nb.int64); nxt=-np.ones(n,nb.int64); m=0
    for i in range(n): a=min(max(int((p[i,0]+505)/c)+1,0),G-1); b=min(max(int((p[i,1]+505)/c)+1,0),G-1); nxt[i]=head[a,b]; head[a,b]=i
    for i in range(n):
        if alt[i]<wart: continue
        a=min(max(int((p[i,0]+505)/c)+1,0),G-1); b=min(max(int((p[i,1]+505)/c)+1,0),G-1)
        for e in range(max(0,a-1),min(G,a+2)):
            for f in range(max(0,b-1),min(G,b+2)):
                j=head[e,f]
                while j>=0:
                    if j>i and alt[j]>=wart and art[i]!=art[j] and (p[i,0]-p[j,0])**2+(p[i,1]-p[j,1])**2<(2*r+.7)**2 and m<len(aus): aus[m,0]=i; aus[m,1]=j; m+=1
                    j=nxt[j]
    return m
def lauf(seed=SEED,speichern=True):
    saat(seed); rng=np.random.default_rng(seed); M=LIM; p=np.zeros((M,2)); v=np.zeros((M,2)); alt=np.full(M,9.); art=np.zeros(M,np.int64); n=5; art[:5]=np.arange(5); w=np.arange(5)*2*np.pi/5-np.pi/2; p[:5]=np.stack([np.cos(w),np.sin(w)],1)*330; b=w+np.pi+rng.normal(0,.35,5); v[:5]=np.stack([np.cos(b),np.sin(b)],1)*300; r=64.; T1=None; f=0; te=np.zeros(M,np.int64); aus=np.zeros((4000,2),np.int64); P,A,C,N,RR,B,X,Q=[],[],[],[],[],[],[],[]; fuehr=[]
    while T1 is None or f/FPS<T1+KLEMM:
        t=f/FPS; r+=((rad(n) if T1 is None else 10.8)-r)*(.12 if T1 is None else .03); alt+=1/FPS; nb_=0
        sp=(0 if t<.75 else 330+60*min(8,t)) if T1 is None else 300+500*(t-T1)
        for _ in range(SUB if t>=.75 else 0):                         # kurz stehen: Zeit, einen auszusuchen
            fl=np.zeros(M,np.int64); wa=np.zeros(M,np.int64); schritt(p,v,n,r,RW,0.,sp,1/FPS/SUB,te,-1.,fl,wa)
            if n<40:
                for i in np.nonzero(wa[:n])[0]: a=np.arctan2(-p[i,1],-p[i,0])+rng.normal(0,.35); s=np.linalg.norm(v[i]); v[i]=(np.cos(a)*s,np.sin(a)*s)
            if T1 is not None: continue
            m=treffer(p,n,r,art,alt,.33,aus); ziel=5*2**((t-.4)/1.28)
            for i,j in aus[rng.permutation(m)]:
                if n>=LIM or alt[i]<.33 or alt[j]<.33 or (n>12 and n>=ziel): continue
                X.append((t,*(p[i]+p[j])/2)); d=(p[j]-p[i])/(np.linalg.norm(p[j]-p[i])+1e-9); e=np.array((-d[1],d[0]))
                for k,s in((i,-1),(j,1)):
                    alt[k]=0
                    if n>=LIM: break
                    q=p[k].copy(); g=np.linalg.norm(v[k])+1; c=s*d
                    for o,z in((k,1),(n,-1)): u=c+z*e*rng.uniform(.6,1.1); p[o]=q+z*e*r*.6+c*r*.2; v[o]=u/np.linalg.norm(u)*g; alt[o]=0; art[o]=art[k]
                    n+=1; nb_+=1
            if n>=LIM: T1=t
        P.append(p[:n].astype(np.float32).copy()); A.append(alt[:n].astype(np.float32).copy()); C.append(art[:n].astype(np.int8).copy()); N.append(n); RR.append(r); B.append(nb_); z=np.bincount(art[:n],minlength=5); Q.append(z); fuehr.append(int(z.argmax())); f+=1
        assert f<40*FPS,n
    z=Q[-1]; wechsel=sum(a!=b for a,b in zip(fuehr[240:],fuehr[241:]))
    if not speichern: return round(T1,2),[round(x[0],2) for x in X[:4]],sorted(z.tolist())[::-1],'Sieger',int(z.argmax()),'Wechsel',wechsel
    print('voll',round(T1,2),'Bilder',f,'| je s',N[::60],'| Stand',z,'| erste',[round(x[0],2) for x in X[:6]],'| ausserhalb',int((np.linalg.norm(p,axis=1)>RW).sum()))
    np.savez('sim.npz',P=np.concatenate(P),A=np.concatenate(A),C=np.concatenate(C),N=N,R=RR,B=B,X=np.array(X),Q=Q,T1=T1,TB=f/FPS)
if __name__=='__main__': lauf()
