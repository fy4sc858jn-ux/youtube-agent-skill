# Fehlende Zwischenbilder per Bewegungsanalyse ergaenzen, Titel darueberlegen -> f/
import cv2, numpy as np, os, sys, math
FR=sys.argv[1]; CUT=[0,3.1,5.4,8.3,10.9,12.1,13.7,16.4,20]; st=[math.ceil(c*24-1e-6) for c in CUT]; os.makedirs('f',exist_ok=True)
from rauch import rauch
only=[int(x) for x in sys.argv[2:]]
rd=lambda i: cv2.imread(f'{FR}/{i:05d}.jpg')
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def warp(im,fl,k):
    h,w=fl.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); return cv2.remap(im,x+fl[...,0]*k,y+fl[...,1]*k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def mid(a,b):
    A,B=(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in(a,b)); f=dis.calc(A,B,None); r=dis.calc(B,A,None)
    return cv2.addWeighted(warp(a,f,-.5),.5,warp(b,r,-.5),.5,0)
Y,X=np.mgrid[-1:1:1920j,-1:1:1080j]; VIG=(1-.20*np.clip((X**2*.6+Y**2*.8),0,1.4)**1.5)[...,None].astype(np.float32)
def film(im,i):
    """Kameralook: Lichthof, Kontrast, warme Lichter, Randabfall, Filmkorn"""
    x=im.astype(np.float32)/255; h=np.clip(x-.78,0,1); sm=cv2.resize(h,(270,480),interpolation=cv2.INTER_AREA); gl=cv2.resize(cv2.GaussianBlur(sm,(0,0),7),(1080,1920)); x=x+gl*.55
    x=np.clip(x,0,1); x=x+(x*x*(3-2*x)-x)*.35; l=x.mean(2,keepdims=True); x=l+(x-l)*1.08; x*=1+(l-.45)*np.array([-.07,0,.06],np.float32); x*=VIG
    g=np.random.default_rng(i).normal(0,.016,(960,540,1)).astype(np.float32); g=cv2.resize(g,(1080,1920),interpolation=cv2.INTER_LINEAR)[...,None]; return np.clip(x+g*(1.1-l),0,1)*255
for s in range(8):
    for i in range(st[s],st[s+1]):
        if only and i not in only: continue
        im=rd(i)
        if im is None: im=mid(rd(i-1),rd(i+1))
        im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_LANCZOS4); im=np.clip(cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),1.6),-.35,0),0,255)
        im=rauch(im,i); im=film(im,i)
        o=cv2.imread(f'o/{i:05d}.png',cv2.IMREAD_UNCHANGED); a=o[...,3:]/255.; cv2.imwrite(f'f/{i:05d}.jpg',(im*(1-a)+o[...,:3]*a).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
