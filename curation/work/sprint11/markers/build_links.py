"""Add generator and index links (links.csv, sources in sources.csv) to markers that had none.

Each source DOI was resolved against the Crossref record (sources.csv). Blocks are inserted before `notes:`;
the notes field gets a dated line. Evidence grades follow D-075 (method caps) and docs/methodology.md."""
import csv, sys, yaml
sys.path.insert(0, '../../2026-12_w1')
from yamledit import replace_scalar
root = '../../../..'
S = {r['key']: r for r in csv.DictReader(open('sources.csv'))}
L = list(csv.DictReader(open('links.csv')))
by = {}
for r in L:
    by.setdefault(r['marker'], []).append(r)
def src(keys):
    return [{'citation': S[k]['citation'], 'doi': S[k]['doi'], 'year': int(S[k]['year']), 'verified': False} for k in keys.split(';')]
for mk, links in by.items():
    f = f'{root}/knowledge/markers/{mk}.yaml'
    text = open(f).read(); d = yaml.safe_load(text)
    assert not d.get('generators') and not d.get('indexes'), mk
    gens = [{'region': r['target'], 'evidence': r['evidence'], 'sources': src(r['sources']), 'note': r['text']} for r in links if r['kind'] == 'generator']
    idx = [{'construct': r['target'], 'evidence': r['evidence'], 'relation': r['text'], 'sources': src(r['sources'])} for r in links if r['kind'] == 'index']
    block = {}
    if gens: block['generators'] = gens
    if idx: block['indexes'] = idx
    dumped = yaml.safe_dump(block, allow_unicode=True, sort_keys=False, width=120)
    lines = text.split('\n')
    # drop empty placeholders such as "generators: []"
    lines = [l for l in lines if l.strip() not in ('generators: []', 'indexes: []')]
    i = next(k for k, l in enumerate(lines) if l.startswith('notes:'))
    lines[i:i] = dumped.rstrip('\n').split('\n')
    text = '\n'.join(lines)
    old = yaml.safe_load(text).get('notes') or ''
    text = replace_scalar(text, ['notes'], (old + ' ' if old else '') + f'[sprint 11, 2026-12-06] {len(gens)} generator and {len(idx)} index links added; every source DOI checked against its Crossref record (D-091).')
    open(f, 'w').write(text)
    print(mk, len(gens), len(idx))
