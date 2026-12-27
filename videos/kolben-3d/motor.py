# Schnittmodell eines Motors: Zylinder, Kopf, Kolben, Pleuel, Kurbelwelle. Achse z, Brennraumdecke bei z=0, Bohrung r=1
import bpy, bmesh, math, os, numpy as np
from mathutils import Vector, Matrix, Euler
HIER=os.path.dirname(os.path.abspath(__file__)); PH=HIER+'/ph/'
KR,KL,KO=1.0,2.2,.36; KZ=-.06-KO-KR-KL
C=lambda:bpy.context.scene.collection
def mat(name,col=(.8,.8,.8),metal=0,rough=.5,bump=0,skala=8,rvar=0,trans=0,ior=1.45,emit=None,coat=0,streck=(1,1,1),fleck=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; T=m.node_tree; N,L=T.nodes,T.links; b=next(n for n in N if n.type=='BSDF_PRINCIPLED'); I=b.inputs
    I['Base Color'].default_value=(*col,1); I['Metallic'].default_value=metal; I['Roughness'].default_value=rough; I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Coat Weight'].default_value=coat
    if emit: I['Emission Color'].default_value=(*emit,1); I['Emission Strength'].default_value=0
    if bump or rvar or fleck:
        c=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=streck; L.new(c.outputs['Object'],mp.inputs[0]); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=skala; n.inputs['Detail'].default_value=6; L.new(mp.outputs[0],n.inputs['Vector'])
        if bump: q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; q.inputs['Distance'].default_value=.02; L.new(n.outputs[0],q.inputs['Height']); L.new(q.outputs[0],I['Normal'])
        if rvar: r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=max(.03,rough-rvar); r.inputs[4].default_value=rough+rvar; L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],I['Roughness'])
        if fleck:                                  # Oel und Gebrauchsspuren
            n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.7; n2.inputs['Detail'].default_value=8; L.new(c.outputs['Object'],n2.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.38; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=(*[v*(1-fleck) for v in col],1); r.color_ramp.elements[1].color=(*col,1); L.new(n2.outputs[0],r.inputs[0]); L.new(r.outputs[0],I['Base Color'])
    return m
def obj(name,bm,m,glatt=True,fase=0):
    me=bpy.data.meshes.new(name); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); C().objects.link(o)
    for x in (m if isinstance(m,(list,tuple)) else [m]): me.materials.append(x)
    if fase: b=o.modifiers.new('f','BEVEL'); b.width=fase; b.segments=2; b.limit_method='ANGLE'
    if glatt:
        for p in me.polygons: p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(32))
    return o
def sektor(bm,r0,r1,z0,z1,a0,a1,n=12,mi=(0,0)):
    """Ringstueck; mi=(Material aussen, Material der Schnittflaechen)"""
    V=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n; c,s=math.cos(a),math.sin(a); V.append([bm.verts.new((r*c,r*s,z)) for r,z in((r0,z0),(r1,z0),(r1,z1),(r0,z1))])
    for i in range(n):
        for k in range(4): f=bm.faces.new((V[i][k],V[i][(k+1)%4],V[i+1][(k+1)%4],V[i+1][k])); f.material_index=mi[0]
    for v in(V[0],V[-1]): f=bm.faces.new(v); f.material_index=mi[1]
def dreh(name,prof,m,n=96,fase=0):
    """Drehkoerper aus (r,z)"""
    bm=bmesh.new(); R=[[bm.verts.new((r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z)) for r,z,*_ in prof] for i in range(n)]
    for i in range(n):
        for k in range(len(prof)-1): f=bm.faces.new((R[i][k],R[i][k+1],R[(i+1)%n][k+1],R[(i+1)%n][k])); f.material_index=prof[k][2] if len(prof[k])>2 else 0
    bm.faces.new([R[i][0] for i in range(n)]); bm.faces.new([R[i][-1] for i in range(n)]); return obj(name,bm,m,fase=fase)
def quader(name,x0,x1,y0,y1,z0,z1,m,fase=.02):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(x1-x0,y1-y0,z1-z0),verts=bm.verts); bmesh.ops.translate(bm,vec=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),verts=bm.verts); return obj(name,bm,m,fase=fase)
def platte(name,pts,y0,y1,m,fase=.02,loch=None):
    """Umriss in xz, in y ausgezogen"""
    bm=bmesh.new(); a=[bm.verts.new((x,y0,z)) for x,z in pts]; b=[bm.verts.new((x,y1,z)) for x,z in pts]; n=len(pts); bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(n): bm.faces.new((a[i],b[i],b[(i+1)%n],a[(i+1)%n]))
    return obj(name,bm,m,fase=fase)
def zyl_y(name,x,z,r,y0,y1,m,n=64,fase=.012):
    return platte(name,[(x+r*math.cos(2*math.pi*i/n),z+r*math.sin(2*math.pi*i/n)) for i in range(n)],y0,y1,m,fase)
def leer(name): o=bpy.data.objects.new(name,None); C().objects.link(o); return o
def kind(o,p): o.parent=p; return o
def bau():
    M=dict(stahl=mat('stahl',(.62,.62,.64),1,.24,bump=.10,skala=5,rvar=.10,streck=(1,1,22)),guss=mat('guss',(.36,.37,.39),1,.46,bump=.5,skala=38,rvar=.10,fleck=.45),alu=mat('alu',(.72,.73,.75),1,.30,bump=.06,skala=6,rvar=.09,streck=(14,14,1),fleck=.18),
      krone=mat('krone',(.66,.66,.68),1,.27,bump=.16,skala=9,rvar=.10,fleck=.14),ring=mat('ring',(.85,.85,.87),1,.12),nut=mat('nut',(.02,.02,.022),.6,.45),rot=mat('schnitt',(.40,.010,.008),0,.36,bump=.12,skala=30,coat=.5,fleck=.25),chrom=mat('chrom',(.9,.9,.92),1,.07),keramik=mat('keramik',(.86,.84,.80),0,.16,coat=.6),schmiede=mat('schmiede',(.30,.29,.29),1,.40,bump=.45,skala=26,rvar=.10,fleck=.4),messing=mat('messing',(.80,.55,.22),1,.22),
      heiss=mat('heiss',(.50,.50,.52),1,.28,bump=.10,skala=5,rvar=.10,streck=(1,1,22),emit=(1,.12,.015)),heissrot=mat('heissrot',(.40,.010,.008),0,.36,bump=.12,skala=30,emit=(1,.12,.015)))
    A0,A1=math.radians(-12),math.radians(192); W=[]; nA,nZ=6,4; zz=np.linspace(0,-3.0,nZ+1); fins=np.arange(-.16,-2.9,-.165)
    for i in range(nA):                             # Zylinder aus 24 Segmenten, damit er platzen kann
        for j in range(nZ):
            a,b=A0+(A1-A0)*i/nA,A0+(A1-A0)*(i+1)/nA; bm=bmesh.new(); sektor(bm,1.0,1.16,zz[j+1],zz[j],a,b,14,(0,1 if i in(0,nA-1) else 0))
            for z in fins:
                if zz[j+1]<z<=zz[j]: sektor(bm,1.15,1.46,z-.028,z+.028,a,b,14,(2,1 if i in(0,nA-1) else 2))
            o=obj(f'wand{i}{j}',bm,[M['heiss'],M['heissrot'],M['guss']]); o['a']=(a+b)/2; o['z']=(zz[j]+zz[j+1])/2; W.append(o)
    kopf=leer('kopf'); bm=bmesh.new(); sektor(bm,.0001,1.46,.0,.20,A0,A1,48,(0,1)); sektor(bm,.0001,1.24,.20,.98,A0,A1,48,(0,1))
    for z in(.36,.52,.68,.84): sektor(bm,1.2,1.50,z-.03,z+.03,A0,A1,48,(0,1))
    kind(obj('kopfguss',bm,[M['guss'],M['rot']]),kopf)
    for s in(-1,1):                                 # Ventile
        v=dreh('ventil',[(.30,-.012),(.30,.02),(.20,.075),(.075,.16),(.045,.26),(.045,1.30)],M['chrom'],48); v.location=(.52*s,-.20,0); kind(v,kopf)
        for k in range(6): r=dreh('feder',[(.10,1.0+k*.045),(.125,1.012+k*.045),(.10,1.024+k*.045)],M['stahl'],32); r.location=(.52*s,-.20,0); kind(r,kopf)
        t=dreh('teller',[(.02,1.28),(.14,1.28),(.14,1.33),(.02,1.33)],M['stahl'],32); t.location=(.52*s,-.20,0); kind(t,kopf)
    for p,m,n in(([(.075,-.02),(.075,.30)],'stahl',32),([(.14,.30),(.14,.46)],'chrom',6),([(.085,.46),(.095,.52),(.08,.58),(.092,.64),(.078,.70),(.085,.78),(.07,1.05)],'keramik',32),([(.04,1.05),(.045,1.16)],'messing',24),([(.022,-.09),(.022,0)],'messing',16)): k=dreh('kerze',p,M[m],n); k.location=(0,-.24,0); kind(k,kopf)
    kol=leer('kolben'); R=.988; pr=[(.0001,0,0),(R-.03,0,0),(R,-.03,0)]
    for z in(-.12,-.21,-.30): pr+=[(R,z,1),(R-.035,z,1),(R-.035,z-.004,2),(R+.006,z-.006,2),(R+.006,z-.044,1),(R-.035,z-.046,1),(R-.035,z-.05,1),(R,z-.05,0)]
    pr+=[(R,-.74,0),(R-.06,-.76,0),(R-.06,-.70,1),(.0001,-.62,1)]; kind(dreh('kolbenkoerper',pr,[M['krone'],M['nut'],M['ring']],128),kol)
    ple=leer('pleuel'); n=28; kind(platte('schaft',[(-.13,-.10),(.13,-.10),(.21,-KL+.30),(-.21,-KL+.30)],-.13,.13,M['schmiede'],.03),ple); kind(platte('steg',[(-.065,-.34),(.065,-.34),(.115,-KL+.50),(-.115,-KL+.50)],-.155,-.12,M['stahl'],.01),ple)
    kind(zyl_y('auge',0,0,.25,-.17,.17,M['schmiede']),ple); kind(zyl_y('augeb',0,0,.15,-.20,.20,M['chrom']),ple); kind(zyl_y('fuss',0,-KL,.41,-.17,.17,M['schmiede']),ple); kind(zyl_y('lager',0,-KL,.31,-.185,.185,M['messing']),ple); kind(zyl_y('zapfen',0,-KL,.26,-.33,.33,M['chrom']),ple)
    for s in(-1,1): kind(quader('schraube',.33*s-.06,.33*s+.06,-.09,.09,-KL-.30,-KL+.30,M['stahl']),ple)
    kur=leer('kurbel'); w=[(.30*math.cos(a),KR+.30*math.sin(a)) for a in np.linspace(-.2,math.pi+.2,14)]+[(.86*math.cos(a),.86*math.sin(a)) for a in np.linspace(math.pi*1.02,math.pi*1.98,28)]
    kind(platte('wange',w,.20,.44,M['schmiede'],.03),kur); kind(zyl_y('welle',0,0,.36,.18,1.2,M['chrom']),kur); kur.location=(0,0,KZ)
    geh=[]
    # oberer Gehaeuseteil weg: Kolben muss durch
    return M,W,kopf,kol,ple,kur,geh
def stelle(kol,ple,kur,z,f):
    """Kolbenkrone auf z, Pleuel und Kurbel passend dazu, Keyframe f"""
    p=z-KO; d=p-KZ; c=max(-1,min(1,(d*d+KR*KR-KL*KL)/(2*d*KR))); a=math.acos(c); zx,zz=KR*math.sin(a),KZ+KR*math.cos(a)
    kol.location=(0,0,z); ple.location=(0,0,p); ple.rotation_euler=(0,math.atan2(-(zx),(p-zz)) ,0); kur.rotation_euler=(0,a,0)
    kol.keyframe_insert('location',frame=f)
    for o in(ple,kur): o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def szene(hdr='machine_shop_02_2k',dreh_=0,stark=.55):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=9; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=9; c.diffuse_bounces=2; c.glossy_bounces=4; c.transmission_bounces=8; c.transparent_max_bounces=4; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_adaptive_sampling=True; c.adaptive_threshold=.05
    r=s.render; r.resolution_x,r.resolution_y=720,1280; r.fps=24; r.use_motion_blur=True; r.motion_blur_shutter=.4; r.use_persistent_data=True; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; N,L=w.node_tree.nodes,w.node_tree.links; b=next(n for n in N if n.type=='BACKGROUND'); e=N.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(PH+f'h/{hdr}.hdr'); t=N.new('ShaderNodeTexCoord'); m=N.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,dreh_); L.new(t.outputs['Generated'],m.inputs[0]); L.new(m.outputs[0],e.inputs[0]); L.new(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=stark
    def licht(n,ort,ziel,gr,w,col): l=bpy.data.lights.new(n,'AREA'); l.size=gr; l.energy=w; l.color=col; o=bpy.data.objects.new(n,l); C().objects.link(o); o.location=ort; o.rotation_euler=(Vector(ziel)-Vector(ort)).to_track_quat('-Z','Y').to_euler(); return o
    licht('haupt',(-3.2,-5,2.2),(0,0,-1),1.6,330,(1,.95,.88)); licht('kante',(3.6,-1.5,1.5),(0,0,-1),1.0,260,(.72,.86,1)); licht('innen',(0,-3.4,-.8),(0,.6,-1),1.4,60,(1,1,1))
    k=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',k); C().objects.link(o); s.camera=o; k.lens=42; k.sensor_width=36; k.sensor_fit='VERTICAL'; k.dof.use_dof=True; k.dof.aperture_fstop=.30; return o
def blick(k,ort,ziel,f=None,fokus=None):
    k.location=ort; d=Vector(ziel)-Vector(ort); k.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); k.data.dof.focus_distance=fokus or (Vector((0,-.45,ziel[2]))-Vector(ort)).length
    if f is not None: k.keyframe_insert('location',frame=f); k.keyframe_insert('rotation_euler',frame=f); k.data.dof.keyframe_insert('focus_distance',frame=f)
def poly_haven(n,hoehe):
    vor=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=PH+f'm/{n}/{n}.gltf'); o=next(x for x in bpy.data.objects if x not in vor and x.type=='MESH'); o.data.transform(o.matrix_world); o.matrix_world=Matrix(); P=np.array([v.co for v in o.data.vertices]); s=hoehe/np.ptp(P[:,2]); m=(P.max(0)+P.min(0))/2; o.data.transform(Matrix.Scale(s,4)@Matrix.Translation((-m[0],-m[1],-P[:,2].min()))); return o
