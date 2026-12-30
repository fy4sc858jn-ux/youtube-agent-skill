"""Karosserien als Distanzfeld: weiche Flaechen, echte Masse in Metern. Vorn=+x, links=+y, oben=+z."""
import numpy as np
from skimage.measure import marching_cubes
def kv(p):
    p=np.array(p,float);X,Y=p[:,0],p[:,1];d=np.diff(Y)/np.diff(X);m=np.zeros(len(X));m[0],m[-1]=d[0],d[-1]
    for i in range(1,len(X)-1): m[i]=0 if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i])
    def f(x):
        x=np.clip(x,X[0],X[-1]);i=np.clip(np.searchsorted(X,x)-1,0,len(X)-2);h=X[i+1]-X[i];t=(x-X[i])/h
        return (1+2*t)*(1-t)**2*Y[i]+t*(1-t)**2*h*m[i]+t*t*(3-2*t)*Y[i+1]+t*t*(t-1)*h*m[i+1]
    return f
def smax(a,b,r): h=np.maximum(r-np.abs(a-b),0)/r; return np.maximum(a,b)+h*h*r*.25
def smin(a,b,r): return -smax(-a,-b,r)
def sst(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def feld(P):
    c={k:kv(v) for k,v in P['kurven'].items()};xv,xh=P['achsen'];R=P['R']
    def f(x,y,z):
        ay=np.abs(y)
        # Unterwagen
        w=c['breite'](x)+c['flanke'](z)
        for xa,b in((xv,P['kot'][0]),(xh,P['kot'][1])):
            d=np.abs(x-xa);w=w+b*(1-sst(.36,.78,d))*sst(P['kante']+.05,P['kante']-.035,z)*sst(-.2,.45,z)
        w=w-P.get('tuer',.018)*np.exp(-((z-.50)/.13)**2)*np.exp(-((x-(xv+xh)/2)/.75)**4)
        t=c['haube'](x)-P.get('woelb',.045)*(ay/.9)**2.6+P.get('grat',.016)*np.exp(-((ay-c['gratq'](x))/.09)**2)*sst(xv-.35,xv+.1,x)
        xf=c['bug'](z)-P['bugrund']*(ay/.95)**P.get('bugexp',3.0);xr=c['heck'](z)+P['heckrund']*(ay/.95)**4
        u=smax(ay-w,z-t,P.get('schulterr',.09));u=smax(u,(x-xf)*.93,.13);u=smax(u,(xr-x)*.95,.13);u=smax(u,c['boden'](x)-z,.05)
        # Kabine
        g=(ay-(c['kabine'](x)-P['neig']*(z-1.0)-.10*np.maximum(z-1.0,0)**2))*.93
        dach=z-c['dach'](x)+P.get('dachw',.05)*(ay/.7)**2.4
        (x0,z0),(x1,z1)=P['scheibe'];n=np.array([z1-z0,x0-x1]);n=n/np.hypot(*n);ws=(x-x0)*n[0]+(z-z0)*n[1]+P.get('scheibr',.10)*(ay/.8)**2*n[0]
        (x0,z0),(x1,z1)=P['heckscheibe'];n=np.array([z1-z0,x0-x1]);n=n/np.hypot(*n);n=n if n[0]<0 else -n;hs=(x-x0)*n[0]+(z-z0)*n[1]+.06*(ay/.8)**2
        k=smax(g,dach,.085);k=smax(k,ws,.07);k=smax(k,hs,.06);k=smax(k,P.get('kabz',.965)-z,.02);u=smin(u,k,P.get('fuge',.035))
        for xa in(xv,xh):
            rad=np.hypot(x-xa,z-R)-(R+P.get('spalt',.045));u=smax(u,-smax(rad,.55-ay,.02),.012)
        return u
    return f
def netz(P):
    h=P.get('h',.0125);f=feld(P);x0,x1,B,H=P['box'];X=np.arange(x0,x1,h);Y=np.arange(-h*.5,B,h);Z=np.arange(.05,H,h)   # halbe Karosse, danach gespiegelt
    V=np.concatenate([f(*np.meshgrid(X[i:i+40],Y,Z,indexing='ij')).astype(np.float32) for i in range(0,len(X),40)])
    v,t,_,_=marching_cubes(V,0,spacing=(h,)*3);v=v+[x0,-h*.5,.05]
    def grad(p,e=2e-3): return np.stack([f(*(p+d).T)-f(*(p-d).T) for d in np.eye(3)*e],1)/(2*e)
    for _ in range(3): g=grad(v);d=f(*v.T);l=(g**2).sum(1)+1e-6;v=v-g*(np.clip(d/l,-h,h))[:,None]
    keep=(v[t][:,:,1]>1e-4).any(1);t=t[keep];v[:,1]=np.maximum(v[:,1],0)
    g=grad(v,3e-3);n=g/np.linalg.norm(g,axis=1,keepdims=True);n[v[:,1]<1e-5,1]=0
    fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    if (fn*n[t].mean(1)).sum()<0:t=t[:,::-1]
    m=np.array([1,-1,1]);N=len(v);return np.concatenate([v,v*m]),np.concatenate([t,t[:,::-1]+N]),np.concatenate([n,n*m])
RS6=dict(achsen=(1.50,-1.43),R=.368,box=(-2.62,2.56,1.04,1.56),kot=(.048,.056),kante=.80,neig=.47,bugrund=.34,heckrund=.17,
 scheibe=((1.30,.985),(.40,1.415)),heckscheibe=((-2.47,1.02),(-2.22,1.36)),
 kurven=dict(breite=[(-2.55,.90),(-1.4,.925),(0,.915),(1.5,.92),(2.5,.89)],flanke=[(.10,-.05),(.22,-.005),(.30,.0),(.45,-.012),(.62,.006),(.80,.004),(.86,-.014),(.95,-.045),(1.05,-.09)],
  haube=[(-2.6,1.0),(-1.5,1.005),(0,.985),(1.1,.985),(1.5,.955),(2.0,.885),(2.3,.815),(2.5,.76)],gratq=[(1,.66),(2.4,.52)],
  bug=[(.1,2.38),(.20,2.45),(.42,2.475),(.58,2.475),(.72,2.44),(.85,2.34),(1.0,2.1)],heck=[(.1,-2.36),(.25,-2.46),(.50,-2.535),(.70,-2.53),(.78,-2.50),(.95,-2.50),(1.05,-2.46),(1.2,-2.4)],
  boden=[(-2.6,.24),(-2.0,.16),(2.1,.15),(2.5,.17)],kabine=[(-2.5,.715),(-1.6,.80),(-.3,.835),(.6,.83),(1.4,.80)],
  dach=[(-2.6,1.325),(-2.3,1.375),(-1.5,1.435),(-.6,1.462),(0,1.455),(.5,1.42)]))
