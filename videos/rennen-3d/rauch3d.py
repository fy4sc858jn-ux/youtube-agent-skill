# Startszene ohne Rauch rendern + Rauchpositionen im Bild ausgeben (rauch.json)
import json
ARG=__import__('sys').argv[1:]
__name__='b'; __import__('sys').argv=['x','render','0','1']; exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'scene2.py')).read())
sm=None
for o in SMK: D.objects.remove(o)
SMK.clear()
R=random.Random(7); B=[(8.27+i/70,-1 if i%2 else 1,R.uniform(-1,1),R.uniform(-1,1),R.random()) for i in range(120)]; out={}
os.makedirs(f'{HERE}/fr3',exist_ok=True)
for fr in range(197,245):
    t=fr/FPS; pose(t); camera(t); bpy.context.view_layer.update(); L=[]
    cy=s.camera.location.y
    for i,(b,sd,a,c2,q) in enumerate(B):
        u=t-b
        if u<=0: continue
        g=1-math.exp(-1.6*u); P=Vector((1.35+sd*.86+a*(.06+.45*g)-.25*g,state(b)['c']+1.35+(1.15+.5*c2)*g,.08+(.35+.35*q)*u+.12*g)); r=.10+.62*g**.8
        v=world_to_camera_view(s,s.camera,P)
        if v.z<.35: continue
        L.append((i,v.x,1-v.y,r/v.z,u,v.z))
    out[fr]=L
    p=f'{HERE}/fr3/{fr:05d}.jpg'
    if ARG!=['pos'] and not os.path.exists(p): shot(fr,p+'.tmp.jpg'); os.rename(p+'.tmp.jpg',p); print(fr,flush=True)
json.dump(out,open(f'{HERE}/rauch.json','w'))
