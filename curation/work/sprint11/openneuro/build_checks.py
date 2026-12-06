"""Build events_check.csv from the task labels, task JSON and first events.tsv of each OpenNeuro dataset graded `config` in sprint 9.

Input: fetched.json written by fetch_events.py (git mirrors at github.com/OpenNeuroDatasets, depth 1, blobs on demand).
"""
import csv, json, sys
fetched = {o['ds']: o for o in json.load(open(sys.argv[1]))}
table = {(x['ds'], x['pid']): x for x in json.load(open(sys.argv[2]))}
D = {  # (ds, paradigm) -> (verdict, new_match, reason)
 ('ds000109','SOC-MORAL-001'): ('removed','', 'the released dataset contains only the false-belief task (task-theoryofmindwithmanualresponse); the moral judgement runs are not included'),
 ('ds001634','MEM-CD-001'): ('downgraded','related','number, position and fraction working-memory conditions, not a change-detection display'),
 ('ds001635','MEM-CD-001'): ('downgraded','related','number, position, rotation and addition working-memory conditions, not a change-detection display'),
 ('ds002181','STA-REST-001'): ('downgraded','related','participants watched screen savers with target events, not a plain resting condition'),
 ('ds002422','IMG-MA-001'): ('downgraded','related','verification of already solved sums against a control condition, not self-paced mental calculation'),
 ('ds002799','STM-DBSEP-001'): ('downgraded','related','DBS with concurrent fMRI (BOLD), no evoked-potential recording'),
 ('ds003612','MOT-MI-014'): ('downgraded','related','kinesthetic imagery and execution only; no visual-imagery condition to contrast'),
 ('ds004121','STA-MW-001'): ('downgraded','related','simulated driving with an auditory task; no thought probes'),
 ('ds004279','STA-REST-002'): ('downgraded','related','sentence perception, preparation and production task with short rest segments'),
 ('ds004356','SSR-FFR-002'): ('downgraded','related','continuous music and speech with deconvolved subcortical responses, not a repeated speech syllable'),
 ('ds004837','PER-MMN-003'): ('downgraded','related','pitch and duration deviants in separate oddball runs, not the Optimum-1 multi-feature sequence'),
 ('ds004952','LAN-NAT-001'): ('downgraded','related','reading of a Chinese novel, not listening'),
 ('ds005340','SSR-FFR-002'): ('downgraded','related','peaky speech and clicks for the ABR, not a repeated speech syllable'),
 ('ds005418','STA-RESP-002'): ('downgraded','related','CO2 inhalation challenge, not breath holding'),
 ('ds003483','CTL-SYLL-001'): ('check','check','deduction and induction runs; events carry numeric codes only, syllogism format not confirmed'),
 ('ds005917','STA-KET-001'): ('check','check','task runs (dot probe, emotional faces) are released; the infusion runs and drug condition labels were not found in the task files'),
}
out = []
for (ds, pid), x in table.items():
    o = fetched[ds]
    v, m, r = D.get((ds, pid), ('confirmed', 'config', 'task labels and event codes consistent with the configuration'))
    if v == 'confirmed' and not any(k in x['tasks'] for k in ('trial_type=','condition=','event_type=','value=','cols=')):
        r = 'task label and task description consistent with the configuration; no events file (continuous recording or not released)'
    out.append(dict(ds=ds, paradigm_id=pid, bids_tasks=';'.join(o.get('tasks', [])), events_seen='yes' if 'trial_type=' in x['tasks'] or 'condition=' in x['tasks'] or 'event_type=' in x['tasks'] or 'value=' in x['tasks'] or 'cols=' in x['tasks'] else 'no',
                    verdict=v, match=m, reason=r, date='2026-12-06'))
w = csv.DictWriter(open('events_check.csv', 'w', newline=''), fieldnames=list(out[0]))
w.writeheader(); w.writerows(out)
import collections; print(collections.Counter(o['verdict'] for o in out), collections.Counter(o['events_seen'] for o in out))
