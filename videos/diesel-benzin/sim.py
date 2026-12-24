# Zwei Farben: eigene Zapfsaeule verdoppelt, Gegner werden beim Zusammenstoss umgefaerbt. team 0=Diesel 1=Benzin
import numpy as np
from kern import *
END=23.8; R=462.; HUB=74.; NMAX=420; TURBO=14.6; ARC=.85
ziel=lambda t:2*np.exp(np.log(NMAX/2)*np.clip((t-.3)/11,0,1)**.8)
anteil=lambda t:np.interp(t,[0,4,7,10,12.5,14.6,16.5,18.5,20.3,21],[.5,.5,.38,.62,.82,.93,.80,.45,.08,-.2])   # Drehbuch: Benzin fuehrt, Diesel dreht das Spiel
def lauf():
    F=int(END*FPS); saat(4); rng=np.random.default_rng(4); p=np.zeros((NMAX,2)); v=np.zeros((NMAX,2)); T=np.zeros(NMAX,np.int64); T[1]=1; n=2; p[0]=(-250,0); p[1]=(250,0); v[0]=(-420,260); v[1]=(420,-260); cd=np.zeros(NMAX)
    P=np.full((F,NMAX,2),np.nan,np.float32); TE=np.zeros((F,NMAX),np.int8); N=np.zeros(F,int); RR=np.zeros(F); AL=np.zeros((F,NMAX),np.float32); alt=np.full(NMAX,9.); TA=np.zeros(F); EV=np.zeros((F,4),int); r=26.; ta=0; sieg=None
    for f in range(F):
        t=f/FPS; sp=560+min(t,20)*16; alt+=1/FPS; cd-=1/FPS
        for k in range(SUB):
            ta+=.55/FPS/SUB; fl=np.zeros(NMAX,np.int64); wa=np.zeros(NMAX,np.int64); s=T[:n].mean(); pb=-1. if n<6 or sieg else float(np.clip(.5+4*(anteil(t)-s),.03,.97))
            if anteil(t)>.02 and pb>=0 and min(T[:n].sum(),n-T[:n].sum())<=2: pb=1. if s<.5 else 0.
            schritt(p,v,n,r,R,HUB,sp,1/FPS/SUB,T,pb,fl,wa); alt[fl>0]=0; EV[f,0]+=((fl>0)&(T==0)).sum(); EV[f,1]+=((fl>0)&(T==1)).sum()
            for i in np.nonzero(wa[:n])[0]:
                a=np.arctan2(p[i,1],p[i,0]); m=ta+(np.pi if T[i]==0 else 0); d=(a-m+np.pi)%(2*np.pi)-np.pi
                treffer=abs(d)<ARC or n<max(8,.7*ziel(t))
                if treffer and cd[i]<=0 and n<min(NMAX,ziel(t)):
                    b=rng.uniform(.25,.6); c,q=np.cos(b),np.sin(b); vx,vy=v[i]; v[n]=(vx*c-vy*q,vx*q+vy*c); v[i]=(vx*c+vy*q,-vx*q+vy*c); p[n]=p[i]*.96+rng.normal(0,2,2); T[n]=T[i]; alt[n]=alt[i]=0; cd[n]=cd[i]=.08; n+=1; EV[f,2+T[i]]+=1
        r+=(min(26,np.sqrt(.30*(R*R-HUB*HUB)/n))-r)*.15
        if sieg is None and n>50 and T[:n].sum()==0: sieg=t; print('Sieg Diesel',t)
        P[f,:n]=p[:n]; TE[f]=T; N[f]=n; RR[f]=r; AL[f]=alt; TA[f]=ta
    for s in range(1,23,2): g=s*60; print(s,N[g],N[g]-TE[g,:N[g]].sum(),TE[g,:N[g]].sum(),round(RR[g],1))
    np.savez_compressed('sim.npz',P=P,T=TE,N=N,R=RR,A=AL,TA=TA,EV=EV,sieg=sieg)
if __name__=='__main__': lauf()
