"""Rendert eine Einstellung mit Cycles: python szene.py <name> <ausgabeordner> [k n] [t=1.2,2.4] [spp=16] [b=720]"""
import sys,os,math,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np,fahrt as F,rs6,verkehr as V
from mathutils import Vector
from auto import *
sin,cos,pi=math.sin,math.cos,math.pi
def Z(i,k=0): v=sin(i*12.9898+k*78.233+1.7)*43758.5453;return v-math.floor(v)
C=lambda:bpy.context.scene.collection.objects
def licht(art,ort,watt,farbe,gr=(1,.3),rot=(0,0,0),eltern=None):
    l=bpy.data.lights.new('l',art);l.energy=watt;l.color=farbe
    if art=='AREA':l.shape='RECTANGLE';l.size,l.size_y=gr
    else:l.shadow_soft_size=gr[0]
    o=bpy.data.objects.new('l',l);C().link(o);o.location=ort;o.rotation_euler=rot;o.parent=eltern;return o
def himmel():
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links;b=N['Background'];tc=N.new('ShaderNodeTexCoord');se=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],se.inputs[0]);r=N.new('ShaderNodeValToRGB');L.new(se.outputs[2],r.inputs[0]);e=r.color_ramp.elements
    e[0].position=0;e[0].color=(.050,.032,.048,1);e[1].position=1;e[1].color=(.0022,.0035,.013,1)
    for p,c in((.045,(.040,.027,.058,1)),(.14,(.014,.014,.044,1)),(.38,(.0045,.0065,.024,1))):x=e.new(p);x.color=c
    n=N.new('ShaderNodeTexVoronoi');n.inputs['Scale'].default_value=95;L.new(tc.outputs['Generated'],n.inputs['Vector']);k=N.new('ShaderNodeMapRange');L.new(n.outputs['Distance'],k.inputs[0]);k.inputs[1].default_value=.0;k.inputs[2].default_value=.045;k.inputs[3].default_value=.8;k.inputs[4].default_value=0
    g=N.new('ShaderNodeMix');g.data_type='RGBA';g.blend_type='ADD';g.inputs[0].default_value=1;L.new(r.outputs[0],g.inputs[6]);m=N.new('ShaderNodeMath');m.operation='MULTIPLY';L.new(k.outputs[0],m.inputs[0]);h=N.new('ShaderNodeMath');h.operation='GREATER_THAN';L.new(se.outputs[2],h.inputs[0]);h.inputs[1].default_value=.06;L.new(h.outputs[0],m.inputs[1]);cb=N.new('ShaderNodeCombineColor');[L.new(m.outputs[0],cb.inputs[i]) for i in range(3)];L.new(cb.outputs[0],g.inputs[7]);L.new(g.outputs[2],b.inputs[0]);b.inputs[1].default_value=1.0
def bodenstoff(name,nass=.0,farbe=(.55,.55,.60),skala=.22):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'].inputs;uv=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(skala,)*3;L.new(uv.outputs['UV'],mp.inputs[0])
    def t(n,c):x=N.new('ShaderNodeTexImage');x.image=bild(HIER+'/modelle/asphalt_'+n+'.jpg',c);L.new(mp.outputs[0],x.inputs[0]);return x
    a=t('diff',True);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(a.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*farbe,1);L.new(mx.outputs[2],b['Base Color'])
    n=N.new('ShaderNodeNormalMap');n.inputs[0].default_value=.55;L.new(t('nor_gl',False).outputs[0],n.inputs[1]);L.new(n.outputs[0],b['Normal'])
    ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=.16;ns.inputs['Detail'].default_value=3;L.new(uv.outputs['UV'],ns.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(ns.outputs[0],r.inputs[0]);r.inputs[1].default_value=.38;r.inputs[2].default_value=.62;r.inputs[3].default_value=.20 if nass else .5;r.inputs[4].default_value=.44 if nass else .7;L.new(r.outputs[0],b['Roughness']);return m
def band(name,s0,s1,prof,mat,ds=4.,uvq=None):
    """Streifen entlang der Bahn: prof=[(quer,hoehe)]"""
    s=np.arange(s0,s1,ds);v=[];uv=[];l=0;m=len(prof)
    for a in s:
        l=0
        for j,(q,h) in enumerate(prof):
            if j:l+=math.hypot(q-prof[j-1][0],h-prof[j-1][1])
            x,y,_=F.weg(a,q);v.append((x,y,h));uv.append((a,l+prof[0][0]))
    f=[(i*m+j+1,i*m+j,(i+1)*m+j,(i+1)*m+j+1) for i in range(len(s)-1) for j in range(m-1)];o=objekt(name,v,f,mat);u=o.data.uv_layers.new(name='u');u.data.foreach_set('uv',np.array([uv[l.vertex_index] for l in o.data.loops],np.float32).ravel());return o
def striche(name,lst,mat,h=.012):
    v=[];f=[]
    for s0,s1,q,b in lst:
        n=max(1,int((s1-s0)/6))
        for i in range(n):
            a,c=s0+(s1-s0)*i/n,s0+(s1-s0)*(i+1)/n;k=len(v)
            for s,d in((a,-b/2),(a,b/2),(c,b/2),(c,-b/2)):x,y,_=F.weg(s,q+d);v.append((x,y,h))
            f.append((k+1,k,k+3,k+2))
    return objekt(name,v,f,mat,glatt=False)
def kopie(me,ort,rot,sk=1): o=bpy.data.objects.new('i',me);C().link(o);o.location=ort;o.rotation_euler=(0,0,rot);o.scale=(sk,)*3 if not isinstance(sk,tuple) else sk;return o
def tannen():
    r=[];g=stoff('nadel','#0d1a13',.8);st=stoff('stamm','#1a1310',.9);sn=stoff('schnee','#8f9bb0',.8)
    for k in range(3):
        R=np.random.default_rng(k);v=[];f=[];mi=[];H=7.5
        for i in range(1500):
            z=.7+(H-.7)*R.random()**1.25;rm=(H-z)*.30+.10;a=R.random()*2*pi;l=rm*(.75+.4*R.random());b=.10+.16*R.random()*rm;d=-.28*l;c,s=cos(a),sin(a);q=len(v)
            v+=[(c*.05,s*.05,z),(c*l*.6-s*b,s*l*.6+c*b,z+d*.45),(c*l,s*l,z+d),(c*l*.6+s*b,s*l*.6-c*b,z+d*.45)];f.append((q,q+1,q+2,q+3));mi.append(1 if R.random()<.13 else 0)
        q=len(v);v+=[(.1,0,0),(-.05,.09,0),(-.05,-.09,0),(0,0,H)];f+=[(q,q+1,q+3),(q+1,q+2,q+3),(q+2,q,q+3)];mi+=[2]*3
        me=bpy.data.meshes.new('tanne');me.from_pydata(v,[],f);[me.materials.append(m) for m in(g,sn,st)];me.polygons.foreach_set('material_index',mi);r.append(me)
    return r
def tafelbild(name,zeilen,b,h,farbe='#0b4ea2'):
    t=Tafel(0,b,0,h,ppm=130);t.flaeche([(-1,-1),(b+1,-1),(b+1,h+1),(-1,h+1)],'#f2f2ee');e=.05;t.flaeche([(e,e),(b-e,e),(b-e,h-e),(e,h-e)],farbe)
    for s,u,v,g in zeilen:t.text(s,u,v,g,'#f4f4f0',font='/usr/share/fonts/opentype/inter/Inter-Bold.otf')
    t.sichern(TEX+name)
def bildplatte(name,tex,ecken,leucht=0,rau=.5,alpha=False):
    o=objekt(name,ecken,[(0,1,2,3)],None,glatt=False);o.data.materials.clear();m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;x=N.new('ShaderNodeTexImage');x.image=bild(TEX+tex+'_f.png');b=N['Principled BSDF'].inputs;L.new(x.outputs[0],b['Base Color']);L.new(x.outputs[0],b['Emission Color']);b['Emission Strength'].default_value=leucht;b['Roughness'].default_value=rau
    if alpha:L.new(x.outputs[1],b['Alpha'])
    o.data.materials.append(m);u=o.data.uv_layers.new(name='u')
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))):u.data[i].uv=c
    return o
def schilder(s0,s1):
    """Blaue Autobahnschilder rechts"""
    tafelbild('sch1',[('Tankstelle',2.7,2.35,.62),('5 km',2.7,1.05,.85)],5.4,3.3);tafelbild('sch2',[('Mega-Sprit',2.7,2.35,.62),('1000 m',2.7,1.05,.85)],5.4,3.3);tafelbild('sch3',[('AUSFAHRT',2.9,2.55,.66),('Tankstelle',2.9,1.35,.60),('→',5.0,.55,.7)],5.8,3.5,'#0b4ea2');stahl=stoff('zinkstahl','#7d828a',.45,.8)
    for i,(s,q,b,h,tx) in enumerate(((F.an('s',11.6)+90,-14.2,5.4,3.3,'sch1'),(F.an('s',27.5)+100,-14.2,5.4,3.3,'sch2'),(F.an('s',36.6)+70,-14.6,5.8,3.5,'sch3'),(F.an('s',39.7)+75,-15.6,5.8,3.5,'sch3'))):
        if not s0<s<s1:continue
        x,y,a=F.weg(s,q);e=leer('sch');e.location=(x,y,0);e.rotation_euler=(0,0,a);p=bildplatte('sch',tx,[(0,b/2,2.6),(0,-b/2,2.6),(0,-b/2,2.6+h),(0,b/2,2.6+h)],.55);p.parent=e
        for z in(-b*.3,b*.3):quader('mast',(.12,z,(2.6+h)/2),(.14,.14,2.6+h),stahl,e,.01)
def autobahn(s0,s1,ausfahrt=None):
    band('strasse',s0,s1,[(-9.6,0),(0,0),(5.9+1.4,0)],bodenstoff('asphalt',1));band('gegen',s0,s1,[(10.6,0),(24,0)],bodenstoff('asphalt2',1,(.5,.5,.55)))
    w=stoff('markierung','#d9d9d2',.45,0,.3);d=[(s0,s1,5.62,.30)]+([(s0,s1,-5.62,.30)] if not ausfahrt else [(s0,ausfahrt,-5.62,.30)]);a=math.ceil(s0/18)*18
    while a<s1-6:
        d+=[(a,a+6,q,.15) for q in(-1.875,1.875,14.5,18.2)]
        if ausfahrt and a>ausfahrt:d.append((a,a+3,-5.62,.30))
        a+=18
    if ausfahrt:d.append((ausfahrt,s1,-9.35,.30));band('zufahrt',s0,s1,[(-13.5,-.01),(-9.5,-.01)],bpy.data.materials['asphalt'])
    d+=[(s0,s1,10.95,.25),(s0,s1,22.2,.25)];striche('linien',d,w)
    # Boeschung mit Schneeresten
    m=bpy.data.materials.new('wiese');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'].inputs;u=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.45;n.inputs['Detail'].default_value=8;L.new(u.outputs['UV'],n.inputs['Vector']);r=N.new('ShaderNodeValToRGB');L.new(n.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.50;e[0].color=(.013,.020,.012,1);e[1].position=.60;e[1].color=(.34,.38,.46,1);L.new(r.outputs[0],b['Base Color']);b['Roughness'].default_value=.9
    ra=-13.5 if ausfahrt else -9.6;band('w1',s0,s1,[(-160,14),(-60,4),(-24,.9),(ra-.6,-.12),(ra,-.02)],m,8);band('w2',s0,s1,[(7.3,-.02),(8.9,-.10),(10.6,-.02)],m,8);band('w3',s0,s1,[(24,-.02),(26,.1),(50,2.5),(170,16)],m,8)
    # Leitplanken: Profil B mit Pfosten
    zn=stoff('zink','#9a9fa6',.32,.9);pr=[(0,.44),(.055,.47),(.055,.53),(.0,.57),(.0,.61),(.055,.65),(.055,.71),(0,.74)]
    for q,v in((7.75,-1),(10.15,1),(ra-.55,1),(24.6,-1)):band('planke',s0,s1,[(q+v*a,h) for a,h in pr],zn,4)
    pf=quader('pfosten',(0,0,-50),(.10,.06,.78),zn,None,0);st=quader('leitpfosten',(0,0,-50),(.05,.12,1.02),stoff('weissplastik','#d8d8d4',.6),None,.015);rf=quader('reflektor',(0,0,-50),(.06,.05,.17),stoff('reflektor','#fff0cc',.2,0,0,5),None,.004);a=math.ceil(s0/4)*4
    while a<s1:
        for q in(7.85,10.05,ra-.68):x,y,h=F.weg(a,q);kopie(pf.data,(x,y,.38),h)
        if a%48==0:
            for q in(ra-1.0,25.2):x,y,h=F.weg(a,q);kopie(st.data,(x,y,.5),h);kopie(rf.data,(x-.0,y,.82),h)
        a+=4
    T_=tannen();a=math.floor(s0/7)
    for i in range(a,int(s1/7)):
        for sd,(q0,br,hh) in enumerate(((-21,-42,.6),(30,45,.8))):
            for j in range(3):
                r=Z(i,sd*7+j);q=q0+(br*r**1.4);x,y,h=F.weg(i*7+Z(i,sd+j*3+9)*7,q);z=np.interp(q,[-160,-60,-24,-14,24,26,50,170],[14,4,.9,-.1,0,.1,2.5,16]);kopie(T_[int(Z(i,j+40)*3)%3],(x,y,z-.1),Z(i,j+3)*6.3,.75+.75*Z(i,j+5))
    # Peitschenmasten im Mittelstreifen
    al=stoff('mast','#5e636b',.4,.8);lm=stoff('lampe','#ffd9a0',.3,0,0,55);a=math.ceil(s0/48)*48;ma=quader('mast0',(0,0,-60),(.14,.14,10),al,None,.03);ar=quader('arm0',(0,0,-60),(.08,6.4,.08),al,None,.02);le=quader('leuchte0',(0,0,-60),(.34,.95,.10),lm,None,.03)
    while a<s1:
        x,y,h=F.weg(a,8.95);kopie(ma.data,(x,y,5),h);kopie(ar.data,(x,y,10),h)
        for q in(-3.0,3.0):X,Y,_=F.weg(a,8.95+q);kopie(le.data,(X,Y,9.93),h);licht('AREA',(X,Y,9.86),950,(1,.72,.42),(.3,.9),(0 if q>0 else 0,0,h))
        a+=48
    schilder(s0,s1)
    # Lichter ferner Doerfer
    li=stoff('dorf','#ffc26b',.3,0,0,16);d=quader('d',(0,0,-60),(.5,.5,.5),li,None,0)
    for i in range(int(s0/9),int((s1+500)/9)):
        if Z(i//7,3)>.45:
            for sd in(-1,1):x,y,_=F.weg(min(i*9,5000),sd*(150+90*Z(i,sd+5)));kopie(d.data,(x,y,13+10*Z(i,sd+8)),0,.5+1.2*Z(i,2))
def schlucke(o,pfad,b,wert=None): 
    if wert is not None:setattr(o,pfad,wert)
    o.keyframe_insert(pfad,frame=b)
FARB=((1,.62,.10),(1,.10,.20),(.18,.65,1),(.35,1,.25),(1,.30,.85),(1,.92,.75))
class Feuerwerk:
    """Leuchtende Funken als kleine Tetraeder; jeder Ausbruch ist ein Netz, das pro Bild neu gesetzt wird."""
    def __init__(s,n,ort,gr,takt,staerke=22,groesse=.6,ab=None):
        s.n,s.ort,s.gr,s.takt,s.g,s.ab=n,ort,gr,takt,groesse,ab;s.o=[]
        for i in range(n):
            N=150;v=np.zeros((N*3*4,3));f=[(k*4+a,k*4+b,k*4+c) for k in range(N*3) for a,b,c in((0,1,2),(0,2,3),(0,3,1),(1,3,2))];m=bpy.data.materials.new('fw');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'].inputs;b['Base Color'].default_value=(0,0,0,1);o=objekt('fw%d'%i,v,f,m,glatt=False);l=licht('POINT',(0,0,-500),0,(1,1,1),(4,4));R=np.random.default_rng(i+3);d=R.normal(size=(N,3));d/=np.linalg.norm(d,axis=1,keepdims=True);s.o.append((o,m,l,d*(.72+.28*R.random((N,1)))))
    def setz(s,t):
        T4=np.array([(1,1,1),(-1,-1,1),(-1,1,-1),(1,-1,-1)])*.5
        for i,(o,m,l,d) in enumerate(s.o):
            if s.ab is None:tt=t+Z(i)*s.takt
            else:tt=t-s.ab-i*.16
            k=math.floor(tt/s.takt);a=tt-k*s.takt
            if tt<0 or a>2.0:o.hide_render=True;l.data.energy=0;continue
            o.hide_render=False;p=np.array(s.ort(i,k));g=s.gr*(.75+.5*Z(i,k+9));P=[];S_=[]
            for h in range(3):b=max(0,a-h*.05);P.append(p+d*g*(1-math.exp(-3.4*b))-np.array([0,0,g*.15*b*b]));S_.append(np.full(len(d),s.g*(1-h*.27)*max(.05,1-a/2.0)))
            P=np.concatenate(P);S_=np.concatenate(S_);o.data.vertices.foreach_set('co',(P[:,None]+T4[None]*S_[:,None,None]).ravel());o.data.update();c=FARB[int(Z(i,k)*6)%6];w=max(0,.75-a*2.2);c=[x+(1-x)*w for x in c];b=m.node_tree.nodes['Principled BSDF'].inputs;b['Emission Color'].default_value=(*c,1);b['Emission Strength'].default_value=5.5*(1.25-a/2)*(1+4*math.exp(-a*9));l.location=p;l.data.color=c;l.data.energy=s.gr**2*170*math.exp(-a*2.6)
def kamera(brenn=35):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);C().link(o);bpy.context.scene.camera=o;o.rotation_mode='QUATERNION';c.sensor_fit='VERTICAL';c.sensor_height=36;c.clip_end=4000;c.clip_start=.03;return o
def blick(o,A,B,f,b,roll=0):
    from mathutils import Quaternion
    q=(Vector(B)-Vector(A)).to_track_quat('-Z','Y')@Quaternion((0,0,1),roll);al=o.rotation_quaternion
    if q.dot(al)<0:q=-q
    o.location=A;o.rotation_quaternion=q;o.data.lens=f;o.keyframe_insert('location',frame=b);o.keyframe_insert('rotation_quaternion',frame=b);o.data.keyframe_insert('lens',frame=b)
def bewege(A,b,ort,rot,roll=0,nick=0,hub=0,lenk=0,dreh=0):
    w,k=A['w'],A['k'];w.location=ort;w.rotation_euler=(0,0,rot);w.keyframe_insert('location',frame=b);w.keyframe_insert('rotation_euler',frame=b);k.rotation_euler=(roll,nick,0);k.location=(0,0,hub);k.keyframe_insert('rotation_euler',frame=b);k.keyframe_insert('location',frame=b)
    for r in A['raeder']:
        r[1].rotation_euler=(0,dreh,0);r[1].keyframe_insert('rotation_euler',frame=b)
        if r[2] and lenk is not None:r[0].rotation_euler=(0,0,lenk);r[0].keyframe_insert('rotation_euler',frame=b)
def baue(m,i,farbe):
    if m=='lkw':return V.lkw(f'lkw{farbe}',*(('#0f5c3a','KARTOFFELSALAT','LKW 80') if not farbe else ('#8b1116','GEWÜRZGURKEN','GU 27')))
    if m=='sport':return V.ferrari()
    if m=='polizei':return V.limo('polizei','#d5d8dc','NRW 110','polizist',True)
    if m=='van':return V.van(f'van{i}',farbe or '#e9a21b','BUMM 31' if not farbe else 'HH FX 12','' if farbe else 'BÖLLER-EXPRESS')
    return (V.limo if m=='limo' else V.kompakt)(f'{m}{i}',farbe or '#c9ccd0')
def strassenszene(art,bilder):
    a,b=F.bereich(art);sm=F.an('s',a)-130;se=F.an('s',b)+650;aus=F.an('s',36.9)-40 if art in('ausfahrt','front') else None
    if art in('vorbei','polizei','junge'):sm-=60
    himmel();autobahn(sm,se,aus if aus and aus<se else None);O=rs6.baue_rs6(figuren=art!='cockpit');fl=[]
    for s in(1,-1):
        for r_,l_,c,e in((.075,.55,'#ff5a14',14),(.045,.34,'#ffc65a',40)):v=[(0,r_*cos(i*pi/8),r_*sin(i*pi/8)) for i in range(16)]+[(-l_,0,0)];o=objekt('flamme',v,[(i,(i+1)%16,16) for i in range(16)],stoff('flamme'+c,c,.5,0,0,e),O['k']);o.location=(-2.53,s*.66,.285);fl.append(o)
        fl.append(licht('POINT',(-2.8,s*.66,.3),60,(1,.45,.12),(.1,),eltern=O['k']))
    licht('AREA',(-7,0,5.5),130,(.62,.72,1),(3.5,3.5),(0,math.radians(-48),0),O['w']);licht('AREA',(7.5,0,5),110,(.62,.72,1),(3.5,3.5),(0,math.radians(52),0),O['w'])
    fremd=[]
    for i,(m,tp,q,v,c) in enumerate(F.VERKEHR):
        if m=='sport' and art!='junge' or m=='polizei' and art not in('polizei','front'):continue
        if art=='cockpit' and not(1<tp<11):continue
        d0,d1=F.sv(i,a)-F.an('s',a),F.sv(i,b)-F.an('s',b)
        if m not in('polizei',) and (max(d0,d1)<-45 or min(d0,d1)>330):continue
        fremd.append((i,baue(m,i,c)))
    geg=[baue('limo',90,'#c9ccd0'),baue('van',91,'#d9dce0'),baue('kompakt',92,'#20262e')]
    ziel=lambda k,i:(F.weg(min(5100,F.an('s',(a+b)/2)+430+260*Z(i,k)),(Z(i,k+2)-.5)*330));rueck=art in('vorbei','junge','front','cockpit','rad')
    def ort(i,k):
        s=F.an('s',(a+b)/2)+(-1 if rueck else 1)*(330+200*Z(i,k));x,y,_=F.weg(max(10,min(5100,s)),(Z(i,k+2)-.5)*300);return x,y,85+95*Z(i,k+4)
    fw=Feuerwerk(6,ort,34,2.4,groesse=1.0);cam=kamera()
    for b_ in range(bilder[0]-2,bilder[-1]+3):
        t=b_/F.FPS;s,q=F.an('s',t),F.an('q',t);x,y,h=F.weg(s,q);bewege(O,b_,(x,y,0),h+F.an('gier',t),F.an('roll',t),F.an('nick',t),.005*sin(t*47)+.003*sin(t*73),F.an('lenk',t),F.an('dreh',t))
        gas=any(p<t<p+.17 for p in(9.45,9.8,12.1,14.3,20.55,33.0,33.3));[(setattr(f,'hide_render',not gas),f.keyframe_insert('hide_render',frame=b_)) for f in fl]
        for i,A in fremd:
            m,tp,qf,v,_=F.VERKEHR[i];sf=F.sv(i,t);x,y,h=F.weg(sf,qf+.08*sin(t*.9+i*2));n=t-tp;sog=math.exp(-n*2.4)*sin(n*12)*.022 if n>0 else 0
            if m=='polizei' and t>tp:sf+=0
            bewege(A,b_,(x,y,0),h,sog,.0015*sin(t*29+i),.004*sin(t*37+i*3),0,sf/.35)
            if 'blau' in A:
                an_=t>29.35
                for j,(mt,l) in enumerate(A['blau']):e=an_ and (int(t*9)+j)%2;p=mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];p.default_value=16 if e else .1;p.keyframe_insert('default_value',frame=b_);l.energy=900 if e else 0;l.keyframe_insert('energy',frame=b_)
        for i,A in enumerate(geg):
            sg=F.an('s',a)-60+((i*137+90-(t-a)*(36+F.an('v',a))+(F.an('s',t)-F.an('s',a)))%400);x,y,h=F.weg(sg,(16.3,20.1,12.6)[i]);bewege(A,b_,(x,y,0),h+pi,0,0,0,0,-t*100)
        P=lambda ds,dq,z:(*F.weg(s+ds,dq)[:2],z);z_=lambda k:k*(sin(t*61)*.6+sin(t*97)*.4);u=F.ss(a,b,t);ro=0
        if art=='vorbei':
            ab=17-7*F.ss(0,1.8,t)-13*F.ss(1.75,3.4,t);A_=P(2.5+ab,q-1.9-.2*sin(t),.72+z_(.012));B=P(.6*F.ss(1.9,2.9,t),q+.05,.80);f=38-15*F.ss(1.9,2.9,t)
        elif art=='cockpit':
            from mathutils import Euler
            M=O['w'].matrix_basis@O['k'].matrix_basis;A_=M@Vector((1.98,.0+.03*sin(t*2),1.47+z_(.004)));B=M@Vector((.35,.0,1.10));f=33
        elif art=='heck':A_=P(-6.6-1.5*u,q-1.5+1.1*u,1.05+z_(.014));B=P(6,q+.2-.2*u,.95);f=38-6*u;ro=F.an('roll',t)*.4
        elif art=='jagd':A_=P(-7.9,F.an('q',t-.25)*.86,1.95+z_(.014));B=P(16,q*.8,.85);f=35;ro=F.an('roll',t)*.4
        elif art=='rad':A_=P(4.9-1.2*u,q+1.62,.52+z_(.012));B=P(.2,q-.35,.72);f=25
        elif art=='drohne':A_=P(-14+5*u,-2.5+4*u,11.5-2*u);B=P(9,q*.6,0);f=33
        elif art=='junge':i=[k for k,v in enumerate(F.VERKEHR) if v[0]=='sport'][0];sj=F.sv(i,t);A_=(*F.weg(sj+9.2,-1.0)[:2],1.05+z_(.010));B=(*F.weg(sj,.95)[:2],1.05);f=41
        elif art=='polizei':i=[k for k,v in enumerate(F.VERKEHR) if v[0]=='polizei'][0];sj=F.sv(i,t);A_=(*F.weg(sj-8.5,-2.1)[:2],1.15+z_(.012));B=(*F.weg(sj+7,1.3)[:2],1.15);f=40
        elif art=='front':A_=P(8.0-1.7*u,q-2.3+1.2*u,.62+z_(.016));B=P(-1.5,q-.05,1.0);f=34;ro=-F.an('roll',t)*.4
        else:A_=P(-8.6,F.an('q',t-.22)*.9,2.2+z_(.016));B=P(16,q*.85-.3,.95);f=33;ro=F.an('roll',t)*.4
        if TITEL:A_=P(8.4,q-1.0,.72);B=P(0,q+.17,1.14);f=56;ro=0
        blick(cam,A_,B,f,b_,ro)
    licht('AREA',(0,1.6,.2),42 if art!='cockpit' else 0,(.75,.82,1),(2.4,1.2),(-.12,0,0),cam)
    if art=='cockpit':licht('AREA',(.55,0,1.36),3.0,(1,.78,.55),(.3,1.0),(0,math.radians(20),0),O['k']);licht('POINT',(.75,0,.80),.9,(1,.10,.06),(.1,),eltern=O['k']);licht('POINT',(-.9,.0,1.32),1.0,(.5,.6,1),(.1,),eltern=O['k'])
    if TITEL:bpy.data.objects['oma'].hide_render=True   # auf dem Titelbild lehnt sie gezeichnet aus dem Dach
    return fw,O
def tankstelle(art,bilder):
    himmel();bo=bodenstoff('hof',1,(.75,.75,.8),.25);o=objekt('hof',[(-140,-140,0),(140,-140,0),(140,140,0),(-140,140,0)],[(0,1,2,3)],bo);u=o.data.uv_layers.new(name='u')
    for i,c in enumerate(((0,0),(280,0),(280,280),(0,280))):u.data[i].uv=c
    # Blick laeuft nach +y; Auto faehrt entlang +x
    rot,we,an_=stoff('sprit_rot','#c4101c',.3,0,1),stoff('sprit_weiss','#dfe0e2',.35,0,.5),stoff('anthrazit','#1a1c20',.4)
    quader('dach',(0,3.2,5.15),(15,8.4,.85),rot,None,.06);quader('dach2',(0,3.2,4.70),(14.8,8.2,.10),we,None,.01);quader('leiste',(0,-1.04,4.80),(15.05,.05,.09),stoff('leiste','#ffffff',.3,0,0,5),None,.01)
    licht('AREA',(-1.5,-9.5,6.5),900,(.80,.88,1),(9,2.5),(math.radians(52),0,0));licht('AREA',(-9,-6,3.2),260,(1,.80,.6),(3,2),(math.radians(75),0,math.radians(-55)))
    le=stoff('led','#fff4e2',.3,0,0,26)
    for x in(-4.8,-1.6,1.6,4.8):
        for y in(.8,3.4):quader('led',(x,y,4.64),(1.5,.5,.03),le,None,.005);licht('AREA',(x,y,4.6),55,(1,.93,.82),(1.5,.5))
    t=Tafel(0,9,0,.8,ppm=130);t.text('MEGA-SPRIT 24h',4.5,.4,.52,'#ffffff');t.sichern(TEX+'mega');bildplatte('mega','mega',[(-4.5,-1.045,4.80),(4.5,-1.045,4.80),(4.5,-1.045,5.60),(-4.5,-1.045,5.60)],2.2,.4,True)
    for x in(-6.2,6.2):quader('saeule',(x,3.0,2.35),(.42,.42,4.7),we,None,.04)
    quader('insel',(0,1.75,.08),(9,1.25,.16),stoff('beton','#8b8c8e',.8),None,.04)
    t=Tafel(0,.9,0,1.9,ppm=420);t.flaeche([(-1,-1),(2,-1),(2,3),(-1,3)],'#c4101c');t.flaeche([(0,1.58),(.9,1.58),(.9,1.9),(0,1.9)],'#e9e9e6');t.text('SUPER',.45,1.74,.15,'#c4101c');t.flaeche([(.10,1.02),(.80,1.02),(.80,1.50),(.10,1.50)],'#07080a',rau=.1);t.text('5,00 €',.45,1.36,.15,'#ffc23d');t.text('2,79 L',.45,1.14,.11,'#ffc23d')
    for x in(.22,.68):t.flaeche([(x-.09,.45),(x+.09,.45),(x+.09,.92),(x-.09,.92)],'#1a1c20')
    t.text('MEGA-SPRIT',.45,.22,.075,'#ffffff');t.sichern(TEX+'zapf');sl=stoff('schlauch','#08080a',.5)
    for x in(-2.9,2.7):
        quader('saeule',(x,1.75,1.12),(.92,.62,1.92),rot,None,.05);bildplatte('zf','zapf',[(x-.44,1.432,.18),(x+.44,1.432,.18),(x+.44,1.432,2.06),(x-.44,1.432,2.06)],.35,.3)
        for d in(-.23,.23):quader('pistole',(x+d,1.38,.98),(.07,.12,.24),an_,None,.02);c=bpy.data.curves.new('s','CURVE');c.dimensions='3D';c.bevel_depth=.016;sp=c.splines.new('BEZIER');sp.bezier_points.add(1);a,bb=sp.bezier_points;a.co=(x+d,1.36,.90);a.handle_right=(x+d,1.22,.05);a.handle_left=a.co;bb.co=(x+d*1.9,1.42,1.95);bb.handle_left=(x+d*2.2,1.2,.6);bb.handle_right=bb.co;c.materials.append(sl);C().link(bpy.data.objects.new('s',c))
    # Laden mit Regalen
    quader('laden',(0,11.2,2.0),(17,4,4),stoff('putz','#b8b4ac',.7),None,.03);t=Tafel(0,13,0,2.7,ppm=110);t.flaeche([(-1,-1),(14,-1),(14,4),(-1,4)],'#f6dfb0');R=np.random.default_rng(2)
    for z in(.55,1.15,1.75):
        x=.2
        while x<12.8:w=.10+.16*R.random();h=.22+.2*R.random();t.flaeche([(x,z),(x+w,z),(x+w,z+h),(x,z+h)],['#b8332c','#2f6db0','#e0a52a','#3f8a4c','#d8d8d2','#7a4a8c','#c9682b'][R.integers(7)]);x+=w+.02
        t.linie([(0,z-.02),(13,z-.02)],.035,'#8b8478')
    for x in np.linspace(0,13,7):t.linie([(x,0),(x,2.7)],.09,'#1a1c20')
    t.sichern(TEX+'laden');bildplatte('fenster','laden',[(-6.5,9.17,.35),(6.5,9.17,.35),(6.5,9.17,3.05),(-6.5,9.17,3.05)],.75,.05);licht('AREA',(0,8.6,2.2),70,(1,.85,.62),(12,2.2),(math.radians(-90),0,0));t=Tafel(0,6,0,.6,ppm=130);t.text('SHOP · KAFFEE · BRÖTCHEN',3,.3,.27,'#ffffff');t.sichern(TEX+'shop');bildplatte('shop','shop',[(-3,9.17,3.25),(3,9.17,3.25),(3,9.17,3.85),(-3,9.17,3.85)],2.5,.4,True)
    def preis(n,a,b,c):
        t=Tafel(0,2.6,0,4.6,ppm=220);t.flaeche([(-1,-1),(4,-1),(4,6),(-1,6)],'#c4101c');t.text('MEGA',1.3,4.12,.42,'#ffffff');t.text('SPRIT',1.3,3.62,.42,'#ffffff');t.flaeche([(.12,.12),(2.48,.12),(2.48,3.25),(.12,3.25)],'#050608')
        for z,x,p in((2.95,'SUPER',a),(1.42,'DIESEL',b)):t.text(x,1.3,z,.24,'#f0f0ee');t.text(p,1.3,z-.68,.72,c)
        t.sichern(TEX+n)
    preis('preis0','1,79','1,69','#6dff7a');preis('preis1','2,99','2,89','#ff3a30');P=[bildplatte('p%d'%i,'preis%d'%i,[(-1.3,0,0),(1.3,0,0),(1.3,0,4.6),(-1.3,0,4.6)],.62,.3) for i in(0,1)];kasten=quader('kasten',(0,0,0),(2.8,.35,4.8),an_,None,.05);mast=quader('mast',(0,0,0),(.35,.3,9),an_,None,.03)
    for p in P:p.location=(-1.4,-1.6,5.85);p.scale=(.84,)*3
    kasten.location=(-1.4,-1.41,7.78);kasten.scale=(.84,1,.84);mast.location=(-1.4,2.2,5.0)
    T_=tannen()
    for i in range(70):kopie(T_[i%3],(-75+150*Z(i),24+30*Z(i,2),0),Z(i,4)*6,1.1+.7*Z(i,5))
    O=rs6.baue_rs6(figuren=art=='tanke');neu=F.NULL_UHR;ort=lambda i,k:((Z(i,k+1)-.5)*62,75+25*Z(i,k+2),34+30*Z(i,k+3));f1=Feuerwerk(2,ort,7,3.1,groesse=.22);f2=Feuerwerk(9,ort,13,1.5,groesse=.30,ab=neu);cam=kamera();cam.data.clip_end=800
    for b_ in range(bilder[0]-2,bilder[-1]+3):
        t=b_/F.FPS;T_1,T2=F.FAHRT-.3,F.HALT-.45;u=min(1,max(0,(t-T_1)/(T2-T_1)));x=-46*(1-u)**2;v=92*(1-u)/(T2-T_1);n=t-T2;ni=.030*F.ss(0,.25,u) if u<1 else .030*math.exp(-n*4)*cos(n*13);dr=.60*sin(pi*min(1,u*1.02))*F.ss(.15,.6,u) if u<1 else 0;bewege(O,b_,(x,-.35-1.5*sin(pi*u)*.6,0),-dr*.8 if 0 else dr*.75,-dr*.06,ni,0,-dr*.9,x/.368)
        if art=='tanke':A_=(3.9,-10.6,1.05);B=(-.5+min(0,x)*.05,0,2.9);f=29
        else:A_=(1.3,-10.4,1.35);B=(.25,0,3.45);f=30.5
        blick(cam,A_,B,f,b_)
        for i,p in enumerate(P):p.hide_render=(t>=neu)!=bool(i);p.keyframe_insert('hide_render',frame=b_)
    class Beide:
        def setz(s,t):f1.setz(t);f2.setz(t)
    return Beide(),O
TITEL='titel=1' in sys.argv
def main():
    a=sys.argv;art=a[1];aus=a[2];opt=dict(x.split('=') for x in a[3:] if '=' in x);pos=[int(x) for x in a[3:] if '=' not in x];t0=time.time()
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR';S.render.fps=F.FPS
    A,B=F.bereich(art);alle=list(range(math.ceil(A*F.FPS-1e-6),math.ceil(B*F.FPS-1e-6)));bl=[round(float(x)*F.FPS) for x in opt['t'].split(',')] if 't' in opt else alle[pos[0]::pos[1]] if pos else alle
    os.makedirs(aus,exist_ok=True);bl=[b for b in bl if not os.path.exists(f'{aus}/{b:05d}.jpg') or 't' in opt]
    if not bl:return
    fw,O=(tankstelle if art in('tanke','zapf') else strassenszene)(art,alle)
    S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=int(opt.get('spp',16));c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST';c.max_bounces=4;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=10;c.sample_clamp_indirect=4;c.sample_clamp_direct=30;c.caustics_reflective=c.caustics_refractive=False;c.use_light_tree=True;S.render.use_persistent_data=True
    br=int(opt.get('b',720));S.render.resolution_x=br;S.render.resolution_y=br*16//9;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(opt.get('ev',.75));S.render.use_motion_blur=opt.get('mb','1')=='1';S.render.motion_blur_shutter=.45
    if 'th' in opt:S.render.threads_mode='FIXED';S.render.threads=int(opt['th'])
    for r in O['raeder']:
        for o in r[1].children_recursive:o.cycles.use_motion_blur=True;o.cycles.motion_steps=3
    print('BAU',round(time.time()-t0,1),'Bilder',len(bl),flush=True)
    if 'probe' in opt:
        S.frame_set(bl[0]);fw.setz(bl[0]/F.FPS);S.render.filepath=aus+'/probe.jpg'
        import resource
        for n,kv in (('erst',{}),('basis',{}),('spp1',dict(samples=1)),('ohne_dn',dict(use_denoising=False)),('mb0',dict(_mb=False)),('b3',dict(max_bounces=2)),('lampen0',dict(_l=1))):
            alt={k:getattr(c,k) for k in kv if k[0]!='_'};[setattr(c,k,v) for k,v in kv.items() if k[0]!='_']
            if '_mb' in kv:S.render.use_motion_blur=False
            if '_l' in kv:[setattr(o,'hide_render',True) for o in S.objects if o.type=='LIGHT' and o.data.type=='AREA' and o.parent is None]
            t1=time.time();bpy.ops.render.render(write_still=True);print('PROBE',n,round(time.time()-t1,1),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'MB',flush=True);[setattr(c,k,v) for k,v in alt.items()];S.render.use_motion_blur=True
        return
    if 'platte' in opt:   # Standbilder der Tankstelle: vor und nach Mitternacht, dazu Himmelsmaske
        for o in S.objects:
            if o.name.startswith('fw'):o.hide_render=True
        for n,z in(('vor',F.HALT+2),('nach',F.NULL_UHR+1)):S.frame_set(round(z*F.FPS));S.render.filepath=f'{aus}/{n}.jpg';bpy.ops.render.render(write_still=True)
        S.render.film_transparent=True;c.samples=8;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.filepath=aus+'/maske.png';bpy.ops.render.render(write_still=True);return
    for b in bl:
        t1=time.time();S.frame_set(b);fw.setz(b/F.FPS);S.render.filepath=f'{aus}/{b:05d}.jpg';bpy.ops.render.render(write_still=True);print('BILD',b,round(time.time()-t1,1),flush=True)
main()
