"""Insert `interop: {bids_task: ...}` before `notes:` for the paradigms in bids_task_fill.csv that have no interop block."""
import csv, glob, yaml
files = {yaml.safe_load(open(f))['id']: f for f in glob.glob('../../../../paradigms/*/*.yaml')}
for r in csv.DictReader(open('bids_task_fill.csv')):
    f = files[r['paradigm_id']]; text = open(f).read()
    assert 'interop' not in yaml.safe_load(text), f
    lines = text.split('\n'); i = next(k for k, l in enumerate(lines) if l.startswith('notes:'))
    lines[i:i] = ['interop:', f"  bids_task: {r['bids_task']}"]
    open(f, 'w').write('\n'.join(lines)); print(r['paradigm_id'], r['bids_task'])
