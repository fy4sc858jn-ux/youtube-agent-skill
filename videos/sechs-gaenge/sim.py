# Sechs Ringe = sechs Gaenge. Jeder Treffer schwaecht den Ring; bricht er, wird jede Kugel zu drei. HP ergibt sich aus dem ersten Lauf.
import numpy as np
from kern import *
END=25.2; RG=[118,187,256,325,394,463]; ZEIT=[3.2,7.0,10.8,14.4,17.8,21.6]; NM=729
def lauf():
    F=int(END*FPS); saat(3); rng=np.random.default_rng(3); p=np.zeros((NM,2)); v=np.zeros((NM,2)); n=1; v[0]=(330,410); P=np.full((F,NM,2),np.nan,np.float32); N=np.zeros(F,int); RR=np.zeros(F); AL=np.zeros((F,NM),np.float32); alt=np.full(NM,9.); G=np.zeros(F,int); HI=np.zeros(F,int); TW=[]; BR=[]; HP=[]; g=0; h=0; r=30.; T=np.zeros(NM,np.int64); fl=T.copy()
    for f in range(F):
        t=f/FPS; alt+=1/FPS
        for k in range(SUB):
            wa=np.zeros(NM,np.int64); dt=1/FPS/SUB
            if g<6:
                schritt(p,v,n,r,float(RG[g]),0.,520+g*95+(t-(BR[-1] if BR else 0))*35,dt,T,-1.,fl,wa)
                for i in np.nonzero(wa[:n])[0]:
                    h+=1; TW.append((t,g,np.arctan2(p[i,1],p[i,0])))
                    if t>=ZEIT[g]:                     # dieser Treffer bricht den Ring
                        BR.append(t); HP.append(h); g+=1; h=0; alt[:n]=0
                        if True:
                            for j in range(n):
                                for q,b in((n+2*j,.7),(n+2*j+1,-.7)): c,s=np.cos(b),np.sin(b); vx,vy=v[j]; v[q]=(vx*c-vy*s,vx*s+vy*c); p[q]=p[j]+v[q]/np.hypot(vx,vy)*r*1.1; alt[q]=0
                            n*=3
                        if g==6: d=np.linalg.norm(p[:n],axis=1,keepdims=True); v[:n]=p[:n]/d*rng.uniform(150,1300,(n,1))+rng.normal(0,260,(n,2))
                        break
            else: u=t-BR[-1]; p[:n]+=v[:n]*dt*(1 if u<.05 else .15+.85*min(1,max(0,(u-.45)/.4)))
        r+=(min(30,[30,27,24,20,16,12.5,12.5][g])-r)*.12; P[f,:n]=p[:n]; N[f]=n; RR[f]=r; AL[f]=alt; G[f]=g; HI[f]=h
    print('Bruch',[round(b,2) for b in BR],'HP',HP,'n',N[::180]); np.savez_compressed('sim.npz',P=P,N=N,R=RR,A=AL,G=G,H=HI,TW=np.array(TW),BR=BR,HP=HP)
if __name__=='__main__': lauf()
