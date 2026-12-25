# Filmlook, Zaehler, Schrift -> f/ ; fertig.py k n  |  fertig.py probe 1 2 3   (Bilder aus $EN/ft)
import sys; sys.path.insert(0,'../physik-kern')
from kern import *; import daten as D
FR=os.environ['EN']+'/ft'; GELB=(255,206,84); WEISS=(255,255,255)
Yv,Xv=np.mgrid[-1:1:1920j,-1:1:1080j]; VIG=(1-.26*np.clip(Xv**2*.4+Yv**2*.8,0,1.3)**1.4)[...,None].astype(np.float32)
def film(im,i):
    x=im/255; h=np.clip(x-.80,0,1); x=x+cv2.resize(cv2.GaussianBlur(cv2.resize(h,(270,480),interpolation=cv2.INTER_AREA),(0,0),7),(1080,1920))*.5; x=np.clip(x,0,1); x=x+(x*x*(3-2*x)-x)*.40; x*=VIG
    g=cv2.resize(np.random.default_rng(i).normal(0,.010,(960,540)).astype(np.float32),(1080,1920))[...,None]; return np.clip(x+g,0,1)*255
def zeile(im,s,z,col,y,sc=1,al=1):
    if al<=0: return
    a=schrift(s,z,col); sc*=min(1,1000/(a.shape[1]*sc)); m=np.pad(a[...,3],24); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9),np.uint8)),(0,0),6); k=np.dstack([np.full(m.shape,8.,np.float32)]*3+[np.clip(m,0,255)]); lege(im,k,540,y+5,sc,al*.8); lege(im,a,540,y,sc,al)
def fenster(t,a,b): return 0 if not a<=t<b else min(1,(b-t)/.18,(t-a)/.08+.3)
pop=lambda u,k:1+k*max(0,1-u/.18)
def bild(i):
    t=i/D.FPS; im=cv2.imread(f'{FR}/{i:05d}.jpg'); im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); im=np.clip(im*1.3-cv2.GaussianBlur(im,(0,0),1.5)*.3,0,255); im=film(im,i)
    k=max(j for j in range(D.K+1) if D.TK[j]<=t+1e-9); aus=max(0,1-max(0,t-D.ZUSAMMEN)/.3)
    if t>=D.ZUSAMMEN+.6: k=0; aus=1
    s=f'{2**k:,}'.replace(',','.'); u=t-D.TK[k] if k else 9; w=D.weich(min(1,max(0,(t-D.WELLE-D.WDAUER)/.35))) if t<D.ZUSAMMEN+.6 else 0; zeile(im,s,230,GELB if k==D.K else WEISS,300-125*w,pop(u,.28)*(1-.38*w),aus)
    zeile(im,'WARTE BIS 16.384 ...',84,GELB,480,1,1 if t<2.3 else fenster(t,0,2.5)); zeile(im,'WARTE BIS 16.384 ...',84,GELB,480,1,min(1,max(0,t-D.ZUSAMMEN-.6)/.1))
    a=D.TK[8]; zeile(im,'SIEHST DU ES SCHON?',84,WEISS,480,pop(t-a,.2),fenster(t,a,a+2.2)); a=D.TK[12]; zeile(im,'JETZT VIELLEICHT?',84,WEISS,480,pop(t-a,.2),fenster(t,a,D.TK[14]))
    a=D.WELLE+D.WDAUER+.30; q=fenster(t,a,D.ZUSAMMEN); zeile(im,'SCHICK DAS DEM FREUND,',80,WEISS,318,pop(t-a,.2),q); a+=.35; zeile(im,'DER ALLES SELBST REPARIERT!',88,GELB,425,pop(t-a,.25),fenster(t,a,D.ZUSAMMEN))
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':
    os.makedirs('f',exist_ok=True)
    if sys.argv[1]=='probe': cv2.imwrite('probe.jpg',np.hstack([cv2.resize(bild(int(a)),(540,960),interpolation=cv2.INTER_AREA) for a in sys.argv[2:]]))
    else:
        for i in range(int(sys.argv[1]),D.ENDE,int(sys.argv[2])): cv2.imwrite(f'f/{i:05d}.jpg',bild(i),[cv2.IMWRITE_JPEG_QUALITY,95])
