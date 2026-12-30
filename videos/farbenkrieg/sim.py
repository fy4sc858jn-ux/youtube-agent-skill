# Farbenkrieg: 4 Farben erobern sich gegenseitig die Felder. Mehr Land = mehr Kugeln. Unter 7 % kommt einmal der RAGE MODE (Riesenkugel, 3 s). Unter 3 % ist man raus.
import numpy as np, numba as nb, sys
from kern import FPS
G=32; Z=31.25; SEED=2234; BON=26; RR=62.; MAX=400; MAXK=130.
@nb.njit(cache=True)
def lauf(seed,maxf):
    np.random.seed(seed); own=np.zeros((G,G),nb.int8)
    for y in range(G):
        for x in range(G): own[y,x]=(1 if x>=G//2 else 0)+(2 if y>=G//2 else 0)
    P=np.full((maxf,MAX,2),np.nan,nb.float32); K=np.full((maxf,MAX),-1,nb.int8); O=np.zeros((maxf,G,G),nb.int8); Q=np.zeros((maxf,4),nb.int64); RG=np.zeros((maxf,4),nb.float32); TR=np.zeros((maxf,4),nb.int64)
    p=np.zeros((MAX,2)); v=np.zeros((MAX,2)); c=np.full(MAX,-1,nb.int64); lebt=np.ones(4,nb.bool_); gut=np.zeros(4); rage=np.zeros(4); benutzt=np.zeros(4,nb.bool_); bonus=np.zeros(4,nb.int64); boss=np.zeros(4,nb.int64); W=G*Z; raus=np.full(4,-1.); wut=np.full(4,-1.)
    for k in range(4):
        p[k,0]=W*(.25+.5*(k%2)); p[k,1]=W*(.25+.5*(k//2)); a=np.random.random()*6.283; v[k,0]=np.cos(a); v[k,1]=np.sin(a); c[k]=k
    f=0; ende=-1
    while f<maxf:
        t=f/60.; sp=950+45*min(t,18.); z=np.zeros(4,nb.int64)
        for y in range(G):
            for x in range(G): z[own[y,x]]+=1
        nk=np.zeros(4,nb.int64)
        for i in range(MAX):
            if c[i]>=0: nk[c[i]]+=1
        nenn=0.
        for k in range(4): nenn+=z[k]**2.2
        for k in range(4):
            if not lebt[k]: continue
            if z[k]<G*G*.03 and rage[k]<=0:
                lebt[k]=False; raus[k]=t; b=-1; m=0
                for j in range(4):
                    if lebt[j] and z[j]>m: m=z[j]; b=j
                for y in range(G):
                    for x in range(G):
                        if own[y,x]==k: own[y,x]=b
                for i in range(MAX):
                    if c[i]==k: c[i]=-1
                continue
            if z[k]<G*G*.08 and not benutzt[k]:
                benutzt[k]=True; rage[k]=3.; wut[k]=t; bonus[k]=BON
                for i in range(MAX):
                    if c[i]==k: boss[k]=i; break
            if rage[k]>0:
                rage[k]-=1/60.
            if f%14==0 and bonus[k]>0: bonus[k]-=1
            soll=int(round(max(1.,min(MAXK,4*1.6**(t*1.05))*z[k]**2.2/nenn)))+bonus[k]
            if nk[k]<min(soll,150) and f%2==0:
                for i in range(MAX):
                    if c[i]<0:
                        q=-1; m=np.random.randint(nk[k])
                        for j in range(MAX):
                            if c[j]==k:
                                if m==0: q=j; break
                                m-=1
                        c[i]=k; p[i,0]=p[q,0]; p[i,1]=p[q,1]; a=np.random.random()*6.283; v[i,0]=np.cos(a); v[i,1]=np.sin(a); break
            elif nk[k]>soll+1 and f%3==0:
                for i in range(MAX-1,-1,-1):
                    if c[i]==k and not(rage[k]>0 and boss[k]==i): c[i]=-1; break
        for s in range(4):
            for i in range(MAX):
                k=c[i]
                if k<0: continue
                wild=rage[k]>0 and boss[k]==i; r=RR if wild else 11.; d=sp*(1.55 if wild else 1.)/240.
                for ax in (0,1):
                    n=p[i,ax]+v[i,ax]*d; dreh=False
                    if n<r: n=r; dreh=v[i,ax]<0
                    elif n>W-r: n=W-r; dreh=v[i,ax]>0
                    if not wild:
                        e=n+(r if v[i,ax]>0 else -r); o=p[i,1-ax]; ix=int(min(max((e if ax==0 else o)/Z,0),G-1)); iy=int(min(max((o if ax==0 else e)/Z,0),G-1))
                        if own[iy,ix]!=k: own[iy,ix]=k; gut[k]+=1; TR[f,k]+=1; dreh=True; n=p[i,ax]
                    p[i,ax]=n
                    if dreh:
                        v[i,ax]=-v[i,ax]; a=np.random.normal(0,.07); u=v[i,0]*np.cos(a)-v[i,1]*np.sin(a); w=v[i,0]*np.sin(a)+v[i,1]*np.cos(a); v[i,0]=u; v[i,1]=w
                if wild:
                    for iy in range(max(0,int((p[i,1]-r)/Z)),min(G,int((p[i,1]+r)/Z)+1)):
                        for ix in range(max(0,int((p[i,0]-r)/Z)),min(G,int((p[i,0]+r)/Z)+1)):
                            if own[iy,ix]!=k and (ix*Z+Z/2-p[i,0])**2+(iy*Z+Z/2-p[i,1])**2<(r+6)**2: own[iy,ix]=k; gut[k]+=.35; TR[f,k]+=1
        for i in range(MAX):
            if c[i]>=0: P[f,i,0]=p[i,0]; P[f,i,1]=p[i,1]; K[f,i]=c[i]+(4 if rage[c[i]]>0 and boss[c[i]]==i else 0)
        O[f]=own
        for y in range(G):
            for x in range(G): Q[f,own[y,x]]+=1
        for k in range(4): RG[f,k]=rage[k]
        f+=1
        if lebt.sum()==1: break
    return f,P[:f],K[:f],O[:f],Q[:f],RG[:f],TR[:f],raus,wut
def kurz(s,maxf=1700):
    f,P,K,O,Q,RG,TR,raus,wut=lauf(s,maxf); q=Q*100./(G*G); w=int(q[-1].argmax()); fertig=q[-1].max()>99.9; mi=int(q[:,w].argmin()); return fertig,round(f/60,1),'RBGY'[w],round(float(q[mi,w]),1),round(mi/60,1),'raus',np.round(raus,1).tolist(),'wut',np.round(wut,1).tolist(),'Kugeln',int((K>=0).sum(1).max())
if __name__=='__main__':
    f,P,K,O,Q,RG,TR,raus,wut=lauf(SEED,1700); print(kurz(SEED)); np.savez_compressed('sim.npz',P=P,K=K,O=O,Q=Q,RG=RG,TR=TR,raus=raus,wut=wut)
