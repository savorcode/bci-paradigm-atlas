"""Apply the D-093 rulings of 2026-12-12: source replacements found by full-text reading (D-090),
re-checks of excluded candidates, and notes for entries whose configuration has no matching source yet.
Run from the repository root."""
import csv, glob, sys
import yaml
sys.path.insert(0, 'curation/work/2026-12_w1')
from yamledit import replace_scalar

DATE = '2026-12-12'
PMIDS = {'MOT-TRACK-001': '30532058', 'MOT-CURSOR-003': '25385765'}
CC = 'curation/verification/content_check.csv'
LIT = 'curation/literature.csv'
PL = 'curation/paradigm_literature.csv'
SC = 'curation/verification/sources_check.csv'

def path(i):
    return glob.glob(f'paradigms/*/{i}.yaml')[0]

def add_note(t, extra):
    d = yaml.safe_load(t)
    return replace_scalar(t, ['notes'], (d.get('notes') or '').rstrip() + ' ' + extra)

SWAPS = [
    # id, authors, year, title, venue, doi, pmcid, verified, reason
    ('MOT-GRASP-003', 'Schwarz A, Escolano C, Montesano L, Müller-Putz GR', 2020,
     'Analyzing and decoding natural reach-and-grasp actions using gel, water and dry EEG systems',
     'Frontiers in Neuroscience. 2020;14:849', '10.3389/fnins.2020.00849', 'PMC7438923', True,
     'the 2026-12-04 upgrade to Schwarz et al. 2018 is reverted: that paper uses cue-paced trials with three grasps, while this one describes the self-initiated palmar and lateral grasps of the entry'),
    ('MOT-TRACK-001', 'Kobler RJ, Sburlea AI, Müller-Putz GR', 2018,
     'Tuning characteristics of low-frequency EEG to positions and velocities in visuomotor and oculomotor tracking tasks',
     'Scientific Reports. 2018;8:17713', '10.1038/s41598-018-36326-y', 'PMC6286357', False,
     'Bradberry et al. 2009 describes self-paced centre-out reaching, not pursuit tracking; this paper describes the pursuit tracking task with open-loop decoding; Schalk et al. 2007 (ECoG, joystick tracking of a target moving on a circle) is an earlier candidate, not yet read'),
    ('STM-ADBS-001', 'Little S, Pogosyan A, Neal S, Zavala B, Zrinzo L, Hariz M, Foltynie T, Limousin P, Ashkan K, FitzGerald J, Green AL, Aziz TZ, Brown P', 2013,
     'Adaptive deep brain stimulation in advanced Parkinson disease',
     'Annals of Neurology. 2013;74(3):449-457', '10.1002/ana.23951', 'PMC3886292', True,
     'the earlier clinical study by the same group describes the same beta-triggered on/off stimulation (threshold on subthalamic beta amplitude, stimulation sustained until beta falls below it)'),
    ('MOT-CURSOR-003', 'Bacher D, Jarosiewicz B, Masse NY, Stavisky SD, Simeral JD, Newell K, Oakley EM, Cash SS, Friehs G, Hochberg LR', 2015,
     'Neural point-and-click communication by a person with incomplete locked-in syndrome',
     'Neurorehabilitation and Neural Repair. 2015;29(5):462-471', '10.1177/1545968314554624', 'PMC4426256', False,
     'the earlier paper describes the same configuration (Kalman-filter cursor velocity plus LDA click, copy typing on QWERTY and radial on-screen keyboards); Kim et al. 2011 and Simeral et al. 2011 (point-and-click without a keyboard) are still to be read'),
]

lit = list(csv.DictReader(open(LIT, encoding='utf-8-sig')))
lit_hdr = list(lit[0])
next_id = max(int(r['ref_id'][1:]) for r in lit) + 1
existing = {(r['doi'] or '').lower(): r['ref_id'] for r in lit}
cc_hdr = next(csv.reader(open(CC, encoding='utf-8-sig')))
sc_hdr = next(csv.reader(open(SC, encoding='utf-8-sig')))
cc_rows, lit_rows, pl_rows, sc_rows = [], [], [], []

for pid, au, yr, title, venue, doi, pmcid, verified, reason in SWAPS:
    f = path(pid)
    t = open(f, encoding='utf-8').read()
    d = yaml.safe_load(t)
    old = d['first_source']
    cit = f'{au}. {title}. {venue}.'
    t = replace_scalar(t, ['first_source', 'citation'], cit)
    t = replace_scalar(t, ['first_source', 'doi'], doi)
    t = replace_scalar(t, ['first_source', 'year'], yr)
    if 'pmid' in old:
        t = replace_scalar(t, ['first_source', 'pmid'], PMIDS[pid])
    t = replace_scalar(t, ['first_source', 'verified'], verified)
    first_author = old['citation'].split(',')[0]
    t = add_note(t, f"first_source replaced ({DATE}): {first_author} et al. {old.get('year')} (doi {old.get('doi')}) -> {au.split(',')[0]} et al. {yr} (doi {doi}); {reason} (D-090, D-093)."
                 + (f' content verified (PMC, {DATE}).' if verified else ''))
    open(f, 'w', encoding='utf-8').write(t)
    if doi.lower() in existing:
        rid = existing[doi.lower()]
    else:
        rid = f'R{next_id:04d}'; next_id += 1
        lit_rows.append(dict({k: '' for k in lit_hdr}, ref_id=rid, authors=au, year=yr, title=title, venue=venue, doi=doi, pmid=PMIDS.get(pid, ''),
                             pmcid=pmcid, url=f'https://doi.org/{doi}', found_via='content_check_sprint12',
                             source_page='curation/work/sprint12/fulltext (D-093)', paradigms=pid, verified='true'))
    pl_rows.append([pid, rid, 'first_source', 'content_check_sprint12'])
    sc_rows.append(dict({k: '' for k in sc_hdr}, entity_type='concrete', entity_id=pid, pkg='E', pkg_reviewer='maintainer',
                        check_status='corrected', source_api='PubMed Central record', matched_doi=doi,
                        corrected_fields='citation,doi,year', note=f"first_source replaced (D-090, D-093); previous source: {old.get('doi')}",
                        checker='maintainer', date=DATE))
    cc_rows.append(dict({k: '' for k in cc_hdr}, entity_type='concrete', entity_id=pid, source_doi=doi, fulltext_access='PMC',
                        fulltext_ref=f'https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/', locator='Methods (experimental set-up and paradigm)',
                        describes_task='yes', match_classes='yes', match_cue='yes', match_timing='yes', match_feedback='yes',
                        earliest='yes' if verified else 'unclear', earlier_candidate='' if verified else reason.split('; ')[-1],
                        outcome='pass' if verified else 'fail_disputed', checker='maintainer', date=DATE,
                        note=reason + '. Search scope: the paper\'s citations and the atlas literature registry'))

# re-checks of entries whose earlier candidate was read and excluded
RECHECK = [
    ('SSR-SSVEP-008', '10.1155/2009/864564', 'PMC', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2676320/', '2.1 Operating Protocol', 'yes', '',
     'pass', 'Martinez et al. 2007 (PMC2266836) read: cued training and evaluation runs plus a free-racing mode, but no idle or no-control state is detected in that mode, so it is not the same asynchronous configuration; this paper is the earliest seen. Feedback corrected to continuous (sprint 12 part 1). Search scope: the paper\'s citations and the atlas literature registry'),
    ('PER-AAD-001', '10.1093/cercor/bht355', 'PMC', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4481604/', 'Materials and Methods: Stimuli and Procedures', 'no',
     'Ding N, Simon JZ. Neural coding of continuous speech in auditory cortex during monaural and dichotic listening. J Neurophysiol. 2012;107(1):78-89 (MEG, dichotic two-talker attention), not verified',
     'fail_disputed', 'Mesgarani and Chang 2012 (PMC3870007) read and excluded: the two talkers are mixed monaurally from one loudspeaker, not presented dichotically. Search scope: the paper\'s citations and the atlas literature registry'),
]
for pid, doi, acc, ref, loc, earliest, cand, outcome, note in RECHECK:
    cc_rows.append(dict({k: '' for k in cc_hdr}, entity_type='concrete', entity_id=pid, source_doi=doi, fulltext_access=acc,
                        fulltext_ref=ref, locator=loc, describes_task='yes', match_classes='yes', match_cue='yes', match_timing='yes',
                        match_feedback='yes', earliest=earliest, earlier_candidate=cand, outcome=outcome, checker='maintainer', date=DATE, note=note))
    if outcome == 'pass':
        f = path(pid); t = open(f, encoding='utf-8').read()
        t = replace_scalar(t, ['first_source', 'verified'], True)
        t = add_note(t, f'content verified (PMC, {DATE}): earlier candidate excluded after reading.')
        open(f, 'w', encoding='utf-8').write(t)

NOTES = {
    'MOT-MI-006': f'Ruling ({DATE}, D-093): Dornhege et al. 2004 records left hand, right hand and foot imagery as one three-class experiment; the two-class right-hand versus feet set is a subset later released as a data set, so the paper does not describe the configuration. ID kept; replacement source to be read (candidate: Blankertz et al. 2006, BCI Competition III, data set IVa).',
    'MOT-MI-010': f'Ruling ({DATE}, D-093): the class set (both fists, both feet, rest; target at the top or bottom of the screen) is documented by the PhysioNet EEG Motor Movement/Imagery data set, for which the BCI2000 paper is the required reference; no peer-reviewed description of the configuration has been found. ID kept; first source unverified until one is found.',
}
for pid, extra in NOTES.items():
    f = path(pid); t = open(f, encoding='utf-8').read(); open(f, 'w', encoding='utf-8').write(add_note(t, extra))

with open(CC, 'a', newline='', encoding='utf-8') as fh:
    csv.DictWriter(fh, fieldnames=cc_hdr).writerows(cc_rows)
with open(LIT, 'a', newline='', encoding='utf-8') as fh:
    csv.DictWriter(fh, fieldnames=lit_hdr).writerows(lit_rows)
with open(PL, 'a', newline='', encoding='utf-8') as fh:
    csv.writer(fh).writerows(pl_rows)
with open(SC, 'a', newline='', encoding='utf-8') as fh:
    csv.DictWriter(fh, fieldnames=sc_hdr).writerows(sc_rows)
print(len(cc_rows), 'check rows;', len(lit_rows), 'literature rows')
