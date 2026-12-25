# Das versteckte Bild: eigener Gorilla als Mechaniker, komplett aus Grundformen gebaut -> bild.png
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kolben-3d'))
from motor import *
from PIL import Image
bpy.ops.wm.read_factory_settings(use_empty=True); k=szene('auto_service_2k',float(os.environ.get('DREH',1.2)),.65)
for n in('haupt','kante','innen'): bpy.data.objects.remove(bpy.data.objects[n])
def licht(ort,ziel,gr,w,col): l=bpy.data.lights.new('l','AREA'); l.size=gr; l.energy=w; l.color=col; o=bpy.data.objects.new('l',l); C().objects.link(o); o.location=ort; o.rotation_euler=(Vector(ziel)-Vector(ort)).to_track_quat('-Z','Y').to_euler()
licht((-2.6,-3.6,2.0),(0,0,-.1),1.4,330,(1,.95,.88)); licht((3,1.8,1.6),(0,0,.1),1.0,420,(.65,.82,1)); licht((-3,1.8,1.2),(0,0,0),1.0,260,(1,.62,.30)); licht((1.5,-4,-.6),(0,0,-.3),1.6,90,(1,1,1))
haut=mat('haut',(.040,.036,.040),0,.50,bump=.6,skala=20); fell=mat('fell',(.022,.020,.022),0,.5); schwarz=mat('schwarz',(.004,.003,.003),0,.5); zahn=mat('zahn',(.86,.80,.66),0,.22,coat=.5); weiss=mat('weiss',(.75,.68,.58),0,.10,coat=1); iris=mat('iris',(.30,.10,.02),0,.08,coat=1)
helm=mat('helm',(.92,.50,.01),0,.22,coat=.6); orange=mat('orange',(.90,.13,.008),0,.7,bump=.3,skala=70); reflex=mat('reflex',(.75,.78,.80),.4,.35); chrom=mat('chrom',(.86,.87,.9),1,.14);
def kugel(ort,sk,m=None,rot_=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=1,location=ort,rotation=rot_); o=bpy.context.object; o.scale=sk; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); bpy.ops.object.shade_smooth()
    if m: o.data.materials.append(m)
    return o
def form(teile,m,vox=.03,glatt=8):                    # viele Ellipsoide zu einer Haut verschmelzen
    os_=[kugel(*t[:2],None,*(t[2:] or ())) for t in teile]; bpy.ops.object.select_all(action='DESELECT')
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]; bpy.ops.object.join(); o=os_[0]; r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; g=o.modifiers.new('g','SMOOTH'); g.iterations=glatt; g.factor=.5
    for x in('r','g'): bpy.ops.object.modifier_apply(modifier=x)
    o.data.materials.clear(); o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def haare(o,n,l,m):
    o.modifiers.new('h','PARTICLE_SYSTEM'); s=o.particle_systems[0].settings; s.type='HAIR'; s.count=n; s.hair_length=l; s.hair_step=4; s.use_advanced_hair=True; s.normal_factor=.012; s.object_align_factor=(0,.012,-.030); s.brownian_factor=.012; s.child_type='INTERPOLATED'; s.rendered_child_count=10; s.child_length=1; s.roughness_1=.01; s.root_radius=.6; s.tip_radius=.1; s.radius_scale=.012; s.material=1
sp=lambda x,y,z,a,b,c,*r:[((s*x,y,z),(a,b,c),*[(q[0],s*q[1],s*q[2]) for q in r]) for s in(-1,1)]
# Fell: Schaedel, Backen, Nacken, Schultern, Arme
kopf=form([((0,.18,.30),(.60,.58,.58)),((0,.30,.62),(.36,.45,.34)),((0,.25,-.35),(.62,.45,.45))]+sp(.42,.10,-.12,.30,.36,.42),fell); haare(kopf,5000,.13,fell)
leib=form([((0,.55,-1.45),(1.05,.62,.85))]+sp(1.02,.50,-1.08,.58,.52,.52)+[((1.42,.05,-1.42),(.36,.55,.40)),((1.18,-.42,-1.22),(.28,.40,.30))],fell); haare(leib,7000,.17,fell)
# Gesicht
form([((0,-.22,.02),(.44,.30,.44)),((0,-.46,-.32),(.43,.36,.30)),((0,-.42,-.50),(.34,.30,.20)),((0,-.50,.08),(.13,.20,.26))]+sp(.20,-.44,.31,.25,.14,.095,(0,.12,0))+sp(.13,-.74,-.10,.135,.10,.105)+sp(.28,-.36,-.07,.17,.13,.14),haut,.022,6)
for s in(-1,1):
    kugel((s*.125,-.835,-.105),(.062,.035,.045),schwarz,(0,s*.4,0)); kugel((s*.205,-.515,.150),(.088,.075,.075),weiss); kugel((s*.200,-.565,.148),(.052,.036,.052),iris); kugel((s*.198,-.590,.148),(.025,.018,.025),schwarz); kugel((s*.180,-.606,.168),(.011,.008,.011),mat('glanz',(1,1,1),0,.1))
    kugel((s*.205,-.505,.205),(.115,.095,.048),haut,(0,s*.22,0)); kugel((s*.205,-.505,.088),(.105,.090,.030),haut)
    o=form([((s*.66,.18,.12),(.10,.14,.19))],haut,.02); 
# Breites Grinsen: Mundhoehle, Zaehne, Lippen auf einem Bogen um die Schnauze
def bogen(u,z0=-.345,kr=.13): a=u*1.12; return Vector((.40*math.sin(a),-.46-.375*math.cos(a),z0+kr*u*u))
def strang(name,z0,kr,r,m,rz=1):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=8; cu.use_fill_caps=True; sp_=cu.splines.new('POLY'); n=40; sp_.points.add(n-1)
    for i in range(n): p=bogen(-1+2*i/(n-1),z0,kr); sp_.points[i].co=(*p,1); sp_.points[i].radius=1-.45*abs(-1+2*i/(n-1))**3
    cu.materials.append(m); o=bpy.data.objects.new(name,cu); C().objects.link(o); return o
strang('hoehle',-.37,.13,.082,schwarz); strang('oben',-.268,.10,.042,haut); strang('unten',-.475,.17,.048,haut)
for rei,z0,h in((0,-.328,.056),(1,-.425,.046)):
    for i in range(10):
        u=(-4.5+i)/4.5*.80; p=bogen(u,z0,.13); a=u*1.12; w=.040 if abs(i-4.5)<1 else .036; q=h*(1.2 if i in(2,7) else 1); o=quader('zahn',-w,w,-.022,.022,-q,q,zahn,.016); o.location=(p.x*1.02,p.y-.062*math.cos(a),p.z); o.rotation_euler=(0,0,a)
# Gelber Schutzhelm mit Rippen und schmaler Krempe
form([((0,.16,.50),(.68,.70,.50))],helm,.02,2); cap=bpy.context.object; bm=bmesh.new(); bm.from_mesh(cap.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,.50),plane_no=(0,-.12,1),clear_inner=True); bm.to_mesh(cap.data); bm.free(); so=cap.modifiers.new('s','SOLIDIFY'); so.thickness=.03
bpy.ops.mesh.primitive_torus_add(major_radius=.70,minor_radius=.045,major_segments=80,minor_segments=16,location=(0,.13,.50),rotation=(.12,0,0)); o=bpy.context.object; o.scale=(1,1.06,.6); o.data.materials.append(helm); bpy.ops.object.shade_smooth()
for x in(-.24,0,.24):                               # nur obere Haelfte sichtbar
    bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.06,major_segments=80,minor_segments=14,location=(x,.17,.535),rotation=(0,math.pi/2,0)); o=bpy.context.object; f=math.sqrt(1-(x/.68)**2); o.scale=(.47*f,.69*f,.75); o.data.materials.append(helm); bpy.ops.object.shade_smooth()
# Warnweste mit Reflexstreifen
form([((0,.42,-1.50),(1.0,.72,.80))]+sp(.55,.36,-1.02,.34,.46,.36),orange,.012,14); w=bpy.context.object; w.data.materials.append(reflex); w.data.materials.append(schwarz)
for p in w.data.polygons:
    c=p.center; p.material_index=2 if abs(c.x)<.17+max(0,c.z+1.35)*.45 and c.y<.3 else (1 if abs(abs(c.x)-.56)<.075 or abs(c.z+1.62)<.07 else 0)
# Faust mit Schraubenschluessel
F=Vector((.86,-.92,-.80))
form([(tuple(F),(.21,.16,.23)),(tuple(F+Vector((.06,.14,-.24))),(.17,.17,.20))]+[(tuple(F+Vector((-.04,-.15,.165-.11*i))),(.175,.085,.066)) for i in range(4)]+[(tuple(F+Vector((-.17,-.13,.17))),(.075,.085,.15),(0,.5,0))],haut,.018,3)
W=leer('schluessel'); st=quader('stiel',-.065,.065,-.035,.035,-.55,.95,chrom,.02); kind(st,W); kind(quader('rille',-.03,.03,-.045,-.02,-.35,.75,mat('matt',(.45,.46,.48),1,.4),.01),W)
g=[(.24*math.cos(a),1.08+.24*math.sin(a)) for a in np.linspace(math.radians(125),math.radians(415),40)]+[(.095,1.05),(-.095,1.05)]; kind(platte('maul',g,-.05,.05,chrom,.015),W); rr=[(.17*math.cos(a),-.62+.17*math.sin(a)) for a in np.linspace(0,2*math.pi,40,endpoint=False)]; kind(platte('ring',rr,-.045,.045,chrom,.015),W)
W.location=F+Vector((.0,-.02,.0)); W.rotation_euler=(0,.10,.15)
k.data.lens=66; k.data.dof.aperture_fstop=.8; blick(k,(-.25,-6.3,.05),(.17,0,-.12),fokus=5.6)
s=bpy.context.scene; r=s.render; r.resolution_x=r.resolution_y=768; r.use_motion_blur=False; s.cycles.samples=int(os.environ.get('SPP',24)); r.image_settings.file_format='PNG'; r.filepath=os.path.abspath(sys.argv[1]); s.view_settings.exposure=.1; bpy.ops.render.render(write_still=True)
a=np.asarray(Image.open(r.filepath).convert('RGB')).astype(float)/255; l=a.mean(2,keepdims=True); a=np.clip(l+(a-l)*1.35,0,1); a=a+(a*a*(3-2*a)-a)*.4; Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(r.filepath)
