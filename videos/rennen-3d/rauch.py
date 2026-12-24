# Reifenrauch: viele weiche Rauschwolken an den 3D-Positionen aus rauch.json
import cv2, numpy as np, json, os
W,H=540,960; N=256
def fbm(rng,n=N):
    a=np.zeros((n,n),np.float32); w=1
    for k in(4,8,16,32,64): a+=w*cv2.resize(rng.random((k,k)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC); w*=.55
    a-=a.min(); return a/a.max()
y,x=np.mgrid[-1:1:N*1j,-1:1:N*1j].astype(np.float32); rad=np.sqrt(x*x+y*y); SP=[]
for k in range(10):
    n=fbm(np.random.default_rng(k)); m=fbm(np.random.default_rng(50+k)); f=np.clip(1-rad-(m-.5)*.55,0,1); f=f*f*(3-2*f)
    a=f*np.clip((n-.18)*1.7,0,1); a*=np.clip((1-rad)*4,0,1); SP.append((a,n))
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rauch.json')))
def rauch(im,fr):
    L=P.get(str(fr))
    if not L: return im
    C=np.zeros((H,W),np.float32); A=np.zeros((H,W),np.float32)
    for i,px,py,r,u,z in sorted(L,key=lambda q:-q[5]):
        R=r*34/36*H*1.5
        if R<2: continue
        cx,cy=px*W,py*H
        if cx+R<0 or cx-R>W or cy-R>H: continue
        a,n=SP[i%10]; M=cv2.getRotationMatrix2D((N/2,N/2),i*47+u*(25 if i%2 else -25),2*R/N); M[:,2]+=(cx-N/2,cy-N/2)
        op=.34*min(1,u/.10)*np.exp(-u*.75)*min(1,(z-.35)/.9)
        al=cv2.warpAffine(a,M,(W,H))*op; sh=.60+.26*cv2.warpAffine(n,M,(W,H))
        C=C*(1-al)+sh*al; A=A*(1-al)+al
    C,A=(cv2.resize(q,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)[...,None] for q in(C,A)); return np.clip(im*(1-A)+C*np.array([.99,.985,.97],np.float32)*255,0,255)
