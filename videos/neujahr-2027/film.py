# Schnitt: Aufhaenger (Hoehepunkt, dann Ruecklauf) + Hauptteil aus f/ + Titelbild. film.py cover | film.py probe | film.py
import sys, os, glob, shutil, wave
from kern import *
import sim, bild as b
I1,I2,CV=72,50,12; T1F=int(round(sim.T1*FPS)); C0=b.S[b.LZ,:2]; F=b.F
def lade(f): return cv2.imread(f'f/{f:05d}.jpg') if os.path.exists(f'f/{f:05d}.jpg') else np.clip(b.bild(f),0,255).astype(np.uint8)
def aufhaenger(g):
    if g<I1:
        f=T1F-(I1-14)+g; im=lade(f); s=g/I1; z=1.10+.55*s*s; M=np.float32([[z,0,C0[0]*(1-z)],[0,z,C0[1]*(1-z)]]); kopf=im[:425].astype(np.float32); im=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE).astype(np.float32); im[:425]=kopf; im[1440:]*=np.clip((1475-np.arange(1440,H))/35,0,1)[:,None,None]
        im+=200*math.exp(-g/3.5)
        if f<T1F: text(im,'CAN 1 BALL',150,(255,255,255),540,1490,1+.25*max(0,1-g/8)); text(im,'KILL 2026?',170,(255,205,60),540,1640,1+.25*max(0,1-g/8))
        else: text(im,'1 HIT LEFT…',150,(255,90,80),540,1530,1+.5*max(0,1-(f-T1F)/8)); im+=70*math.exp(-(f-T1F)/4)
        return im
    s=(g-I1+1)/I2; e=s*s*(3-2*s); f=int(round(T1F*(1-e))); im=lade(f).astype(np.float32); im[1420:]=0; k=int(22*(1-abs(2*s-1)))+3; r=np.random.default_rng(g)
    im[...,2]=np.roll(im[...,2],k,1); im[...,0]=np.roll(im[...,0],-k,1)
    for _ in range(9): y=int(r.integers(430,1390)); h=int(r.integers(8,60)); im[y:y+h]=np.roll(im[y:y+h],int(r.normal(0,60)*(1-s)),1)
    im[::4]*=.72; text(im,'REWIND',150,(255,255,255),620,1530,1,1 if g//5%2 else .55)
    for x in(170,235): cv2.fillConvexPoly(im,np.array([(x+50,1475),(x+50,1575),(x-10,1525)]),(255,255,255),cv2.LINE_AA)
    return im
def cover():
    """Titelbild: grosse goldene Kugel durchschlaegt 2026"""
    im,gl=leer((120,30,95)); r=np.random.default_rng(4); kx,ky=600.,965.; z=1.10
    for a in np.linspace(0,2*math.pi,28,endpoint=False): cv2.fillConvexPoly(im,np.array([(q8(kx),q8(ky)),(q8(kx+math.cos(a-.045)*1500),q8(ky+math.sin(a-.045)*1500)),(q8(kx+math.cos(a+.045)*1500),q8(ky+math.sin(a+.045)*1500))]),(92,26,74),cv2.LINE_AA,3)
    for k in range(b.M):
        x,y=(b.S[k,:2]-(540,905))*z+(540,930); d=math.hypot(x-kx,y-ky); c=b.ZF[int(b.S[k,2])]*1.0
        if d<250:
            u=np.array((x-kx,y-ky))/(d+1e-6); s=d+r.uniform(150,560); b.quad(im,kx+u[0]*s,ky+u[1]*s,r.uniform(9,17),r.uniform(0,6),c*.9+25)
        else:
            q=max(0,1-(d-250)/130); x+=(x-kx)/d*q*24; y+=(y-ky)/d*q*24; b.quad(im,x,y,B2:=11.3,r.normal(0,.5)*q,c*(1-q*.6)+255*q*.6); cv2.circle(gl,(q8(x/2),q8(y/2)),q8(6),tuple(c*.25),-1,cv2.LINE_AA,3)
    for j in range(26): s=j/26; cv2.circle(gl,(q8((kx+760*(1-s))/2),q8((ky-640*(1-s))/2)),q8(12+66*s),tuple(np.array((20,120+90*s,255))*(.15+.5*s)),-1,cv2.LINE_AA,3)
    glanz(im,gl); R=150
    for i in range(R,0,-2): s=1-i/R; cv2.circle(im,(q8(kx-s*46),q8(ky-s*52)),q8(i),(40+190*s**2.2,165+85*s**.8,255),-1,cv2.LINE_AA,3)
    text(im,'1 BALL',270,(255,205,60),540,300); text(im,'vs 2026',200,(255,255,255),540,535)
    b.herz(im,225,1555,6.2,(70,50,255)); text(im,'1 LEFT',190,(255,255,255),675,1560)
    return im
def ton():
    w=wave.open('ton.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; n1,n2=int(I1/FPS*SR),int(I2/FPS*SR); a0=int((T1F-(I1-14))/FPS*SR); a=x[a0:a0+n1].copy(); rng=np.random.default_rng(2); kn=knall(rng,.9); a[:len(kn)]+=kn[:len(a)]*.8
    s=(np.arange(n2)+1)/n2; e=s*s*(3-2*s); pos=(T1F/FPS*(1-e)*SR).astype(int); rw=np.interp(np.linspace(0,n2,n2),np.arange(n2),x[np.clip(pos,0,len(x)-1)])*.35; t=np.arange(n2)/SR; rw+=np.sin(2*np.pi*np.cumsum(700+1500*np.sin(np.pi*s))/SR)*.16*np.sin(np.pi*s)+tief(rng.normal(size=n2),3)*.10*np.sin(np.pi*s)
    y=np.concatenate([a,rw,x,np.zeros(int(CV/FPS*SR))]); y=np.clip(y,-1,1); o=wave.open('film.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y*32767).astype('<i2').tobytes())
sp=lambda p,im:cv2.imwrite(p,np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else ''
    if m=='cover': sp('../covers/neujahr-2027-vertikal.jpg',cover())
    elif m=='probe': sp('probe.jpg',np.hstack([cv2.resize(np.clip(x,0,255).astype(np.uint8),(540,960),interpolation=cv2.INTER_AREA) for x in[aufhaenger(g) for g in(2,25,50,63,80,100,119)]+[cover()]]))
    else:
        ton(); shutil.rmtree('g',ignore_errors=True); os.makedirs('g'); q=I1+I2
        for g in range(q): sp(f'g/{g:05d}.jpg',aufhaenger(g))
        for f in range(F): os.link(f'f/{f:05d}.jpg',f'g/{q+f:05d}.jpg')
        for k in range(CV): shutil.copy('../covers/neujahr-2027-vertikal.jpg',f'g/{q+F+k:05d}.jpg')
