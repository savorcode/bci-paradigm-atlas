"""Append the sprint 12 content checks (checks.csv) to curation/verification/content_check.csv and update the YAML.

pass -> first_source.verified: true and notes phrase "content verified (library, <date>)";
fail_disputed -> notes phrase "content disputed (<date>): <short reason>". Protocol corrections from fixes.csv
are applied to the protocol block. Rows already in content_check.csv (same entity, DOI and date) are skipped."""
import csv, glob, sys, yaml
sys.path.insert(0, '../../2026-12_w1')
from yamledit import replace_scalar
root = '../../../..'
DATE = '2026-12-08'
files = {yaml.safe_load(open(f))['id']: f for f in glob.glob(f'{root}/paradigms/*/*.yaml')}
log = f'{root}/curation/verification/content_check.csv'
cols = next(csv.reader(open(log)))
seen = {(r['entity_id'], r['source_doi'].lower(), r['date']) for r in csv.DictReader(open(log))}
rows = list(csv.DictReader(open('checks.csv')))
queue = {r['entity_id']: r for r in csv.DictReader(open('queue.csv'))}
for r in rows:
    r['pmcid'] = queue[r['entity_id']]['pmcid'] if r['fulltext_access'] == 'PMC' else ''
fixes = list(csv.DictReader(open('fixes.csv')))

def replace_seq(text, path, items):
    root_node = yaml.compose(text)
    node = root_node
    for k in path:
        node = next(v for kk, v in node.value if kk.value == k)
    lines = text.split('\n')
    s, e = node.start_mark.line, node.end_mark.line
    ind = ' ' * node.start_mark.column
    new = [f'{ind}- {yaml.safe_dump(x, allow_unicode=True, width=10**6).strip().removesuffix("...").strip()}' for x in items]
    return '\n'.join(lines[:s] + new + lines[e:])

def append_note(text, phrase):
    d = yaml.safe_load(text)
    old = d.get('notes') or ''
    return replace_scalar(text, ['notes'], (old.rstrip() + ' ' if old else '') + phrase)

out = []
for r in rows:
    key = (r['entity_id'], r['source_doi'].lower(), DATE)
    if key in seen:
        continue
    f = files[r['entity_id']]; text = open(f).read(); d = yaml.safe_load(text)
    assert d['first_source']['doi'].lower() == r['source_doi'].lower(), r['entity_id']
    for x in [x for x in fixes if x['entity_id'] == r['entity_id']]:
        fld = x['field'].split('.')
        if fld[-1] == 'classes':
            text = replace_seq(text, fld, [c.strip() for c in x['value'].split(';')])
        elif fld[-1] == 'n_classes':
            text = replace_scalar(text, fld, x['value']) if 'n_classes' in d['protocol'] else text
        else:
            text = replace_scalar(text, fld, x['value'])
    if r['outcome'] == 'pass':
        text = replace_scalar(text, ['first_source', 'verified'], 'true')
        text = append_note(text, f'content verified ({r['fulltext_access']}, {DATE})')
    elif r['outcome'] == 'fail_disputed':
        short = r['earlier_candidate'].split(';')[0][:160] if r['earlier_candidate'] else 'the first source does not describe the configuration in protocol'
        text = append_note(text, f'content disputed ({DATE}): {short}')
    open(f, 'w').write(text)
    row = {c: '' for c in cols}
    row.update(entity_type='concrete', entity_id=r['entity_id'], source_doi=r['source_doi'], fulltext_access=r['fulltext_access'],
               fulltext_ref=(f"https://pmc.ncbi.nlm.nih.gov/articles/{r['pmcid']}/" if r.get('pmcid') else f"https://doi.org/{r['source_doi']}"), locator=r['locator'], describes_task=r['describes_task'],
               match_classes=r['match_classes'], match_cue=r['match_cue'], match_timing=r['match_timing'], match_feedback=r['match_feedback'],
               earliest=r['earliest'], earlier_candidate=r['earlier_candidate'], outcome=r['outcome'], checker='maintainer', date=DATE, note=r['note'])
    out.append(row)
with open(log, 'a', newline='') as fh:
    csv.DictWriter(fh, fieldnames=cols).writerows(out)
print(len(out), 'rows appended')
