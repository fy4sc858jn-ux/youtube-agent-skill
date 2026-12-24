import json,sys,os,urllib.request,concurrent.futures as C
import subprocess
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ph','')
def get(u,p):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p): subprocess.run(['curl','-sf','--retry','3','-m','300','-o',p+'.t',u],check=True); os.rename(p+'.t',p)
def files(k): return json.loads(subprocess.run(['curl','-sf','--retry','3','https://api.polyhaven.com/files/'+k],capture_output=True,check=True).stdout)
def one(a):
    kind,k,res=a.split(':')
    assert '/' not in k and '..' not in k
    d=files(k)
    if kind=='h': get(d['hdri'][res]['hdr']['url'],f'{B}h/{k}_{res}.hdr')
    if kind=='m':
        g=d['gltf'][res]['gltf']; get(g['url'],f'{B}m/{k}/{k}.gltf')
        for n,v in g['include'].items(): assert '..' not in n and n[0]!='/'; get(v['url'],f'{B}m/{k}/{n}')
    if kind=='t':
        for q,s in(('Diffuse','diff'),('Rough','rough'),('nor_gl','nor'),('Displacement','disp')):
            if q in d: get(d[q][res]['jpg']['url'],f'{B}t/{k}_{s}.jpg')
    return a
with C.ThreadPoolExecutor(8) as e:
    for f in [e.submit(one,a) for a in sys.argv[1:]]:
        try: print('ok',f.result())
        except Exception as x: print('ERR',x)
