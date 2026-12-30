"""Baut ein Auto in Blender: Karosserie, Glas, Licht, Raeder, Innenraum."""
import bpy,math,os,numpy as np,karosse as K
from tafel import Tafel,spiegeln
HIER=os.path.dirname(os.path.abspath(__file__));TEX=HIER+'/tex/'
_mat={}
def hexf(c): 
    from PIL import ImageColor
    return tuple(((v/255+.055)/1.055)**2.4 if v>10 else v/255/12.92 for v in ImageColor.getrgb(c))+(1,)
def stoff(name,farbe,rau=.4,metall=0,lack=0,licht=0):
    if name in _mat:return _mat[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'].inputs;c=hexf(farbe);b['Base Color'].default_value=c;b['Roughness'].default_value=rau;b['Metallic'].default_value=metall;b['Coat Weight'].default_value=lack
    if licht:b['Emission Color'].default_value=c;b['Emission Strength'].default_value=licht
    _mat[name]=m;return m
def bild(p,farbe=True):
    i=bpy.data.images.load(p,check_existing=True);i.colorspace_settings.name='sRGB' if farbe else 'Non-Color';return i
def lackstoff(name,tafel,lack,toenung,stark=30,metall=.55):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;B=N['Principled BSDF'];b=B.inputs;out=N['Material Output']
    def neu(t,**k):
        n=N.new(t)
        for a,v in k.items():setattr(n,a,v)
        return n
    f=neu('ShaderNodeTexImage',image=bild(tafel+'_f.png'),extension='CLIP');e=neu('ShaderNodeTexImage',image=bild(tafel+'_e.png',False),extension='CLIP');s=neu('ShaderNodeSeparateColor');L.new(e.outputs[0],s.inputs[0])
    mx=neu('ShaderNodeMix',data_type='RGBA');L.new(f.outputs[1],mx.inputs[0]);mx.inputs[6].default_value=hexf(lack);L.new(f.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],b['Base Color'])
    def misch(a,quelle,ziel):
        q=neu('ShaderNodeMix');L.new(f.outputs[1],q.inputs[0]);q.inputs[2].default_value=a
        if hasattr(quelle,'links'):L.new(quelle,q.inputs[3])
        else:q.inputs[3].default_value=quelle
        L.new(q.outputs[0],ziel)
    misch(.30,s.outputs[2],b['Roughness']);misch(metall,0.,b['Metallic']);b['Coat Weight'].default_value=1;b['Coat Roughness'].default_value=.03
    st=neu('ShaderNodeMath',operation='POWER');L.new(s.outputs[1],st.inputs[0]);st.inputs[1].default_value=2.2;sm=neu('ShaderNodeMath',operation='MULTIPLY');L.new(st.outputs[0],sm.inputs[0]);sm.inputs[1].default_value=stark;al=neu('ShaderNodeMath',operation='MULTIPLY');L.new(sm.outputs[0],al.inputs[0]);L.new(f.outputs[1],al.inputs[1]);L.new(f.outputs[0],b['Emission Color']);L.new(al.outputs[0],b['Emission Strength'])
    tr=neu('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(toenung,toenung*1.03,toenung*1.06,1);gl=neu('ShaderNodeBsdfAnisotropic');gl.inputs['Roughness'].default_value=.01;fr=neu('ShaderNodeFresnel');fr.inputs[0].default_value=1.52
    g=neu('ShaderNodeMixShader');L.new(fr.outputs[0],g.inputs[0]);L.new(tr.outputs[0],g.inputs[1]);L.new(gl.outputs[0],g.inputs[2]);z=neu('ShaderNodeMixShader');ga=neu('ShaderNodeMath',operation='MULTIPLY');L.new(s.outputs[0],ga.inputs[0]);L.new(f.outputs[1],ga.inputs[1]);L.new(ga.outputs[0],z.inputs[0])
    # Innenseite der Karosserie schwarz
    geo=neu('ShaderNodeNewGeometry');sw=neu('ShaderNodeBsdfDiffuse');sw.inputs[0].default_value=(.004,.004,.005,1);inn=neu('ShaderNodeMixShader');L.new(geo.outputs['Backfacing'],inn.inputs[0]);L.new(B.outputs[0],inn.inputs[1]);L.new(sw.outputs[0],inn.inputs[2]);L.new(inn.outputs[0],z.inputs[1]);L.new(g.outputs[0],z.inputs[2]);L.new(z.outputs[0],out.inputs[0]);return m
def objekt(name,v,f,mat,eltern=None,normalen=None,glatt=True):
    me=bpy.data.meshes.new(name);me.from_pydata(np.asarray(v).tolist(),[],np.asarray(f).tolist() if not isinstance(f,list) else f)
    if glatt:me.shade_smooth()
    if normalen is not None:me.normals_split_custom_set_from_vertices(np.asarray(normalen).tolist())
    for m in(mat if isinstance(mat,list) else [mat]):me.materials.append(m)
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);o.parent=eltern;return o
def leer(name,eltern=None): o=bpy.data.objects.new(name,None);bpy.context.scene.collection.objects.link(o);o.parent=eltern;return o
def quader(name,m,g,mat,eltern,r=.02,seg=3):
    o=objekt(name,[((i&1)*2-1,(i>>1&1)*2-1,(i>>2&1)*2-1) for i in range(8)],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],mat,eltern,glatt=True)
    for v in o.data.vertices:v.co=[v.co[i]*g[i]/2 for i in range(3)]
    o.location=m
    if r:b=o.modifiers.new('b','BEVEL');b.width=r;b.segments=seg;b.limit_method='NONE';o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def dreh(prof,n=72,achse='y'):
    """Drehkoerper: prof=[(radius,quer)]"""
    v=[];f=[];m=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for r,q in prof:v.append((r*math.cos(a),q,r*math.sin(a)))
    for i in range(n):
        for j in range(m-1):a,b=i*m+j,((i+1)%n)*m+j;f.append((a,b,b+1,a+1))
    return v,f
def ring(name,R,r,mat,eltern,ort,rot=(0,0,0),k=(1,1,1)):
    v=[];f=[];n,m=40,10
    for i in range(n):
        for j in range(m):a,b=2*math.pi*i/n,2*math.pi*j/m;q=R+r*math.cos(b);v.append((r*math.sin(b)*k[0],q*math.cos(a)*k[1],q*math.sin(a)*k[2]))
    for i in range(n):
        for j in range(m):f.append((i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j))
    o=objekt(name,v,f,mat,eltern);o.location=ort;o.rotation_euler=rot;return o
def rad(S,eltern,x,seite,R):
    """Aussen liegt bei +y (lokal), linke Seite; rechts gespiegelt durch Drehung."""
    halt=leer('achse',eltern);halt.location=(x,seite*S['spur'],R);dr=leer('rad',halt);inn=leer('rs',dr);inn.rotation_euler=(0,0,0 if seite>0 else math.pi);b=S.get('reifen',.285)/2;F=S.get('felgeR',R*.80)
    gummi=stoff('gummi','#0b0b0c',.75);fel=stoff('felge'+S['felge'],S['felge'],.28,.85,.3);dunkel=stoff('tief','#040405',.6);stahl=stoff('scheibe','#6d7076',.35,.9)
    p=[(F-.005,b-.035),(F+.012,b-.012),(F+.03,b+.002),(R*.90,b+.008),(R*.955,b-.002),(R*.985,b-.018),(R,b-.045)]+[(R-(.008 if k%2 else 0),q) for k,q in enumerate(np.linspace(b*.6,-b*.6,9))]+[(R,-b+.045),(R*.955,-b),(F,-b+.03)]
    v,f=dreh(p,96);objekt('reifen',v,f,gummi,inn)
    v,f=dreh([(F-.004,b-.030),(F+.004,b-.012),(F-.010,b-.006),(F-.022,b-.016),(F-.030,b-.05),(F-.045,-b*.8),(F,-b)],96);objekt('horn',v,f,fel,inn)
    v,f=dreh([(.0,b-.13),(F-.035,b-.13)],48);objekt('tiefe',v,f,dunkel,inn)
    # Speichen: Paare, zur Nabe hin nach innen gewoelbt
    n=S.get('speichen',5);V=[];Q=[];y=lambda r:b-.030-.030*(1-(r/F))**1.3-.018*math.sin(math.pi*r/F)
    for i in range(n):
        for d in S.get('paar',(-1,1)):
            a0=2*math.pi*i/n;m=len(V);rs=np.linspace(.055,F-.012,9)
            for r in rs:
                u=r/F;q=d*(S.get('gab0',.016)+S.get('gab1',.052)*u);w=S.get('dick',.017)*(1-.25*u);ca,sa=math.cos(a0),math.sin(a0)
                for s_,h in((-1,-.030),(-1,-.004),(-.62,.004),(.62,.004),(1,-.004),(1,-.030)):t=q+s_*w;V.append((r*ca-t*sa,y(r)+h,r*sa+t*ca))
            for k in range(8):
                for j in range(5):Q.append((m+k*6+j,m+k*6+6+j,m+k*6+7+j,m+k*6+1+j))
    o=objekt('speichen',V,Q,fel,inn);o.data.shade_auto_smooth(angle=math.radians(35)) if hasattr(o.data,'shade_auto_smooth') else None
    v,f=dreh([(.0,y(0)+.012),(.030,y(0)+.012),(.036,y(0)+.006),(.075,y(0)+.002),(.085,y(0)-.03)],40);objekt('nabe',v,f,fel,inn)
    v,f=dreh([(.09,b-.105),(F*.80,b-.105),(F*.80,b-.13)],64);objekt('brems',v,f,stahl,inn)
    sa=quader('sattel',(0,0,0),(.10,.07,.24),stoff('sattel'+S.get('bremse','#22242a'),S.get('bremse','#22242a'),.35,0,1),halt,.02);sa.location=(-F*.66 if x>0 else F*.66,seite*(b-.095),0)
    return halt,dr
def karosserie(name,S,eltern):
    P=S['form'];d=TEX+'netz_'+S['netz']+'.npz'
    if not os.path.exists(d) or os.path.getmtime(d)<os.path.getmtime(HIER+'/karosse.py'):v,f,n=K.netz(P);np.savez(d,v=v,f=f,n=n)
    q=np.load(d);v,f,n=q['v'],q['f'],q['n'];c=v[f].mean(1);nn=n[f].mean(1);nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    x0,x1,B,H=P['box'];grenz=S.get('grenz',(1.92,-2.0))
    kl=np.where(nn[:,1]>0,0,1);kl[(nn[:,2]>.60)]=2;w=(P['scheibe'][1][0]-.06<c[:,0])&(nn[:,0]>.25)&(nn[:,2]>.35)&(c[:,2]>P['scheibe'][0][1]+S.get('scheibrand',.0));kl[w]=3
    kl[(c[:,0]>grenz[0])&(nn[:,0]>.10)&(nn[:,2]<.86)&~w]=4;kl[(c[:,0]<grenz[1])&(nn[:,0]<-.12)&(nn[:,2]<.86)]=5
    tn={'s':(x0,x1,0,H),'t':(x0,x1,0,H),'o':(x0,x1,-B,B),'w':(-B,B,0,H),'v':(-B,B,0,H),'h':(-B,B,0,H)}
    farb={}
    for i,k in enumerate('stowvh'):
        t=Tafel(*tn[k],ppm=S.get('ppm',520) if k in'stow' else S.get('ppmv',900))
        if k in S['mal']:S['mal'][k](t)
        t.sichern(TEX+name+'_'+k)
    mats=[lackstoff(name+k,TEX+name+'_'+k,S['lack'],S.get('toen',dict(s=.30,t=.30,o=.1,w=.80,v=.5,h=.25))[k],S.get('stark',30)*(.22 if k=='h' else 1),S.get('metall',.55)) for k in'stowvh']
    o=objekt(name,v,f,mats,eltern,n);o.data.polygons.foreach_set('material_index',kl.astype(np.int32))
    uv=np.zeros((len(f)*3,2),np.float32);p=v[f].reshape(-1,3);kk=np.repeat(kl,3)
    for i,k in enumerate('stowvh'):
        m=kk==i;a,b,c0,d0=tn[k];U=p[m,0] if k in'sto' else p[m,1]*(1 if k in'vw' else -1);W=p[m,1] if k=='o' else p[m,2];uv[m,0]=(U-a)/(b-a);uv[m,1]=(W-c0)/(d0-c0)
    o.data.uv_layers.new(name='u').data.foreach_set('uv',uv.ravel());o.data.update();return o
def karte(name,png,ort,h,eltern,rot=0,hell=.6):
    """Zeichentrickfigur als aufgestellte Karte im Auto"""
    i=bild(png);w=h*i.size[0]/i.size[1];o=objekt(name,[(0,w/2,-h/2),(0,-w/2,-h/2),(0,-w/2,h/2),(0,w/2,h/2)],[(0,1,2,3)],karten(png,hell),eltern);u=o.data.uv_layers.new(name='u')
    for k,q in enumerate(((1,0),(0,0),(0,1),(1,1))):u.data[k].uv=q
    o.location=ort;o.rotation_euler=(0,0,rot);return o
def karten(png,hell):
    m=bpy.data.materials.new('karte');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'].inputs;t=N.new('ShaderNodeTexImage');t.image=bild(png);L.new(t.outputs[0],b['Base Color']);L.new(t.outputs[1],b['Alpha']);L.new(t.outputs[0],b['Emission Color']);b['Emission Strength'].default_value=hell;b['Roughness'].default_value=.8;return m
def kennz(name,text,eltern,ort,rot,b=.52):
    t=Tafel(-b/2,b/2,-.055,.055,ppm=900);t.flaeche([(-1,-1),(1,-1),(1,1),(-1,1)],'#0a0a0a');m=.004;t.flaeche([(-b/2+m,-.051),(b/2-m,-.051),(b/2-m,.051),(-b/2+m,.051)],'#eceae2');t.flaeche([(-b/2+m,-.051),(-b/2+.045,-.051),(-b/2+.045,.051),(-b/2+m,.051)],'#1b3f9c');t.text('D',-b/2+.024,-.024,.024,'#ffffff');t.text(text,.022,0,.074,'#0c0c0e',font='/usr/share/fonts/opentype/inter/Inter-Bold.otf');t.sichern(TEX+name)
    o=quader(name,ort,(.012,b,.11),stoff('rahmen','#050505',.4),eltern,.003,1);o.rotation_euler=rot
    p=objekt(name+'f',[(.0075,-b/2,-.055),(.0075,b/2,-.055),(.0075,b/2,.055),(.0075,-b/2,.055)],[(0,1,2,3)],None,o);p.data.materials.clear();mt=bpy.data.materials.new(name);mt.use_nodes=True;x=mt.node_tree.nodes.new('ShaderNodeTexImage');x.image=bild(TEX+name+'_f.png');bb=mt.node_tree.nodes['Principled BSDF'].inputs;mt.node_tree.links.new(x.outputs[0],bb['Base Color']);mt.node_tree.links.new(x.outputs[0],bb['Emission Color']);bb['Emission Strength'].default_value=.12;bb['Roughness'].default_value=.4;p.data.materials.append(mt)
    u=p.data.uv_layers.new(name='u')
    for k,q in enumerate(((0,0),(1,0),(1,1),(0,1))):u.data[k].uv=q
    return o
def spiegel(S,k,x,y,z,mat,gr=(.13,.11,.085)):
    for s in(1,-1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1);o=bpy.context.object;o.data.materials.append(mat);o.parent=k
        for v in o.data.vertices:
            c=v.co;c.x=math.copysign(abs(c.x)**.8,c.x)*gr[0] if c.x>0 else max(c.x,-.45)*gr[0];c.y=math.copysign(abs(c.y)**.7,c.y)*gr[1];c.z=math.copysign(abs(c.z)**.75,c.z)*gr[2]
        o.data.shade_smooth();o.location=(x,s*y,z);o.rotation_euler=(0,0,s*-.12);quader('fuss',(x+.02,s*(y-.13),z-.075),(.07,.16,.028),stoff('schwarzglanz','#060607',.18,0,1),k,.01)
def scheinwerfer(k,x,y,z,kraft,farbe=(.86,.93,1)):
    for s in(1,-1):
        l=bpy.data.lights.new('sw','SPOT');l.energy=kraft;l.color=farbe;l.spot_size=math.radians(62);l.spot_blend=.9;l.shadow_soft_size=.05;o=bpy.data.objects.new('sw',l);bpy.context.scene.collection.objects.link(o);o.parent=k;o.location=(x,s*y,z);o.rotation_euler=(math.radians(90-3.2),0,math.radians(-90)+s*.03)
def innen(k,sitze,tief=.0,h=1.0):
    m=stoff('leder','#0d0d0f',.55);quader('armatur',(sitze[0][0]+.62,0,.93+tief),(.45,1.35,.16),m,k,.06)
    for x,y in sitze:quader('lehne',(x-.12,y,.86+tief),(.16,.46,.56),m,k,.06);quader('kopf',(x-.15,y,1.20+tief),(.09,.24,.16),m,k,.04)
