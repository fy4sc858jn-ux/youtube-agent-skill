# 1 Kugel gegen "2026": jeder Treffer kostet 1 von 10000 HP, bei jedem Schlag verdoppeln sich die Kugeln. Bei 1 HP bleibt die Zeit stehen, die goldene Kugel verfehlt den letzten Stein knapp und trifft dann. Aus den Kugeln wird "2027".
import numpy as np, numba as nb
from kern import *
X0,X1,Y0,Y1=50.,1030.,440.,1390.; B=21.; GX,GY=90.,695.; HPG=10000; NM=512; NACH=6.4; ZL=3.1
SCHLAG=[1.0,2.2,3.5,4.9,6.3,7.7,9.1,10.5,11.9]
def ziffer(z):
    a=np.zeros((20,10),bool); o,m,u=slice(0,3),slice(8,11),slice(17,20); l,r=slice(0,3),slice(7,10)
    if z!='7': a[u]=1
    a[o]=1
    if z in '26': a[m]=1
    if z=='2': a[:11,r]=1; a[8:,l]=1
    if z=='0': a[:,l]=1; a[:,r]=1
    if z=='6': a[:,l]=1; a[8:,r]=1
    if z=='7': a[:,r]=1
    return a
def steine(s):
    """Mittelpunkte und Ziffernindex aller Steine"""
    L=[(GX+k*230+(x+.5)*B,GY+(y+.5)*B,k) for k,z in enumerate(s) for y,x in np.argwhere(ziffer(z))]; return np.array(L,float)
@nb.njit(cache=True)
def schritt(p,v,n,r,speed,dt,sp,hp,treffer):
    """ein Teilschritt; treffer[b] zaehlt Treffer je Stein, Rueckgabe: Anzahl"""
    z=0; c=2*r+.5; A=int(980/c)+3; C=int(950/c)+3; head=-np.ones((A,C),nb.int64); nxt=-np.ones(n,nb.int64); m=len(sp)
    for i in range(n):
        p[i,0]+=v[i,0]*dt; p[i,1]+=v[i,1]*dt
        a=min(max(int((p[i,0]-X0)/c)+1,0),A-1); b=min(max(int((p[i,1]-Y0)/c)+1,0),C-1); nxt[i]=head[a,b]; head[a,b]=i
    for a in range(A):
        for b in range(C):
            i=head[a,b]
            while i>=0:
                for q in range(5):
                    e=a+(0,1,1,0,-1)[q]; f=b+(0,0,1,1,1)[q]
                    if e<0 or f<0 or e>=A or f>=C: continue
                    j=nxt[i] if q==0 else head[e,f]
                    while j>=0:
                        dx=p[j,0]-p[i,0]; dy=p[j,1]-p[i,1]; d2=dx*dx+dy*dy
                        if d2<4*r*r and d2>1e-9:
                            d=np.sqrt(d2); nx=dx/d; ny=dy/d; o=(2*r-d)*.5; p[i,0]-=nx*o; p[i,1]-=ny*o; p[j,0]+=nx*o; p[j,1]+=ny*o
                            vn=(v[j,0]-v[i,0])*nx+(v[j,1]-v[i,1])*ny
                            if vn<0: v[i,0]+=nx*vn; v[i,1]+=ny*vn; v[j,0]-=nx*vn; v[j,1]-=ny*vn
                        j=nxt[j]
                i=nxt[i]
    h=B/2
    for i in range(n):
        best=1e9; bk=-1; bx=0.; by=0.
        if p[i,1]>GY-r and p[i,1]<GY+20*B+r:
            for k in range(m):
                if hp[k]<=0: continue
                ax=p[i,0]-sp[k,0]; ay=p[i,1]-sp[k,1]
                if abs(ax)>h+r or abs(ay)>h+r: continue
                qx=min(max(ax,-h),h); qy=min(max(ay,-h),h); d=np.sqrt((ax-qx)**2+(ay-qy)**2)
                if d<r and d<best: best=d; bk=k; bx=ax-qx; by=ay-qy
        if bk>=0:
            if best<1e-6:                              # Mitte steckt im Stein: zurueck
                s=np.sqrt(v[i,0]**2+v[i,1]**2)+1e-9; nx=-v[i,0]/s; ny=-v[i,1]/s
            else: nx=bx/best; ny=by/best
            p[i,0]+=nx*(r-best+.05); p[i,1]+=ny*(r-best+.05); vn=v[i,0]*nx+v[i,1]*ny
            if vn<0:
                w=np.random.normal(0,.10); ca,sa=np.cos(w),np.sin(w); vx=v[i,0]-2*vn*nx; vy=v[i,1]-2*vn*ny; v[i,0]=vx*ca-vy*sa; v[i,1]=vx*sa+vy*ca; hp[bk]-=1; treffer[bk]+=1; z+=1
        if p[i,0]<X0+r: p[i,0]=X0+r; v[i,0]=abs(v[i,0])
        if p[i,0]>X1-r: p[i,0]=X1-r; v[i,0]=-abs(v[i,0])
        if p[i,1]<Y0+r: p[i,1]=Y0+r; v[i,1]=abs(v[i,1])
        if p[i,1]>Y1-r: p[i,1]=Y1-r; v[i,1]=-abs(v[i,1])
        if abs(v[i,1])<.12*speed: v[i,1]+=(.05*speed if v[i,1]>=0 else -.05*speed)       # nie nur waagerecht pendeln
        q=np.sqrt(v[i,0]**2+v[i,1]**2)+1e-9; k2=1+(speed/q-1)*.2; v[i,0]*=k2; v[i,1]*=k2
    return z
def lauf():
    saat(11); rng=np.random.default_rng(11); S=steine('2026'); sp=S[:,:2].copy(); m=len(S); hp=np.rint(HPG/m*1.12*rng.uniform(.75,1.25,m)).astype(np.int64); hp0=hp.copy()
    Z=steine('2027')[:,:2]; ziel=np.concatenate([Z,Z[rng.choice(len(Z),NM-len(Z),replace=len(Z)*2<NM)]]) if len(Z)<NM else Z[:NM]
    p=np.zeros((NM,2)); v=np.zeros((NM,2)); p[0]=(300,520); v[0]=(520,700); n=1; r=25.; alt=np.full(NM,9.); rest=HPG; K=0; TB=None; T1=None; f=0; P,A,N,RR,HP,RE,TR=[],[],[],[],[],[],[]
    while TB is None or f/FPS<TB+NACH:
        assert f<45*FPS,f"rest {rest}"; t=f/FPS; alt+=1/FPS; tr=np.zeros(m,np.int64)
        if T1 is not None and TB is None:              # Zeitlupe: nur die goldene Kugel fliegt
            u=(t-T1)/ZL; p[1:n]+=v[1:n]*(.03+.5*np.exp(-(t-T1)*9))/FPS; p[1:n]=np.clip(p[1:n],(X0+r,Y0+r),(X1-r,Y1-r)); L=np.linalg.norm(np.diff(weg,axis=0),axis=1); s=min(1,u)*L.sum(); p[0]=weg[0]+(weg[1]-weg[0])*s/L[0] if s<L[0] else weg[1]+(weg[2]-weg[1])*(s-L[0])/L[1]
            if u>=1:
                rest=0; TB=t; hp[:]=0; tr[letzter]=1; d=p[:n]-sp[letzter]; v[:n]=d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-6)*rng.uniform(250,1500,(n,1))+rng.normal(0,250,(n,2)); start=None
        elif TB is None:
            while K<len(SCHLAG) and t>=SCHLAG[K]:
                for i in range(n):
                    a=.6*(1 if i%2 else -1); c,s=np.cos(a),np.sin(a); x,y=v[i]; v[n+i]=(x*c-y*s,x*s+y*c); v[i]=(x*c+y*s,-x*s+y*c); p[n+i]=p[i]+rng.normal(0,1,2); alt[i]=alt[n+i]=0
                n*=2; K+=1
            for k in range(SUB):
                rest-=schritt(p,v,n,r,820+t*22,1/FPS/SUB,sp,hp,tr)
                if rest<=1:                            # genau 1 HP bleibt: ein Stein lebt, der Rest faellt
                    rest=1; T1=t; lebt=np.nonzero(hp>0)[0]; letzter=lebt[np.argmin(np.linalg.norm(sp[lebt]-(540,905),axis=1))]; hp[:]=0; hp[letzter]=1; c0=sp[letzter]; d=c0-p[0]; d/=np.linalg.norm(d); best=9
                    for q in(1,-1):
                        a=c0+np.array((-d[1],d[0]))*q*(B*.75+r+5); e=(a-p[0])/np.linalg.norm(a-p[0]); lim=[((X1-r if e[0]>0 else X0+r)-a[0])/e[0] if abs(e[0])>1e-6 else 1e9,((Y1-r if e[1]>0 else Y0+r)-a[1])/e[1] if abs(e[1])>1e-6 else 1e9]; w=a+e*min(lim); e2=e*np.where(np.array(lim)==min(lim),-1,1); zu=(c0-w)/np.linalg.norm(c0-w)
                        if -e2@zu<best: best=-e2@zu; weg=np.array([p[0],w,c0-zu*(B/2+r)])
                    break
            r+=(max(8.6,25*n**-.19)-r)*.12
        else:
            u=t-TB; zl=1. if u<.05 else .2+.8*min(1,max(0,(u-.35)/.4))
            if u<1.25: p[:n]+=v[:n]*zl/FPS; v[:n,1]+=500*zl/FPS; v[:n]*=.985
            else:
                if start is None:                      # Kugeln nach x sortiert den Zielpunkten zuordnen
                    start=p[:n].copy(); o=np.argsort(start[:,0]); zz=np.zeros((n,2)); zz[o]=ziel[np.argsort(ziel[:,0]+.01*ziel[:,1])][:n]; vz=rng.uniform(0,.35,n)
                w=np.clip((u-1.25-vz)/.75,0,1)[:,None]; w=1-(1-w)**3; p[:n]=start+(zz-start)*w
        P.append(np.where(np.arange(NM)[:,None]<n,p,np.nan).astype(np.float32)); A.append(alt.copy()); N.append(n); RR.append(r); HP.append(np.maximum(hp,0)); RE.append(rest); TR.append(tr); f+=1
    print('Steine',m,'Stopp',round(T1,2),'Mitternacht',round(TB,2),'Bilder',f,'Kugeln',n,'Steine uebrig',int((hp>0).sum())); print('HP je Sekunde',RE[::60])
    np.savez_compressed('sim.npz',P=P,A=np.array(A,np.float32),N=N,R=RR,HP=np.array(HP,np.int16),RE=RE,TR=np.array(TR,np.uint8),TB=TB,T1=T1,LETZT=letzter,S=S,HP0=hp0)
if __name__=='__main__': lauf()
else:
    try: _z=np.load('sim.npz'); TB=float(_z['TB']); T1=float(_z['T1']); END=len(_z['N'])/FPS
    except FileNotFoundError: pass
