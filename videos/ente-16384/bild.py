# Das versteckte Bild: Gummiente mit Sonnenbrille am Steuer -> bild.png (quadratisch)
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kolben-3d'))
from motor import *
bpy.ops.wm.read_factory_settings(use_empty=True); k=szene('german_town_street_1k',float(sys.argv[2]) if len(sys.argv)>2 else 2.2,1.0)
for n in('haupt','kante','innen'): bpy.data.objects.remove(bpy.data.objects[n])
def licht(ort,ziel,gr,w,col): l=bpy.data.lights.new('l','AREA'); l.size=gr; l.energy=w; l.color=col; o=bpy.data.objects.new('l',l); C().objects.link(o); o.location=ort; o.rotation_euler=(Vector(ziel)-Vector(ort)).to_track_quat('-Z','Y').to_euler()
licht((-2,-3,2.2),(0,0,.7),1.2,150,(1,.95,.86)); licht((2.4,1.2,1.8),(0,0,.7),.8,140,(.8,.9,1))
e=poly_haven('rubber_duck_toy',1.02); W=-.42; e.rotation_euler=(0,0,W)
P=np.array([v.co for v in e.data.vertices]); print('ENTE',P.min(0),P.max(0))
schw=mat('brille',(.006,.006,.008),0,.06,coat=1); leder=mat('leder',(.018,.018,.02),0,.42,bump=.3,skala=60); chrom=mat('chrom',(.85,.85,.88),1,.12); gold=mat('gold',(.95,.62,.16),1,.16); gelb=mat('gelb',(.95,.42,.03),0,.35,coat=.3); rot=mat('sitz',(.012,.05,.16),0,.35,coat=.6)
def ring(name,R,r,m,ort,rot_=(0,0,0),sk=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=20,location=ort,rotation=rot_); o=bpy.context.object; o.scale=sk; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def kugel(ort,sk,m,rot_=(0,0,0)): bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=1,location=ort,rotation=rot_); o=bpy.context.object; o.scale=sk; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
# Brille: zwei Glaeser, Steg, Buegel (Kopf der Ente: Mitte ca. z=.76)
BY,BZ=-.36,.86; g=leer('brille')
for s in(-1,1):
    pts=[(s*(.012+x),z) for x,z in((0,.065),(.215,.075),(.225,.02),(.17,-.085),(.10,-.105),(.035,-.075),(0,0))]; kind(platte('glas',pts,-.02,.02,schw,.014),g)
    kind(quader('buegel',s*.215-.012,s*.215+.012,0,.30,.035,.065,schw,.006),g)
kind(quader('steg',-.03,.03,-.018,.018,.03,.068,schw,.006),g); g.location=(-BY*math.sin(W)+.035,BY*math.cos(W),BZ); g.rotation_euler=(.05,0,W); g.scale=(1.42,1.0,1.25)
# Lenkrad
L=leer('lenkrad')
kind(ring('kranz',.36,.036,leder,(0,0,0)),L); kind(kugel((0,0,-.01),(.095,.095,.045),leder),L); kind(ring('emblem',.05,.008,chrom,(0,0,.032)),L)
for a in(0,math.pi,-math.pi/2): o=quader('speiche',.06,.35,-.028,.028,-.02,.012,chrom,.008); o.rotation_euler=(0,0,a); kind(o,L)
L.location=(0,-.70,.20); L.rotation_euler=(math.radians(68),0,0); L.scale=(1.05,)*3
for s in(-1,1): f=kugel((s*.355,-.66,.36),(.085,.075,.125),gelb,(0,s*-.35,0))
for x0,x1,z0,z1 in((-1.6,1.6,-.6,-.12),): quader('armatur',x0,x1,-1.5,-.95,z0,z1,leder,.08)
# Sitzlehne
quader('sitz',-.62,.62,.62,.82,-.4,.72,rot,.12); quader('kopfst',-.30,.30,.62,.80,.80,1.16,rot,.10)
k.data.lens=70; k.data.dof.aperture_fstop=.9; blick(k,(0,-3.6,.80),(0,0,.62),fokus=3.3)
s=bpy.context.scene; r=s.render; r.resolution_x=r.resolution_y=768; r.use_motion_blur=False; s.cycles.samples=24; r.image_settings.file_format='PNG'; r.filepath=os.path.abspath(sys.argv[1]); bpy.ops.render.render(write_still=True)
from PIL import Image                  # kraeftigere Farben, dann Vorschau in 128 x 128
a=np.asarray(Image.open(r.filepath).convert('RGB')).astype(float)/255; mx,mn=a.max(2),a.min(2); h=(a[...,1]-mn)/(mx-mn+1e-6); w=np.clip((h-.16)/.14,0,1)*(a[...,0]>=mx-1e-6)*np.clip((mx-mn)/.12,0,1); a[...,1]=a[...,1]+(mn+(mx-mn)*np.clip(h*1.12+.12,0,.86)-a[...,1])*w; a[...,2]*=1-.55*w; l=a.mean(2,keepdims=True); a=np.clip((l+(a-l)*1.4)*(1,1.07,.95),0,1); a=a+(a*a*(3-2*a)-a)*.6; im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8')); im.save(r.filepath)
