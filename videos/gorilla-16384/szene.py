# szene.py probe f…  |  szene.py render von bis ; Bilder nach $EN/ft/
import sys,time; sys.path.insert(0,'../kolben-3d'); sys.path.insert(0,'.')
import importlib.util; from motor import *
from daten import *
O=os.environ['EN']+'/'; os.makedirs(O+'ft',exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); k=szene('machine_shop_02_2k',1.57,.22); s=bpy.context.scene; r=s.render
for n in('haupt','kante','innen'): bpy.data.objects.remove(bpy.data.objects[n])
def licht(ort,ziel,gr,w,col): l=bpy.data.lights.new('l','AREA'); l.size=gr; l.energy=w; l.color=col; o=bpy.data.objects.new('l',l); C().objects.link(o); o.location=ort; o.rotation_euler=(Vector(ziel)-Vector(ort)).to_track_quat('-Z','Y').to_euler()
licht((-2.6,1.6,4.2),(0,0,0),2.0,190,(1,.96,.90)); licht((3.2,-1.0,3.0),(0,0,0),1.3,85,(.78,.88,1)); licht((0,4.5,2.4),(0,0,0),2.2,95,(1,1,1))
grund=mat('grund',(.115,.11,.125),0,.55,bump=.05,skala=40); lack=mat('lack',(.006,.006,.008),0,.30,bump=.05,skala=90,coat=.3); gold=mat('gold',(.90,.66,.28),1,.18)
bm=bmesh.new(); Y=[(-14,-.16)]+[(4+3*math.sin(a),-.16+3-3*math.cos(a)) for a in np.linspace(0,math.pi/2,16)]+[(7,14)]; V=[[bm.verts.new((x,y,z)) for y,z in Y] for x in(-16,16)]
for i in range(len(Y)-1): bm.faces.new((V[0][i],V[1][i],V[1][i+1],V[0][i+1]))
obj('studio',bm,grund)
q=1.10; quader('brett',-q,q,-q,q,-.15,0,lack,.012)
for a,b,c,d in((-q-.02,q+.02,-q-.02,-q),(-q-.02,q+.02,q,q+.02),(-q-.02,-q,-q,q),(q,q+.02,-q,q)): quader('rand',a,b,c,d,-.022,.012,gold,.004)
schr=mat('schrift',(.9,.7,.35),0,.5,emit=(.9,.66,.30)); next(n for n in schr.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=.5
cu=bpy.data.curves.new('schild','FONT'); cu.body='V L O G  -  D E'; cu.size=.075; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.materials.append(schr); so=bpy.data.objects.new('schild',cu); C().objects.link(so); so.location=(0,-q-.004,-.088); so.rotation_euler=(math.pi/2,0,0)
# Kugeln als echte Punktkugeln
km=bpy.data.materials.new('kugel'); km.use_nodes=True; N,L=km.node_tree.nodes,km.node_tree.links; b=next(n for n in N if n.type=='BSDF_PRINCIPLED'); I=b.inputs; I['Roughness'].default_value=.24; I['Coat Weight'].default_value=.35; I['Coat Roughness'].default_value=.08
at=N.new('ShaderNodeAttribute'); at.attribute_name='farbe'; L.new(at.outputs['Color'],I['Base Color']); L.new(at.outputs['Color'],I['Emission Color']); ag=N.new('ShaderNodeAttribute'); ag.attribute_name='glut'; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.85; L.new(ag.outputs['Fac'],mu.inputs[0]); L.new(mu.outputs[0],I['Emission Strength'])
ng=bpy.data.node_groups.new('punkte','GeometryNodeTree'); ng.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry'); n=ng.nodes; l=ng.links
gi,go,mp,na,sm=n.new('NodeGroupInput'),n.new('NodeGroupOutput'),n.new('GeometryNodeMeshToPoints'),n.new('GeometryNodeInputNamedAttribute'),n.new('GeometryNodeSetMaterial'); na.data_type='FLOAT'; na.inputs['Name'].default_value='rad'; sm.inputs['Material'].default_value=km
l.new(gi.outputs[0],mp.inputs['Mesh']); l.new(na.outputs['Attribute'],mp.inputs['Radius']); l.new(mp.outputs[0],sm.inputs[0]); l.new(sm.outputs[0],go.inputs[0])
ko=bpy.data.objects.new('kugeln',bpy.data.meshes.new('kugeln')); C().objects.link(ko); ko.modifiers.new('p','NODES').node_group=ng
def setze(t):
    P,R,F,G=zustand(t); alt=ko.data; me=bpy.data.meshes.new('kugeln'); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.astype(np.float32).ravel())
    me.attributes.new('rad','FLOAT','POINT').data.foreach_set('value',R.astype(np.float32)); me.attributes.new('glut','FLOAT','POINT').data.foreach_set('value',G.astype(np.float32)); me.attributes.new('farbe','FLOAT_COLOR','POINT').data.foreach_set('color',np.column_stack([F,np.ones(len(F))]).astype(np.float32).ravel())
    ko.data=me; bpy.data.meshes.remove(alt); o,z=kamera(t); blick(k,o,z,fokus=(Vector(z)-Vector(o)).length)
s.view_settings.look='None'; s.view_settings.view_transform='Standard'; s.view_settings.exposure=float(os.environ.get('EX',-.35)); k.data.lens=35.5; k.data.dof.aperture_fstop=1.6; r.use_motion_blur=False; r.resolution_x,r.resolution_y=[int(v) for v in os.environ.get('GR','720,1280').split(',')]; c=s.cycles; c.samples=int(os.environ.get('SPP',8)); c.adaptive_threshold=float(os.environ.get('AD',.05)); c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=0
m=sys.argv[1]; fs=[int(a) for a in sys.argv[2:]]; fs=fs if m=='probe' else range(*fs)
for f in fs:
    p=f'{O}p{f:03d}.jpg' if m=='probe' else f'{O}ft/{f:05d}.jpg'
    if m!='probe' and os.path.exists(p): continue
    t=time.time(); setze(f/FPS); r.filepath=p[:-4]+'.tmp.jpg'; bpy.ops.render.render(write_still=True); os.rename(r.filepath,p); print('BILD',f,round(time.time()-t,1),flush=True)
