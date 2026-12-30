"""Drehplan und Fahrphysik (ohne Blender). Zeiten in Sekunden Film, y links positiv."""
import numpy as np
FPS=24;FAHRT=41.0;HALT=43.6;NULL_UHR=49.0;ENDE=60.0
EINST=[(0,'vorbei'),(3.2,'cockpit'),(8.6,'heck'),(11.0,'jagd'),(16.0,'rad'),(19.0,'drohne'),(23.5,'junge'),(27.5,'polizei'),(31.0,'front'),(35.5,'ausfahrt'),(FAHRT,'tanke'),(HALT,'zapf'),(ENDE,'ende')]
TEMPO=[(0,215),(8.6,205),(9.4,212),(16,258),(23.5,280),(31,298),(33,302),(36,306),(39.0,304),(41.4,235)]
SPUR=[(9.1,1.6,0.),(12.9,1.5,3.75),(19.1,1.5,0.),(21.9,1.4,3.75),(36.9,1.3,0.),(38.0,1.35,-3.75),(39.25,1.4,-7.6)]
# Modell, Zeitpunkt des Ueberholens, Spur, km/h, Farbe
VERKEHR=[('limo',.85,0.,140,'#20262e'),('lkw',2.1,-3.75,84,0),('kompakt',2.75,0.,150,'#8f1218'),('van',6.0,0.,130,'#d9dce0'),('van',12.0,3.75,165,0),('lkw',12.7,-3.75,84,0),('limo',14.9,0.,165,0),('kompakt',15.5,-3.75,130,'#1d4f91'),('lkw',17.55,0.,90,1),
 ('kompakt',20.6,-3.75,150,'#d9dce0'),('limo',21.2,3.75,172,'#20262e'),('van',23.1,0.,150,'#d9dce0'),('sport',25.7,0.,232,0),('polizei',29.05,0.,150,0),('lkw',30.5,-3.75,84,1),('van',33.4,0.,140,0),('lkw',37.15,-3.75,86,0),('lkw',40.35,-3.75,86,1)]
DT=1/480
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def ruck(x): x=np.clip(x,0,1);return x**3*(10-15*x+6*x*x)
def lin(p,t):
    t=np.asarray(t,float);r=np.full(t.shape,float(p[-1][1]))
    for (a,b),(c,d) in reversed(list(zip(p,p[1:]))): r=np.where(t<=c,b+(d-b)*ss(a,c,t),r)
    return r
def quer(t):
    y=np.full(np.shape(t),3.75)
    for a,d,z in SPUR:y=y+(z-y)*ruck((np.asarray(t)-a)/d)
    return y
kr=lambda s:.00062*np.sin(s/260)+.00042*np.sin(s/117+1)
_s=np.arange(0,5200.);_h=np.cumsum(kr(_s));_x=np.cumsum(np.cos(_h));_y=np.cumsum(np.sin(_h))
def weg(s,q=0.):
    h=np.interp(s,_s,_h);return np.interp(s,_s,_x)-np.sin(h)*q,np.interp(s,_s,_y)+np.cos(h)*q,h
_t=np.arange(0,FAHRT+1,DT);_v=lin(TEMPO,_t)/3.6;_S=400+np.cumsum(_v)*DT;_q=quer(_t);_vq=np.gradient(_q,DT);_aq=np.gradient(_vq,DT)+_v**2*kr(_S)*.3;_a=np.gradient(_v,DT)
_roll=np.zeros(len(_t));_nick=np.zeros(len(_t));r=rv=n=nv=0.
for i in range(len(_t)):
    rv+=((_aq[i]*.0052-r)*120-rv*14)*DT;r+=rv*DT;nv+=((np.clip(_a[i],-14,9)*-.0034-n)*95-nv*11)*DT;n+=nv*DT;_roll[i]=r;_nick[i]=n
_gier=np.arctan2(_vq,_v)*1.7;_dreh=np.cumsum(_v)*DT/.368
W={'s':_S,'v':_v,'q':_q,'roll':_roll,'nick':_nick,'gier':_gier,'lenk':_aq*.006,'dreh':_dreh}
def an(k,t): return float(np.interp(t,_t,W[k]))
def sv(i,t): m,tp,_,v,_c=VERKEHR[i];return an('s',tp)+v/3.6*(t-tp)
def welche(t): return [n for a,n in EINST if t>=a][-1]
def bereich(n): i=[b for _,b in EINST].index(n);return EINST[i][0],EINST[i+1][0]
if __name__=='__main__':
    T_=np.arange(0,FAHRT,.02)
    for i,(m,tp,q,v,c) in enumerate(VERKEHR):
        L=10.6 if m=='lkw' else 5.3;d=[abs(an('q',t)-q) for t in T_ if abs(sv(i,t)-an('s',t))<L];print(m,tp,'Abstand quer',round(min(d),2),end=' | ')
        for j in range(i):
            if VERKEHR[j][2]==q:
                for t in T_[(T_>min(tp,VERKEHR[j][1])-4)&(T_<max(tp,VERKEHR[j][1])+2)]:
                    if abs(sv(i,t)-sv(j,t))<9:print('STAU',j,round(t,1),end=' ');break
    print('\nmax quer',np.abs(np.gradient(_vq,DT)).max().round(1),'Weg',_S[-1].round(),'Bremse',_a.min().round(1))
