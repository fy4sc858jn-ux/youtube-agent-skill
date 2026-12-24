import bpy, math, random, os, sys, time
from mathutils import Vector, Matrix, Euler
HERE=os.path.dirname(os.path.abspath(__file__))
SL=os.path.join(bpy.utils.resource_path('LOCAL'),'datafiles','studiolights','world')
D=bpy.data
def link(o,c=None): (c or bpy.context.scene.collection).objects.link(o); return o
def reset(rx=720,ry=1280,spp=24):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.05
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.glossy_bounces=3; c.diffuse_bounces=2; c.transmission_bounces=4; c.transparent_max_bounces=6; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4
    s.render.resolution_x=rx; s.render.resolution_y=ry; s.render.fps=24; s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; return s
def world(path,strength=1,rot=0,bg=None):
    w=D.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links
    e=n.new('ShaderNodeTexEnvironment'); e.image=D.images.load(path); m=n.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,rot); t=n.new('ShaderNodeTexCoord')
    l.new(t.outputs['Generated'],m.inputs[0]); l.new(m.outputs[0],e.inputs[0]); b=n['Background'] if 'Background' in n else n.new('ShaderNodeBackground'); l.new(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=strength
    o=[x for x in n if x.type=='OUTPUT_WORLD'] ; o=o[0] if o else n.new('ShaderNodeOutputWorld'); l.new(b.outputs[0],o.inputs[0]); return w
def mat(name,col,rough=.5,metal=0,emit=0,coat=0):
    m=D.materials.new(name); m.use_nodes=True; p=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal; p.inputs['Coat Weight'].default_value=coat
    if emit: p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=emit
    return m
def asphalt(wet=.5):
    m=mat('asphalt',(.03,.03,.032),.8); nt=m.node_tree; n=nt.nodes; l=nt.links; p=[x for x in n if x.type=='BSDF_PRINCIPLED'][0]
    tc=n.new('ShaderNodeTexCoord')
    def noise(sc,det=6):
        x=n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=sc; x.inputs['Detail'].default_value=det; l.new(tc.outputs['Object'],x.inputs['Vector']); return x
    big=noise(.35); fine=noise(90,3); mid=noise(5)
    r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.62-wet*.3; r.inputs[2].default_value=.72-wet*.3; r.inputs[3].default_value=.82; r.inputs[4].default_value=.07; l.new(big.outputs[0],r.inputs[0]); l.new(r.outputs[0],p.inputs['Roughness'])
    cr=n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.75; cr.color_ramp.elements[0].color=(.018,.018,.02,1); cr.color_ramp.elements[1].color=(.085,.082,.08,1)
    mx=n.new('ShaderNodeMath'); mx.operation='MULTIPLY_ADD'; mx.inputs[1].default_value=.55; l.new(fine.outputs[0],mx.inputs[0]); m2=n.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=.45; l.new(mid.outputs[0],m2.inputs[0]); l.new(m2.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],cr.inputs[0]); l.new(cr.outputs[0],p.inputs['Base Color'])
    b=n.new('ShaderNodeBump'); b.inputs['Distance'].default_value=.006; l.new(fine.outputs[0],b.inputs['Height']); st=n.new('ShaderNodeMapRange'); st.inputs[1].default_value=.07; st.inputs[2].default_value=.82; st.inputs[3].default_value=.03; st.inputs[4].default_value=.8; l.new(r.outputs[0],st.inputs[0]); l.new(st.outputs[0],b.inputs['Strength']); l.new(b.outputs[0],p.inputs['Normal']); return m
def box(name,loc,size,m,rot=(0,0,0),bev=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.scale=size; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    return o
def cyl(name,loc,r,h,m,rot=(0,0,0),v=32):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,rotation=rot,vertices=v); o=bpy.context.object; o.name=name; o.data.materials.append(m); bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') else None; return o
def load(f,name):
    a=set(D.objects); bpy.ops.import_scene.gltf(filepath=f'{HERE}/models/{f}.glb'); new=[o for o in D.objects if o not in a]; r=link(D.objects.new(name,None)); 
    for o in new:
        if o.parent is None: o.parent=r
    return r,new
def cam(loc,target,lens=35,focus=None,f=2.8,roll=0):
    s=bpy.context.scene; c=s.camera
    if not c: c=link(D.objects.new('cam',D.cameras.new('cam'))); s.camera=c
    c.location=loc; q=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y'); c.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); c.data.lens=lens; c.data.sensor_fit='VERTICAL'; c.data.sensor_height=36
    c.data.dof.use_dof=focus is not None
    if focus is not None: c.data.dof.focus_distance=(Vector(focus)-Vector(loc)).length; c.data.dof.aperture_fstop=f
    return c
def render(path):
    s=bpy.context.scene; s.render.filepath=path; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=95; t=time.time(); bpy.ops.render.render(write_still=True); return time.time()-t
