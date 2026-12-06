"""Fetch task labels, task JSON, the first events.tsv and dataset_description.json for every OpenNeuro dataset graded config.

Usage: python fetch_events.py <openneuro_matches.csv> <clone dir> <fetched.json>
"""
import csv,subprocess,json,os,sys,re,concurrent.futures as cf
base=sys.argv[2]; os.makedirs(base,exist_ok=True)
rows=[r for r in csv.DictReader(open(sys.argv[1])) if r['match']=='config']
dss=sorted({r['ds'] for r in rows})
def run(ds):
    d=f'{base}/{ds}'
    out={'ds':ds}
    try:
        if not os.path.isdir(d):
            subprocess.run(['git','clone','-q','--depth','1','--filter=blob:none','--no-checkout',f'https://github.com/OpenNeuroDatasets/{ds}.git',d],check=True,timeout=120,capture_output=True)
        files=subprocess.run(['git','-C',d,'ls-tree','-r','--name-only','HEAD'],capture_output=True,text=True,timeout=60).stdout.split('\n')
        tasks=sorted({m.group(1) for f in files for m in [re.search(r'task-([A-Za-z0-9]+)',f)] if m})
        out['tasks']=tasks
        want=[]
        for t in tasks:
            js=[f for f in files if re.search(rf'(^|/)task-{t}_[a-z]+\.json$',f) and f.count('/')==0] or [f for f in files if re.search(rf'task-{t}_.*(bold|eeg|meg|ieeg|nirs)\.json$',f)][:1]
            ev=[f for f in files if re.search(rf'task-{t}(_.*)?_events\.tsv$',f)][:1]
            evj=[f for f in files if re.search(rf'^task-{t}_events\.json$',f)]
            want+= [(t,'json',x) for x in js[:1]]+[(t,'events',x) for x in ev]+[(t,'evjson',x) for x in evj]
        want.append((None,'readme','README')) if 'README' in files else None
        want.append((None,'desc','dataset_description.json'))
        info={}
        for t,k,f in want:
            r=subprocess.run(['git','-C',d,'show',f'HEAD:{f}'],capture_output=True,text=True,timeout=60)
            txt=r.stdout
            if txt.startswith('/annex/') or 'annex/objects' in txt[:200]: txt='[annexed]'
            info.setdefault(t or '_',{})[k]=txt[:3000]
        out['info']=info
    except Exception as e:
        out['error']=str(e)[:200]
    return out
res=[]
with cf.ThreadPoolExecutor(8) as ex:
    for o in ex.map(run,dss): res.append(o); print(o['ds'],o.get('tasks'),o.get('error',''),flush=True)
json.dump(res,open(sys.argv[3],'w'))
