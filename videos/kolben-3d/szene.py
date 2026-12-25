# szene.py bau <1-4>: Szene samt Bruch und Physik berechnen -> blend/  |  szene.py render <1-4> [k n] | probe <1-4> f1 f2 ..
import sys, random, time; from motor import *
O=os.environ.get('K3',HIER)+'/'; LANG={1:100,2:116,3:120,4:236}; START={2:0,1:116,3:216,4:336}
ZW={1:[(1,43),(86,100)],2:[(1,49),(92,116)],3:[(1,66),(98,120)],4:[(1,117),(130,164),(182,236)]}       # ruhige Stellen: jedes zweite Bild reicht
noetig=lambda n:[f for f in range(1,LANG[n]+1) if not(f%2==0 and any(a<f<b for a,b in ZW[n]))]
def bruch(o,n,innen,seed=1,rand=.02):
    """Voronoi-Bruch: Netz an Mittelebenen zerschneiden, Schnittflaechen schliessen"""
    rng=np.random.default_rng(seed); o.data.materials.append(innen); mi=len(o.data.materials)-1; B=bmesh.new(); B.from_mesh(o.data); bmesh.ops.remove_doubles(B,verts=B.verts,dist=1e-4); V=np.array([v.co for v in B.verts]); lo,hi=V.min(0),V.max(0)
    from mathutils.bvhtree import BVHTree; tr=BVHTree.FromBMesh(B); S=[]
    while len(S)<n:
        q=rng.uniform(lo,hi); h=tr.find_nearest(Vector(q))
        if (Vector(q)-h[0]).dot(h[1])<rand and all(np.linalg.norm(q-s)>.35*((hi-lo).prod()/n)**(1/3) for s in S): S.append(q)
    S=np.array(S); T=[]
    for i,s in enumerate(S):
        b=B.copy(); D=np.linalg.norm(S-s,axis=1)
        for j in np.argsort(D)[1:18]:
            if not b.verts: break
            m=(s+S[j])/2; d=S[j]-s; g=bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=m,plane_no=d,clear_outer=True,dist=1e-5)['geom_cut']; e=[x for x in g if isinstance(x,bmesh.types.BMEdge)]
            if e:
                r=bmesh.ops.triangle_fill(b,edges=e,use_beauty=True,use_dissolve=False)
                for x in r['geom']:
                    if isinstance(x,bmesh.types.BMFace): x.material_index=mi; x.smooth=False
        if len(b.verts)<5: b.free(); continue
        me=bpy.data.meshes.new('stueck'); b.to_mesh(me); b.free()
        for x in o.data.materials: me.materials.append(x)
        me.set_sharp_from_angle(angle=.6); P=np.array([v.co for v in me.vertices]); c=(P.min(0)+P.max(0))/2; me.transform(Matrix.Translation(-c)); q=bpy.data.objects.new('stueck',me); C().objects.link(q); q.matrix_world=o.matrix_world@Matrix.Translation(c); T.append(q)
    return T
def physik(o,T,kol,f0,f1,schub,g=-22):
    """Stuecke ab f0 frei; Ergebnis als Keyframes"""
    s=bpy.context.scene; bpy.context.view_layer.update(); bpy.ops.rigidbody.world_add(); w=s.rigidbody_world; w.collection=bpy.data.collections.new('rb'); w.substeps_per_frame=24; w.solver_iterations=30; s.gravity=(0,0,g); s.frame_start=f0; s.frame_end=f1; w.point_cache.frame_start=f0; w.point_cache.frame_end=f1
    def rb(x,typ,form,**k):
        w.collection.objects.link(x); x.rigid_body.type=typ; x.rigid_body.collision_shape=form; x.rigid_body.use_margin=True; x.rigid_body.collision_margin=.004
        for a,b in k.items(): setattr(x.rigid_body,a,b)
    # einfache Kollisionskoerper: Kolbenkrone, Decke, halbe Wand
    kr=dreh('kr',[(.0001,-.6),(.985,-.6),(.985,0),(.0001,0)],[],48); kr.parent=kol; de=quader('de',-2,2,-1.0,2,0,.5,[],0); wa=[]
    for i in range(14): a=math.radians(-14+208*(i+.5)/14); q=quader('wa',-.13,.13,0,.3,-3.2,.1,[],0); q.rotation_euler=(0,0,a-math.pi/2); q.location=(math.cos(a),math.sin(a),0); wa.append(q)
    bpy.context.view_layer.update(); rb(kr,'PASSIVE','CONVEX_HULL',kinematic=True,friction=.5,restitution=.15); rb(de,'PASSIVE','BOX',friction=.3)
    for q in wa: rb(q,'PASSIVE','CONVEX_HULL',friction=.3,restitution=.3)
    rng=np.random.default_rng(3); Z=np.mean([q.matrix_world.translation for q in T],0)
    for q in T:
        q.scale=(.97,)*3; rb(q,'ACTIVE','CONVEX_HULL',mass=max(.05,q.dimensions[0]*q.dimensions[1]*q.dimensions[2]*8),friction=.6,restitution=.2,angular_damping=.2)
        # Anfangsschub: zwei Bilder kinematisch bewegen, dann loslassen
        p=q.location.copy(); d=np.array(p)-Z; d/=np.linalg.norm(d)+1e-6; v=(d*np.array([1,1,.35])+np.array([0,-.55,0])+rng.normal(0,.35,3))*schub/24; q.rigid_body.kinematic=True; q.rigid_body.keyframe_insert('kinematic',frame=f0); q.keyframe_insert('location',frame=f0); q.keyframe_insert('rotation_euler',frame=f0); q.location=p+Vector(v); q.rotation_euler=[a+b for a,b in zip(q.rotation_euler,rng.normal(0,.12,3))]; q.keyframe_insert('location',frame=f0+1); q.keyframe_insert('rotation_euler',frame=f0+1); q.rigid_body.keyframe_insert('kinematic',frame=f0+1); q.rigid_body.kinematic=False; q.rigid_body.keyframe_insert('kinematic',frame=f0+2)
    A=[]
    for f in range(f0,f1+1): s.frame_set(f); d=bpy.context.evaluated_depsgraph_get(); A.append([q.evaluated_get(d).matrix_world.copy() for q in T])
    bpy.ops.rigidbody.world_remove()
    for x in [kr,de]+wa: bpy.data.objects.remove(x)
    for i,q in enumerate(T):
        q.animation_data_clear(); q.rotation_mode='QUATERNION'; alt=None
        for k,Mx in enumerate(m[i] for m in A):
            l,r,_=Mx.decompose()
            if alt and r.dot(alt)<0: r.negate()
            alt=r; q.location=l; q.rotation_quaternion=r; q.keyframe_insert('location',frame=f0+k); q.keyframe_insert('rotation_quaternion',frame=f0+k)
        zeig(q,f0,None)
    zeig(o,None,f0); s.frame_start=1; print('hoechste Lage',max(max(m.translation.length for m in a) for a in A))
def zeig(o,ab,bis):
    """sichtbar von ab bis bis-1"""
    def k(f,v): o.hide_render=not v; o.keyframe_insert('hide_render',frame=f)
    if ab is not None: k(0,False); k(ab,True)
    else: k(0,True)
    if bis is not None: k(bis,False)
    for fc in kurven(o):
        if 'hide' in fc.data_path:
            for p in fc.keyframe_points: p.interpolation='CONSTANT'
def kurven(o):
    a=o.animation_data
    if not a or not a.action: return []
    try: return list(a.action.fcurves)
    except AttributeError: return [c for l in a.action.layers for st in l.strips for b in st.channelbags for c in b.fcurves]
def eisig(m):
    """milchige Schlieren im Eis"""
    T=m.node_tree; b=next(n for n in T.nodes if n.type=='BSDF_PRINCIPLED'); c=T.nodes.new('ShaderNodeTexCoord'); n=T.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.6; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=1.6; r=T.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.42; r.inputs[2].default_value=.66; r.inputs[3].default_value=.97; r.inputs[4].default_value=.35; T.links.new(c.outputs['Object'],n.inputs['Vector']); T.links.new(n.outputs[0],r.inputs[0]); T.links.new(r.outputs[0],b.inputs['Transmission Weight']); b.inputs['Base Color'].default_value=(.74,.89,1,1)
def weg(P,f):
    """weiche Interpolation durch (bild,wert)"""
    for (a,x),(b,y) in zip(P,P[1:]):
        if a<=f<=b: u=(f-a)/(b-a); u=u*u*(3-2*u); return x+(y-x)*u
    return P[-1][1] if f>P[-1][0] else P[0][1]
KAM={1:[(1,(1.5,-5.6,-.9),(0,0,-1.45)),(34,(1.5,-7.2,.1),(0,0,-1.0)),(60,(1.0,-7.2,-.2),(0,0,-.85)),(100,(.4,-7.6,.3),(0,0,-1.3))],
     2:[(1,(-.6,-5.0,-.9),(0,0,-1.25)),(36,(-1.3,-6.6,-.5),(0,0,-1.0)),(60,(-1.6,-7.2,-.1),(0,0,-.95)),(116,(-.8,-8.2,.5),(0,0,-1.35))],
     3:[(1,(1.7,-5.6,-1.0),(0,0,-1.4)),(40,(1.2,-7.0,-.2),(0,0,-.85)),(66,(.8,-6.4,-.1),(0,0,-.75)),(120,(-.3,-6.6,-.3),(0,0,-1.25))],
     4:[(1,(-1.6,-5.4,-1.1),(0,0,-1.55)),(44,(-1.0,-6.6,-.5),(0,0,-.75)),(112,(.6,-7.4,-.2),(0,0,-.85)),(124,(.8,-9.2,.0),(0,0,-.95)),(180,(1.4,-9.6,.3),(0,0,-1.0)),(236,(.3,-5.6,.1),(0,0,-.55))]}
KOLB={1:[(1,-1.95),(38,-1.02),(44,-1.00),(56,-.26),(66,-.26),(90,-1.75),(100,-1.95)],2:[(1,-2.0),(40,-1.50),(52,-1.48),(66,-.34),(76,-.34),(100,-1.9),(116,-2.0)],3:[(1,-2.0),(34,-1.06),(54,-.16),(68,-.16),(82,-1.7),(120,-2.0)],4:[(1,-2.0),(42,-.68),(120,-.655),(128,-.60),(236,-.60)]}
def bau_szene(n):
    bpy.ops.wm.read_factory_settings(use_empty=True); M,W,kopf,kol,ple,kur,_=bau(); k=szene(dreh_=1.57); L=LANG[n]; rng=np.random.default_rng(n)
    zitter=lambda f:0 if n!=4 else .012*max(0,min(1,(f-44)/70))*rng.normal()*(f<121)
    for f in range(0,L+2): z=weg(KOLB[n],f)+zitter(f)*.5; stelle(kol,ple,kur,z,f)
    auf=lambda o,dz=0,bis=L+1:[(setattr(o,'location',(o.location.x,o.location.y,weg(KOLB[n],f)+dz)),o.keyframe_insert('location',frame=f)) for f in range(0,bis+1)]
    knall=[];
    if n==1:
        eis=mat('eis',(.93,.97,1),0,.07,trans=1,ior=1.31,bump=.35,skala=3.5); eisig(eis); inn=mat('eisbruch',(.80,.92,1),0,.28,trans=.62,ior=1.31,bump=.6,skala=14)
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=.98); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.09,segments=5,affect='EDGES'); bmesh.ops.translate(bm,vec=(0,0,.49),verts=bm.verts); o=obj('eis',bm,[eis]); o.rotation_euler=(0,0,.45); o.location=(0,-.1,0); auf(o,.004); f0=44; bpy.context.scene.frame_set(f0); T=bruch(o,46,inn,2); physik(o,T,kol,f0,L,3.4); knall=[(f0,.05)]
    if n==2:
        o=poly_haven('garden_gnome',1.47); ton=mat('ton',(.62,.30,.17),0,.85,bump=.6,skala=30); o.location=(0,-.12,0); auf(o,.002)
        for f in range(40,52): o.rotation_euler=(rng.normal(0,.010*(f-39)/6),rng.normal(0,.010*(f-39)/6),.1); o.keyframe_insert('rotation_euler',frame=f)
        o.rotation_euler=(0,0,.1); o.keyframe_insert('rotation_euler',frame=1); o.keyframe_insert('rotation_euler',frame=39); f0=52; bpy.context.scene.frame_set(f0); T=bruch(o,64,ton,5,.0); physik(o,T,kol,f0,L,3.6); knall=[(f0,.06)]
    if n==3:
        o=poly_haven('rubber_duck_toy',1.02); o.location=(0,-.15,0); o.rotation_euler=(0,0,.35); me=o.data; P=np.array([v.co for v in me.vertices]); o.shape_key_add(name='Basis'); s=o.shape_key_add(name='platt'); h=1.02; z=P[:,2]/h; r=np.hypot(P[:,0],P[:,1]); zf=.14/h; rr=np.minimum(r*(1.55+.9*np.sin(np.pi*z)),1e9); rr=.80*np.tanh(rr/.80); q=P.copy(); q[:,0]*=rr/np.maximum(r,1e-6); q[:,1]*=rr/np.maximum(r,1e-6); q[:,1]*=.95; q[:,2]=P[:,2]*zf
        for i,c in enumerate(q): s.data[i].co=c
        s.slider_min=-1
        for f in range(0,L+2):
            kr=weg(KOLB[3],f)
            if f<70: v=max(0,min(1,(1.02+kr)/(1.02-.14))) if f>20 else 0; dz=.002
            else: t=(f-70)/24; v=math.exp(-t*2.6)*math.cos(t*15)*.62; t2=t; dz=max(0,2.6*t2-5.2*t2*t2) if t2<.5 else 0; dz=dz*.7
            if f<70: v=max(0,min(1,(1.02+kr)/(.88))) 
            s.value=v; s.keyframe_insert('value',frame=f); o.location=(0,-.15,kr+.004+dz); o.keyframe_insert('location',frame=f)
            o.rotation_euler=(0,0,.35-1.0*max(0,min(1,(f-72)/22))); o.keyframe_insert('rotation_euler',frame=f)
    if n==4:
        dia=mat('diamant',(.94,.98,1),0,.0,trans=1,ior=2.2); N=16; R=.60; bm=bmesh.new(); ring=lambda r,z,ph,m:[bm.verts.new((r*math.cos(2*math.pi*(i+ph)/m),r*math.sin(2*math.pi*(i+ph)/m),z)) for i in range(m)]
        ring(R*.56,0,0,8); ring(R*.80,.10,.5,8); ring(R,.185,0,16); ring(R,.205,0,16); ring(R*.45,.49,.5,8); bm.verts.new((0,0,.672)); bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.dissolve_limit(bm,angle_limit=.01,verts=bm.verts,edges=bm.edges); o=obj('diamant',bm,[dia],False); o.location=(0,-.2,0); auf(o,.002)
        for f in range(121,L+2): t=(f-121)/24; kr=weg(KOLB[4],f); o.location=(0,-.2,kr+.002+max(0,1.5*t-2.6*t*t)*.55); o.keyframe_insert('location',frame=f); o.rotation_euler=(0,0,.9*max(0,t-.2)); o.keyframe_insert('rotation_euler',frame=f)
        FB=121
        zeit=lambda f:0 if f<FB else ((f-FB)/24*.9 if f<FB+3 else .1125+(f-FB-3)/24*.16 if f<FB+46 else .1125+.287+(f-FB-46)/24*1.25)
        for o_ in W:
            a,z=o_['a'],o_['z']; v=Vector((math.cos(a)*rng.uniform(3,5.5),math.sin(a)*rng.uniform(2.5,4)-.4,rng.uniform(.5,3.5)+1.1*(z+1.5))); w=Vector(rng.normal(0,3,3)); c=Vector((math.cos(a)*1.2,math.sin(a)*1.2,z))
            for f in list(range(44,FB,3))+list(range(FB-1,L+2,1)):
                q=max(0,min(1,(f-60)/58))
                if f<FB: s_=q*q*.055; p=c+Vector((math.cos(a)*s_*(1.4+rng.uniform(-.2,.2)),math.sin(a)*s_,z*0+s_*.5*(z+1.5))); e=Euler((0,0,0))
                else: t=zeit(f); p=c+v*t+Vector((0,0,-4.5*t*t)); e=Euler(w*t)
                o_.matrix_world=Matrix.Translation(p)@e.to_matrix().to_4x4()@Matrix.Translation(-c); o_.keyframe_insert('location',frame=f); o_.keyframe_insert('rotation_euler',frame=f)
        for f in range(40,L+2):
            q=max(0,min(1,(f-50)/68)); t=zeit(f); kopf.location=(.5*t,0,q*q*.022*(f<FB)+rng.normal(0,.004)*q*(f<FB)+7.5*t+(.022 if f>=FB else 0)); kopf.rotation_euler=(0,-.9*t,0); kopf.keyframe_insert('location',frame=f); kopf.keyframe_insert('rotation_euler',frame=f)
        for m in('heiss','heissrot'):
            b=next(x for x in bpy.data.materials[m].node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Emission Strength']
            for f,v in((44,0),(80,.05),(118,.42),(FB+10,.35),(L,.15)): b.default_value=v; b.keyframe_insert('default_value',frame=f)
        gl=bpy.data.lights.new('glut','POINT'); gl.color=(1,.38,.08); gl.shadow_soft_size=.5; go=bpy.data.objects.new('glut',gl); C().objects.link(go); go.location=(0,.45,-.3)
        for f,v in((44,0),(118,16),(FB-1,20),(FB,900),(FB+2,420),(FB+12,60),(FB+50,8)): gl.energy=v; gl.keyframe_insert('energy',frame=f)
        knall=[(FB,.16)]
    for f in range(1,L+1):                          # Kamera mit Handbewegung und Erschuetterung
        K=KAM[n]; ort=[weg([(a,p[i]) for a,p,_ in K],f) for i in range(3)]; zi=[weg([(a,p[i]) for a,_,p in K],f) for i in range(3)]; am=sum(s*math.exp(-(f-a)/5) for a,s in knall if f>=a)+(0 if n!=4 else .012*max(0,min(1,(f-60)/58))*(f<121)); j=rng.normal(0,1,3)*am
        blick(k,(ort[0]+j[0]+.03*math.sin(f*.07),ort[1],ort[2]+j[2]+.02*math.sin(f*.09)),(zi[0]+j[0]*.6,zi[1],zi[2]+j[2]*.6),f)
    bpy.context.scene.frame_end=L; bpy.ops.wm.save_as_mainfile(filepath=f'{O}blend/{n}.blend',relative_remap=False); print('fertig',n)
def bilder(n,L,ziel,proz=100):
    bpy.ops.wm.open_mainfile(filepath=f'{O}blend/{n}.blend'); s=bpy.context.scene; s.render.resolution_percentage=proz
    for f in L:
        p=ziel(f)
        if os.path.exists(p): continue
        s.frame_set(f); s.render.filepath=p[:-4]+'.tmp.jpg'; t=time.time(); bpy.ops.render.render(write_still=True); os.rename(p[:-4]+'.tmp.jpg',p); print('BILD',n,f,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    m,n=sys.argv[1],int(sys.argv[2])
    if m=='bau': bau_szene(n)
    if m=='probe':
        for f in sys.argv[3:]:
            if os.path.exists(f'{O}p{n}_{int(f):03d}.jpg'): os.remove(f'{O}p{n}_{int(f):03d}.jpg')
        bilder(n,[int(f) for f in sys.argv[3:]],lambda f:f'{O}p{n}_{f:03d}.jpg',45)
    if m=='render': bilder(n,noetig(n),lambda f:f'{O}ft/{START[n]+f-1:05d}.jpg')
