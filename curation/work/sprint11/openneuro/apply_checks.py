"""Apply events_check.csv to paradigm dataset entries: change `match` and `note` of downgraded or check rows, drop removed rows,
and fill an empty `interop.bids_task` from a confirmed dataset whose single task label is a plain lowercase word."""
import csv, glob, re, sys, yaml
sys.path.insert(0, '../../2026-12_w1')
from yamledit import replace_scalar
root = '../../../..'
files = {yaml.safe_load(open(f))['id']: f for f in glob.glob(f'{root}/paradigms/*/*.yaml')}
rows = list(csv.DictReader(open('events_check.csv')))
log = []
for r in rows:
    f = files[r['paradigm_id']]; text = open(f).read(); d = yaml.safe_load(text)
    ds = d.get('datasets') or []
    idx = next(i for i, e in enumerate(ds) if r['ds'] in ' '.join(str(e.get(k, '')) for k in ('identifier', 'url', 'name')))
    if r['verdict'] in ('downgraded', 'check'):
        text = replace_scalar(text, ['datasets', idx, 'match'], r['match'])
        old = ds[idx].get('note', '')
        text = replace_scalar(text, ['datasets', idx, 'note'], f"{old}; events check 2026-12-06: {r['reason']}")
        log.append((r['paradigm_id'], r['ds'], r['verdict']))
    elif r['verdict'] == 'removed':
        node = yaml.compose(text).value
        seq = next(v for k, v in node if k.value == 'datasets')
        item = seq.value[idx]
        lines = text.split('\n')
        start = item.start_mark.line
        end = seq.value[idx + 1].start_mark.line if idx + 1 < len(seq.value) else item.end_mark.line
        # include the "- " line of this item
        text = '\n'.join(lines[:start] + lines[end:])
        log.append((r['paradigm_id'], r['ds'], 'removed'))
    open(f, 'w').write(text)
# bids_task
done = set()
for r in rows:
    if r['verdict'] != 'confirmed' or r['paradigm_id'] in done: continue
    tasks = r['bids_tasks'].split(';')
    tasks = [t for t in tasks if t not in ('rest', 'noise', '')]
    if len(tasks) != 1 or not re.fullmatch(r'[a-z]{3,24}', tasks[0]): continue
    f = files[r['paradigm_id']]; text = open(f).read(); d = yaml.safe_load(text)
    if (d.get('interop') or {}).get('bids_task'): continue
    if 'interop' in d and 'bids_task' in d['interop']:
        text = replace_scalar(text, ['interop', 'bids_task'], tasks[0])
    else:
        continue
    open(f, 'w').write(text); done.add(r['paradigm_id']); log.append((r['paradigm_id'], r['ds'], f'bids_task={tasks[0]}'))
for l in log: print(*l)
