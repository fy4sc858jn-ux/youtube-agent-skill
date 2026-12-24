# Feldweg mit Spurrillen, Pfuetzen und Gras (Poly Haven, CC0). Traktor zieht Sportwagen aus dem Schlamm.
import json, numpy as np
from trecker import *
from bpy_extras.object_utils import world_to_camera_view
MODE=sys.argv[1]; FPS=24; DUR=20.0
s=reset(*(tuple(int(q) for q in os.environ.get('TRES','360,640,8').split(',')) if MODE=='test' else (720,1280,8))); c=s.cycles; c.max_bounces=5; c.diffuse_bounces=1; c.glossy_bounces=3; c.transparent_max_bounces=10
s.render.use_motion_blur=True; s.render.motion_blur_shutter=.5
w=world(f'{PH}/h/spaichingen_hill_8k.hdr',float(os.environ.get('LICHT','.9')),0)
UY=float(os.environ.get('UY','.55')); [n for n in w.node_tree.nodes if n.type=='MAPPING'][0].inputs['Rotation'].default_value=(0,0,math.pi-(UY-.5)*2*math.pi-math.pi/2); w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=1024
ld=D.lights.new('sonne','SUN'); ld.energy=5.5; ld.color=(1,.84,.64); ld.angle=math.radians(.6); so=link(D.objects.new('sonne',ld)); az,el=math.radians(-128),math.radians(30); so.rotation_euler=Vector((-math.cos(az)*math.cos(el),-math.sin(az)*math.cos(el),-math.sin(el))).to_track_quat('-Z','Y').to_euler()
# ---------- Gelaende
rg=np.random.default_rng(3)
def rausch(x,y,sc,seed):
    r=np.random.default_rng(seed); G=r.random((256,256)); u=x/sc+500; v=y/sc+500; i=np.floor(u).astype(int); j=np.floor(v).astype(int); a=u-i; b=v-j; a=a*a*(3-2*a); b=b*b*(3-2*b); g=lambda p,q:G[p%256,q%256]
    return g(i,j)*(1-a)*(1-b)+g(i+1,j)*a*(1-b)+g(i,j+1)*(1-a)*b+g(i+1,j+1)*a*b-.5
def hoehe(x,y,fein=True):
    x=np.asarray(x,float); y=np.asarray(y,float); h=.10*rausch(x,y,2.3,1)+.05*rausch(x,y,.8,2)
    if fein: h=h+.035*rausch(x,y,.3,4)+.018*rausch(x,y,.13,5)
    weg=1/(1+np.exp((np.abs(x)-1.75)/.18)); h=h*(1-.45*weg)+.10*(1-weg)                      # Wegrand hoeher
    wob=.05*rausch(y,y*0,1.7,6)
    for m in(-.82,.82):
        d=np.abs(x-m-wob); tief=.10+.03*rausch(y,y*0,1.1,7); h=h-tief*np.exp(-(d/.17)**4)+.055*np.exp(-((d-.27)/.09)**2)*(1+rausch(x,y,.25,8))
    loch=np.exp(-((y-.05)/2.3)**6); 
    for m in(-.82,.82): d=np.abs(x-m); h=h-loch*(.07*np.exp(-(d/.22)**4)-.075*np.exp(-((d-.36)/.10)**2)*(1+1.2*rausch(x,y,.2,9)))
    return h
def netz(name,x0,x1,nx,y0,y1,ny,m):
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny)); Z=hoehe(X,Y); v=np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32); a=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel(); F=np.stack([a,a+1,a+nx+1,a+nx],-1)
    me=D.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(m); return link(D.objects.new(name,me))
schl=scan('schlamm','brown_mud_03',2.2,(.50,.41,.33),bump=1.6,macro=.45)
# Schlamm: tiefe Stellen nass und glaenzend
nt=schl.node_tree; n=nt.nodes; l=nt.links; p=P(schl); geo=n.new('ShaderNodeNewGeometry'); sx=n.new('ShaderNodeSeparateXYZ'); l.new(geo.outputs['Position'],sx.inputs[0]); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.06; mr.inputs[2].default_value=-.06; l.new(sx.outputs[2],mr.inputs[0])
src=p.inputs['Roughness'].links[0].from_socket; mm=n.new('ShaderNodeMix'); mm.data_type='FLOAT'; l.new(mr.outputs[0],mm.inputs[0]); l.new(src,mm.inputs[2]); mm.inputs[3].default_value=.36; l.new(mm.outputs[0],p.inputs['Roughness'])
sc=p.inputs['Base Color'].links[0].from_socket; md=n.new('ShaderNodeMapRange'); md.inputs[3].default_value=1; md.inputs[4].default_value=.55; l.new(mr.outputs[0],md.inputs[0]); mu=n.new('ShaderNodeVectorMath'); mu.operation='MULTIPLY'; l.new(sc,mu.inputs[0]); l.new(md.outputs[0],mu.inputs[1]); l.new(mu.outputs[0],p.inputs['Base Color'])
wiese=scan('wiese','leafy_grass',2.4,(.62,.70,.42),bump=1.2,macro=.35)
netz('weg',-2.3,2.3,150,-52,26,1950,schl); netz('wl',-42,-2.3,160,-60,60,420,wiese); netz('wr',2.3,42,160,-60,60,420,wiese); netz('vorn',-2.3,2.3,24,26,60,120,schl); netz('hint',-2.3,2.3,24,-60,-52,30,schl)
wa=mat('wasser',(.055,.040,.026),.03); P(wa).inputs['IOR'].default_value=1.33; box('wasser',(0,-13,-.1395),(3.2,78,.05),wa)
# Gras als wiederverwendete Buescheltreppiche
gr=[o for k in('grass_medium_01','grass_medium_02') for o in gltf(k) if o.type=='MESH']
for o in list(gr):
    if any(q in o.name for q in('01_tall','01_mid_a','01_mid_b','01_tiny')): gr.remove(o); D.objects.remove(o)
for o in gr: o.parent=None
def teppich(nm,anz,seed):
    c0=D.collections.new(nm); R=random.Random(seed); 
    for i in range(anz):
        q=R.choice(gr); o=D.objects.new('g',q.data); o.location=(R.uniform(-.5,.5),R.uniform(-.5,.5),0); k=R.uniform(.9,1.7); o.rotation_euler=(math.pi/2 if q.rotation_mode=='XYZ' and abs(q.rotation_euler.x)>1 else 0,0,R.uniform(0,6.3)); o.scale=(k,k,k*R.uniform(.8,1.2)); c0.objects.link(o)
    return c0
TEP=[teppich(f'tep{i}',70,i) for i in range(5)]; TD=[teppich(f'ted{i}',22,20+i) for i in range(3)]
R=random.Random(9); cnt=0
for iy in range(-34,17):
    for sd in(-1,1):
        for ix in range(0,9):
            x=sd*(2.35+ix*.92); y=iy*.95+R.uniform(-.1,.1); 
            if ix>4 and R.random()<.25: continue
            put(R.choice(TEP),(x,y,float(hoehe(x,y,False))-.02),R.choice([0,1,2,3])*math.pi/2,R.uniform(.95,1.15)*(.68 if sd<0 and ix<4 else 1)); cnt+=1
    if iy%2==0: put(R.choice(TD),(R.uniform(-.08,.08),iy*.95,float(hoehe(0,iy*.95,False))-.03),R.uniform(0,6),.62)       # Grasnarbe in der Mitte
for _ in range(420):
    a=R.uniform(10,30)*R.choice((-1,1)); y=R.uniform(-45,40); put(R.choice(TEP),(a,y,float(hoehe(a,y,False))-.02),R.uniform(0,6),R.uniform(1.1,1.7))
for o in gr: D.objects.remove(o)
# Zaunpfaehle und zwei Baeume
holz=scan('holz','brown_mud',.6,(.85,.72,.55)); 
for i in range(26):
    y=22-i*2.6; x=6.3+R.uniform(-.08,.08); q=cyl('pfahl',(x,y,.55),.055,1.3,holz,(R.uniform(-.05,.05),R.uniform(-.05,.05),0),12)
dr=mat('draht',(.3,.3,.3),.4,.9)
for z in(.55,.95): cyl('draht',(6.3,-10,z),.004,66,dr,(math.pi/2,0,0),6)
g=gltf('jacaranda_tree'); keep=[o for o in g if o.type=='MESH' and 'LOD0' in o.name]
for o in g:
    if o not in keep: D.objects.remove(o)
bau=lib('baum',keep); [put(bau,(x,y,0),r,k) for x,y,r,k in((13,17,.4,.62),(-15,28,2,.7),(19,-7,3.6,.66),(12.5,-24,5,.5))]
# ---------- Autos
CR,co=load('car','car')
for o in co:
    if o.name.startswith('License'): D.objects.remove(o)
rub=mat('rubber',(.014,.014,.014),.75)
for o in D.objects:
    if o.type=='MESH':
        for sl in o.material_slots:
            if sl.material and sl.material.name.startswith('Tireside'): sl.material=rub
def verdrecken(m,hoch):
    """Schlammspritzer ueber ein fertiges Material legen, unten dicht, oben vereinzelt"""
    nt=m.node_tree; n=nt.nodes; l=nt.links
    ps=[x for x in n if x.type=='BSDF_PRINCIPLED']
    if not ps: return
    p=ps[0]; tc=n.new('ShaderNodeTexCoord'); ob=n.new('ShaderNodeTexNoise'); tc.object=CR; ob.inputs['Scale'].default_value=11; ob.inputs['Detail'].default_value=12; ob.inputs['Roughness'].default_value=.78; l.new(tc.outputs['Object'],ob.inputs['Vector']); sp=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],sp.inputs[0])
    h=n.new('ShaderNodeMapRange'); h.inputs[1].default_value=0; h.inputs[2].default_value=hoch; h.inputs[3].default_value=.22; h.inputs[4].default_value=-.22; l.new(sp.outputs[2],h.inputs[0]); ad=n.new('ShaderNodeMath'); l.new(h.outputs[0],ad.inputs[0]); l.new(ob.outputs[0],ad.inputs[1]); r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.54; r.inputs[2].default_value=.58; l.new(ad.outputs[0],r.inputs[0]); f=r.outputs[0]
    for nm,val in(('Base Color',(.075,.052,.034,1)),('Roughness',.55),('Metallic',0),('Coat Weight',0),('Emission Strength',None)):
        if val is None or nm not in p.inputs: continue
        k=p.inputs[nm]; x=n.new('ShaderNodeMix'); x.data_type='RGBA' if nm=='Base Color' else 'FLOAT'; A,B=(6,7) if nm=='Base Color' else (2,3); l.new(f,x.inputs[0]); x.inputs[B].default_value=val
        if k.links: l.new(k.links[0].from_socket,x.inputs[A])
        else: x.inputs[A].default_value=k.default_value
        l.new(x.outputs[2 if nm=='Base Color' else 0],k)
done=set()
for o in co:
    try:
        if o.type!='MESH': continue
    except ReferenceError: continue
    for sl in o.material_slots:
        m=sl.material
        if m and m.name not in done and not any(q in m.name.lower() for q in('glass','light','lamp')): done.add(m.name); verdrecken(m,1.15)
print('MAT',sorted(done),'GRAS',cnt,flush=True)
pl=box('plate',(0,1.915,.315),(.46,.012,.105),mat('plate',(.8,.8,.78),.4),bev=.004); pl.parent=CR; pt=text3('BOSS 1',(0,1.924,.313),.092,D.materials['rubber'],(math.pi/2,0,math.pi)); pt.parent=CR
W=[D.objects[q] for q in('WheelFrontL','WheelFrontR','WheelRearL','WheelRearR')]
for q in W: q.rotation_mode='XYZ'
TR,HR,VR=traktor()
# Kette
kst=lack('kette',(.10,.10,.10),.8,.2); bpy.ops.mesh.primitive_torus_add(major_radius=.034,minor_radius=.0095,major_segments=20,minor_segments=8); kg=bpy.context.object; kg.scale=(1,1.45,1); bpy.ops.object.transform_apply(scale=True); kg.data.materials.append(kst); bpy.ops.object.shade_smooth(); KET=[kg]+[link(kg.copy()) for _ in range(45)]
# Schlammbrocken
br=mat('brocken',(.04,.027,.017),.45); BR=[]; Q=random.Random(4)
for i in range(6):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); o=bpy.context.object; o.data.materials.append(br)
    for v in o.data.vertices: v.co*=Q.uniform(.35,1.4)
    bpy.ops.object.shade_smooth(); BR.append(o)
BR+=[link(BR[i%6].copy()) for i in range(520)]; BP=[(Q.random(),Q.choice((-1,1)),Q.gauss(0,1),Q.uniform(.5,1),Q.random(),Q.random()) for _ in BR]
def ez(p): p=max(0,min(1,p)); return p*p*(3-2*p)
def pr(t,a,b): return max(0,min(1,(t-a)/(b-a)))
def mx(a,b,p): return a+(b-a)*p
CUT=[0,3.1,5.4,8.3,10.9,12.1,13.7,16.4,DUR]
def state(t):
    """c=Auto y, cz=Einsinktiefe, T=Traktor (x,y), spin=Radschlupf in rad, wurf=Schlamm 0-1, kette=Durchhang oder None"""
    S=dict(c=0,cz=-.135,cr=.0,tx=0,ty=30,spin=t*34,wurf=1,kette=None)
    if t<5.4: S['spin']=t*34+3*math.sin(t*3); return S
    if t<8.3: u=t-5.4; S.update(tx=3.05,ty=mx(13.5,1.6,u/2.9),wurf=0,spin=0); return S
    if t<10.9: S.update(ty=-5.6,wurf=0,spin=0,kette=.17); return S
    if t<13.7:
        u=t-10.9; z=ez(pr(u,.25,.7)); weg=0 if u<.9 else 1.05*(u-.9)**1.7; S.update(c=-weg,cz=mx(-.135,-.035,ez(pr(u,.95,2.0))),cr=.02*math.sin(min(u-.9,1.2)*5)*math.exp(-max(0,u-.9)*1.5) if u>.9 else 0,ty=-5.6-.16*z-weg,kette=mx(.17,.012,z),spin=0 if u<.7 else (u-.7)*22,wurf=1 if u>.75 else 0); return S
    if t<16.4: u=t-13.7; S.update(c=-14-u*2.6,cz=-.03,ty=-14-5.76-u*2.6,kette=.02,spin=0,wurf=0); return S
    S.update(c=-24,cz=-.03,ty=-29.76,kette=.13,spin=0,wurf=0); return S
def boden(x,y,r=.3): return float(np.mean(hoehe([x,x,x],[y-r,y,y+r],False)))
def pose(t):
    S=state(t); z=math.sin(t*31)*.0022
    vib=.006*math.sin(t*47) if S['wurf'] else 0
    CR.location=(0,S['c'],S['cz']+z+vib); CR.rotation_euler=(.018 if t<10.9 else S['cr'],.012*math.sin(t*5.1) if S['wurf'] else 0,.012*math.sin(t*6.3) if S['wurf'] else 0)
    for i,q in enumerate(W): q.rotation_euler=(S['c']/.36+(S['spin'] if i>1 else 0),0,0)
    x,y=S['tx'],S['ty']; hl=[boden(x+sx*.665,y+.75)for sx in(-1,1)]; vl=[boden(x+sx*.6,y-1.1) for sx in(-1,1)]; hh=sum(hl)/2; vv=sum(vl)/2; rk=math.sin(t*2*math.pi*6.5)*.0035
    TR.location=(x,y,hh+(vv-hh)*(.75/1.85)+.015+rk); TR.rotation_euler=(math.atan2(hh-vv,1.85)+rk*.5,math.atan2(hl[0]-hl[1],1.33)*.8,0)
    for q in HR: q.rotation_euler=(y/.68,0,0)
    for q in VR: q.rotation_euler=(y/.37,0,0)
    # Kette
    a=Vector((0,S['ty']+1.42,TR.location.z+.50)); b=Vector((0,S['c']-2.30,CR.location.z+.34)); k=S['kette']; L=(b-a).length; n=min(len(KET),max(2,int(L*(1+(2.7*(k or 0)**2))/.078)))
    for i,o in enumerate(KET):
        o.hide_render=k is None or i>=n
        if o.hide_render: continue
        f=(i+.5)/n; q=a.lerp(b,f); q.z-=4*k*f*(1-f); d=(b-a)/L; d.z-=4*k*(1-2*f)/L; o.location=q; o.rotation_euler=(d.to_track_quat('Y','Z').to_matrix()@Matrix.Rotation(math.pi/2*(i%2)+.3,3,'Y')).to_euler()
    # fliegender Schlamm: ballistische Bahn ab Hinterrad
    for o,(ph,sd,g1,v,q1,q2) in zip(BR,BP):
        T0=.85; lo=max(c for c in CUT if c<=t+1e-6); st=lo-.8 if lo<5 else 10.9+.8; n=math.floor((t-st)/T0-ph); born=st+(n+ph)*T0; u=t-born; on=S['wurf'] and n>=0 and u<T0*.98
        if lo>5 and born<st: on=False
        o.hide_render=not on
        if not on: continue
        h=random.Random(n*977+int(ph*1e6)); w0=math.radians(h.uniform(22,76)); sp=v*h.uniform(3.6,7.6); vy=sp*math.cos(w0); vz=sp*math.sin(w0); vx=h.gauss(0,.45)+sd*.12; y0=S['c']+1.62; z0=.06
        r=.005+.024*q1**2.4; pos=Vector((sd*.84+h.uniform(-.11,.11)+vx*u,y0+vy*u,z0+vz*u-4.9*u*u)); o.location=pos
        if pos.z<-.05: o.hide_render=True; continue
        ve=Vector((vx,vy,vz-9.8*u)); st1=1+ve.length*.0075/r; o.scale=(r,r*st1,r); o.rotation_euler=ve.to_track_quat('Y','Z').to_euler()
def camera(t):
    S=state(t)
    if t<3.1: p=ez(pr(t,0,3.1)); cam((mx(-3.7,-3.3,p),mx(-5.3,-4.9,p),mx(.95,.82,p)),(mx(-.05,-.15,p),-.1,mx(.95,.88,p)),33,(-.5,-2.0,.45),5)
    elif t<5.4: p=pr(t,3.1,5.4); cam((mx(-2.55,-2.35,p),mx(-.35,-.15,p),mx(.36,.32,p)),(-.62,1.75,mx(.46,.42,p)),40,(-.9,1.3,.25),4)
    elif t<8.3: p=pr(t,5.4,8.3); cam((mx(1.15,1.35,p),mx(-5.6,-5.9,p),mx(.62,.72,p)),(mx(1.75,2.05,ez(p)),3.2,mx(1.15,1.2,p)),36,(3.0,state(t)['ty']-1.2,1),5.6)
    elif t<10.9: p=pr(t,8.3,10.9); cam((mx(-4.3,-4.0,p),mx(-11.6,-11.2,p),1.5),(mx(-.45,-.35,p),-3.6,mx(1.1,1.05,p)),40,(-.3,-5,.9),8)
    elif t>=12.1 and t<13.7: S=state(t); p=pr(t,12.1,13.7); y=S['ty']; cam((-3.5+math.sin(t*13)*.01,y*.9-4.9,.72+math.sin(t*19)*.008),(mx(-.42,-.35,p),y+1.5,1.0),35,(-.3,y,.9),6.3)
    elif t<13.7: S=state(t); p=pr(t,10.9,13.7); cam((-2.35+math.sin(t*13)*.006,S['c']*.8-4.3,.50+math.sin(t*19)*.005),(-.05,S['c']*.92-2.1,.55),31,(-.3,S['c']-2.3,.4),5)
    elif t<16.4: p=pr(t,13.7,16.4); y=S['ty']; cam((mx(-2.75,-2.95,p)+math.sin(t*9)*.008,y-mx(5.6,5.3,p),.78+math.sin(t*14)*.006),(mx(-.25,-.3,p),y+.6,1.12),31,(-.3,y-1.2,.95),5)
    else: p=ez(pr(t,16.4,20)); y=S['ty']; cam((mx(-1.95,-1.6,p),mx(y-3.5,y-2.95,p),mx(1.42,1.52,p)),(mx(.05,0,p),y+.3,mx(1.32,1.40,p)),38,(-.1,y+.2,1.5),4)
ALL=[CR,TR]+W+HR+VR
def key(fr):
    t=fr/FPS; lo=max(c for c in CUT if c<=t+1e-6); hi=min(c for c in CUT if c>t+1e-6)
    for d in(-1,0,1):
        u=max(lo,min(hi-1e-3,t+d/FPS)); pose(u); camera(u)
        for o in ALL+[s.camera]: o.keyframe_insert('location',frame=fr+d); o.keyframe_insert('rotation_euler',frame=fr+d)
    pose(t); camera(t)
def shot(fr,path):
    for o in ALL+[s.camera]:
        if o and o.animation_data: o.animation_data_clear()
    key(fr); s.frame_set(fr); return render(path)
def bilder():
    st=[math.ceil(c*FPS-1e-6) for c in CUT]; todo=[]
    for i in range(8): q=range(st[i],st[i+1]); todo+=list(q) if i in(0,1,4,5) else sorted(set(list(q)[::2]+[q[-1]]))
    return todo
def abgas():
    """Auspuffwolken: Bildposition, Radius, Alter, Tiefe, Grauwert"""
    out={}; Rr=random.Random(8); B=[]; b=5.4
    while b<20: last=11.1<b<13.7; B.append((b,last,Rr.random(),Rr.gauss(0,1),Rr.gauss(0,1))); b+=1/(13 if last else 6.5)
    for fr in range(130,480):
        t=fr/FPS; pose(t); camera(t); bpy.context.view_layer.update(); lo=max(c for c in CUT if c<=t+1e-6); L=[]; cur=state(t)
        for i,(b,la,q,g1,g2) in enumerate(B):
            u=t-b
            if u<=0 or u>2.2: continue
            bs=state(max(b,8.3 if lo==8.3 else 13.7 if lo==13.7 else 16.4 if lo==16.4 else 5.4)); ty=cur['ty'] if lo in(8.3,16.4) else bs['ty']-(2.6*(13.7-b) if lo==13.7 and b<13.7 else 0)*-1; g=1-math.exp(-2.2*u); PP=Vector((bs['tx']+.17+.28*g*(1+.2*g1)+.05*g1*g,ty-.72+.12*g2*g,2.02+(1.0 if la else .62)*g+.18*u)); r=(.045+(.42 if la else .26)*g)
            v=world_to_camera_view(s,s.camera,PP)
            if v.z<.4: continue
            L.append((i,v.x,1-v.y,r/v.z*s.camera.data.lens/36,u,v.z,.16 if la else .42))
        out[fr]=L
    json.dump(out,open(f'{HERE}/abgas.json','w'))
camera(0); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
if __name__=='__main__':
    if MODE=='pos': abgas()
    elif MODE=='test':
        for a in sys.argv[2:]: print('T',a,round(shot(round(float(a)*FPS),f'{HERE}/t/f{float(a):05.2f}.jpg'),1),flush=True)
    else:
        k,n=int(sys.argv[2]),int(sys.argv[3]); os.makedirs(f'{HERE}/ft',exist_ok=True); todo=bilder(); print('N',len(todo),flush=True)
        for fr in todo[k::n]:
            p=f'{HERE}/ft/{fr:05d}.jpg'
            if not os.path.exists(p): shot(fr,p+'.tmp.jpg'); os.rename(p+'.tmp.jpg',p); print(fr,flush=True)
