# Fotorealistische Strasse aus Poly-Haven-Scans (CC0)
from base import *
SONNE=0.599609375
PH=f'{HERE}/ph'
def P(m): return [x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]
def himmel(strength,grad=float(os.environ.get('GRAD','24'))):
    w=world(f'{PH}/h/german_town_street_8k.hdr',strength)
    phi=math.pi-(SONNE-.5)*2*math.pi                    # Sonne im Panorama
    phi=math.pi-(float(os.environ.get('HU','.38'))-.5)*2*math.pi; ziel=math.radians(-90)                  # Sonne schraeg hinter der Kamera
    [n for n in w.node_tree.nodes if n.type=='MAPPING'][0].inputs['Rotation'].default_value=(0,0,phi-ziel); w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=1024
    ld=D.lights.new('sonne','SUN'); ld.energy=float(os.environ.get('SONNE_W','8')); ld.color=(1,.84,.65); ld.angle=math.radians(.6); o=link(D.objects.new('sonne',ld)); az,el=math.radians(30),math.radians(43); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),-math.sin(el))); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
def scan(name,k,size,tint=(1,1,1),puddle=0,bump=1,macro=.35):
    m=mat(name,(1,1,1),.8); nt=m.node_tree; n=nt.nodes; l=nt.links; p=P(m); tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size,)*3; l.new(tc.outputs['Object'],mp.inputs[0])
    def img(s,nc=True):
        x=n.new('ShaderNodeTexImage'); x.image=D.images.load(f'{PH}/t/{k}_{s}.jpg'); x.image.colorspace_settings.name='Non-Color' if nc else 'sRGB'; l.new(mp.outputs[0],x.inputs[0]); return x.outputs[0]
    def noise(sc,det=5):
        x=n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=sc; x.inputs['Detail'].default_value=det; l.new(tc.outputs['Object'],x.inputs['Vector']); return x.outputs[0]
    def rng(a,b,c,d,src):
        r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=a; r.inputs[2].default_value=b; r.inputs[3].default_value=c; r.inputs[4].default_value=d; l.new(src,r.inputs[0]); return r.outputs[0]
    def mul(a,b):
        x=n.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; l.new(a,x.inputs[0])
        if isinstance(b,tuple): x.inputs[1].default_value=b
        else: l.new(b,x.inputs[1])
        return x.outputs[0]
    col=mul(mul(img('diff',False),tint),rng(.3,.7,1-macro,1+macro,noise(.6))); ro=img('rough')
    nm=n.new('ShaderNodeNormalMap'); l.new(img('nor'),nm.inputs['Color']); nm.inputs['Strength'].default_value=bump
    if puddle:
        wet=rng(.70-puddle*.35,.78-puddle*.35,0,1,noise(.32)); pud=rng(.78-puddle*.35,.80-puddle*.35,0,1,noise(.32))
        dk=n.new('ShaderNodeMapRange'); dk.inputs[3].default_value=1; dk.inputs[4].default_value=.42; l.new(wet,dk.inputs[0]); col=mul(col,dk.outputs[0])
        def mix(a,b,f):
            x=n.new('ShaderNodeMix'); x.data_type='FLOAT'; l.new(f,x.inputs[0]); l.new(a,x.inputs[2]) if not isinstance(a,float) else setattr(x.inputs[2],'default_value',a); x.inputs[3].default_value=b; return x.outputs[0]
        ro=mix(mix(ro,.32,wet),.03,pud); l.new(mix(float(bump),.02,pud),nm.inputs['Strength'])
    l.new(col,p.inputs['Base Color']); l.new(ro,p.inputs['Roughness']); l.new(nm.outputs[0],p.inputs['Normal']); return m
def gltf(k,skip=None):
    a=set(D.objects); bpy.ops.import_scene.gltf(filepath=f'{PH}/m/{k}/{k}.gltf'); new=[o for o in D.objects if o not in a]
    return new
def lib(name,objs):
    c=D.collections.new(name)
    for o in objs:
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    return c
def put(c,loc,rz=0,sc=1,hide=False):
    o=D.objects.new(c.name,None); o.instance_type='COLLECTION'; o.instance_collection=c; o.location=loc; o.rotation_euler=(0,0,rz); o.scale=(sc,)*3; return link(o)
def haeuser(n=7):
    K={o.name:o for o in gltf('modular_urban_apartments_facade') if o.type=='MESH'}
    for o in K.values(): o.parent=None
    # Glas: dunkel und spiegelnd, dahinter muss nichts gebaut werden
    g=D.materials['modular_urban_apartments_facade_glass']; g.node_tree.links.clear(); nt=g.node_tree; p=P(g); o=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0]; nt.links.new(p.outputs[0],o.inputs[0])
    p.inputs['Base Color'].default_value=(.012,.015,.018,1); p.inputs['Roughness'].default_value=.02; p.inputs['Alpha'].default_value=1; p.inputs['Transmission Weight'].default_value=0; p.inputs['Metallic'].default_value=0; p.inputs['IOR'].default_value=1.8
    def tint(m,c,s):
        m=m.copy(); nt=m.node_tree; p=P(m); q=p.inputs['Base Color'].links
        if q:
            src=q[0].from_socket; h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=s; nt.links.new(src,h.inputs['Color']); x=nt.nodes.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; x.inputs[1].default_value=c; nt.links.new(h.outputs[0],x.inputs[0]); nt.links.new(x.outputs[0],p.inputs['Base Color'])
        return m
    PAL=[((1.0,.86,.62),.5),((.92,.93,.92),.2),((.95,.66,.5),.5),((.72,.80,.84),.4),((1.0,.93,.78),.4),((.72,.76,.62),.5),((.80,.55,.45),.7)]
    W1=['window_centered_double','window_centered_large','window_centered_small']; out=[]
    for b in range(n):
        R=random.Random(b+3); c=D.collections.new(f'haus{b}'); tc,ts=PAL[b%len(PAL)]; cache={}; nb=[4,5,4,6,5,4,5][b%7]; fl=[4,4,3,5,4,4,3][b%7]
        def add(name,x,z,y=0,sx=1):
            if name not in K: raise KeyError(name)
            if name not in cache:
                me=K[name].data.copy()
                for i,m in enumerate(me.materials):
                    if m and 'plaster' in m.name:
                        me.materials[i]=cache.setdefault('P',None) or cache.__setitem__('P',tint(m,tc,ts)) or cache['P']
                cache[name]=me
            o=D.objects.new(name,cache[name]); o.location=(x,y,z); o.rotation_euler=K[name].rotation_euler if K[name].rotation_mode!='QUATERNION' else K[name].rotation_quaternion.to_euler(); c.objects.link(o)
        door=R.randrange(nb); kind=[R.choice(W1) for _ in range(nb)]; kind=[kind[min(i,nb-1-i)] for i in range(nb)]; top=['01','02'][b%2]
        for i in range(nb):
            x=3*(i+1); add('base_standard_01',x,0)
            if i==door: add('wall_door_centered_large_01',x,.0); add('door_centered_large_01',x,.0); add('base_standard_01',x,3.0)
            else: add('wall_'+kind[i]+'_01',x,.75); add(kind[i]+'_01',x,.75)
            z=3.75; add('cornice_standard_standard_01',x,z); z+=.2
            for f in range(1,fl):
                v='03' if f==fl-1 and b%3==0 else top; add('wall_'+kind[i]+'_'+v,x,z); add(kind[i]+'_'+v,x,z); z+=3
            add('crown_standard_standard_01',x,z)
        for x in(.0,3*nb):
            pass
        H=z+.6; me=D.meshes.new('kern'); 
        L=3*nb; v=[(0,.6,0),(L,.6,0),(L,11,0),(0,11,0),(0,.6,H),(L,.6,H),(L,11,H),(0,11,H)]+[(0,.0,0),(0,.0,H),(L,.0,0),(L,.0,H)]
        # Seitenwaende, Dach mit First
        v+=[(0,5.5,H+3.2),(L,5.5,H+3.2),(0,-.15,H+.15),(L,-.15,H+.15),(0,11,H+.15),(L,11,H+.15)]
        f=[(8,3,7,9),(10,11,6,2),(2,6,7,3),(14,15,13,12),(12,13,17,16),(14,12,16),(15,17,13),(4,5,1,0)]
        me.from_pydata(v,[],f); k=D.objects.new('kern',me); wm=mat('kern',tuple(.33*q for q in tc),.9); rm=mat('dach',R.choice([(.16,.055,.035),(.05,.05,.055),(.13,.05,.035)]),.75)
        for q in(wm,rm): me.materials.append(q)
        for i,q in enumerate(me.polygons): q.material_index=1 if i in(3,4) else 0
        c.objects.link(k); out.append((c,L))
    for o in K.values(): D.objects.remove(o)
    return out
def strasse(baum=True):
    asph=scan('asphalt','asphalt_04',4,(.36,.36,.37),puddle=.62,bump=1.3); geh=scan('gehweg','concrete_pavers',1.92,(.8,.8,.8),bump=1,macro=.15); kerb=scan('kerb','concrete_pavement',1.8,(.95,.95,.95),macro=.1)
    box('road',(0,-250,-.05),(12.2,900,.1),asph)
    for s in(-1,1):
        box('geh',(s*8.6,-250,.0),(5,900,.24),geh)
    k=box('bord',(6.13,30,.0),(.16,1.0,.27),kerb,bev=.015)
    for i in range(360):
        for s in(-1,1): o=link(k.copy()); o.location=(s*6.13,60-i*1.006,0)
    H=haeuser()
    for s in(-1,1):
        y=62; R=random.Random(11+s); last=-1
        while y>-330:
            i=R.choice([q for q in range(len(H)) if q!=last]); last=i; c,L=H[i]
            # Fassade zeigt zur Strasse
            if s>0: put(c,(11,y,.12),-math.pi/2)
            else: put(c,(-11,y-L,.12),math.pi/2)
            y-=L+(R.random()<.12)*4
    for x0 in(-34,-17,0,17): put(H[(x0//17)%7][0],(x0+15,70,.0),0); put(H[(x0//17+3)%7][0],(x0+2,-345,0),math.pi)
    la=lib('laterne',[o for o in gltf('street_lamp_01') if o.type=='MESH'])
    for i in range(16):
        for s in(-1,1): put(la,(s*6.75,24-i*22-(s>0)*11,.12),math.pi/2,1.35)
    if baum:
        g=gltf('jacaranda_tree'); keep=[o for o in g if o.type=='MESH' and 'LOD0' in o.name]; 
        for o in g:
            if o not in keep: D.objects.remove(o)
        print('BAUM',[(o.name,len(o.data.polygons),[round(v,1) for v in o.dimensions]) for o in keep],flush=True); t=lib('baum',keep); R=random.Random(5)
        for i in range(11):
            for s in(-1,1): put(t,(s*7.6,13-i*33-(s>0)*16,.1),R.uniform(0,6.28),R.uniform(.34,.42))
    b=lib('beton',[o for o in gltf('concrete_road_barrier') if o.type=='MESH']); return b
def farbe(name,col):
    """abgenutzte Strassenmarkierung"""
    m=mat(name,col,.6); nt=m.node_tree; n=nt.nodes; l=nt.links; p=P(m); tc=n.new('ShaderNodeTexCoord'); geo=n.new('ShaderNodeNewGeometry')
    a=n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=7; a.inputs['Detail'].default_value=12; a.inputs['Roughness'].default_value=.75; l.new(geo.outputs['Position'],a.inputs['Vector']); r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.36; r.inputs[2].default_value=.44; l.new(a.outputs[0],r.inputs[0]); l.new(r.outputs[0],p.inputs['Alpha']); return m
