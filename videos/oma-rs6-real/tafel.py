"""Bemalung einer Projektion: Farbe (RGBA) und Eigenschaften (R=Glas, G=Leuchten, B=Rauheit)."""
from PIL import Image,ImageDraw,ImageFont,ImageColor
import os
FONT='/usr/share/fonts/opentype/inter/Inter-Black.otf'
class Tafel:
    def __init__(s,u0,u1,v0,v1,ppm=520):
        s.r=(u0,u1,v0,v1);s.k=ppm*2;s.n=(int((u1-u0)*s.k),int((v1-v0)*s.k));s.F=Image.new('RGBA',s.n,(0,0,0,0));s.E=Image.new('RGB',s.n,(0,0,80));s.f=ImageDraw.Draw(s.F);s.e=ImageDraw.Draw(s.E)
    def p(s,q): return [((u-s.r[0])*s.k,(s.r[3]-v)*s.k) for u,v in q]
    def flaeche(s,q,c,glas=0,licht=0,rau=.3): s.f.polygon(s.p(q),fill=ImageColor.getrgb(c)+(255,));s.e.polygon(s.p(q),fill=(int(glas*255),int(licht*255),int(rau*255)))
    def linie(s,q,w,c='#050506',licht=0,rau=.7): 
        for d,f in((s.f,ImageColor.getrgb(c)+(255,)),(s.e,(0,int(licht*255),int(rau*255)))): 
            d.line(s.p(q),fill=f,width=max(1,int(w*s.k)),joint='curve')
            for x,y in s.p(q): r=w*s.k/2;d.ellipse((x-r,y-r,x+r,y+r),fill=f)
    def oval(s,u,v,a,b,c,licht=0,rau=.3,glas=0):
        x,y=s.p([(u,v)])[0];k=(x-a*s.k,y-b*s.k,x+a*s.k,y+b*s.k);s.f.ellipse(k,fill=ImageColor.getrgb(c)+(255,));s.e.ellipse(k,fill=(int(glas*255),int(licht*255),int(rau*255)))
    def text(s,t,u,v,h,c,rau=.4,spiegel=False,licht=0,font=FONT):
        f=ImageFont.truetype(font,int(h*s.k*1.37));b=f.getbbox(t);w,H=b[2]-b[0]+8,b[3]-b[1]+8;m=Image.new('L',(w,H),0);ImageDraw.Draw(m).text((4-b[0],4-b[1]),t,font=f,fill=255)
        if spiegel:m=m.transpose(Image.FLIP_LEFT_RIGHT)
        x,y=s.p([(u,v)])[0];o=(int(x-w/2),int(y-H/2));s.F.paste(ImageColor.getrgb(c)+(255,),o,m);s.E.paste((0,int(licht*255),int(rau*255)),o,m)
    def sichern(s,name):
        n=(s.n[0]//2,s.n[1]//2);s.F.resize(n,Image.LANCZOS).save(name+'_f.png');s.E.resize(n,Image.LANCZOS).save(name+'_e.png')
def spiegeln(q): return [(-a,b) for a,b in q]
