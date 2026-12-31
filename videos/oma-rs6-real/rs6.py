import math,karosse as K
from auto import *
def fenster(P,x0,x1,u0,u1,oben=.075,schraeg=.0,rand=.012,n=40):
    d=K.kv(P['kurven']['dach']);u=[];o=[]
    for i in range(n+1):
        x=x0+(x1-x0)*i/n;lo=u0+(u1-u0)*i/n;hi=float(d(x))-oben;(sx,sz),(tx,tz)=P['scheibe'];hi=min(hi,sz+(x-sx)*(tz-sz)/(tx-sx)-.055)
        if schraeg:hi=min(hi,lo+(x-x0)*schraeg)
        if hi>lo+.004:u.append((x,lo));o.append((x,hi))
    return u+o[::-1]
def aussen(q,w): # Rahmen als Linie rundum
    return q+[q[0]]
def seite(t,sp,P):
    g='#0b0d10';F=fenster(P,-2.13,1.03,1.012,.985,.085,1.25);t.linie(aussen(F,0),.030,'#060607',rau=.15);t.flaeche(F,g,glas=1,rau=.02)
    d=K.kv(P['kurven']['dach'])
    for x,w in((-.16,.075),(-1.13,.07)):t.flaeche([(x-w/2-.02,.98),(x+w/2-.02,.98),(x+w/2-.075,float(d(x))-.07),(x-w/2-.075,float(d(x))-.07)],'#060607',rau=.12)
    t.linie([(1.02,.975),(-2.14,1.002)],.012,'#0a0a0b',rau=.2)
    f=.0045 # Tuerfugen
    t.linie([(.94,.97),(.99,.80),(.985,.42),(.93,.27)],f);t.linie([(-.16,.98),(-.165,.60),(-.14,.27)],f);t.linie([(.93,.27),(-.90,.27)],f);t.linie([(-1.14,1.0),(-1.10,.90),(-.99,.76),(-.92,.58),(-.90,.27)],f);t.linie([(1.05,.95),(1.6,.93),(2.05,.85)],f);t.linie([(-2.02,1.0),(-2.06,.80),(-1.86,.72)],f);t.linie([(2.02,.60),(1.93,.55)],f)
    t.flaeche([(-1.0,.10),(1.05,.10),(1.06,.215),(-1.0,.215)],'#070708',rau=.2)
    t.flaeche([(1.98,.30),(2.02,.44),(2.06,.44),(2.05,.28)],'#060607',rau=.2)
def tuergriffe(k,P,orte,z,mat):
    f=K.feld(P)
    for x in orte:
        import numpy as np
        y=1.05
        while float(f(np.array([x]),np.array([y]),np.array([z]))[0])>0:y-=.002
        for s in(1,-1):quader('griff',(x,s*(y+.012),z),(.205,.022,.030),mat,k,.010)
def vorn(t):
    sw='#050506'
    t.flaeche([(-1,.05),(1,.05),(1,.205),(-1,.205)],sw,rau=.25)
    G=[(-.50,.715),(.50,.715),(.625,.565),(.535,.275),(-.535,.275),(-.625,.565)];t.flaeche(G,sw,rau=.08)
    I=[(-.485,.70),(.485,.70),(.605,.562),(.52,.29),(-.52,.29),(-.605,.562)];t.flaeche(I,'#020203',rau=.5)
    # Wabengitter
    from PIL import Image,ImageDraw
    m=Image.new('L',t.n,0);ImageDraw.Draw(m).polygon(t.p(I),fill=255);w=Image.new('L',t.n,0);dw=ImageDraw.Draw(w);a=.030
    for j in range(30):
        for i in range(-30,31):
            u=i*a*1.5;v=.27+j*a*.866+(i%2)*a*.433;dw.line(t.p([(u+a*.5*math.cos(k*math.pi/3),v+a*.5*math.sin(k*math.pi/3)) for k in range(7)]),fill=255,width=int(.0055*t.k))
    from PIL import ImageChops
    m=ImageChops.multiply(m,w);t.F.paste((46,47,52,255),(0,0),m);t.E.paste((0,0,46),(0,0),m)
    t.flaeche([(-.42,.742),(.42,.742),(.40,.728),(-.40,.728)],'#020202',rau=.6)
    for s in(1,-1):
        z=lambda q:[(s*a,b) for a,b in q]
        t.flaeche(z([(.655,.50),(.90,.53),(.93,.30),(.72,.225),(.62,.235)]),sw,rau=.15);t.flaeche(z([(.70,.46),(.86,.485),(.885,.32),(.73,.26),(.675,.27)]),'#010101',rau=.7)
        for i in range(4):t.linie(z([(.695-.004*i,.44-.045*i),(.875,.462-.042*i)]),.006,'#1b1c20',rau=.3)
        t.flaeche(z([(.60,.655),(.985,.80),(.985,.70),(.93,.665),(.80,.625),(.655,.575)]),'#030304',rau=.04)    # Scheinwerfer
        t.linie(z([(.625,.650),(.80,.712),(.975,.775)]),.011,'#eef5ff',licht=.62)
        for i in range(9):u=.665+i*.034;t.linie(z([(u,.600+i*.0085),(u+.010,.628+i*.0095)]),.0075,'#eef5ff',licht=.55)
        for u,v in((.735,.662),(.815,.690),(.885,.714)):t.flaeche(z([(u-.026,v-.022),(u+.026,v-.012),(u+.028,v+.012),(u-.024,v+.004)]),'#f4f8ff',licht=1)
def hinten(t):
    sw='#050506';t.flaeche([(-1,.05),(1,.05),(.96,.40),(.70,.44),(-.70,.44),(-.96,.40)],sw,rau=.3);t.flaeche([(-.42,.10),(.42,.10),(.40,.34),(-.40,.34)],'#020203',rau=.6)
    for i in range(-3,4):t.linie([(i*.11,.12),(i*.105,.33)],.010,'#17181b',rau=.3)
    t.linie([(-.97,.60),(.97,.60)],.0045)
    G=[(-.60,1.075),(.60,1.075),(.53,1.315),(-.53,1.315)];t.linie(G+[G[0]],.05,'#060607',rau=.12);t.flaeche(G,'#08090b',glas=1,rau=.02)
    t.linie([(-.02,1.09),(.38,1.105)],.012,'#0a0a0a',rau=.7)
    t.flaeche([(-.36,.625),(.36,.625),(.33,.775),(-.33,.775)],'#0a0a0b',rau=.5)
    t.flaeche([(-.99,.815),(.99,.815),(.99,.93),(.40,.905),(-.40,.905),(-.99,.93)],'#16040a',rau=.05)
    t.linie([(-.97,.905),(-.42,.887),(.42,.887),(.97,.905)],.011,'#ff1410',licht=.62)
    for s in(1,-1):
        for i in range(8):u=.47+i*.062;t.linie([(s*u,.835),(s*(u+.018),.875+i*.0015)],.013,'#ff1410',licht=.66)
    t.text('RS6',.60,.775,.040,'#d9dce2',rau=.15);t.linie([(-.98,.79),(-.40,.79),(-.36,.61),(.36,.61),(.40,.79),(.98,.79)],.0045)
def oben(t):
    for s in(1,-1):t.linie([(1.10,s*.70),(1.6,s*.62),(2.10,s*.545),(2.36,s*.50)],.0045);t.linie([(.30,s*.60),(-2.2,s*.565)],.008,'#070708')
    t.linie([(2.38,-.50),(2.38,.50)],.0045);t.flaeche([(.12,-.50),(.12,.50),(-.62,.49),(-.62,-.49)],'#050506',rau=.04);t.flaeche([(-.70,-.49),(-.70,.49),(-1.55,.48),(-1.55,-.48)],'#050506',rau=.04)
    t.flaeche([(1.36,-.72),(1.36,.72),(1.12,.76),(1.12,-.76)],'#060607',rau=.6)
def scheibe(t):
    G=[(-.83,.90),(.83,.90),(.585,1.40),(-.585,1.40)];t.flaeche([(-1,.8),(1,.8),(1,1.0),(.86,1.0),(-.86,1.0)],'#070708',rau=.5);t.flaeche([(-.80,1.005),(.80,1.005),(.605,1.395),(-.605,1.395)],'#050506',rau=.06);t.flaeche([(-.765,1.03),(.765,1.03),(.58,1.372),(-.58,1.372)],'#0a0c0f',glas=1,rau=.02)
    for a,b in((.70,.10),(.05,-.55)):t.linie([(a,1.012),(b,1.05)],.012,'#060606',rau=.7)
def baue_rs6(name='rs6',figuren=True,lack='#8d949d',schild='OMA 300'):
    P=K.RS6;w=leer(name);k=leer(name+'_k',w)
    S=dict(netz='rs6',form=P,lack=lack,mal=dict(s=lambda t:seite(t,0,P),t=lambda t:seite(t,1,P),v=vorn,h=hinten,o=oben,w=scheibe),stark=38,spur=.835,reifen=.285,felge='#5d6066',speichen=5,bremse='#c2121c',paar=(-1,1))
    karosserie(name,S,k);R=P['R'];raeder=[rad(S,w,x,s,R)+(x>0,) for x in P['achsen'] for s in(1,-1)]
    schw=stoff('schwarzglanz','#060607',.18,0,1);chrom=stoff('chrom','#c9ccd2',.12,1);al=stoff('alu','#8b8f96',.3,.9)
    spiegel(S,k,.80,1.03,1.045,schw);lk=stoff('lackteil'+lack,lack,.3,.55,1);tuergriffe(k,P,(.02,-.97),.905,lk)
    for i in range(4):ring('ringv',.062,.0085,chrom,k,(2.482,-.144+i*.096,.595),(0,math.radians(-3),0));ring('ringh',.047,.0065,chrom,k,(-2.515,-.108+i*.072,.955),(0,0,0))
    for s in(1,-1):
        r=ring('auspuff',.082,.013,schw,k,(-2.475,s*.66,.285),(0,0,0),(3,1,.66));ring('auspuff2',.075,.004,chrom,k,(-2.512,s*.66,.285),(0,0,0),(1,1,.62));v,f=dreh([(0,0),(.075,0)],32);o=objekt('loch',v,f,stoff('loch','#010101',1),k);o.rotation_euler=(0,0,math.pi/2);o.location=(-2.47,s*.66,.285);o.scale=(1,1,.62)
        quader('reling',(-.95,s*.585,1.418),(2.0,.030,.026),schw,k,.010)
    quader('lippe',(2.40,0,.155),(.16,1.10,.018),schw,k,.007);quader('spoiler',(-2.30,0,1.345),(.26,1.06,.030),lk,k,.011);quader('brems3',(-2.432,0,1.342),(.008,.40,.012),stoff('rot3','#ff1410',.3,0,0,9),k,.002)
    kennz(name+'kv',schild,k,(2.500,0,.385),(0,math.radians(-2),0));kennz(name+'kh',schild,k,(-2.548,0,.700),(0,0,math.pi))
    innen(k,[(.28,.38),(.28,-.38),(-.62,.38),(-.62,-.38)])
    if figuren:karte('oma',TEX+'oma.png',(.42,.37,1.185),.43,k,0,.22);karte('gurke',TEX+'gurke.png',(.42,-.37,1.15),.42,k,0,.22)
    scheinwerfer(k,2.52,.70,.66,900);return dict(w=w,k=k,raeder=raeder,S=S)
