# Rennen: Sportwagen gegen Spielzeugauto. Aufruf: scene.py test t1 t2 .. | scene.py render k n
from base import *
from bpy_extras.object_utils import world_to_camera_view
mode=sys.argv[1]; FPS=24; DUR=18.0
RX,RY,SPP=(360,640,10) if mode=='test' else (720,1280,12)
s=reset(RX,RY,SPP); s.cycles.transparent_max_bounces=14; world(f'{SL}/sunset.exr',.75,math.radians(200)); random.seed(4)
s.render.use_motion_blur=True; s.render.motion_blur_shutter=.5
# Strecke
box('road',(0,-250,-.05),(11,700,.1),asphalt(.55)); box('land',(0,-250,-.12),(1500,1800,.1),mat('land',(.025,.035,.02),.95))
wl=mat('line',(.7,.7,.68),.55); conc=mat('conc',(.33,.32,.31),.85); red=mat('red',(.55,.02,.02),.45); steel=mat('steel',(.25,.26,.28),.35,.9); lampm=mat('lamp',(1,.62,.28),.5,emit=22)
def inst(src,loc,rz=0): o=src.copy(); o.location=loc; o.rotation_euler=(0,0,rz); return link(o)
ln=box('dash',(0,30,.003),(.13,3,.004),wl); [inst(ln,(0,30-i*7,.003)) for i in range(1,80)]
for x in(-5,5): box('edge',(x,-250,.003),(.14,700,.004),wl)
b1=box('bar',(-5.75,30,.42),(.42,3.9,.84),conc,bev=.06); b2=box('barr',(-5.75,26,.42),(.42,3.9,.84),red,bev=.06)
for i in range(110):
    for x in(-5.75,5.75): inst(b1 if i%2 else b2,(x,30-i*4,.42))
pole=cyl('pole',(-6.6,20,3.4),.07,6.8,steel,v=16); arm=box('arm',(-5.7,20,6.8),(1.9,.09,.09),steel); head=box('head',(-4.9,20,6.74),(.75,.26,.1),steel,bev=.03); bulb=box('bulb',(-4.9,20,6.67),(.62,.2,.03),lampm)
for i in range(1,24):
    y=20-i*17
    for o in(pole,arm,head,bulb): inst(o,(o.location.x,y,o.location.z)); inst(o,(-o.location.x,y-8,o.location.z))
# Haeuser mit beleuchteten Fenstern
def house(col,seed):
    m=mat('h',col,.8); n=m.node_tree.nodes; l=m.node_tree.links; p=[x for x in n if x.type=='BSDF_PRINCIPLED'][0]; tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,math.pi/2,0) 
    sx=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],sx.inputs[0]); ad=n.new('ShaderNodeMath'); l.new(sx.outputs[0],ad.inputs[0]); l.new(sx.outputs[1],ad.inputs[1]); cb=n.new('ShaderNodeCombineXYZ'); l.new(ad.outputs[0],cb.inputs[0]); l.new(sx.outputs[2],cb.inputs[1])
    br=n.new('ShaderNodeTexBrick'); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=2.4; br.inputs['Row Height'].default_value=3; br.inputs['Mortar Size'].default_value=.62; br.inputs['Mortar Smooth'].default_value=.05; l.new(cb.outputs[0],br.inputs['Vector']); br.inputs['Color1'].default_value=(0,0,0,1); br.inputs['Color2'].default_value=(1,1,1,1); br.inputs['Mortar'].default_value=(0,0,0,1); br.inputs['Bias'].default_value=-.05
    gt=n.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=.5; l.new(br.outputs['Color'],gt.inputs[0]); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1.5; l.new(gt.outputs[0],mu.inputs[0]); p.inputs['Emission Color'].default_value=(1,.5,.18,1); l.new(mu.outputs[0],p.inputs['Emission Strength']); return m
hm=[house(c,i) for i,c in enumerate([(.16,.13,.12),(.2,.17,.13),(.1,.11,.14),(.18,.1,.08)])]
for i in range(34):
    for sx in(-1,1):
        h=random.uniform(9,24); w=random.uniform(9,14); box('haus',(sx*random.uniform(19,24),40-i*15+random.uniform(-2,2),h/2),(10,w,h),random.choice(hm))
for sx in range(-3,4): h=random.uniform(16,34); box('hausx',(sx*16,72,h/2),(14,10,h),random.choice(hm)); box('hausy',(sx*17,-470,h/2),(14,10,h*1.4),random.choice(hm))
# Start- und Ziellinie, Zielbogen
blk=mat('blk',(.012,.012,.012),.6)
FIN=-150
for Y in(-3.0,FIN):
    for i in range(20):
        for j in range(2): box('chk',(-4.75+i*.5,Y-j*.5,.004),(.5,.5,.004),wl if (i+j)%2 else blk)
for x in(-5.2,5.2): box('zp',(x,FIN,2.6),(.3,.3,5.2),red,bev=.04)
box('zb',(0,FIN,5.0),(10.7,.35,1.0),blk,bev=.04)
def text(t,loc,size,m,rot,ex=.01):
    c=D.curves.new('t','FONT'); c.body=t; c.size=size; c.extrude=ex; c.align_x='CENTER'; c.align_y='CENTER'; o=link(D.objects.new('t',c)); o.location=loc; o.rotation_euler=rot; c.materials.append(m); return o
glow=mat('glow',(1,.95,.85),.5,emit=6)
text('ZIEL',(0,FIN+.19,4.98),.85,glow,(math.pi/2,0,math.pi)); text('ZIEL',(0,FIN-.19,4.98),.85,glow,(math.pi/2,0,0))
# Ampel
AX,AY=-2.6,-4.6
cyl('ap',(AX,AY,1.1),.05,2.2,steel); box('ab',(AX,AY,2.75),(.42,.3,1.2),blk,bev=.05)
amp=[]
for i,c in enumerate([(1,.03,.02),(1,.45,.03),(.05,1,.2)]):
    m=mat(f'amp{i}',c,.3,emit=1); z=3.13-i*.38; cyl('al',(AX,AY-.15,z),.145,.04,m,(math.pi/2,0,0)); amp.append([x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0])
    bpy.ops.mesh.primitive_cylinder_add(radius=.165,depth=.2,location=(AX,AY-.24,z),rotation=(math.pi/2,0,0),end_fill_type='NOTHING'); o=bpy.context.object; o.data.materials.append(blk); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.012
# Autos
CR,co=load('car','car'); TR,to=load('toy','toy')
for o in to:
    if o.name.startswith('Fabric') or o.type=='CAMERA': D.objects.remove(o)
for o in co:
    if o.name.startswith('License'): D.objects.remove(o)
rub=mat('rubber',(.014,.014,.014),.75)
for o in D.objects:
    if o.type=='MESH':
        for sl in o.material_slots:
            if sl.material and sl.material.name.startswith('Tireside'): sl.material=rub
pl=box('plate',(0,1.915,.315),(.46,.012,.105),mat('plate',(.8,.8,.78),.4),bev=.004); pl.parent=CR; pt=text('BOSS 1',(0,1.924,.313),.092,blk,(math.pi/2,0,math.pi),.001); pt.parent=CR
W=[D.objects[n] for n in('WheelFrontL','WheelFrontR','WheelRearL','WheelRearR')]
for w in W: w.rotation_mode='XYZ'
TS=15.0
for x in(-.62,.62):
    ld=D.lights.new('hl','SPOT'); ld.energy=260; ld.spot_size=math.radians(62); ld.spot_blend=.7; ld.color=(1,.95,.86); ld.shadow_soft_size=.05; o=link(D.objects.new('hl',ld)); o.parent=CR; o.location=(x,-2.45,.62); o.rotation_euler=(math.radians(82),0,math.pi)
# Flamme aus zwei weichen Koerpern
def flame(col,st,pw,al=1):
    m=D.materials.new('fl'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); o=n.new('ShaderNodeOutputMaterial'); mx=n.new('ShaderNodeMixShader'); tr=n.new('ShaderNodeBsdfTransparent'); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=st; lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=n.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; l.new(lw.outputs['Facing'],iv.inputs[1]); po=n.new('ShaderNodeMath'); po.operation='POWER'; po.inputs[1].default_value=pw; l.new(iv.outputs[0],po.inputs[0]); q=n.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=al; l.new(po.outputs[0],q.inputs[0]); l.new(q.outputs[0],mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(e.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0]); return m
def ball(name,m,sub=4):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1); o=bpy.context.object; o.name=name; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    return o
FL=[]
for nme,m,r,L in(('f1',flame((1,.22,.03),14,2.2),.065,.8),('f2',flame((1,.62,.2),40,1.6),.036,.46),('f3',flame((.35,.55,1),60,1.4),.022,.2)):
    o=ball(nme,m)
    for v in o.data.vertices: k=(v.co.y+1)/2; f=1-.85*k**1.3; v.co.x*=f; v.co.z*=f; v.co.y+=1
    FL.append((o,r,L))
fl=D.lights.new('fl','POINT'); fl.color=(1,.4,.1); fl.shadow_soft_size=.08; FLo=link(D.objects.new('fl',fl))
# Reifenrauch
sm=flame((.42,.42,.46),.6,2.2,.17); SMK=[ball(f's{i}',sm) for i in range(26)]
rs=[(random.random(),random.random(),random.random()) for _ in SMK]
def ez(p): p=max(0,min(1,p)); return p*p*(3-2*p)
def pr(t,a,b): return max(0,min(1,(t-a)/(b-a)))
def mx(a,b,p): return a+(b-a)*p
CUT=[0,2.9,5.6,8.2,10.2,12.9,14.6,DUR]
def state(t):
    """Positionen: (Auto y, Spielzeug x, y, Drehung, Flamme 0-1, Rauch 0-1, Bremsen)"""
    if t<8.2: return dict(c=0,tx=-.75,ty=-2.4,tr=0,f=0,s=0)
    if t<10.2:
        u=t-8.2; cy=-1.1*max(0,u-.75)**2*1.6; ty=-2.4-(1.2*(u-.12)+5*(u-.12)**2 if u>.12 else 0); return dict(c=cy,tx=-.75,ty=ty,tr=0,f=1,s=1 if u<1.7 else .6,spin=u*60)
    if t<12.9:
        u=t-10.2; cy=-30-u*35; return dict(c=cy,tx=-1.05,ty=cy+mx(1.25,-3.3,ez(pr(u,.3,2.2))),tr=math.sin(u*9)*.03,f=1,s=0)
    if t<14.6:
        u=t-12.9; p=1-(1-pr(u,0,.95))**2; ty=mx(FIN+14,FIN-3.75,p); return dict(c=FIN+44-u*15,tx=mx(-.9,-.12,p),ty=ty,tr=ez(pr(u,.35,.95))*2.35,f=1 if u<.45 else 0,s=0)
    return dict(c=FIN-2.3,tx=-1.25,ty=FIN-5.3,tr=.5,f=0,s=0)
def pose(t):
    S=state(t); fr=round(t*FPS); R=random.Random(fr//1); 
    idle=math.sin(t*70)*.0025 if t<8.2 else 0
    sq=.018 if 8.95<t<10.2 else 0
    CR.location=(1.35,S['c'],idle); CR.rotation_euler=(-sq,0,math.sin((t-8.2)*16)*.012 if 8.2<=t<9.4 else 0)
    for i,w in enumerate(W): w.rotation_euler=(S['c']/.38+(S.get('spin',0) if i>1 else 0),0,0)
    TR.location=(S['tx'],S['ty'],.002+(abs(math.sin(t*38))*.006 if S['f'] else 0)); TR.scale=(TS,)*3; TR.rotation_euler=(-.05 if S['f'] and t<10.2 else 0,0,S['tr']+TOYROT)
    M=Matrix.Translation(Vector((S['tx'],S['ty'],0)))@Matrix.Rotation(S['tr'],4,'Z')
    for o,r,L in FL:
        k=S['f']*R.uniform(.75,1.15); o.hide_render=k==0; o.scale=(r*R.uniform(.9,1.1),max(.001,L*k/2),r); o.location=M@Vector((0,.3,.1)); o.rotation_euler=(0,0,S['tr'])
    FLo.location=M@Vector((0,.42,.12)); fl.energy=16*S['f']*R.uniform(.7,1.2)
    for i,o in enumerate(SMK):
        a,b,c=rs[i]; u=t-8.2-a*1.2; on=S['s'] and u>0 and u<1.4; o.hide_render=not on
        if on: z=.13+u*.42; o.scale=(z*1.15,z*1.3,z*.75); o.location=(1.35+(.98 if i%2 else -.98)*(1+u*.3)+(b-.5)*.4,1.35+u*1.5+c*.5,.12+u*.22)
def camera(t):
    f0=2.4
    if t<2.9: p=ez(pr(t,0,2.9)); cam((mx(-1.75,-1.45,p),mx(-5.5,-4.9,p),mx(.36,.3,p)),(mx(.05,-.1,p),-1.4,mx(.62,.55,p)),32,(-.75,-2.7,.15),5)
    elif t<5.6: p=pr(t,2.9,5.6); cam((mx(-2.1,-1.75,p),mx(-3.85,-3.95,p),.27),(-.68,-2.35,.23),54,(-.78,-2.6,.12),4)
    elif t<8.2: p=pr(t,5.6,8.2); cam((-3.5,mx(-10.4,-9.9,p),1.15),(-1.35,-3.6,1.72),46,(AX,AY,2.7),2)
    elif t<10.2: p=pr(t,8.2,10.2); cam((-.35,mx(5.0,3.4,ez(p)),mx(.55,.7,p)),(.1,-3.5,.55),34,(0,-1,.3),4)
    elif t<12.9: S=state(t); u=t-10.2; cam((mx(-4.3,-4.0,u/2.7)+math.sin(t*11)*.012,S['c']+mx(-3.6,-5.6,ez(u/2.7)),.42+math.sin(t*17)*.008),(.35,S['c']+mx(-.4,-2.3,ez(u/2.7)),.5),31,(-.6,S['c']-1.2,.4),4)
    elif t<14.6: p=pr(t,12.9,14.6); cam((.3,FIN-5.6,.26),(-.15,FIN+3,mx(2.1,1.5,ez(p))),25,(-.12,FIN-3.75,.15),4)
    else: p=ez(pr(t,14.6,18)); cam((mx(-2.6,-2.2,p),mx(FIN-8.4,FIN-7.9,p),mx(.46,.38,p)),(mx(-.35,-.5,p),FIN-3.9,.5),36,(-1.25,FIN-5.5,.15),5)
def lights(t):
    k=0 if t<6.35 else 1 if t<7.15 else 2
    for i,a in enumerate(amp): a.inputs['Emission Strength'].default_value=14 if i==k and t>5.2 or (i==0 and t<=5.2) else .02
TOYROT=float(os.environ.get('TOYROT','0'))
def key(fr):
    # drei Teilbilder pro Bild, damit Bewegungsunschaerfe stimmt; Schnitte werden nicht verwischt
    t=fr/FPS; lo=max(c for c in CUT if c<=t+1e-6); hi=min(c for c in CUT if c>t+1e-6)
    objs=[CR,TR,s.camera,FLo]+W+[f[0] for f in FL]
    for d in(-1,0,1):
        u=max(lo,min(hi-1e-3,t+d/FPS)); pose(u)
        if d: 
            keep=[(o.scale.copy()) for o,_,_ in FL]
        camera(u)
        for o in objs+[s.camera]:
            o.keyframe_insert('location',frame=fr+d); o.keyframe_insert('rotation_euler',frame=fr+d)
    pose(t); camera(t); lights(t)
def clear():
    for o in [CR,TR,s.camera,FLo]+W+[f[0] for f in FL]:
        if o and o.animation_data: o.animation_data_clear()
camera(0)
def shot(fr,path):
    clear(); key(fr); s.frame_set(fr); return render(path)
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
if __name__=='__main__':
    if mode=='test':
        for a in sys.argv[2:]: f=round(float(a)*FPS); print('T',a,round(shot(f,f'{HERE}/t/s{float(a):05.2f}.jpg'),1),flush=True)
    else:
        k,n=int(sys.argv[2]),int(sys.argv[3]); os.makedirs(f'{HERE}/fr',exist_ok=True)
        import math as M; st=[M.ceil(c*FPS-1e-6) for c in CUT]; todo=[]
        for i in range(7):
            q=range(st[i],st[i+1]); todo+= list(q) if i in(3,4,5) else sorted(set(list(q)[::2]+[q[-1]]))
        print('N',len(todo),flush=True)
        for fr in todo[k::n]:
            p=f'{HERE}/fr/{fr:05d}.jpg'
            if not os.path.exists(p): shot(fr,p+'.tmp.jpg'); os.rename(p+'.tmp.jpg',p); print(fr,flush=True)
