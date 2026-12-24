from kern import *
from sim import END,TURBO,NMAX
Z=np.load('sim.npz'); EV,N,T,SG=Z['EV'],Z['N'],Z['T'],float(Z['sieg']); L=int(END*SR); o=np.zeros(L); rng=np.random.default_rng(1); F=len(N)
for f in range(F):
    t=f/FPS
    if t>SG: break
    d,b,ed,eb=EV[f]
    if ed or eb: add(o,zupf(int(4+np.log(N[f])*1.5)+int(rng.integers(0,3))),t,.36 if N[f]<60 else .22)
    if f%4==0:
        q=EV[f:f+4].sum(0)
        if q[0]: add(o,zupf(int(rng.integers(0,5))),t,.10+.05*min(q[0],3))
        if q[1]: add(o,zupf(10+int(rng.integers(0,5))),t+.03,.08+.04*min(q[1],3))
s=np.array([T[f,:N[f]].mean() for f in range(F)]); tt0=np.arange(L)/SR; di=tief(np.interp(tt0,np.arange(F)/FPS,1-s),6001); la=np.interp(tt0,[0,.4,SG,SG+1.2,END],[0,1,1,.3,.0])
rd=850+1500*np.clip(tt0/TURBO,0,1)+np.interp(tt0,[TURBO,SG],[0,2600]); rb=1100+4200*np.clip(tt0/TURBO,0,1)
o+=motor(rd,(.05+.22*di)*la,rng,1.2)+motor(rb,(.02+.15*(1-di))*la*(tt0<SG),rng)
x=tt(1.2); add(o,tief(rng.normal(size=len(x)),5)*np.sin(np.pi*x/1.2)**2*.6+np.sin(2*np.pi*np.cumsum(600+3000*(x/1.2)**2)/SR)*.09*np.sin(np.pi*x/1.2),TURBO-.7)
add(o,knall(rng,1.5),TURBO,.45); add(o,knall(rng),SG,.8)
for i,k in enumerate((5,7,8,10,13,15)): add(o,zupf(k),SG+.25+i*.11,.4)
schreibe(o)
