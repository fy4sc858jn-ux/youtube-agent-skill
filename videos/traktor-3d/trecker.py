# Alter Traktor ohne fremde Marke, komplett selbst gebaut. Faehrt in Richtung -y, Hinterachse bei y=.75
from strasse import *
def mesh(name,v,f,m,smooth=True,bev=0):
    me=D.meshes.new(name); me.from_pydata([tuple(q) for q in v],[],f); me.validate(); o=link(D.objects.new(name,me)); me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(38))
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    return o
def lathe(name,prof,m,seg=72,closed=True):
    """prof=[(x,r)] um die x-Achse"""
    v=[(x,r*math.cos(a),r*math.sin(a)) for a in(2*math.pi*i/seg for i in range(seg)) for x,r in prof]; n=len(prof); f=[]
    for i in range(seg):
        for j in range(n if closed else n-1): a,b=i*n,((i+1)%seg)*n; f.append((a+j,a+(j+1)%n,b+(j+1)%n,b+j))
    return mesh(name,v,f,m)
def sweep(name,prof,ys,m,cap=True,bev=0):
    """Profil [(x,z)] entlang y; ys=[(y,skala_x,skala_z)]"""
    n=len(prof); v=[(x*sx,y,z*sz+dz) for y,sx,sz,dz in ys for x,z in prof]; f=[(k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j) for k in range(len(ys)-1) for j in range(n)]
    if cap: f+=[tuple(range(n)),tuple(range((len(ys)-1)*n,len(ys)*n))]
    return mesh(name,v,f,m,bev=bev)
def lack(name,col,rust=.5,dirt=.62):
    """verblichener Lack mit Rost und Schlamm von unten"""
    m=mat(name,col,.35,0); nt=m.node_tree; n=nt.nodes; l=nt.links; p=P(m); tc=n.new('ShaderNodeTexCoord'); p.inputs['Coat Weight'].default_value=.15; p.inputs['Coat Roughness'].default_value=.25
    geo=n.new('ShaderNodeNewGeometry')
    def noise(sc,det=8,ro=.6):
        x=n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=sc; x.inputs['Detail'].default_value=det; x.inputs['Roughness'].default_value=ro; l.new(tc.outputs['Object'],x.inputs['Vector']); return x.outputs[0]
    def rng(s,a,b,c,d):
        r=n.new('ShaderNodeMapRange'); [setattr(r.inputs[i+1],'default_value',q) for i,q in enumerate((a,b,c,d))]; l.new(s,r.inputs[0]); return r.outputs[0]
    def mix(f,a,b):
        x=n.new('ShaderNodeMix'); x.data_type='RGBA'; l.new(f,x.inputs[0])
        for q,i in((a,6),(b,7)):
            if isinstance(q,tuple): x.inputs[i].default_value=(*q,1)
            else: l.new(q,x.inputs[i])
        return x.outputs[2]
    def fmix(f,a,b):
        x=n.new('ShaderNodeMix'); x.data_type='FLOAT'; l.new(f,x.inputs[0])
        for q,i in((a,2),(b,3)):
            if isinstance(q,(int,float)): x.inputs[i].default_value=q
            else: l.new(q,x.inputs[i])
        return x.outputs[0]
    def math2(op,a,b):
        x=n.new('ShaderNodeMath'); x.operation=op
        for i,q in enumerate((a,b)):
            if isinstance(q,(int,float)): x.inputs[i].default_value=q
            else: l.new(q,x.inputs[i])
        return x.outputs[0]
    fade=mix(rng(noise(2.2),.35,.7,0,1),tuple(c*.82 for c in col),tuple(min(1,c*1.12+.05) for c in col))
    ru=rng(noise(5.5,12,.72),.70-rust*.16,.73-rust*.16,0,1); rc=mix(rng(noise(30),.3,.7,0,1),(.075,.024,.01),(.23,.085,.03))
    sp=n.new('ShaderNodeSeparateXYZ'); l.new(geo.outputs['Position'],sp.inputs[0]); h=rng(sp.outputs[2],0,dirt*2,.32,-.32); mu=rng(math2('ADD',noise(9,10,.7),h),.56,.62,0,1)
    c=mix(mu,mix(ru,fade,rc),(.085,.062,.043)); l.new(c,p.inputs['Base Color']); r=fmix(mu,fmix(ru,rng(noise(14),.3,.7,.28,.5),.85),.62); l.new(r,p.inputs['Roughness'])
    b=n.new('ShaderNodeBump'); b.inputs['Distance'].default_value=.004; b.inputs['Strength'].default_value=.6; l.new(math2('ADD',ru,math2('MULTIPLY',mu,noise(40))),b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal']); inv=math2('SUBTRACT',.15,math2('MULTIPLY',mu,.15)); l.new(inv,p.inputs['Coat Weight']); return m
def reifen(name,R,w,rim,gummi,felge,lugs,lh):
    root=link(D.objects.new(name,None)); h=w/2
    parts=[lathe('mantel',[(-h*.72,rim),(-h*.98,rim+(R-rim)*.35),(-h,rim+(R-rim)*.65),(-h*.86,R-lh*1.2),(-h*.5,R-lh*.3),(0,R-lh*.1),(h*.5,R-lh*.3),(h*.86,R-lh*1.2),(h,rim+(R-rim)*.65),(h*.98,rim+(R-rim)*.35),(h*.72,rim)],gummi)]
    if lugs:
        v=[];f=[]; K=6
        for i in range(lugs):
            for s in(-1,1):
                a0=2*math.pi*(i+(s>0)*.5)/lugs; base=len(v); wd=.030/R*1.0
                for k in range(K+1):
                    q=k/K; x=s*(-.03*w+q*(h*1.02)); a=a0+q*.30*(.68/R); top=R+lh*.55-(q**3)*lh*1.5; bot=R-lh*1.9
                    for da,r in((-wd*1.25,bot),(-wd*.7,top),(wd*.7,top),(wd*1.25,bot)): v.append((x,r*math.cos(a+da),r*math.sin(a+da)))
                for k in range(K):
                    b=base+k*4; f+=[(b+j,b+j+1,b+j+5,b+j+4) for j in range(3)]
                f+=[(base,base+1,base+2,base+3),(base+K*4+3,base+K*4+2,base+K*4+1,base+K*4)]
        parts.append(mesh('stollen',v,f,gummi,bev=.004))
    else:
        for x in(-.3,-.1,.1,.3): parts.append(lathe('rille',[(x*w-.012,R-lh*.4),(x*w-.009,R+lh*.35),(x*w+.009,R+lh*.35),(x*w+.012,R-lh*.4)],gummi))
    for s in(-1,1): parts.append(lathe('felge',[(s*h*.72,rim*1.02),(s*h*.86,rim*1.05),(s*h*.84,rim*.97),(s*h*.55,rim*.93),(s*h*.42,rim*.80),(s*h*.5,rim*.55),(s*h*.62,rim*.36),(s*h*.62,rim*.02)],felge,closed=False))
    parts.append(lathe('nabe',[(-h*.86,.001),(-h*.86,rim*.17),(-h*.6,rim*.22),(h*.6,rim*.22),(h*.86,rim*.17),(h*.86,.001)],felge,24,False))
    st=D.materials['tstahl']
    for i in range(6):
        a=i*math.pi/3
        for s in(-1,1): parts.append(cyl('bolzen',(s*h*.66,rim*.45*math.cos(a),rim*.45*math.sin(a)),.018*(R/.68)**.5,.03,st,(0,math.pi/2,0),6))
    for o in parts: o.parent=root
    return root
def traktor():
    T=link(D.objects.new('traktor',None)); st0=mat('tstahl',(.18,.18,.18),.4,.9)
    blau=lack('blau',(.045,.19,.33),.45); rot=lack('rotfelge',(.42,.035,.02),.55,.5); guss=lack('guss',(.05,.052,.055),.75); schw=mat('schwarz',(.012,.012,.012),.55); chrom=mat('chrom',(.75,.75,.75),.13,1); gummi=lack('gummi',(.022,.021,.02),0,.75); P(gummi).inputs['Coat Weight'].default_value=0
    for q in list(gummi.node_tree.links):
        if q.to_socket.name in('Coat Weight',): gummi.node_tree.links.remove(q)
    creme=lack('creme',(.62,.57,.44),.35,.3); A=[]
    a=A.append
    # Motorhaube
    prof=[(-.25,0),(-.25,.30)]+[(-.25+.13*(1-math.cos(q)),.30+.12*math.sin(q)) for q in(.4,.8,1.2,1.57)]+[(.25-.13*(1-math.cos(q)),.30+.12*math.sin(q)) for q in(1.57,1.2,.8,.4)]+[(.25,.30),(.25,0)]
    a(sweep('haube',prof,[(-1.36,.90,.93,.80),(-1.33,.97,.98,.79),(-1.25,1,1,.785),(-.5,1,1,.79),(.14,1.04,1.05,.79)],blau,bev=.006))
    # Kuehlergrill
    a(box('grillr',(0,-1.365,1.0),(.42,.02,.40),chrom,bev=.03)); a(box('grill',(0,-1.374,1.0),(.36,.02,.34),schw,bev=.02))
    for i in range(11): a(box('stab',(-.15+i*.03,-1.386,1.0),(.007,.012,.33),chrom))
    a(box('zier',(0,-1.0,1.222),(.022,.68,.018),chrom,bev=.006))
    for s in(-1,1):
        for i in range(9): a(box('schlitz',(s*.252,-1.12+i*.055,.99),(.012,.022,.17),schw,(math.radians(14),0,0),bev=.004))
        a(box('leiste',(s*.256,-.6,1.12),(.01,1.25,.014),chrom,bev=.003))
        a(cyl('lampe',(s*.335,-1.2,1.02),.085,.13,blau,(math.pi/2,0,0),28)); a(cyl('lring',(s*.335,-1.268,1.02),.09,.02,chrom,(math.pi/2,0,0),28)); g=mat('lglas',(.9,.86,.7),.08,emit=1.2); a(cyl('lglas',(s*.335,-1.279,1.02),.078,.012,g,(math.pi/2,0,0),28)); a(box('lhalt',(s*.28,-1.18,.95),(.10,.03,.03),guss))
    tx=text3('OMA 18',(-.264,-.42,1.03),.13,chrom,(math.pi/2,0,-math.pi/2)); a(tx); a(text3('OMA 18',(.264,-.42,1.03),.13,chrom,(math.pi/2,0,math.pi/2)))
    a(box('schild',(0,-1.44,.62),(.42,.012,.10),mat('tschild',(.8,.8,.76),.45),bev=.004)); a(text3('OMA 2',(0,-1.449,.62),.085,schw,(math.pi/2,0,0)))
    # Rahmen, Motor, Getriebe
    a(box('rahmen',(0,-.35,.62),(.26,2.1,.22),guss,bev=.02)); a(box('motor',(0,-.45,.72),(.38,.85,.22),guss,bev=.025)); a(box('getriebe',(0,.62,.72),(.46,.85,.44),guss,bev=.05)); a(box('stoss',(0,-1.42,.62),(.62,.05,.13),blau,bev=.012))
    for i in range(4): a(cyl('kr',(-.23,-.75+i*.19,.80),.035,.14,guss,(0,math.pi/2,0),16))
    a(cyl('filter',(.24,-.2,.80),.07,.2,st0,v=24)); a(cyl('achse',(0,.75,.72),.085,1.05,guss,(0,math.pi/2,0),24)); a(box('vachse',(0,-1.1,.44),(1.02,.09,.10),guss,bev=.015)); a(box('vbock',(0,-1.1,.53),(.2,.16,.14),guss,bev=.02)); a(cyl('spur',(0,-.97,.40),.014,1.0,st0,(0,math.pi/2,0),12))
    for s in(-1,1): a(cyl('schenkel',(s*.5,-1.1,.44),.035,.24,guss,v=16))
    # Auspuff mit Schalldaempfer
    a(cyl('ausp1',(.17,-.72,1.28),.026,.25,guss,v=20)); a(cyl('ausp2',(.17,-.72,1.52),.055,.36,lack('rost',(.12,.045,.02),1,.1),v=24)); a(cyl('ausp3',(.17,-.72,1.83),.028,.32,chrom,v=20)); 
    # Kotfluegel
    for s in(-1,1):
        v=[];f=[];N=26; rr=.79
        for i in range(N+1):
            q=math.radians(-8+176*i/N); 
            for x,r in((.44,rr-.10),(.44,rr),(.50,rr+.015),(.84,rr+.015),(.88,rr-.02),(.875,rr-.03),(.835,rr+.003),(.505,rr+.003),(.452,rr-.01),(.452,rr-.10)): v.append((s*x,.75+r*math.cos(q),.68+r*math.sin(q)))
        for i in range(N):
            for j in range(10): f.append((i*10+j,i*10+(j+1)%10,(i+1)*10+(j+1)%10,(i+1)*10+j))
        f+=[tuple(range(10)),tuple(range(N*10,N*10+10))]; a(mesh('kotfl',v,f,blau)); a(cyl('rueck',(s*.72,1.5,.98),.045,.03,mat('rueckl',(.5,.01,.01),.2,emit=.4),(math.pi/2,0,0),20))
        a(box('tritt',(s*.40,.02,.48),(.34,.34,.03),guss,bev=.005))
    # Kabine
    z0,z1=1.16,2.16
    for s in(-1,1):
        for y in(.10,1.22): a(box('saeule',(s*.52,y,(z0+z1)/2),(.055,.055,z1-z0),creme,bev=.012))
        a(box('holmu',(s*.52,.66,z0+.03),(.055,1.15,.06),creme,bev=.01)); a(box('holmo',(s*.52,.66,z1-.03),(.055,1.15,.06),creme,bev=.01)); a(box('tuer',(s*.52,.62,1.66),(.035,.035,.98),creme,bev=.008))
        a(box('spiegelarm',(s*.62,.05,1.92),(.2,.015,.015),st0)); a(box('spiegel',(s*.74,.05,1.84),(.13,.025,.2),schw,bev=.012))
    for y in(.10,1.22):
        for z in(z0+.03,z1-.03): a(box('quer',(0,y,z),(1.04,.055,.06),creme,bev=.01))
    a(box('wand',(0,.12,1.03),(.98,.03,.26),blau,bev=.01)); a(box('rwand',(0,1.2,.98),(.98,.03,.34),blau,bev=.01))
    a(box('dach',(0,.62,z1+.05),(1.26,1.42,.09),creme,bev=.04)); a(box('dach2',(0,.62,z1+.11),(1.0,1.12,.06),creme,bev=.03)); a(cyl('rund1',(-.42,.1,z1+.16),.05,.05,schw,v=20)); a(cyl('rundum',(-.42,.1,z1+.235),.045,.11,mat('orange',(1,.25,.01),.15,emit=.8),v=20))
    gl=D.materials.new('tglas'); gl.use_nodes=True; nn=gl.node_tree.nodes; ll=gl.node_tree.links; nn.clear(); o=nn.new('ShaderNodeOutputMaterial'); mm=nn.new('ShaderNodeMixShader'); tr=nn.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.70,.75,.74,1); gy=nn.new('ShaderNodeBsdfGlossy'); gy.inputs['Roughness'].default_value=.02; fr=nn.new('ShaderNodeFresnel'); fr.inputs[0].default_value=1.4; ll.new(fr.outputs[0],mm.inputs[0]); ll.new(tr.outputs[0],mm.inputs[1]); ll.new(gy.outputs[0],mm.inputs[2]); ll.new(mm.outputs[0],o.inputs[0])
    for y in(.10,1.22): a(box('scheibe',(0,y,1.66),(1.0,.006,.92),gl))
    for s in(-1,1): a(box('scheibe',(s*.52,.66,1.66),(.006,1.08,.92),gl))
    # Oma am Steuer: Kopftuch, Haare, Pullover
    haut=mat('haut',(.62,.36,.25),.5); P(haut).inputs['Subsurface Weight'].default_value=.15; tuch=mat('tuch',(.55,.03,.05),.85); pulli=mat('pulli',(.33,.10,.35),.95); haar=mat('haar',(.72,.71,.69),.8)
    def kugel(nm,loc,sc,m):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1,location=loc); o=bpy.context.object; o.scale=sc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); a(o); return o
    kugel('rumpf',(0,.78,1.30),(.24,.17,.32),pulli); kugel('kopf',(0,.70,1.74),(.105,.12,.14),haut); kugel('haarv',(0,.725,1.785),(.118,.122,.125),haar); kugel('tuch',(0,.755,1.785),(.135,.135,.15),tuch); kugel('knoten',(0,.655,1.60),(.05,.035,.04),tuch); kugel('nase',(0,.575,1.735),(.022,.03,.022),haut)
    for s in(-1,1):
        kugel('arm',(s*.23,.62,1.38),(.075,.2,.075),pulli).rotation_euler=(math.radians(-8),0,s*math.radians(18)); kugel('hand',(s*.16,.42,1.42),(.045,.05,.045),haut)
        bpy.ops.mesh.primitive_torus_add(major_radius=.038,minor_radius=.006,location=(s*.046,.585,1.765),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(schw); a(o)
        kugel('auge',(s*.043,.592,1.765),(.013,.010,.015),schw)
    kugel('mund',(0,.592,1.672),(.034,.012,.009),mat('mund',(.35,.03,.04),.5))
    bpy.ops.mesh.primitive_torus_add(major_radius=.19,minor_radius=.014,major_segments=48,location=(0,.40,1.40),rotation=(math.radians(35),0,0)); lk=bpy.context.object; lk.data.materials.append(schw); a(lk); a(cyl('lsaeule',(0,.28,1.25),.02,.38,st0,(math.radians(-35),0,0),12)); a(box('sitz',(0,.9,1.02),(.42,.36,.10),schw,bev=.03)); a(box('lehne',(0,1.05,1.25),(.42,.07,.4),schw,bev=.03))
    kl=D.lights.new('kabine','AREA'); kl.energy=9; kl.size=.7; kl.color=(1,.93,.84); q=link(D.objects.new('kabine',kl)); q.location=(0,.30,2.08); q.rotation_euler=(math.radians(28),0,0); a(q)
    # Zugmaul
    a(box('zug',(0,1.2,.50),(.10,.5,.05),guss,bev=.01)); a(cyl('zbolzen',(0,1.40,.52),.018,.16,st0,v=12))
    for o in A: o.parent=T
    HR=[]; VR=[]
    for s in(-1,1):
        w=reifen('hr',.68,.32,.37,gummi,rot,20,.045); w.parent=T; w.location=(s*.665,.75,.68); HR.append(w)
        w=reifen('vr',.37,.15,.21,gummi,rot,0,.02); w.parent=T; w.location=(s*.60,-1.1,.37); VR.append(w)
    return T,HR,VR
def text3(t,loc,size,m,rot):
    c=D.curves.new('t','FONT'); c.body=t; c.size=size; c.extrude=.006; c.bevel_depth=.0015; c.align_x='CENTER'; c.align_y='CENTER'; o=link(D.objects.new('t',c)); o.location=loc; o.rotation_euler=rot; c.materials.append(m); return o
if __name__=='__main__':
    s=reset(700,900,24); w=world(f'{PH}/h/spaichingen_hill_1k.hdr',.8,0); T,H,V=traktor(); box('b',(0,0,-.05),(60,60,.1),mat('b',(.12,.09,.06),.9))
    ld=D.lights.new('so','SUN'); ld.energy=5; ld.color=(1,.86,.68); o=link(D.objects.new('so',ld)); o.rotation_euler=Vector((.5,.6,-.5)).to_track_quat('-Z','Y').to_euler()
    for i,(l,t,f) in enumerate((((-4.2,-.42,1.1),(0,-.42,1.05),150),((3.8,-.6,1.3),(0,-.5,1.1),100),((-1.1,-3.9,1.6),(0,.4,1.6),90))): cam(l,t,f); render(f'{HERE}/t/tr{i}.jpg')
