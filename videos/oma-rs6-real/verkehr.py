"""Uebriger Verkehr: Kompaktwagen, Limousine, Polizei, Transporter, Sattelzug, Sportwagen (Ferrari-Modell, CC BY)."""
import math,numpy as np,karosse as K
from auto import *
from rs6 import fenster
flanke=[(.10,-.05),(.22,-.005),(.45,-.010),(.62,.004),(.82,.002),(.88,-.014),(.97,-.045),(1.1,-.10)]
KOMPAKT=dict(achsen=(1.31,-1.32),R=.325,box=(-2.25,2.18,.97,1.56),kot=(.025,.028),kante=.78,neig=.40,bugrund=.32,heckrund=.15,scheibe=((1.12,.985),(.32,1.41)),heckscheibe=((-2.10,1.02),(-1.86,1.40)),
 kurven=dict(breite=[(-2.2,.85),(0,.882),(2.2,.85)],flanke=flanke,haube=[(-2.3,1.0),(0,.985),(.95,.985),(1.4,.945),(1.8,.87),(2.12,.77)],gratq=[(1,.6),(2.1,.5)],bug=[(.1,2.0),(.25,2.08),(.5,2.11),(.68,2.08),(.82,1.96),(1,1.7)],heck=[(.1,-2.04),(.3,-2.13),(.55,-2.16),(.8,-2.13),(1.0,-2.08),(1.2,-2.0)],boden=[(-2.2,.24),(-1.7,.18),(1.8,.17),(2.1,.2)],kabine=[(-2.2,.70),(-1,.79),(.5,.80),(1.2,.76)],dach=[(-2.2,1.39),(-1.6,1.45),(-.5,1.475),(.4,1.44)]))
LIMO=dict(achsen=(1.46,-1.45),R=.345,box=(-2.56,2.52,1.0,1.52),kot=(.028,.032),kante=.80,neig=.46,bugrund=.33,heckrund=.18,scheibe=((1.20,.985),(.28,1.40)),heckscheibe=((-1.98,1.02),(-1.12,1.375)),
 kurven=dict(breite=[(-2.5,.88),(0,.91),(2.5,.88)],flanke=flanke,haube=[(-2.5,1.015),(-1.9,1.03),(0,.985),(1.0,.985),(1.5,.945),(2.1,.865),(2.45,.775)],gratq=[(1,.62),(2.4,.5)],bug=[(.1,2.32),(.25,2.41),(.5,2.44),(.68,2.42),(.82,2.30),(1,2.0)],heck=[(.1,-2.34),(.3,-2.46),(.6,-2.49),(.85,-2.47),(1.0,-2.42),(1.2,-2.3)],boden=[(-2.5,.24),(-2,.17),(2.1,.16),(2.4,.19)],kabine=[(-2.1,.70),(-1,.79),(.5,.81),(1.3,.78)],dach=[(-2.0,1.30),(-1.2,1.40),(-.4,1.44),(.35,1.41)]))
VAN=dict(achsen=(1.75,-1.70),R=.345,box=(-2.86,2.82,1.06,2.52),h=.017,kot=(.012,.012),kante=.80,neig=.10,bugrund=.30,heckrund=.03,bugexp=3.4,scheibe=((2.02,1.24),(1.18,2.18)),heckscheibe=((-2.76,1.0),(-2.73,2.3)),kabz=1.02,fuge=.05,dachw=.06,
 kurven=dict(breite=[(-2.8,.965),(1.6,.965),(2.7,.90)],flanke=[(.1,-.04),(.25,0),(.75,0),(.8,-.008),(1.1,-.02),(1.4,-.05)],haube=[(-2.9,1.25),(1.7,1.25),(2.1,1.18),(2.4,1.06),(2.7,.90)],gratq=[(1,.6),(2.6,.5)],bug=[(.1,2.62),(.3,2.70),(.6,2.71),(.85,2.65),(1.0,2.5),(1.3,2.2)],heck=[(.1,-2.72),(.3,-2.78),(1.3,-2.77)],boden=[(-2.8,.30),(2.7,.24)],kabine=[(-2.8,.945),(1.2,.94),(2.1,.86)],dach=[(-2.8,2.36),(-2.4,2.43),(.6,2.43),(1.3,2.33)]))
SW='#050506'
def lampen(t,q,rot,seg):
    for s in(1,-1):
        z=lambda p:[(s*a,b) for a,b in p];t.flaeche(z(q),'#1a0306' if rot else '#040405',rau=.05);seg(t,z)
def lin(z,q,w,c,l): return lambda t:t.linie(z(q),w,c,licht=l)
def seite_std(P,F,tueren,saeulen,extra=None):
    def f(t,sp):
        w=fenster(P,*F);t.linie(w+[w[0]],.028,'#070708',rau=.18);t.flaeche(w,'#0b0d10',glas=1,rau=.02);d=K.kv(P['kurven']['dach'])
        for x,b in saeulen:t.flaeche([(x-b/2-.02,F[2]-.02),(x+b/2-.02,F[2]-.02),(x+b/2-.07,float(d(x))-.07),(x-b/2-.07,float(d(x))-.07)],'#070708',rau=.15)
        for q in tueren:t.linie(q,.0055)
        xa,xb=P['achsen'];t.flaeche([(xb+.42,.1),(xa-.42,.1),(xa-.42,.225),(xb+.42,.225)],'#070708',rau=.35)
        if extra:extra(t,sp)
    return dict(s=lambda t:f(t,0),t=lambda t:f(t,1))
def glas_v(a,b,z0,z1):
    def f(t):t.flaeche([(-a-.06,z0-.14),(a+.06,z0-.14),(a+.05,z0),(-a-.05,z0)],'#070708',rau=.5);t.flaeche([(-a,z0),(a,z0),(b,z1),(-b,z1)],SW,rau=.06);t.flaeche([(-a+.035,z0+.025),(a-.035,z0+.025),(b-.025,z1-.025),(-b+.025,z1-.025)],'#0a0c0f',glas=1,rau=.02)
    return f
def dreier(P):
    return [[(.86,.97),(.92,.75),(.90,.40),(.84,.27)],[(-.14,.98),(-.14,.27)],[(.84,.27),(P['achsen'][1]+.52,.27)],[(P['achsen'][1]+.33,1.0),(P['achsen'][1]+.42,.76),(P['achsen'][1]+.52,.27)]]
def fertig(name,S,xs,lack,schild,plv,plh,fig,spg=(.80,.95,1.04),sw=None,sitz=None,glanz=True,kraft=420):
    w=leer(name);k=leer(name+'_k',w);P=S['form'];S['lack']=lack;P.setdefault('h',.020);S.setdefault('ppm',330);S['ppmv']=520;karosserie(name,S,k);R=P['R'];r=[rad(S,w,x,s,R)+(x>0,) for x in P['achsen'] for s in(1,-1)]
    if spg:spiegel(S,k,*spg,stoff('lackteil'+lack,lack,.3,S.get('metall',.4),1) if glanz else stoff('schwarzglanz','#060607',.18,0,1))
    kennz(name+'kv',schild,k,plv,(0,0,0));kennz(name+'kh',schild,k,plh,(0,0,math.pi))
    sitz=sitz or [(.22,.36),(.22,-.36),(-.65,.36),(-.65,-.36)];innen(k,sitz,S.get('sitztief',0))
    if fig:karte('fahrer',TEX+fig+'.png',(sitz[0][0]+.12,sitz[0][1],1.17+S.get('sitztief',0)),.38,k,0,.2)
    if sw:scheinwerfer(k,*sw,kraft)
    return dict(w=w,k=k,raeder=r,S=S)
def kompakt(name='kompakt',lack='#1d4f91',schild='B OM 24',fig='mann'):
    P=KOMPAKT
    def v(t):
        t.flaeche([(-1,.05),(1,.05),(.95,.30),(.80,.36),(-.80,.36),(-.95,.30)],SW,rau=.45);t.flaeche([(-.50,.60),(.50,.60),(.52,.665),(-.52,.665)],SW,rau=.15);t.linie([(-.52,.632),(.52,.632)],.006,'#c9ccd2',rau=.2)
        lampen(t,[(.50,.585),(.90,.62),(.92,.76),(.70,.735),(.52,.68)],0,lambda t,z:(t.linie(z([(.53,.605),(.72,.62),(.89,.65)]),.012,'#f3f7ff',licht=.6),t.oval(z([(.66,.675)])[0][0],.675,.036,.036,'#ffffff',licht=1),t.oval(z([(.79,.695)])[0][0],.695,.033,.033,'#ffffff',licht=.95)))
        t.oval(0,.632,.055,.055,'#c9ccd2',rau=.2);t.oval(0,.632,.045,.045,'#0a0a0c')
    def h(t):
        t.flaeche([(-1,.05),(1,.05),(.95,.36),(-.95,.36)],SW,rau=.5);G=[(-.60,1.07),(.60,1.07),(.53,1.36),(-.53,1.36)];t.linie(G+[G[0]],.04,'#070708',rau=.2);t.flaeche(G,'#08090b',glas=1,rau=.02)
        lampen(t,[(.46,.80),(.95,.80),(.95,.955),(.50,.935)],1,lambda t,z:(t.linie(z([(.50,.825),(.90,.825),(.90,.92)]),.016,'#ff1410',licht=.6),t.linie(z([(.56,.88),(.82,.885)]),.02,'#ff1410',licht=.45)));t.linie([(-.93,.56),(.93,.56)],.005);t.oval(0,.90,.05,.05,'#c9ccd2',rau=.2);t.oval(0,.90,.04,.04,'#0a0a0c')
    S=dict(netz='kompakt',form=P,spur=.765,reifen=.225,felge='#b9bcc2',paar=(0,),dick=.045,speichen=5,metall=.45,grenz=(1.62,-1.72),mal=dict(**seite_std(P,(-1.80,.88,1.015,.985,.09,1.6),dreier(P),[(-.14,.075),(-1.08,.16)]),v=v,h=h,w=glas_v(.72,.56,1.01,1.385)))
    return fertig(name,S,0,lack,schild,(2.13,0,.45),(-2.17,0,.66),fig,(.70,.93,1.04),(2.16,.70,.67))
def limo(name='limo',lack='#c9ccd0',schild='M TB 500',fig='mann',pol=False):
    P=LIMO
    def v(t):
        t.flaeche([(-1,.05),(1,.05),(.95,.22),(-.95,.22)],SW,rau=.4);t.flaeche([(-.62,.26),(.62,.26),(.56,.40),(-.56,.40)],SW,rau=.5)
        for s in(1,-1):
            z=lambda q:[(s*a,b) for a,b in q];t.flaeche(z([(.02,.50),(.27,.48),(.33,.58),(.31,.72),(.05,.735),(.015,.66)]),'#b9bcc2',rau=.15);t.flaeche(z([(.035,.515),(.26,.497),(.312,.58),(.293,.705),(.06,.718),(.032,.655)]),'#020203',rau=.5)
            for i in range(7):t.linie(z([(.062+i*.034,.52),(.066+i*.034,.70)]),.006,'#2c2d31',rau=.3)
            t.flaeche(z([(.68,.26),(.92,.30),(.93,.44),(.74,.40)]),SW,rau=.4)
        lampen(t,[(.40,.60),(.95,.66),(.96,.775),(.66,.755),(.40,.70)],0,lambda t,z:[(t.linie(z([(u-.05,.725+.02*i),(u-.055,.655+.02*i),(u+.045,.655+.022*i),(u+.055,.72+.02*i)]),.010,'#f3f7ff',licht=.62),t.oval(z([(u,0)])[0][0],.69+.02*i,.024,.024,'#fff',licht=1)) for i,u in enumerate((.52,.70))])
    def h(t):
        t.flaeche([(-1,.05),(1,.05),(.95,.36),(-.95,.36)],SW,rau=.4)
        lampen(t,[(.38,.80),(.97,.80),(.97,.94),(.40,.91)],1,lambda t,z:(t.linie(z([(.42,.89),(.66,.90),(.66,.83),(.94,.83)]),.016,'#ff1410',licht=.62),t.linie(z([(.72,.885),(.92,.89)]),.014,'#ff1410',licht=.5)));t.linie([(-.36,1.0),(-.37,.62),(.37,.62),(.36,1.0)],.005);t.linie([(-.95,.58),(.95,.58)],.005)
        if pol:t.text('POLIZEI',0,.955,.085,'#0b3f9e')
        for s in(1,-1):t.oval(s*.62,.24,.075,.045,'#b9bcc2',rau=.2);t.oval(s*.62,.24,.062,.034,'#010101',rau=.9)
    def o(t):
        G=[(-1.88,-.66),(-1.88,.66),(-1.20,.53),(-1.20,-.53)];t.linie(G+[G[0]],.05,'#070708',rau=.2);t.flaeche(G,'#08090b',glas=1,rau=.02)
        if pol:t.flaeche([(1.15,-.9),(1.15,.9),(2.5,.9),(2.5,-.9)],'#0b3f9e',rau=.3)
    def ex(t,sp):
        if pol:
            t.flaeche([(-2.4,.50),(2.3,.50),(2.3,.74),(-2.4,.74)],'#0b3f9e',rau=.3);t.linie([(-2.4,.485),(2.3,.485)],.025,'#d8f000',rau=.4);t.text('POLIZEI',-.05,.62,.17,'#f4f4f0',spiegel=not sp)
    S=dict(netz='limo',form=P,spur=.79,reifen=.245,felge='#9da1a8',paar=(-1,1),speichen=5,metall=.05 if pol else .55,toen=dict(s=.3,t=.3,o=.25,w=.8,v=.5,h=.3),mal=dict(**seite_std(P,(-1.52,.96,1.012,.985,.085,.62),dreier(P),[(-.14,.075),(-1.08,.055)],ex),v=v,h=h,o=o,w=glas_v(.76,.57,1.01,1.375)))
    A=fertig(name,S,0,lack,schild,(2.46,0,.44),(-2.50,0,.72),fig,(.78,.96,1.04),(2.50,.72,.69))
    if pol:
        k=A['k'];quader('balken',(-.02,0,1.475),(.24,1.16,.035),stoff('schwarzglanz','#060607',.18,0,1),k,.01);A['blau']=[]
        for s in(1,-1):
            m=stoff('blau%+d'%s,'#0a3cff',.2,0,0,14);quader('blaulicht',(-.02,s*.40,1.535),(.22,.34,.095),m,k,.035);l=bpy.data.lights.new('bl','POINT');l.color=(.05,.2,1);l.energy=600;l.shadow_soft_size=.15;x=bpy.data.objects.new('bl',l);bpy.context.scene.collection.objects.link(x);x.parent=k;x.location=(-.02,s*.45,1.75);A['blau'].append((m,l))
    return A
def van(name='van',lack='#e9a21b',schild='BUMM 31',text='BÖLLER-EXPRESS',fig='mann'):
    P=VAN
    def f(t,sp):
        q=[(.78,1.28),(1.98,1.26),(1.60,1.74),(1.30,2.06),(.78,2.08)];t.linie(q+[q[0]],.04,'#070708',rau=.2);t.flaeche(q,'#0b0d10',glas=1,rau=.02)
        for l in([(1.88,1.2),(1.95,.85),(1.36,.72),(1.30,.34)],[(.66,2.15),(.66,.34)],[(-.66,2.15),(-.66,.34)],[(1.30,.34),(-.66,.34)],[(-2.62,1.32),(-.7,1.32)]):t.linie(l,.007)
        t.flaeche([(-1.25,.1),(1.32,.1),(1.32,.30),(-1.25,.30)],'#0a0a0b',rau=.6);t.linie([(-2.70,.62),(-2.08,.62)],.07,'#0a0a0b',rau=.6);t.linie([(-1.30,.62),(1.30,.62)],.07,'#0a0a0b',rau=.6)
        if text:t.text(text,-1.02,1.72,.235,'#c4141c',spiegel=not sp);t.text('Feuerwerk · Böller · Raketen',-1.02,1.47,.095,'#1a1a1c',spiegel=not sp)
    def v(t):
        t.flaeche([(-1,.05),(1,.05),(1,.50),(.55,.56),(-.55,.56),(-1,.50)],'#0a0a0b',rau=.6);t.flaeche([(-.46,.62),(.46,.62),(.50,.90),(-.50,.90)],SW,rau=.4)
        for i in range(4):t.linie([(-.45,.66+i*.065),(.45,.66+i*.065)],.012,'#8b8f96',rau=.3)
        lampen(t,[(.54,.66),(.90,.68),(.92,.98),(.72,.96),(.56,.80)],0,lambda t,z:(t.oval(z([(.70,0)])[0][0],.80,.055,.055,'#fff',licht=1),t.linie(z([(.60,.70),(.86,.72),(.88,.92)]),.014,'#f3f7ff',licht=.55)))
    def h(t):
        t.flaeche([(-1,.05),(1,.05),(1,.50),(-1,.50)],'#0a0a0b',rau=.6);t.linie([(0,.5),(0,2.4)],.008)
        for s in(1,-1):q=[(s*.08,1.38),(s*.76,1.38),(s*.72,2.05),(s*.08,2.05)];t.linie(q+[q[0]],.03,'#070708',rau=.2);t.flaeche(q,'#050607',rau=.04)
        lampen(t,[(.80,.80),(.95,.80),(.95,1.30),(.80,1.30)],1,lambda t,z:(t.linie(z([(.875,.86),(.875,1.04)]),.07,'#ff1410',licht=.52),t.linie(z([(.875,1.14),(.875,1.24)]),.06,'#ff7a10',licht=.2)))
        if text:t.text('ACHTUNG: LAUT!',0,1.18,.10,'#c4141c')
    S=dict(netz='van',form=P,spur=.82,reifen=.235,felge='#8e9197',paar=(0,),dick=.05,speichen=6,metall=.0,sitztief=.52,scheibrand=.03,grenz=(2.2,-2.6),ppm=380,mal=dict(s=lambda t:f(t,0),t=lambda t:f(t,1),v=v,h=h,w=glas_v(.80,.74,1.30,2.12)))
    return fertig(name,S,0,lack,schild,(2.72,0,.50),(-2.79,0,.70),fig,(1.62,1.08,1.42),(2.76,.71,.80),[(1.0,.42),(1.0,-.42)],False)
def lkw(name='lkw',kab='#0f5c3a',text='KARTOFFELSALAT',schild='LKW 80'):
    """Sattelzug: Zugmaschine vorn, Auflieger hinten"""
    w=leer(name);k=leer(name+'_k',w);lk=stoff('lackteil'+kab,kab,.3,.1,1);schw=stoff('kunst','#0b0b0c',.5);gl=stoff('scheibe_lkw','#07090c',.03,0,1);al=stoff('alu','#8b8f96',.3,.9);S=dict(spur=1.08,reifen=.32,felge='#8b8f96',paar=(0,),dick=.03,speichen=10,felgeR=.31)
    quader('kabine',(6.55,0,2.35),(2.15,2.46,2.55),lk,k,.16,6);quader('wind',(6.35,0,3.72),(1.7,2.3,.35),lk,k,.15,5);quader('front',(7.60,0,.72),(.34,2.46,.66),lk,k,.09,4);quader('unter',(7.72,0,.40),(.14,2.3,.16),schw,k,.03)
    quader('scheibe',(7.612,0,2.72),(.03,2.12,.92),gl,k,.012);quader('grill',(7.625,0,1.62),(.03,1.7,.86),schw,k,.012)
    for i in range(5):quader('lam',(7.648,0,1.30+i*.16),(.02,1.6,.035),al,k,.005)
    for s in(1,-1):
        quader('fenst',(6.95,s*1.222,2.68),(.95,.03,.78),gl,k,.012);quader('lampe',(7.775,s*.92,.80),(.02,.46,.22),schw,k,.008);quader('licht',(7.79,s*.92,.80),(.012,.20,.13),stoff('weisslicht','#fff6e6',.3,0,0,45),k,.004);quader('spg',(7.45,s*1.42,2.55),(.12,.22,.62),schw,k,.04);quader('spg2',(7.45,s*1.42,2.0),(.12,.22,.28),schw,k,.04);quader('stufe',(6.55,s*1.12,.62),(1.0,.22,.36),schw,k,.03);quader('tank',(5.0,s*1.02,.66),(1.1,.42,.52),al,k,.10)
        for i in range(12):quader('seitenlicht',(4.6-i*.98,s*1.285,1.12),(.05,.012,.035),stoff('orange','#ff8a1a',.3,0,0,14),k,.003,1)
    quader('rahmen',(1.0,0,.92),(12,.9,.22),schw,k,.02);k2=leer('auflieger',w)
    t=Tafel(-6.8,6.8,0,2.9,ppm=150);t.flaeche([(-9,-9),(9,-9),(9,9),(-9,9)],'#d9d6cc',rau=.55);t.flaeche([(-9,-1),(9,-1),(9,.36),(-9,.36)],'#a3121a',rau=.5);t.text(text,-1.35,1.50,.80,'#a3121a');t.text('Omas Rezept – seit 1949',-.9,.72,.30,'#26262a')
    for i in range(14):t.linie([(-6.8+i*.98,0),(-6.8+i*.98,2.9)],.012,'#b9b6ac',rau=.6)
    from PIL import Image
    g=Image.open(TEX+'gurke.png').convert('RGBA');g=g.resize((int(g.width*t.k*2.3/g.height),int(t.k*2.3)));x,y=t.p([(4.45,2.65)])[0];t.F.paste(g,(int(x),int(y)),g);t.sichern(TEX+name+'_plane')
    h=Tafel(-1.3,1.3,0,2.9,ppm=300);h.flaeche([(-9,-9),(9,-9),(9,9),(-9,9)],'#cfccc2',rau=.45);h.linie([(0,0),(0,2.9)],.02,'#232326')
    for u in(-.8,-.35,.35,.8):h.linie([(u,.05),(u,2.85)],.028,'#8b8f96',rau=.3);h.linie([(u-.12,.5),(u+.12,.5)],.03,'#6d7076',rau=.3)
    h.text('BIN LANGSAM',0,1.75,.23,'#a3121a');h.text('Kartoffelsalat an Bord',0,1.38,.115,'#26262a')
    for s in(1,-1):h.linie([(s*1.25,.03),(s*1.25,2.87)],.045,'#c41616',rau=.5)
    h.sichern(TEX+name+'_tuer')
    quader('koffer',(-1.0,0,2.55),(13.4,2.52,2.86),stoff('koffer','#cfccc2',.5),k2,.02)
    def pl(n,q,tex):
        o=objekt(n,q,[(0,1,2,3)],None,k2);o.data.materials.clear();m=bpy.data.materials.new(n);m.use_nodes=True;x=m.node_tree.nodes.new('ShaderNodeTexImage');x.image=bild(TEX+tex+'_f.png');b=m.node_tree.nodes['Principled BSDF'].inputs;m.node_tree.links.new(x.outputs[0],b['Base Color']);b['Roughness'].default_value=.42;o.data.materials.append(m);u=o.data.uv_layers.new(name='u')
        for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))):u.data[i].uv=c
    pl('pr',[(-7.68,-1.265,1.13),(5.68,-1.265,1.13),(5.68,-1.265,3.97),(-7.68,-1.265,3.97)],name+'_plane');pl('pl',[(5.68,1.265,1.13),(-7.68,1.265,1.13),(-7.68,1.265,3.97),(5.68,1.265,3.97)],name+'_plane');pl('ph',[(-7.706,1.25,1.13),(-7.706,-1.25,1.13),(-7.706,-1.25,3.97),(-7.706,1.25,3.97)],name+'_tuer')
    quader('stoss',(-7.6,0,.72),(.16,2.4,.20),schw,k2,.03);kennz(name+'kh',schild,k2,(-7.70,0,.72),(0,0,math.pi))
    for s in(1,-1):quader('rl',(-7.70,s*.92,.98),(.05,.50,.15),stoff('rotlkw','#ff1a10',.3,0,0,7),k2,.01);quader('ro',(-7.70,s*1.2,3.93),(.04,.08,.05),stoff('rotlkw','#ff1a10',.3),k2,.006);quader('schutz',(1.4,s*1.2,.72),(5.4,.05,.42),schw,k2,.015)
    r=[rad(S,w,x,s,.50)+(x>6,) for x in(6.75,3.3,-3.4,-4.72,-6.04) for s in(1,-1)];scheinwerfer(k,7.85,.92,.82,420);karte('fahrer',TEX+'mann.png',(7.0,.62,2.66),.55,k,0,.2);return dict(w=w,k=k,raeder=r,S=S)
def glasstoff():
    m=bpy.data.materials.new('glas');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;t=N.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.75,.78,.8,1);g=N.new('ShaderNodeBsdfAnisotropic');g.inputs['Roughness'].default_value=.01;f=N.new('ShaderNodeFresnel');f.inputs[0].default_value=1.45;x=N.new('ShaderNodeMixShader');L.new(f.outputs[0],x.inputs[0]);L.new(t.outputs[0],x.inputs[1]);L.new(g.outputs[0],x.inputs[2]);L.new(x.outputs[0],N['Material Output'].inputs[0]);return m
def ferrari(name='sport',pfad=None):
    """Ferrari 458 von vicent091036 (Sketchfab, CC BY), aus den three.js-Beispielen. Wird beim Bauen geladen."""
    alt=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=pfad or HIER+'/modelle/ferrari.glb');n=[o for o in bpy.data.objects if o not in alt];w=leer(name);k=leer(name+'_k',w);h=leer('dreh',k);h.rotation_euler=(0,0,-math.pi/2)
    for o in n:
        if o.parent is None:o.parent=h
        if o.type!='MESH':continue
        for m in o.data.materials:
            b=m.node_tree.nodes['Principled BSDF'].inputs if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes else None
            if not b:continue
            if m.name.startswith('Body_Color'):b['Base Color'].default_value=(.42,.005,.006,1);b['Metallic'].default_value=.35;b['Roughness'].default_value=.32;b['Coat Weight'].default_value=1;b['Coat Roughness'].default_value=.03
            if m.name.startswith('Glass_Gray'):o.data.materials[0]=glasstoff()
            if m.name.startswith('Interior_light') or m.name.startswith('Leather'):b['Base Color'].default_value=(.02,.02,.022,1)
            if m.name.startswith('Turn_Signal'):b['Emission Color'].default_value=(.9,.95,1,1);b['Emission Strength'].default_value=25
            if m.name.startswith('Taillight'):b['Emission Color'].default_value=(1,.02,.01,1);b['Emission Strength'].default_value=5
    for s in(1,-1):quader('auge',(1.93,s*.70,.66),(.10,.07,.05),stoff('fernlicht','#ffffff',.2,0,0,60),k,.02)
    karte('junge',TEX+'junge.png',(.05,.36,1.02),.44,k,0,.25);kennz('sportkv','JUNGE 1',k,(2.28,0,.36),(0,0,0));scheinwerfer(k,2.3,.70,.62,420)
    return dict(w=w,k=k,raeder=[],S={},teile=n)
